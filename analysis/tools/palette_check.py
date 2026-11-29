"""Whether the colors the Morton County model's 3D view uses can be told apart by color-blind readers: the distance (CIE76 delta E)
between every pair of the kinds of land and the worn-soil tint, as seen with normal color vision and as simulated for protanopia,
deuteranopia and tritanopia (Machado, Oliveira and Fernandes 2009, full severity). A delta E over about 20 is plainly different.
tests/test_palette.py holds the model's own colors (tools/view_words.py) to it."""
import itertools, sys

# Machado, Oliveira and Fernandes 2009, severity 1.0, on linear RGB
M = {
    "protanopia": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "deuteranopia": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "tritanopia": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def gam(c):
    c = max(0.0, min(1.0, c))
    return 255 * (12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055)


def lab(rgb):
    r, g, b = [lin(x) for x in rgb]
    x = 0.4124 * r + 0.3576 * g + 0.1805 * b
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = 0.0193 * r + 0.1192 * g + 0.9505 * b
    def f(t):
        return t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = f(x / 0.95047), f(y), f(z / 1.08883)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def sim(rgb, kind):
    if kind == "normal":
        return rgb
    m = M[kind]
    l = [lin(x) for x in rgb]
    return tuple(gam(sum(m[i][j] * l[j] for j in range(3))) for i in range(3))


def de(a, b):
    la, lb = lab(a), lab(b)
    return sum((x - y) ** 2 for x, y in zip(la, lb)) ** 0.5


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def check(colors, floor):
    bad = []
    for kind in ["normal", "protanopia", "deuteranopia", "tritanopia"]:
        worst = None
        for (na, a), (nb, b) in itertools.combinations(colors.items(), 2):
            d = de(sim(a, kind), sim(b, kind))
            if worst is None or d < worst[0]:
                worst = (d, na, nb)
            if d < floor:
                bad.append((kind, na, nb, round(d, 1)))
        print(f"{kind:13s} closest pair: {worst[1]} / {worst[2]}  dE {worst[0]:.1f}")
    return bad
