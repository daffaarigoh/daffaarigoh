"""Tiny pixel-art toolkit: paint cells on a grid, get compact SVG paths back."""

FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001", "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01111 10000 10000 10000 10000 10000 01111", "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111", "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01111 10000 10000 10011 10001 10001 01111", "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111", "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001", "N": "10001 11001 10101 10011 10001 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110", "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101", "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110", "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 11011 10001", "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100", "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110", "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00110 01000 10000 11111", "3": "11110 00001 00001 01110 00001 00001 11110",
    "4": "00010 00110 01010 10010 11111 00010 00010", "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "01110 10000 10000 11110 10001 10001 01110", "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110", "9": "01110 10001 10001 01111 00001 00001 01110",
    "&": "01100 10010 10100 01000 10101 10010 01101", ".": "00000 00000 00000 00000 00000 01100 01100",
    ">": "01000 00100 00010 00001 00010 00100 01000", "-": "00000 00000 00000 11111 00000 00000 00000",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}


class Grid:
    """A sparse grid of coloured cells."""

    def __init__(self):
        self.cells = {}

    def rect(self, x, y, w, h, color):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                if color is None:
                    self.cells.pop((xx, yy), None)
                else:
                    self.cells[xx, yy] = color
        return self

    def box(self, x, y, w, h, fill, line):
        """A filled box with an outline and clipped pixel corners."""
        self.rect(x + 1, y, w - 2, h, line).rect(x, y + 1, w, h - 2, line)
        return self.rect(x + 1, y + 1, w - 2, h - 2, fill)

    def disc(self, cx, cy, r, color):
        for y in range(int(cy - r), int(cy + r) + 2):
            for x in range(int(cx - r), int(cx + r) + 2):
                if (x + .5 - cx) ** 2 + (y + .5 - cy) ** 2 <= r * r:
                    self.cells[x, y] = color
        return self

    def line(self, x0, y0, x1, y1, color):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            self.cells[round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)] = color
        return self

    def sprite(self, x, y, rows, palette):
        for dy, row in enumerate(rows):
            for dx, char in enumerate(row):
                if char in palette:
                    self.cells[x + dx, y + dy] = palette[char]
        return self

    def text(self, x, y, value, color, scale=1):
        for i, char in enumerate(value):
            for dy, row in enumerate(FONT[char].split()):
                for dx, bit in enumerate(row):
                    if bit == "1":
                        self.rect(x + (i * 6 + dx) * scale, y + dy * scale, scale, scale, color)
        return self

    def svg(self, cls="", style=""):
        """Merge neighbouring cells into runs, one path per colour."""
        paths = {}
        for (x, y), color in sorted(self.cells.items(), key=lambda c: (c[0][1], c[0][0])):
            runs = paths.setdefault(color, [])
            if runs and runs[-1][1] == y and runs[-1][0] + runs[-1][2] == x:
                runs[-1][2] += 1
            else:
                runs.append([x, y, 1])
        body = "".join(
            f'<path fill="{color}" d="' + "".join(f"M{x} {y}h{w}v1h-{w}z" for x, y, w in runs) + '"/>'
            for color, runs in paths.items())
        attrs = (f' class="{cls}"' if cls else "") + (f' style="{style}"' if style else "")
        return f"<g{attrs}>{body}</g>"


def width(value, scale=1):
    return (len(value) * 6 - 1) * scale


def document(w, h, unit, title, css, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * unit}" height="{h * unit}" '
        f'shape-rendering="crispEdges" role="img" aria-label="{title}"><title>{title}</title>'
        f"<style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n")
