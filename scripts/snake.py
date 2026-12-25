"""Turns the contribution calendar into a pixel snake animation.

Usage: python scripts/snake.py OUTPUT.svg   (needs GITHUB_TOKEN and GITHUB_USER)
"""
import json
import os
import sys
from pathlib import Path
from urllib.request import Request, urlopen

QUERY = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionLevel weekday}}}}}}"
LEVELS = {"NONE": "#eef1ec", "FIRST_QUARTILE": "#bfe8c5", "SECOND_QUARTILE": "#86d196", "THIRD_QUARTILE": "#4fb36a", "FOURTH_QUARTILE": "#2f8a55"}
STEP, SECONDS, LENGTH = 12, 28, 6


def calendar(user, token):
    request = Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"u": user}}).encode(),
                      {"Authorization": f"Bearer {token}", "User-Agent": "profile-snake"})
    with urlopen(request, timeout=30) as response:
        return json.load(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def render(data):
    weeks = data["weeks"]
    w, h = len(weeks) * STEP + 20, 7 * STEP + 20
    # Down one column, up the next, with room to enter and leave the board.
    path = [(-2 - LENGTH, 0)] + [(x, y) for x in range(len(weeks)) for y in (range(7) if x % 2 == 0 else range(6, -1, -1))]
    end = path[-1]
    path.append((len(weeks) + 1 + LENGTH, end[1]))
    times, clock = [0], 0
    for a, b in zip(path, path[1:]):
        clock += abs(a[0] - b[0]) + abs(a[1] - b[1])
        times.append(clock)
    when = {cell: t / clock for cell, t in zip(path, times)}
    keys = []
    for i, (cell, t) in enumerate(zip(path, times)):
        before, after = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
        straight = (cell[0] - before[0], cell[1] - before[1]) == (after[0] - cell[0], after[1] - cell[1])
        if i in (0, len(path) - 1) or not straight:
            keys.append(f"{t / clock * 100:.2f}%{{transform:translate({cell[0] * STEP}px,{cell[1] * STEP}px)}}")
    css = (f"@keyframes s{{{''.join(keys)}}}.s{{animation:s {SECONDS}s linear infinite}}"
           f"@keyframes e{{0%,45%{{opacity:0}}46%,to{{opacity:1}}}}.e{{animation:e {SECONDS}s steps(1) infinite}}"
           "@media(prefers-reduced-motion:reduce){*{animation:none!important}}")
    cells = []
    for x, week in enumerate(weeks):
        for day in week["contributionDays"]:
            y, level = day["weekday"], day["contributionLevel"]
            shape = f'd="M{x * STEP + 1} {y * STEP}h8v1h1v8h-1v1h-8v-1h-1v-8h1z"/>'
            cells.append(f'<path fill="{LEVELS["NONE"]}" {shape}')
            if level != "NONE":
                # Vanishes when the snake arrives, then grows back before its next lap.
                cells.append(f'<path class="e" style="animation-delay:{(when[x, y] - 1) * SECONDS:.2f}s" fill="{LEVELS[level]}" {shape}')
    body = []
    pace = SECONDS / clock
    for i in reversed(range(LENGTH)):
        color = "#f5964b" if i % 2 == 0 else "#ffb877"
        eyes = '<path fill="#26324d" d="M2 3h2v2h-2zM6 3h2v2h-2z"/><path fill="#e8605a" d="M4 8h2v2h-2z"/>' if i == 0 else ""
        body.append(f'<g class="s" style="animation-delay:{i * pace * .85 - SECONDS:.2f}s"><path fill="{color}" d="M1 0h8v1h1v8h-1v1h-8v-1h-1v-8h1z"/>{eyes}</g>')
    title = f"A pixel snake eating {data['totalContributions']} contributions from the past year"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges" role="img" aria-label="{title}">'
            f'<title>{title}</title><style>{css}</style><path fill="#26324d" d="M2 0h{w - 4}v2h2v{h - 4}h-2v2h-{w - 4}v-2h-2v-{h - 4}h2z"/>'
            f'<path fill="#fffdf6" d="M2 2h{w - 4}v{h - 4}h-{w - 4}z"/><svg x="2" y="2" width="{w - 4}" height="{h - 4}"><g transform="translate(9 9)">{"".join(cells)}{"".join(body)}</g></svg></svg>\n')


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(calendar(os.environ["GITHUB_USER"], os.environ["GITHUB_TOKEN"])), encoding="utf-8", newline="\n")
