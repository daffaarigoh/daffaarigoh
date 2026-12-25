"""Draws every animated SVG used in the profile README. Run: python scripts/art.py"""
from math import atan2, pi
from pathlib import Path
from random import Random
from pixel import Grid, document, width

OUT = Path(__file__).parent.parent / "assets"

INK, NAVY, NAVY2, HAIR = "#26324d", "#2f4270", "#4a63a0", "#1f2233"
SKIN, SKIN2 = "#d99a6c", "#b97a50"
CYAN, TEAL, ORANGE, YELLOW = "#4cc3e0", "#2fa58e", "#f5964b", "#ffd05c"
PINK, RED, GREEN, LEAF, LEAF2 = "#f59ab5", "#e8605a", "#62c06f", "#8fd694", "#5fb878"
WHITE, PAPER, CREAM, GREY, GREY2 = "#ffffff", "#fffdf6", "#fff1d6", "#c9d3e3", "#93a1ba"
WOOD, WOOD2 = "#d9a066", "#b57d48"
PAL = dict(K=HAIR, H="#454a66", S=SKIN, D=SKIN2, W=WHITE, N=NAVY, M=NAVY2, C=CYAN, O=ORANGE, Y=YELLOW,
           T=TEAL, I=INK, G=GREY, g=GREY2, R=RED, P=PINK, L=LEAF, l=LEAF2, B="#3f7fd0", w=PAPER)

HEAD = """
....KKKKKKKKK...
..KKKKHHKKKKKK..
.KKKHHKKKHHKKKK.
.KKKKKKHHKKKKKK.
.KKKKKKKKKKKKKK.
.KKSSSKSSSSSSKK.
.KSSSSSSSSSSSSK.
.KSKKKSSSSKKKSK.
SSSSSSSSSSSSSSSS
SDSWKSSSSSWKSSDS
.SSWKSSSSSWKSSS.
.SSSSSSDDSSSSSS.
.SSSSSSSSSSSSSS.
..SSSWWWWWWSSS..
...SSSSSSSSSS...
.....DDDDDD.....""".split("\n")[1:]
BODY = """
......NNNNDSSDNNNN......
...NNNNMNNNSSNNNMNNNN...
..NNNNNNMNNNNNNMNNNNNN..
.NNNNNNNNWNNNNWNNNNNNNN.
.NNNNNNNNWNNNNWNNNNNNNN.
NNNNNNNNNWNNNNWNNNNNNNNN
NNNMNNNNNNNNNNNNNNNNMNNN
NNNMNNNNNNNNNNNNNNNNMNNN
NNNMNNNNNNNNNNNNNNNNMNNN
NNNMNNNNNNNNNNNNNNNNMNNN""".split("\n")[1:]
ROBOT = """
......OO......
......II......
..IIIIIIIIII..
..ICCCCCCCCI..
.IICWWCCWWCII.
.IICIWCCIWCII.
..ICCCCCCCCI..
..ICCIIIICCI..
..IIIIIIIIII..
....IIIIII....
.IIITTTTTTIII.
.ITITTYYTTITI.
.ITITTYYTTITI.
.II.TTTTTT.II.
....IIIIII....""".split("\n")[1:]
LEGS = (["....TT..TT....", "....II..III..."], [".....TTTT.....", "....IIIII....."])
CAT = """
.O...O......
.OOOOO......
.OIOIO......
.OOPOO......
..OWOOOOOO..
..OWOOOOOOO.
..OOOOOOOOO.
..OO.OO.OO..""".split("\n")[1:]
WALKER = """
..KKKKKK..
.KKKKKKKK.
.KKSSSSSK.
.KSSKSSKS.
.SSSKSSKS.
..SSSSSS..
.NNNNNNNN.
.NNNNNNNN.
.SNNNNNNS.
..IIIIII..""".split("\n")[1:]
WALK = (["..II..II..", "..WW..WW.."], ["...IIII...", "...WWWW..."])

FRAMES = ("@keyframes a{0%,49.9%{opacity:1}50%,to{opacity:0}}@keyframes b{0%,49.9%{opacity:0}50%,to{opacity:1}}"
          ".fa{animation:a .5s infinite}.fb{opacity:0;animation:b .5s infinite}"
          "@keyframes bob{0%,to{transform:translateY(0)}50%{transform:translateY(-1px)}}.bob{animation:bob 1s steps(2) infinite}")


def frames(first, second, slow=""):
    style = f"animation-duration:{slow}" if slow else ""
    return first.svg("fa", style) + second.svg("fb", style)


def walker(rows, legs, x=0, y=0):
    top = Grid().sprite(x, y, rows, PAL).svg("bob", "animation-duration:.5s")
    return top + frames(Grid().sprite(x, y + len(rows), legs[0], PAL), Grid().sprite(x, y + len(rows), legs[1], PAL))


def cloud(x, y, s=1, color=WHITE, shade="#e3f1fb"):
    g = Grid().rect(x, y + 4 * s, 22 * s, 3 * s, color).rect(x + 3 * s, y + 2 * s, 15 * s, 3 * s, color)
    g.rect(x + 7 * s, y, 7 * s, 3 * s, color).rect(x + 2 * s, y + 7 * s, 18 * s, s, shade)
    return g


def plant(g, x, y):
    g.rect(x + 1, y + 5, 5, 4, ORANGE).rect(x, y + 5, 7, 1, "#d97a35").rect(x + 3, y, 1, 5, LEAF2)
    return g.rect(x + 1, y + 1, 2, 2, LEAF).rect(x + 4, y, 2, 2, LEAF).rect(x, y + 3, 3, 1, LEAF2).rect(x + 4, y + 3, 3, 1, LEAF2)


def hero():
    w, h, rnd = 280, 128, Random(7)
    css = FRAMES + (
        "@keyframes drift{from{transform:translateX(-60px)}to{transform:translateX(300px)}}"
        "@keyframes fly{from{transform:translate(300px,0)}to{transform:translate(-30px,-10px)}}"
        "@keyframes walk{0%{transform:translateX(-20px)}to{transform:translateX(290px)}}"
        "@keyframes blink{0%,60%{opacity:1}61%,to{opacity:.15}}.win{animation:blink 5s steps(1) infinite}"
        "@keyframes wave{0%,25%{opacity:0}26%,to{opacity:1}}.wave{animation:wave 1.6s steps(1) infinite}"
        "@keyframes line{0%{opacity:0}1%,32%{opacity:1}33.3%,to{opacity:0}}.line{opacity:0;animation:line 12s infinite}"
        "@keyframes caret{50%{opacity:0}}.caret{animation:caret .8s steps(1) infinite}"
        "@keyframes eye{0%,94%{opacity:0}95%,to{opacity:1}}.eye{opacity:0;animation:eye 4s steps(1) infinite}"
        "@keyframes spin{50%{opacity:.35}}.ray{animation:spin 2s steps(1) infinite}")
    back = Grid()
    bands = ["#c4e8fb", "#cfedfc", "#daf2fc", "#e6f6fb", "#f1f9f3", "#fbf8e6", "#fff3d8", "#ffedcb"]
    for i, color in enumerate(bands):
        back.rect(0, i * 12, w, 12, color)
        if i:
            for x in range(0, w, 2):
                back.rect(x, i * 12 - 1, 1, 1, color)
                back.rect(x + 1, i * 12 - 3, 1, 1, color) if x % 4 == 0 else None
    parts = [back.svg()]
    # Sun
    parts.append(Grid().disc(247, 20, 9, YELLOW).disc(246, 19, 6, "#ffe08a").svg())
    rays = Grid()
    for x, y, a, b in ((246, 5, 2, 4), (246, 31, 2, 4), (232, 19, 4, 2), (258, 19, 4, 2)):
        rays.rect(x, y, a, b, YELLOW)
    diag = Grid()
    for x, y in ((236, 9), (237, 10), (257, 9), (256, 10), (236, 30), (237, 29), (257, 30), (256, 29)):
        diag.rect(x, y, 1, 1, ORANGE)
    parts += [rays.svg("ray"), diag.svg("ray", "animation-delay:-1s")]
    for y, s, t, d in ((4, 1, 60, -8), (44, 1, 80, -45), (30, 1, 70, -66)):
        parts.append(cloud(0, y, s).svg("", f"animation:drift {t}s linear {d}s infinite"))
    # Skyline: a pale far row, then a nearer colourful one
    far, near, wins = Grid(), Grid(), [Grid() for _ in range(4)]
    x = 0
    while x < w:
        bw, bh = rnd.randint(12, 22), rnd.randint(16, 40)
        far.rect(x, 104 - bh, bw, bh, "#bfdcee").rect(x, 104 - bh, bw, 1, "#d8ebf6")
        x += bw + rnd.randint(-2, 2)
    x = -3
    walls = [("#f7b9a5", "#e79c86"), ("#a9d8c8", "#86c2ae"), ("#fbd48f", "#eabb6b"), ("#b7c5ee", "#97a8dc"), ("#f3c0d4", "#e0a1ba")]
    i = 0
    while x < w:
        bw, bh = rnd.randint(17, 25), rnd.randint(14, 30)
        if 178 < x + bw / 2 < 206:
            x += 8
            continue
        wall, shade = walls[i % 5]
        top = 104 - bh
        near.rect(x, top, bw, bh, wall).rect(x + bw - 3, top, 3, bh, shade).rect(x - 1, top - 1, bw + 2, 2, WHITE)
        for wy in range(top + 4, 100, 6):
            for wx in range(x + 3, x + bw - 5, 5):
                near.rect(wx, wy, 3, 3, "#6f8fb5")
                wins[rnd.randrange(4)].rect(wx, wy, 3, 3, "#fff6c9")
        x += bw + 1
        i += 1
    parts += [far.svg(), near.svg()] + [g.svg("win", f"animation-delay:-{n * 1.3}s") for n, g in enumerate(wins)]
    # Telecom tower
    tower, cx = Grid(), 192
    for y in range(46, 104):
        half = 1 + (y - 46) // 8
        color = RED if (y // 8) % 2 else WHITE
        tower.rect(cx - half, y, 1, 1, color).rect(cx + half, y, 1, 1, color)
        if y % 4 == 0:
            tower.rect(cx - half, y, half * 2 + 1, 1, color)
    tower.rect(cx, 38, 1, 8, GREY2).rect(cx - 3, 50, 2, 5, WHITE).rect(cx + 3, 50, 2, 5, WHITE)
    parts.append(tower.svg())
    parts.append(Grid().rect(cx - 1, 36, 3, 3, RED).svg("caret"))
    for n in range(2):
        g, r = Grid(), 5 + n * 4
        for side in (-1, 1):
            g.rect(cx + side * r, 35 - n, 1, 5 + n * 2, ORANGE).rect(cx + side * (r - 1), 34 - n, 1, 1, ORANGE).rect(cx + side * (r - 1), 40 + n, 1, 1, ORANGE)
        parts.append(g.svg("wave", f"animation-delay:{n * .4}s"))
    # Birds
    up, down = Grid(), Grid()
    for bx, by in ((0, 4), (10, 0), (18, 6)):
        up.sprite(bx, by, ["I...I", ".I.I.", "..I.."], PAL)
        down.sprite(bx, by, [".....", "..I..", "II.II"], PAL)
    parts.append(f'<g style="animation:fly 26s linear infinite"><g transform="translate(0 44)">{frames(up, down)}</g></g>')
    # Rooftop
    roof = Grid().rect(0, 104, w, 24, "#f3dfc1").rect(0, 104, w, 2, WHITE).rect(0, 106, w, 1, "#dfc39a")
    for y in range(110, 128, 5):
        roof.rect(0, y, w, 1, "#e8cfa9")
        for x in range((y % 2) * 8, w, 16):
            roof.rect(x, y - 3, 1, 3, "#e8cfa9")
    plant(roof, 14, 95)
    plant(roof, 262, 95)
    parts.append(roof.svg())
    # Name plate, with a soft shadow so it stays readable over the sky
    first, second = "MUHAMMAD", "DAFFA ARIGOH"
    name = Grid()
    for value, y in ((first, 8), (second, 26)):
        for dx, dy, color in ((1, 1, WHITE), (-1, 0, WHITE), (0, -1, WHITE), (1, 0, WHITE), (0, 1, WHITE), (0, 0, INK)):
            name.text(12 + dx, y + dy, value, color, 2)
    parts.append(name.svg())
    # Dialogue box with three typed lines
    parts.append(Grid().box(10, 46, 146, 17, PAPER, INK).rect(24, 63, 5, 1, PAPER).rect(25, 64, 3, 1, INK).rect(24, 63, 1, 1, INK).rect(28, 63, 1, 1, INK).svg())
    parts.append(Grid().text(14, 51, ">", ORANGE).svg())
    parts.append('<clipPath id="d"><path d="M21 48h134v13h-134z"/></clipPath>')
    for n, value in enumerate(("AI ENGINEER", "LLM APPS & AI AGENTS", "FULL STACK DEVELOPER")):
        size, count = width(value) + 1, len(value)
        css += (f"@keyframes t{n}{{0%{{transform:translateX(0)}}{count * .55:.1f}%,to{{transform:translateX({size}px)}}}}"
                f".t{n}{{animation:t{n} 12s steps({count}) {n * 4}s infinite}}")
        delay = f"animation-delay:{n * 4}s"
        # steps() applies per keyframe interval, so the cover uncovers one letter at a time
        parts.append(f'<g class="line l{n}" clip-path="url(#d)" style="{delay}">{Grid().text(22, 51, value, INK).svg()}'
                     f'<g class="t{n}"><path fill="{PAPER}" d="M22 50h{155 - 22}v9h-{155 - 22}z"/>'
                     f'<path class="caret" fill="{ORANGE}" d="M23 51h4v7h-4z"/></g></g>')
    css += "@media(prefers-reduced-motion:reduce){.l0{opacity:1}.t0{display:none}}"
    # Developer at the desk
    dx, dy = 78, 70
    parts.append(Grid().sprite(dx, dy + 15, BODY, PAL).svg())
    parts.append(f'<g class="bob" style="animation-duration:2s">{Grid().sprite(dx + 4, dy, HEAD, PAL).svg()}'
                 f'{Grid().rect(dx + 7, dy + 9, 2, 2, SKIN).rect(dx + 14, dy + 9, 2, 2, SKIN).rect(dx + 7, dy + 10, 2, 1, SKIN2).rect(dx + 14, dy + 10, 2, 1, SKIN2).svg("eye")}</g>')
    left = Grid().rect(dx + 1, dy + 23, 4, 3, SKIN).rect(dx + 19, dy + 24, 4, 2, SKIN)
    right = Grid().rect(dx + 1, dy + 24, 4, 2, SKIN).rect(dx + 19, dy + 23, 4, 3, SKIN)
    parts.append(frames(left, right, ".3s"))
    desk = Grid().rect(dx - 24, 96, 72, 3, WOOD).rect(dx - 24, 99, 72, 1, WOOD2).rect(dx - 21, 100, 3, 14, WOOD2).rect(dx + 42, 100, 3, 14, WOOD2)
    desk.box(dx + 4, 84, 16, 12, "#dfe6f0", GREY2).rect(dx + 11, 89, 2, 2, CYAN)
    desk.rect(dx + 31, 90, 6, 6, WHITE).rect(dx + 37, 91, 2, 3, WHITE).rect(dx + 31, 90, 6, 1, WOOD2)
    desk.box(dx - 20, 79, 19, 14, "#eaf7fb", INK).rect(dx - 12, 93, 3, 2, GREY2).rect(dx - 15, 95, 9, 1, GREY2)
    parts.append(desk.svg())
    for n, (lx, ly, lw, color) in enumerate(((3, 3, 8, CYAN), (5, 5, 9, ORANGE), (5, 7, 6, TEAL), (3, 9, 11, PINK))):
        parts.append(Grid().rect(dx - 20 + lx, 79 + ly, lw, 1, color).svg("wave", f"animation-duration:3.2s;animation-delay:{n * .4}s"))
    steam = Grid().rect(dx + 32, 86, 1, 2, GREY).rect(dx + 35, 85, 1, 2, GREY), Grid().rect(dx + 33, 85, 1, 2, GREY).rect(dx + 34, 87, 1, 2, GREY)
    parts.append(frames(*steam, "1.2s"))
    # Cat, then the robot that crosses the roof
    parts.append(Grid().sprite(238, 96, CAT, PAL).svg())
    parts.append(frames(Grid().rect(248, 98, 1, 3, ORANGE).rect(249, 96, 1, 3, ORANGE), Grid().rect(248, 99, 1, 2, ORANGE).rect(249, 98, 2, 1, ORANGE).rect(251, 97, 1, 1, ORANGE), "1.4s"))
    parts.append(f'<g style="transform:translateX(150px);animation:walk 24s linear -12s infinite">{walker(ROBOT, LEGS, 0, 105)}'
                 f'{Grid().box(14, 111, 9, 8, WOOD, WOOD2).rect(17, 111, 3, 3, CREAM).svg("bob", "animation-duration:.5s")}</g>')
    return document(w, h, 4, "Pixel art morning city: Muhammad Daffa Arigoh codes at a rooftop desk while a robot delivers a parcel", css, "".join(parts))


def scene_tower(p):
    g = Grid()
    for x in (8, 26, 88):
        g.box(x, 13, 15, 19, "#dbe7f5", GREY2)
        for y in (18, 24):
            g.rect(x + 1, y, 13, 1, GREY2)
    g.rect(0, 37, 120, 3, GREY2).rect(0, 40, 120, 2, "#7d8ba6")
    p.append(g.svg())
    a, b = Grid(), Grid()
    for x in range(0, 120, 8):
        a.rect(x, 38, 4, 1, WHITE)
        b.rect(x + 4, 38, 4, 1, WHITE)
    p.append(frames(a, b))
    for n in range(3):
        box = Grid().box(0, 26, 13, 11, WOOD, WOOD2).rect(5, 26, 3, 4, CREAM).rect(9, 33, 2, 2, GREEN)
        p.append(f'<g style="transform:translateX({10 + n * 40}px);animation:belt 9s linear -{n * 3}s infinite">{box.svg()}</g>')
    p.append(f'<g class="bob">{Grid().sprite(53, 6, ROBOT, PAL).svg()}</g>')
    p.append(Grid().box(70, 4, 14, 9, WHITE, INK).rect(73, 8, 2, 2, GREEN).rect(75, 9, 1, 2, GREEN).rect(76, 8, 1, 2, GREEN).rect(77, 7, 1, 2, GREEN).rect(78, 6, 1, 2, GREEN).svg("pop"))
    return "@keyframes belt{from{transform:translateX(-14px)}to{transform:translateX(121px)}}"


def scene_handrail(p):
    p.append(Grid().box(8, 7, 38, 12, WHITE, GREY2).rect(12, 11, 26, 1, GREY2).rect(12, 14, 18, 1, GREY).svg("pop"))
    p.append(Grid().box(14, 23, 32, 11, "#cdeefa", CYAN).rect(18, 27, 22, 1, "#3a9dbb").rect(18, 30, 14, 1, "#8fd3e8").svg("pop", "animation-delay:.8s"))
    shield = Grid()
    for y in range(24):
        half = 11 if y < 12 else 11 - (y - 11) * 10 // 12
        shield.rect(82 - half, 7 + y, half * 2, 1, TEAL)
        if y > 1 and half > 2:
            shield.rect(84 - half, 7 + y, half * 2 - 4, 1, "#d4f3ea") if y < 21 else None
    for i in range(4):
        shield.rect(76 + i, 17 + i, 2, 2, TEAL)
    for i in range(7):
        shield.rect(80 + i, 19 - i, 2, 2, TEAL)
    p.append(f'<g class="bob" style="animation-duration:2s">{shield.svg()}</g>')
    rail = Grid().rect(0, 37, 120, 2, ORANGE).rect(0, 39, 120, 1, "#d97a35")
    for x in range(6, 120, 12):
        rail.rect(x, 39, 2, 4, ORANGE)
    p.append(rail.svg())
    p.append(Grid().rect(0, 20, 5, 1, RED).rect(3, 19, 1, 3, RED).rect(4, 20, 2, 1, RED).svg("", "transform:translateX(50px);animation:bounce 2.4s steps(12) infinite"))
    return "@keyframes bounce{0%{transform:translateX(48px)}55%{transform:translateX(64px)}80%{transform:translate(52px,8px);opacity:1}81%,to{transform:translate(48px,12px);opacity:0}}"


def scene_rag(p):
    for n, x in enumerate((10, 34, 58)):
        g = Grid().box(x, 8, 20, 29, WHITE, GREY2)
        for i, y in enumerate(range(12, 34, 3)):
            g.rect(x + 3, y, 14 - (i * 5 + n * 3) % 6, 1, GREY)
        p.append(g.svg())
        p.append(Grid().rect(x + 2, 17 + n * 3, 15, 3, YELLOW).rect(x + 3, 18 + n * 3, 11, 1, INK).svg("hit", f"animation-delay:{n * 1.5}s"))
    lens = Grid().disc(8, 8, 8, INK).disc(8, 8, 6, "#d8f4fc")
    for i in range(6):
        lens.rect(13 + i, 13 + i, 3, 3, WOOD2)
    lens.rect(5, 4, 3, 1, WHITE).rect(4, 5, 1, 3, WHITE)
    p.append(f'<g style="transform:translate(12px,11px);opacity:.9;animation:look 4.5s ease-in-out infinite">{lens.svg()}</g>')
    p.append(Grid().box(86, 13, 28, 18, "#d4f3ea", TEAL).rect(90, 17, 18, 1, TEAL).rect(90, 20, 14, 1, TEAL).rect(90, 24, 5, 3, YELLOW).rect(97, 24, 5, 3, YELLOW).svg("pop"))
    return ("@keyframes look{0%,20%{transform:translate(12px,11px)}33%,53%{transform:translate(36px,14px)}66%,86%{transform:translate(60px,17px)}to{transform:translate(12px,11px)}}"
            "@keyframes hit{0%,33%{opacity:1}34%,to{opacity:0}}.hit{opacity:0;animation:hit 4.5s steps(1) infinite}")


def scene_nalar(p):
    g = Grid().box(12, 5, 34, 36, WHITE, GREY2).rect(17, 9, 14, 2, NAVY2)
    for y in range(15, 37, 4):
        g.rect(17, y, 24 - (y * 7) % 9, 1, GREY)
    p.append(g.svg())
    p.append(Grid().rect(9, 0, 40, 1, CYAN).rect(9, 1, 40, 2, "#bdeaf6").svg("", "opacity:.8;transform:translateY(8px);animation:scan 3s steps(30) infinite alternate"))
    for n, (ok, y) in enumerate(((True, 7), (True, 18), (False, 29))):
        g = Grid().box(60, y, 46, 9, "#dcf5e0" if ok else "#fde0dd", GREEN if ok else RED).rect(74, y + 4, 26 - n * 5, 1, INK)
        if ok:
            for x, yy in ((64, 4), (65, 5), (66, 6), (67, 5), (68, 4), (69, 3), (70, 2)):
                g.rect(x, y + yy, 1, 1, GREEN)
        else:
            for i in range(5):
                g.rect(65 + i, y + 2 + i, 1, 1, RED).rect(69 - i, y + 2 + i, 1, 1, RED)
        p.append(g.svg("pop", f"animation-delay:{n * .5}s"))
    return "@keyframes scan{from{transform:translateY(6px)}to{transform:translateY(37px)}}"


def scene_court(p):
    g = Grid().rect(6, 12, 108, 30, "#8bd3a0").rect(6, 12, 108, 1, WHITE).rect(6, 41, 108, 1, WHITE).rect(6, 12, 1, 30, WHITE).rect(113, 12, 1, 30, WHITE)
    g.rect(6, 27, 108, 1, WHITE).rect(28, 12, 1, 30, WHITE).rect(91, 12, 1, 30, WHITE)
    g.rect(59, 8, 2, 36, INK)
    for y in range(9, 43, 2):
        g.rect(57, y, 6, 1, WHITE)
    p.append(g.svg())
    for x, flip in ((14, 0), (99, 1)):
        racket = Grid().disc(3.5, 4, 4, ORANGE if flip else NAVY2).disc(3.5, 4, 2.6, CREAM).rect(3, 8, 1, 5, WOOD2)
        p.append(f'<g transform="translate({x} 17)">{racket.svg("bob", f"animation-duration:.8s;animation-delay:-{flip * .4}s")}</g>')
    p.append(f'<g style="transform:translate(50px,12px);animation:shot 3.2s linear infinite">{Grid().disc(2, 2, 2.2, "#ddf25c").svg("", "animation:lob .8s cubic-bezier(.2,.6,.8,.4) infinite alternate")}</g>')
    return ("@keyframes shot{0%,to{transform:translate(22px,18px)}50%{transform:translate(94px,18px)}}"
            "@keyframes lob{from{transform:translateY(4px)}to{transform:translateY(-12px)}}")


def scene_polyp(p):
    p.append(Grid().box(10, 5, 44, 35, "#f9c4bd", INK).rect(29, 40, 6, 2, GREY2).disc(20, 14, 5, "#f4ada5").disc(46, 32, 6, "#f4ada5").disc(33, 24, 9, "#e8837d").disc(30, 21, 3, "#f6b0a8").svg())
    p.append(Grid().box(66, 5, 44, 35, "#eaf7fb", INK).rect(85, 40, 6, 2, GREY2).svg())
    ring = [Grid(), Grid(), Grid(), Grid()]
    mask = Grid().disc(89, 24, 9, "#9be3d0")
    p.append(mask.svg("pop"))
    for x in range(20, 48):
        for y in range(10, 40):
            r = ((x + .5 - 33) ** 2 + (y + .5 - 24) ** 2) ** .5
            if 9 < r <= 10.4:
                ring[int((atan2(y - 24, x - 33) + pi) / (2 * pi) * 3.999)].rect(x, y, 1, 1, "#17c3a4")
    for n, g in enumerate(ring):
        p.append(g.svg("draw", f"animation-delay:{n * .5}s"))
    corner = Grid()
    for x, y, sx, sy in ((20, 11, 1, 1), (45, 11, -1, 1), (20, 36, 1, -1), (45, 36, -1, -1)):
        for i in range(5):
            corner.rect(x + i * sx, y, 1, 1, YELLOW).rect(x, y + i * sy, 1, 1, YELLOW)
    p.append(corner.svg("ray"))
    p.append(Grid().rect(57, 22, 5, 1, INK).rect(60, 21, 1, 3, INK).rect(61, 22, 2, 1, INK).svg("bob"))
    return "@keyframes draw{0%{opacity:0}10%,80%{opacity:1}90%,to{opacity:0}}.draw{animation:draw 4s steps(1) infinite}@keyframes ray{50%{opacity:.3}}.ray{animation:ray 1.2s steps(1) infinite}"


CARDS = [
    ("balitowerops", "BALITOWEROPS", "#dff1fb", CYAN, scene_tower, "Robot checking parcels on a conveyor belt"),
    ("handrail", "HANDRAIL", "#fff0df", ORANGE, scene_handrail, "Chat bubbles beside a shield and a guard rail"),
    ("rag-engine", "RAG ENGINE", "#fff8dc", YELLOW, scene_rag, "Magnifying glass searching documents and returning a cited answer"),
    ("nalar", "NALAR", "#e8ecfb", NAVY2, scene_nalar, "Document being scanned and checked"),
    ("court-booking", "COURT BOOKING", "#e3f6e6", GREEN, scene_court, "Ball flying between two rackets on a court"),
    ("polyp-segmentation", "POLYP SEGMENTATION", "#fde9ee", PINK, scene_polyp, "Outline drawn around a shape in a medical image"),
]


def card(title, sky, accent, scene, label):
    css = FRAMES + "@keyframes pop{0%,8%{opacity:0;transform:translateY(2px)}12%,to{opacity:1;transform:none}}.pop{animation:pop 5s steps(1) infinite}"
    parts = [Grid().box(0, 0, 120, 62, sky, INK).svg()]
    inner = []
    css += scene(inner)
    parts.append(f'<clipPath id="c"><path d="M1 1h118v43H1z"/></clipPath><g clip-path="url(#c)">{"".join(inner)}</g>')
    strip = Grid().rect(1, 44, 118, 17, PAPER).rect(1, 44, 118, 1, INK).rect(1, 45, 118, 1, accent)
    strip.text((120 - width(title)) // 2, 50, title, INK)
    parts.append(strip.svg())
    return document(120, 62, 4, f"{title.title()}: {label}", css, "".join(parts))


def icons():
    """One 16 x 14 icon per tool."""
    def python(g):
        g.rect(4, 0, 6, 4, "#3f7fd0").rect(1, 4, 9, 3, "#3f7fd0").rect(1, 7, 3, 3, "#3f7fd0").rect(5, 1, 1, 1, WHITE)
        g.rect(5, 10, 6, 4, "#ffcf3f").rect(5, 7, 9, 3, "#ffcf3f").rect(11, 4, 3, 3, "#ffcf3f").rect(9, 12, 1, 1, WHITE)
    def langgraph(g):
        g.line(3, 3, 12, 3, INK).line(3, 3, 7, 11, INK).line(12, 3, 8, 11, INK)
        g.disc(3, 3, 2.6, TEAL).disc(13, 3, 2.6, ORANGE).disc(8, 11, 2.6, CYAN)
    def mcp(g):
        g.rect(4, 0, 2, 4, GREY2).rect(10, 0, 2, 4, GREY2).rect(2, 4, 12, 5, INK).rect(4, 9, 8, 2, INK).rect(7, 11, 2, 3, ORANGE)
    def rag(g):
        g.box(1, 0, 11, 14, WHITE, INK).rect(3, 3, 6, 1, GREY2).rect(3, 5, 4, 1, YELLOW)
        g.disc(10, 8, 3.6, INK).disc(10, 8, 2.3, "#d8f4fc").rect(12, 11, 2, 2, WOOD2).rect(14, 13, 1, 1, WOOD2)
    def n8n(g):
        g.line(3, 7, 8, 7, "#ea4b71").line(8, 7, 12, 2, "#ea4b71").line(8, 7, 12, 11, "#ea4b71")
        for x, y in ((3, 7), (8, 7), (13, 3), (13, 11)):
            g.disc(x, y, 2.3, "#ea4b71").rect(x - 1, y - 1, 1, 1, WHITE)
    def fastapi(g):
        g.disc(8, 7, 7, "#0a9c8b").rect(8, 2, 2, 3, WHITE).rect(6, 5, 3, 2, WHITE).rect(5, 7, 6, 1, WHITE).rect(7, 8, 2, 2, WHITE).rect(6, 10, 2, 2, WHITE)
    def postgres(g):
        for i, y in enumerate((0, 5, 10)):
            g.rect(3, y, 10, 4, "#4169e1").rect(2, y + 1, 12, 2, "#4169e1").rect(4, y + 1, 5, 1, "#a9bdf5").rect(11, y + 1, 1, 1, "#7fe08a")
    def docker(g):
        blue = "#2496ed"
        g.rect(1, 7, 13, 3, blue).rect(2, 10, 10, 2, blue).rect(4, 12, 6, 1, blue).rect(13, 5, 1, 2, blue).rect(14, 6, 2, 1, blue)
        for x, y in ((2, 4), (5, 4), (8, 4), (5, 1), (8, 1)):
            g.rect(x, y, 2, 2, "#6cbcf5")
        g.rect(11, 8, 1, 1, WHITE)
    def redis(g):
        for i, y in enumerate((9, 5, 1)):
            g.rect(2, y, 12, 3, "#d8453b").rect(4, y - 1, 8, 1, "#f0776e").rect(2, y, 12, 1, "#f0776e").rect(4, y + 3, 8, 1, "#a8322a")
        g.rect(6, 1, 1, 1, WHITE).rect(9, 0, 1, 1, WHITE)
    def git(g):
        for i in range(7):
            g.rect(7 - i, i, 2 + i * 2, 1, "#f05032").rect(7 - i, 13 - i, 2 + i * 2, 1, "#f05032")
        g.rect(7, 3, 1, 8, WHITE).rect(6, 2, 3, 2, WHITE).rect(6, 10, 3, 2, WHITE).rect(8, 6, 2, 1, WHITE).rect(10, 6, 2, 2, WHITE)
    def react(g):
        c = "#22b8dc"
        g.rect(3, 4, 10, 1, c).rect(1, 5, 2, 4, c).rect(13, 5, 2, 4, c).rect(3, 9, 10, 1, c)
        g.rect(5, 0, 1, 3, c).rect(6, 0, 4, 1, c).rect(10, 0, 1, 3, c).rect(5, 11, 1, 3, c).rect(6, 13, 4, 1, c).rect(10, 11, 1, 3, c).rect(4, 3, 1, 8, c).rect(11, 3, 1, 8, c)
        g.rect(7, 6, 2, 2, INK)
    def nextjs(g):
        g.disc(8, 7, 7, HAIR).rect(5, 4, 1, 6, WHITE).rect(10, 4, 1, 6, WHITE)
        for i in range(4):
            g.rect(6 + i, 5 + i, 1, 1, WHITE)
    def pytorch(g):
        g.disc(8, 8.5, 5.4, "#ee4c2c").disc(8, 8.5, 3.4, PAPER)
        for i in range(4):
            g.rect(5 + i, 3 - i + 1, 2, 2, "#ee4c2c")
        g.rect(8, 0, 1, 3, "#ee4c2c").rect(9, 2, 2, 3, PAPER).rect(11, 2, 2, 2, "#ee4c2c")
    def pandas(g):
        g.disc(8, 8, 7, GREY).disc(8, 8, 6, WHITE).rect(1, 1, 4, 4, HAIR).rect(11, 1, 4, 4, HAIR).rect(4, 6, 3, 4, HAIR).rect(9, 6, 3, 4, HAIR)
        g.rect(5, 7, 1, 1, WHITE).rect(10, 7, 1, 1, WHITE).rect(7, 10, 2, 1, HAIR)
    def yolo(g):
        for x, y, sx, sy in ((1, 0, 1, 1), (14, 0, -1, 1), (1, 13, 1, -1), (14, 13, -1, -1)):
            for i in range(4):
                g.rect(x + i * sx, y, 1, 1, "#7a4fe0").rect(x, y + i * sy, 1, 1, "#7a4fe0")
        g.disc(8, 7, 3.6, PINK).rect(6, 5, 1, 1, WHITE)
    return [("PYTHON", python), ("LANGGRAPH", langgraph), ("MCP", mcp), ("RAG", rag), ("N8N", n8n),
            ("FASTAPI", fastapi), ("POSTGRES", postgres), ("DOCKER", docker), ("REDIS", redis), ("GIT", git),
            ("REACT", react), ("NEXT.JS", nextjs), ("PYTORCH", pytorch), ("PANDAS", pandas), ("YOLO", yolo)]


def inventory():
    items, step_x, step_y = icons(), 60, 36
    w, h = 5 * step_x + 10, 3 * step_y + 24
    css = FRAMES + "@keyframes hop{0%,12%,to{transform:none}6%{transform:translateY(-3px)}}.hop{animation:hop 15s infinite}"
    base = Grid().box(0, 0, w, h, "#fff4df", INK).rect(1, 1, w - 2, 15, ORANGE).rect(1, 16, w - 2, 1, INK)
    base.text(8, 5, "INVENTORY", WHITE).text(w - 8 - width("15 ITEMS"), 5, "15 ITEMS", WHITE)
    parts, stops = [], []
    for n, (label, draw) in enumerate(items):
        x, y = 6 + n % 5 * step_x, 21 + n // 5 * step_y
        base.box(x, y, 58, 33, PAPER, "#dcc39a").text(x + (59 - width(label)) // 2, y + 22, label, INK)
        icon = Grid()
        draw(icon)
        parts.append(f'<g transform="translate({x + 21} {y + 4})">{icon.svg("hop", f"animation-delay:{n}s")}</g>')
        stops.append(f"{n / 15 * 100:.2f}%{{transform:translate({x}px,{y}px)}}")
    css += f"@keyframes pick{{{''.join(stops)}to{{transform:translate({6 + 4 * step_x}px,{21 + 2 * step_y}px)}}}}.pick{{transform:translate(6px,21px);animation:pick 15s steps(1) infinite}}"
    cursor = Grid()
    for cx, cy, sx, sy in ((0, 0, 1, 1), (57, 0, -1, 1), (0, 32, 1, -1), (57, 32, -1, -1)):
        cursor.rect(min(cx, cx + 7 * sx) + (sx < 0), cy + (0 if sy > 0 else -1), 7, 2, ORANGE)
        cursor.rect(cx + (0 if sx > 0 else -1), min(cy, cy + 7 * sy) + (sy < 0), 2, 7, ORANGE)
    return document(w, h, 4, "Game inventory: " + ", ".join(i[0].title() for i in items), css, base.svg() + "".join(parts) + cursor.svg("pick"))


def quest():
    w, h = 280, 62
    stops = [(26, "2024", "SAMSUNG", CYAN), (83, "2024", "PT GARAM", GREEN), (140, "2024", "BANGKIT", RED),
             (197, "2024", "ALGO", YELLOW), (252, "NOW", "BALITOWER", ORANGE)]
    g = Grid().box(0, 0, w, h, "#dff3fc", INK).rect(1, 36, w - 2, h - 37, LEAF).rect(1, 36, w - 2, 1, LEAF2)
    g.rect(1, 39, w - 2, 5, CREAM).rect(1, 44, w - 2, 1, "#e0c698")
    rnd = Random(3)
    for _ in range(26):
        x = rnd.randint(4, w - 6)
        g.rect(x, 46 + rnd.randint(0, 1), 1, 2, LEAF2)
    hills = Grid()
    for cx, r in ((40, 26), (112, 32), (180, 24), (236, 34)):
        for y in range(max(0, 36 - r // 2), 36):
            half = int((r * r - (2 * (36 - y)) ** 2) ** .5)
            hills.rect(max(1, cx - half), y, min(w - 1, cx + half) - max(1, cx - half), 1, "#c4ead0")
    parts = [g.svg(), hills.svg(), cloud(60, 5).svg("bob", "animation-duration:4s"), cloud(212, 4).svg("bob", "animation-duration:5s")]
    keys = []
    for n, (x, year, label, color) in enumerate(stops):
        parts.append(Grid().rect(x, 20, 1, 19, INK).svg())
        parts.append(frames(Grid().rect(x + 1, 20, 9, 6, color).rect(x + 10, 21, 1, 4, color), Grid().rect(x + 1, 21, 9, 6, color).rect(x + 10, 20, 1, 5, color), "1s"))
        parts.append(Grid().text(max(3, min(w - 3 - width(label), x - width(label) // 2)), 51, label, INK).text(x - width(year) // 2, 10, year, NAVY2).svg())
        at = 4 + n * 21
        keys.append(f"{at}%,{at + 7}%{{transform:translateX({x - 14}px)}}")
    css = FRAMES + f"@keyframes go{{0%{{transform:translateX(-12px)}}{''.join(keys)}99%{{transform:translateX({w}px)}}to{{transform:translateX({w}px)}}}}"
    parts.append(f'<clipPath id="q"><path d="M1 1h{w - 2}v{h - 2}H1z"/></clipPath><g clip-path="url(#q)"><g style="transform:translateX(238px);animation:go 18s linear infinite">{walker(WALKER, WALK, 0, 31)}</g></g>')
    return document(w, h, 4, "Quest map: Samsung Innovation Campus, PT Garam, Bangkit, Algo Network, and Bali Towerindo", css, "".join(parts))


def divider():
    w, h = 280, 14
    g = Grid().rect(0, 11, w, 1, LEAF2).rect(0, 12, w, 2, LEAF)
    for x in range(3, w, 9):
        g.rect(x, 10, 1, 1, LEAF2)
    parts = [g.svg()]
    for n, x in enumerate(range(20, 270, 24)):
        coin = Grid().rect(x + 1, 3, 3, 5, YELLOW).rect(x, 4, 5, 3, YELLOW).rect(x + 2, 4, 1, 3, ORANGE)
        parts.append(coin.svg("coin", f"animation-delay:{(x + 10) / 300 * 14 - 14:.2f}s"))
    css = FRAMES + "@keyframes coin{0%,45%{opacity:0}46%,to{opacity:1}}.coin{animation:coin 14s steps(1) infinite}@keyframes run{from{transform:translateX(-14px)}to{transform:translateX(286px)}}"
    parts.append(f'<g style="transform:translateX(130px);animation:run 14s linear infinite"><g transform="translate(0 -1)">{walker(WALKER, WALK)}</g></g>')
    return document(w, h, 4, "", css, "".join(parts)).replace(' role="img" aria-label=""><title></title>', ' aria-hidden="true">')


def button(label, color, draw):
    w, h = width(label) + 30, 21
    icon = Grid()
    draw(icon)
    g = Grid().box(0, 2, w, 19, INK, INK).box(0, 0, w, 19, color, INK).rect(2, 1, w - 4, 1, WHITE).text(22, 6, label, INK)
    css = FRAMES
    return document(w, h, 4, label.title(), css, g.svg() + f'<g transform="translate(6 4)">{icon.svg("bob")}</g>')


def main():
    OUT.mkdir(exist_ok=True)
    files = {"hero": hero(), "inventory": inventory(), "quest": quest(), "divider": divider()}
    for slug, title, sky, accent, scene, label in CARDS:
        files["card-" + slug] = card(title, sky, accent, scene, label)
    files["btn-portfolio"] = button("PORTFOLIO", "#bdeaf6", lambda g: g.box(0, 0, 12, 10, WHITE, INK).rect(1, 1, 10, 2, ORANGE).rect(3, 5, 6, 1, CYAN).rect(3, 7, 4, 1, GREY2))
    files["btn-linkedin"] = button("LINKEDIN", "#c9d8fa", lambda g: g.box(0, 0, 11, 11, "#2f6fd0", "#2f6fd0").rect(2, 2, 1, 1, WHITE).rect(2, 4, 1, 5, WHITE).rect(5, 4, 1, 5, WHITE).rect(6, 4, 2, 1, WHITE).rect(8, 5, 1, 4, WHITE))
    files["btn-email"] = button("EMAIL", "#ffdcb8", lambda g: g.box(0, 1, 13, 9, WHITE, INK).line(1, 2, 6, 6, INK).line(11, 2, 6, 6, INK))
    for name, svg in files.items():
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
        print(f"{name}.svg {len(svg) // 1024} KB")


if __name__ == "__main__":
    main()
