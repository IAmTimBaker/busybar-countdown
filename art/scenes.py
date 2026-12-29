"""One scene for each theme: a function of t, which runs from 0 to 1 over a loop that joins up with itself."""
import math
import random

import numpy as np
from kit import H, W, X, Y, blend, disc, glow, quiet, ramp, rgb, sprite, vertical

TAU = 2 * math.pi


def wave(t, n=1, phase=0.0):
    return math.sin(TAU * (n * t + phase))


def vacation(t):
    """A beach at sunset: the sun over the sea, a palm in the wind."""
    img = vertical((0, "#1C1068"), (0.3, "#6A1C90"), (0.52, "#C83078"), (0.7, "#F06848"), (1, "#FFA050"))
    glow(img, 11.5, 8, 9, "#FF7020", 0.55)
    blend(img, ramp((Y - 4) / 7, (0, "#FFFFB0"), (0.5, "#FFD840"), (1, "#FF9030")), disc(11.5, 8, 3.6))
    quiet(img, 15, 0.5, 24)
    sea = ramp((Y - 11) / 4, (0, "#1890B8"), (1, "#063A78"))
    sea = sea * np.where(X > 17, 0.62, 1)[..., None]
    blend(img, sea, (Y >= 11).astype(float))
    for y in range(11, 16):
        for x in range(W):
            s = math.sin(x * 0.75 + y * 2.1 + TAU * t) + math.sin(x * 0.31 - y * 1.3 - TAU * 2 * t)
            near = math.exp(-((x - 12) / 6) ** 2)
            if s > 1.15 - near * 0.9:
                blend(img[y:y + 1, x:x + 1], "#FFC070" if near > 0.25 else "#58D0E8", np.array([[0.85 if x < 18 else 0.45]]))
    sway = round(wave(t) * 0.9)
    trunk = {"t": "#381008", "T": "#8A4018", "s": "#F0C070", "S": "#C08840"}
    sprite(img, ["Tt", "Tt"], trunk, 5, 7, 0)
    sprite(img, ["Tt", "Tt", "Tt"], trunk, 4, 9, 0)
    sprite(img, ["...ssss...", ".ssssssss.", "SSSSSSSSSS"], trunk, 0, 12, 0.3)
    sprite(img, ["Tt"], trunk, 4, 12, 0)
    leaf = {"g": "#28B048", "G": "#0C6030", "l": "#90E050"}
    sprite(img, [
        "..lll.lll..",
        ".lggglgggl.",
        "lgGGgggGGgl",
        "gG.GgtgG.Gg",
        "G..gG.Gg..G",
        "...G...G...",
    ], {**leaf, "t": "#6A3010"}, sway, 1, 0.35)
    return img


CONFETTI = random.Random(7)
PIECES = [(CONFETTI.uniform(17, 72), CONFETTI.random(), CONFETTI.choice([1, 1, 2]), CONFETTI.random(),
           CONFETTI.choice(["#FFD838", "#40D8FF", "#FF70B8", "#80F080", "#FFFFFF"])) for _ in range(20)]


def birthday(t):
    """A cake by candlelight, with confetti coming down."""
    img = ramp((X / 72 + Y / 30) / 1.5, (0, "#2C1490"), (0.3, "#5A1CA8"), (0.65, "#A02090"), (1, "#D83070"))
    flick = [wave(t, 5, p) * 0.12 + wave(t, 7, p * 2) * 0.1 for p in (0, 0.37, 0.71)]
    for x, f in zip((3, 8, 13), flick):
        glow(img, x, 1.5, 6, "#FF8020", 0.4 + f)
    quiet(img, 17, 0.55, 28)
    for x0, y0, speed, phase, color in PIECES:
        y = ((y0 + speed * t) % 1) * 20 - 2
        x = x0 + 1.5 * wave(t, 1, phase)
        shine = 0.45 + 0.3 * wave(t, 4, phase)
        i, j = int(round(x)), int(round(y))
        if 17 <= i < W and 0 <= j < H:
            blend(img[j:j + 1, i:i + 1], color, np.array([[shine]]))
    c = {"w": "#FFFFFF", "W": "#F0D0E8", "p": "#FF68B0", "q": "#E04090", "P": "#B02870", "c": "#F0B868", "C": "#C07830",
         "b": "#50D0FF", "B": "#2080D0", "y": "#FFE050", "Y": "#E09820", "s": "#80E8FF"}
    for x, a, b in ((3, "b", "B"), (8, "y", "Y"), (13, "b", "B")):
        sprite(img, [a, b, a], c, x, 4, 0.3)
    sprite(img, [
        ".wwwwwwwwwwwww.",
        "wwwwwwwwwwwwwwW",
        "pwwppwwwppwwpWq",
        "ppwppwppppwppqP",
        "cccccccccccccCC",
        "wwwwwwwwwwwwwWW",
        "ppyppsppyppspqP",
        "pppppppppppppqP",
        "PqqqqqqqqqqqqPP",
    ], c, 1, 7, 0.6)
    for k, x in enumerate((3, 8, 13)):
        up = wave(t, 6, k * 0.3) > 0.1
        img[3, x] = rgb("#FF8010")
        img[2, x] = rgb("#FFE860")
        if up:
            img[1, x] = rgb("#FFF8D0")
        else:
            blend(img[1:2, x:x + 1], "#FF9020", np.array([[0.6]]))
    return img


def film(t):
    """Opening night: a velvet curtain, a sweeping spotlight and chasing bulbs."""
    folds = 0.5 + 0.5 * np.sin(X * 0.95 + 0.5 * np.sin(Y * 0.35 + TAU * t) + 0.4 * math.sin(TAU * t))
    img = ramp(folds, (0, "#38000C"), (0.5, "#8C0A1C"), (1, "#D82434")) * (1.05 - 0.35 * Y / 15)[..., None]
    quiet(img, 17, 0.5, 26)
    cx = 45 + 24 * wave(t)
    light = np.clip(1 - np.hypot((X - cx) / 11, (Y - 7) / 9), 0, 1)
    img += rgb("#FF9A50") * (light ** 1.3 * 0.42)[..., None]
    step = int(t * 48)
    for y in (0, 15):
        for x in range(W):
            phase = (x - step if y == 0 else -x - step) % 4
            img[y, x] = rgb(("#FFF0A8", "#E09820", "#6A3808", "#6A3808")[phase])
    c = {"w": "#FFFFFF", "W": "#B8C0D8", "k": "#282838", "K": "#141420", "g": "#58607C", "r": "#FFD040", "R": "#F08820"}
    snap = t % 0.5
    top = [
        ["..........wwW.", ".......kkwwwk.", "....wwwkkkww..", ".kkwwwkkk.....", "wwkkkww.......", "wwwk.........."],
        ["..............", "..............", "........kkwwW.", "..wwwkkkwwwkk.", "kkwwwwkkkw....", "wwkkk........."],
        ["..............", "..............", "..............", "..............", "kkwwkkwwkkwwkk", "wkkwwkkwwkkwwk"],
    ]
    pose = 0 if snap < 0.36 else 1 if snap < 0.38 else 2 if snap < 0.46 else 1 if snap < 0.48 else 0
    body = [
        "wwkkwwkkwwkkwW",
        "wkkwwkkwwkkwwW",
        "kkkkkkkkkkkkkK",
        "kggkrrkkkkggkK",
        "kkkkrrrRkkkkkK",
        "kggkrrkkkkggkK",
        "KKKKKKKKKKKKKK",
    ]
    sprite(img, top[pose] + body, c, 2, 1, 0.65)
    return img


def dot(img, x, y, color, alpha=1.0):
    i, j = int(round(x)), int(round(y))
    if 0 <= i < W and 0 <= j < H:
        blend(img[j:j + 1, i:i + 1], color, np.array([[alpha]]))


def drift(img, t, seed, count, colors, down=0, across=0, alpha=0.5, left=0):
    """Specks that move and wrap around; whole numbers of rounds a loop, so that it joins up."""
    r = random.Random(seed)
    for _ in range(count):
        x0, y0, phase, color = r.random(), r.random(), r.random(), r.choice(colors)
        k = r.choice((1, 1, 2))
        x = left - 2 + ((x0 + k * across * t) % 1) * (W - left + 4)
        y = -2 + ((y0 + k * down * t) % 1) * (H + 4)
        dot(img, x, y, color, alpha * (0.7 + 0.3 * wave(t, 3, phase)))


def work_trip(t):
    """An airliner over the clouds at dawn."""
    img = vertical((0, "#0A2A78"), (0.5, "#2870C8"), (0.8, "#78B0E8"), (1, "#F8C090"))
    quiet(img, 16, 0.42, 26)
    for x0, y, w, k, a in ((0, 14, 9, 1, 0.8), (30, 12, 7, 1, 0.4), (55, 15, 10, 1, 0.5), (18, 3, 5, 2, 0.35), (64, 6, 6, 2, 0.3)):
        x = ((x0 - k * 84 * t) % 84) - 6
        puff = np.clip(1 - np.hypot((X - x) / w, (Y - y) / 2.6), 0, 1) ** 0.6
        blend(img, "#FFFFFF", puff * a * np.where(X > 16, 0.6, 1))
    c = {"w": "#FFFFFF", "W": "#C8D8EC", "g": "#8098B8", "b": "#1858D0", "o": "#FF8030"}
    sprite(img, [
        ".....wW........",
        ".....wwW.......",
        "oo....wwW......",
        "ooo...wwwW.....",
        "wooo...wwwW....",
        "wwwwwwwwwwwwww.",
        "wwbwbwbwbwwbbww",
        "WWWWWWWWWWWWWWW",
        ".gggwwwWggggg..",
        "...wwwW........",
        "..wwwW.........",
        "..wwW..........",
    ], c, 0, 2 + round(0.5 + 0.5 * wave(t)), 0.4)
    return img


def album(t):
    """A record on the turntable, with the music's levels behind the words."""
    img = ramp((X / 72 + Y / 40) / 1.4, (0, "#5018A0"), (0.4, "#401488"), (0.75, "#8A1878"), (1, "#C82868"))
    quiet(img, 16, 0.42, 24)
    for n, x in enumerate(range(19, 72, 3)):
        h = 5 + 4 * wave(t, 2 + n % 3, n * 0.37) + 2.5 * wave(t, 5, n * 0.61)
        for y in range(H):
            if 15 - y < h:
                blend(img[y:y + 1, x:x + 2], ramp(np.array((15 - y) / 11), (0, "#6028E0"), (1, "#FF50B0")), np.full((1, 2), 0.42))
    d, a = np.hypot(X - 7.5, Y - 7.5), np.arctan2(Y - 7.5, X - 7.5)
    blend(img, "#100418", disc(8.7, 8.7, 7.4) * 0.6)
    shine = np.clip(np.cos(2 * (a - TAU * t)), 0, 1) ** 5
    groove = 20 + 9 * (np.round(d) % 2) + 150 * shine * np.clip(d / 6, 0, 1)
    blend(img, np.stack([groove, groove * 0.92, groove * 1.15], -1), disc(7.5, 7.5, 7.2))
    blend(img, ramp((np.cos(a - TAU * t) + 1) / 2, (0, "#FF3080"), (1, "#FFC040")), disc(7.5, 7.5, 2.9))
    blend(img, "#FFFFFF", disc(7.5, 7.5, 0.5))
    return img


def custom(t):
    """A golden star among twinkling ones."""
    img = ramp((X / 72 + (15 - Y) / 40) / 1.4, (0, "#1840B0"), (0.45, "#3820A0"), (1, "#881890"))
    glow(img, 7.5, 7, 13, "#FFB020", 0.45 + 0.1 * wave(t))
    quiet(img, 16, 0.45, 26)
    r = random.Random(5)
    for _ in range(26):
        x, y, p = r.randrange(17, 72), r.randrange(16), r.random()
        a = max(0, wave(t, r.choice((1, 2)), p)) ** 2
        dot(img, x, y, "#FFFFFF", a * 0.7)
        if a > 0.8 and p > 0.6:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                dot(img, x + dx, y + dy, "#A0C0FF", 0.3)
    c = {"l": "#FFF8B0", "y": "#FFD838", "o": "#F8A010", "O": "#C06808"}
    sprite(img, [
        ".......l.......",
        "......lly......",
        "......lyy......",
        ".....llyyo.....",
        "lllllllyyyyyyyo",
        ".llllllyyyyyyo.",
        "..lllllyyyyyo..",
        "...llllyyyyo...",
        "...lyyyyyyyo...",
        "..lyyyyyyyyyo..",
        "..lyyyyooyyyo..",
        ".lyyyoO..ooyyO.",
        ".yyoO......oOO.",
    ], c, 0, 1, 0.5)
    k = t * 26 - 3
    for y in range(1, 14):
        for x in range(15):
            if abs(x + y - k) < 1.2 and img[y, x, 0] > 180:
                blend(img[y:y + 1, x:x + 1], "#FFFFFF", np.array([[0.8]]))
    return img


def concert(t):
    """A microphone on stage, with sweeping beams of light."""
    img = vertical((0, "#180838"), (1, "#480C58"))
    for x0, color, p, n in ((4, "#FF3090", 0, 1), (26, "#30A0FF", 0.3, 1), (46, "#B040FF", 0.6, 1), (66, "#FF7030", 0.15, 1)):
        lean = 1.1 * wave(t, n, p)
        off = np.abs(X - (x0 + lean * Y))
        img += rgb(color) * (np.clip(1 - off / (1.2 + Y * 0.36), 0, 1) * (1 - Y / 26) * 0.75)[..., None]
    quiet(img, 16, 0.55, 24)
    for x in range(16, W):
        h = 1.4 + 1.1 * math.sin(x * 1.1) + 0.9 * abs(wave(t, 4, x * 0.23))
        blend(img[:, x:x + 1], "#080210", np.clip(h - (15 - Y[:, x:x + 1]), 0, 1))
    c = {"w": "#FFFFFF", "l": "#D0D8F0", "g": "#8890B0", "d": "#485070", "k": "#202438", "y": "#FFC840"}
    sprite(img, [
        ".......lwwl...",
        "......lwgwgl..",
        ".....lwgwgwgg.",
        ".....wgwgwggd.",
        ".....lwgwggdd.",
        "....ygwggddd..",
        "...kyyggdd....",
        "...gkyydd.....",
        "..gdk.yy......",
        "..gdk.........",
        ".gdk..........",
        ".gdk..........",
        "gdk...........",
        "gk............",
    ], c, 1, 1, 0.6)
    return img


def wedding(t):
    """Two gold rings and a sparkling stone, with petals coming down."""
    img = ramp((X / 72 + Y / 40) / 1.4, (0, "#D85888"), (0.4, "#A83878"), (1, "#5A2478"))
    glow(img, 8, 8, 12, "#FFC8A0", 0.35)
    quiet(img, 16, 0.5, 26)
    drift(img, t, 3, 16, ["#FFFFFF", "#FFB8D0", "#FF88B0"], down=1, across=1, alpha=0.6, left=17)
    for cx, cy, k in ((10.5, 9.8, 1), (5.3, 9.8, 0)):
        d = np.hypot(X - cx, Y - cy)
        blend(img, "#30081C", np.clip(1.1 - np.abs(np.hypot(X - cx - 0.8, Y - cy - 0.8) - 4.2), 0, 1) * 0.45)
        light = (np.cos(np.arctan2(Y - cy, X - cx) + 2.2 - TAU * t) + 1) / 2
        blend(img, ramp(light, (0, "#B06810"), (0.6, "#FFC840"), (1, "#FFFFD8")), np.clip(1.25 - np.abs(d - 4.2), 0, 1))
    c = {"w": "#FFFFFF", "c": "#A0F0FF", "b": "#50B8F0"}
    sprite(img, ["wwcb", "wccb", ".cb."], c, 4, 2, 0.4)
    s = max(0, wave(t, 2)) ** 2
    for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, -2)):
        dot(img, 5 + dx, 2 + dy, "#FFFFFF", s * (1 if abs(dx) + abs(dy) < 2 else 0.5))
    return img


def holiday(t):
    """A lit tree on a snowy night."""
    img = vertical((0, "#081440"), (0.6, "#183C80"), (1, "#3870A8"))
    glow(img, 7.5, 6, 12, "#FFC860", 0.3)
    quiet(img, 16, 0.5, 26)
    drift(img, t, 9, 34, ["#FFFFFF", "#D0E8FF"], down=1, alpha=0.65)
    bank = 14.2 - 0.8 * np.sin(X * 0.21)
    blend(img, ramp((Y - 13) / 3, (0, "#F0F8FF"), (1, "#90B8E8")), np.clip(Y - bank + 0.5, 0, 1) * np.where(X > 16, 0.55, 1))
    c = {"g": "#20A048", "G": "#0C6C34", "l": "#58D060", "y": "#FFE050", "t": "#7A4018", "w": "#FFFFFF"}
    sprite(img, [
        "......y......",
        ".....yyy.....",
        "......l......",
        ".....lgG.....",
        "....llggG....",
        "...wlggggG...",
        ".....lgG.....",
        "....llggG....",
        "...llggggG...",
        "..wlggggggG..",
        "....lgggG....",
        "...llggggG...",
        "..llggggggG..",
        ".wlggggggggG.",
        "......t......",
    ], c, 1, 0, 0.5)
    for n, (x, y) in enumerate(((7, 4), (6, 7), (9, 8), (5, 9), (8, 11), (4, 12), (10, 12), (7, 13), (12, 13), (3, 13))):
        on = wave(t, 2, n * 0.29) > -0.2
        dot(img, x, y, ("#FF4040", "#FFD840", "#50C8FF", "#FF70D0")[n % 4], 1 if on else 0.35)
    return img


def game_day(t):
    """A trophy under the stadium lights."""
    img = vertical((0, "#0C2848"), (0.6, "#12603C"), (1, "#30A048"))
    lawn = (np.floor((X + 3) / 7) % 2) * (Y >= 10)
    img *= (1 - 0.22 * lawn)[..., None]
    quiet(img, 16, 0.45, 26)
    for n, x in enumerate((22, 34, 46, 58, 70)):
        glow(img, x, 0, 9, "#D8F0FF", 0.35 + 0.2 * wave(t, 1, n / 5))
        dot(img, x, 0, "#FFFFFF", 0.9)
        dot(img, x - 1, 0, "#FFFFFF", 0.7)
    r = random.Random(4)
    for _ in range(12):
        dot(img, r.randrange(17, 72), r.randrange(7, 10), "#FFFFFF", max(0, wave(t, 2, r.random())) ** 8 * 0.9)
    glow(img, 7.5, 5, 11, "#FFD060", 0.35)
    c = {"l": "#FFFAC0", "y": "#FFD840", "o": "#F0A018", "O": "#A86010", "b": "#5A3018", "B": "#38180C", "w": "#FFFFFF"}
    sprite(img, [
        "..lyyyyyyyyoo..",
        "yylylyyyyyoooyo",
        "y.lylyyyyyooO.o",
        "y.lylyyyyyooO.o",
        "yo.yyyyyyyoO.oo",
        ".yoylyyyyooOoo.",
        "....yyyyooO....",
        ".....yyooO.....",
        "......yoO......",
        "......yoO......",
        "....lyyyooO....",
        "...bbbbbbbbB...",
        "...bbyyyybbB...",
        "...bbbbbbbbB...",
    ], c, 0, 1, 0.55)
    k = t * 34 - 4
    for y in range(1, 12):
        for x in range(2, 13):
            if abs(x + y * 0.6 - k) < 1.1 and img[y, x, 0] > 200:
                blend(img[y:y + 1, x:x + 1], "#FFFFFF", np.array([[0.85]]))
    return img


def new_baby(t):
    """A stroller under a mobile of clouds, hearts and stars."""
    img = ramp((X / 72 + Y / 40) / 1.4, (0, "#58B8E8"), (0.45, "#7088D8"), (1, "#C868B0"))
    quiet(img, 16, 0.42, 26)
    heart = ["h.h", "hhh", ".h."]
    for n, (x, y, p) in enumerate(((24, 1, 0.0), (37, 9, 0.4), (50, 2, 0.7), (64, 8, 0.2), (67, 0, 0.55))):
        yy = y + round(1.2 * wave(t, 1, p))
        sprite(img, heart, {"h": ("#C85890", "#5890C8", "#B890C8")[n % 3]}, x, yy, 0)
    c = {"p": "#FF80B0", "P": "#D84880", "l": "#FFC0D8", "w": "#FFFFFF", "W": "#C8D0E8", "k": "#404868", "y": "#FFE060"}
    lift = 1 if wave(t, 2) > 0.3 else 0
    sprite(img, [
        "...llpP........",
        "..lplpPP.......",
        ".llplppPP......",
        ".lpplpppP....kk",
        ".lplpppPP...k..",
        ".wwwwwwwwwwwk..",
        ".wpppppppppW...",
        ".wpypppyppPW...",
        "..wppppppPW....",
        "...wWWWWWW.....",
    ], c, 0, 2 - lift, 0.35)
    for cx in (4, 10):
        blend(img, "#303858", disc(cx, 13, 2.0))
        blend(img, "#FFFFFF", disc(cx, 13, 0.7))
        a = TAU * t * 2
        dot(img, cx + 1.4 * math.cos(a), 13 + 1.4 * math.sin(a), "#A0B0E0", 0.9)
    return img


def graduation(t):
    """A cap with a swinging tassel, and gold confetti."""
    img = ramp((X / 72 + Y / 40) / 1.4, (0, "#1450B0"), (0.5, "#183890"), (1, "#40207C"))
    glow(img, 7, 7, 13, "#60B0FF", 0.4)
    quiet(img, 16, 0.5, 26)
    drift(img, t, 21, 20, ["#FFD840", "#FFF0A0", "#E0A020", "#FFFFFF"], down=1, alpha=0.6, left=17)
    c = {"k": "#282C44", "K": "#141628", "l": "#505878", "y": "#FFD840", "Y": "#E09818"}
    sprite(img, [
        ".......l.......",
        "....lllkkkk....",
        ".lllkkkkkkkkkk.",
        "lkkkkkkyykkkkkk",
        ".KkkkkkkkkkkkK.",
        "...KKkkkkkKK...",
        "...kkKKKKKkk...",
        "...kkkkkkkkK...",
        "...kkkkkkkKK...",
        "....KKKKKKK....",
    ], c, 0, 2, 0.5)
    for x, y in ((9, 5), (10, 6), (11, 6), (12, 7)):
        dot(img, x, y, "#FFD840")
    lean = wave(t, 2) * 1.3
    for k in range(5):
        x = 13 + lean * k / 4
        dot(img, x, 8 + k, "#FFD840" if k < 2 else "#FFB020")
        if k >= 3:
            dot(img, x + 1, 8 + k, "#E09018")
            dot(img, x - 1, 8 + k, "#FFE880")
    return img


def moving_day(t):
    """A loaded truck on the road past rolling hills."""
    img = vertical((0, "#2890D8"), (0.55, "#88D0F0"), (1, "#F8E0A0"))
    for speed, base, amp, color in ((1, 9, 1.8, "#58B088"), (2, 11, 1.4, "#309860")):
        n = 3 if speed == 1 else 4
        hill = base - amp * np.sin(TAU * (X * n / 72 + speed * t)) - 0.6 * np.sin(TAU * (X * 7 / 72 + speed * 2 * t))
        blend(img, color, np.clip(Y - hill + 0.5, 0, 1))
    quiet(img, 17, 0.42, 26)
    road = (Y >= 13).astype(float)
    blend(img, "#30343C", road)
    for x in range(W):
        if (x + int(t * 72)) % 9 < 4:
            dot(img, x, 14, "#FFE070", 0.9 if x < 18 else 0.4)
    c = {"o": "#FF9838", "O": "#D86010", "l": "#FFC070", "r": "#F0F4FF", "b": "#80D8FF", "R": "#B0BCD8", "k": "#202430", "w": "#FFFFFF", "y": "#FFF080"}
    bob = 1 if (t * 8) % 1 < 0.2 else 0
    sprite(img, [
        "llllllllll.....",
        "ooooooooOO.....",
        "oowwoowwOO.....",
        "oowwwwwwOOrrr..",
        "ooowwwwoOOrbbr.",
        "oowwwwwwOOrbbr.",
        "oowwoowwOOrrrrr",
        "ooooooooOOrrrry",
        "OOOOOOOOOORRRRR",
    ], c, 0, 3 - bob, 0.4)
    for cx in (3, 12):
        blend(img, "#101218", disc(cx, 12.5, 1.9))
        dot(img, cx, 12.5, "#C0C8D8")
        a = TAU * t * 8
        dot(img, cx + math.cos(a), 12.5 + math.sin(a), "#687088", 0.8)
    return img


def retirement(t):
    """A sailboat on a golden evening."""
    img = vertical((0, "#207098"), (0.35, "#60B0A8"), (0.62, "#FFD080"), (1, "#FFB060"))
    glow(img, 24, 8, 16, "#FFE8A0", 0.5)
    quiet(img, 16, 0.42, 26)
    sea = ramp((Y - 11) / 4, (0, "#209098"), (1, "#0C4870"))
    blend(img, sea * np.where(X > 17, 0.6, 1)[..., None], (Y >= 11).astype(float))
    for y in range(11, 16):
        s = np.sin(X[y] * 0.6 + y * 1.9 + TAU * t) + np.sin(X[y] * 0.27 - y - TAU * t)
        blend(img[y:y + 1], "#FFE0A0", (np.clip(s - 1.1, 0, 1) * 0.7)[None, :])
    for p, y in ((0.0, 2), (0.45, 5)):
        x = ((p + t) % 1) * 64 + 14
        flap = 0 if wave(t, 6, p) > 0 else 1
        for dx in (-2, -1, 1, 2):
            dot(img, x + dx, y - (abs(dx) == 2) * (1 - 2 * flap) , "#FFFFFF", 0.55)
        dot(img, x, y, "#FFFFFF", 0.55)
    c = {"w": "#FFFFFF", "W": "#D8E4F0", "r": "#FF6048", "R": "#D03828", "m": "#6A3818", "b": "#A05828", "B": "#70380F", "l": "#E8A860"}
    sprite(img, [
        ".......m.......",
        "......wmr......",
        ".....wwmrr.....",
        "....wwWmrr.....",
        "....wwWmrrR....",
        "...wwwWmrrR....",
        "..wwwwWmrrrR...",
        ".wwwwwWmrrrRR..",
        ".......m.......",
        "llllllllllllll.",
        ".bbbbbbbbbbbB..",
        "..BBBBBBBBBB...",
    ], c, 0, 1 + round(0.5 + 0.5 * wave(t)), 0.3)
    for x in range(0, 17):
        dot(img, x, 14 if math.sin(x * 0.8 + TAU * t) > 0 else 15, "#80E0E0", 0.7)
    return img


def race_day(t):
    """A checkered flag in the wind, with streaks of speed."""
    img = ramp((X / 72 + Y / 30) / 1.5, (0, "#E02828"), (0.4, "#B01838"), (1, "#501060"))
    quiet(img, 16, 0.45, 24)
    r = random.Random(8)
    for _ in range(12):
        y, x0, k, n = r.randrange(16), r.random(), r.choice((1, 2, 2, 3)), r.randrange(5, 14)
        head = W + 14 - ((x0 + k * t) % 1) * (W + 28)
        for i in range(n):
            if head + i > 16:
                dot(img, head + i, y, "#FFB060", 0.5 * (1 - i / n))
    for y in range(1, 16):
        dot(img, 1, y, "#E8ECF8" if y < 14 else "#9098B0")
        dot(img, 2, y, "#400818", 0.4)
    for x in range(2, 16):
        lift = 1.3 * (x - 2) / 13 * math.sin(TAU * (2 * t - x / 11))
        shade = 1 + 0.28 * math.cos(TAU * (2 * t - x / 11))
        for y in range(9):
            j = int(round(1.6 + y + lift))
            light = ((x - 2) // 3 + y // 3) % 2 == 0
            if 0 <= j < H:
                img[j, x] = np.clip(rgb("#F0F2FF" if light else "#282A3A") * min(shade, 1.06 if light else 1.6), 0, 255)
        j = int(round(1.6 + 9 + lift))
        if j < H:
            dot(img, x + 1, j, "#300010", 0.5)
    return img


def video_game(t):
    """A controller over a neon grid that rolls toward you."""
    img = vertical((0, "#100428"), (0.45, "#4C1078"), (0.56, "#E83090"), (0.6, "#28084C"), (1, "#140430"))
    for y in range(9, 16):
        depth = 6.0 / (y - 8 + 0.4)
        line = (depth + 3 * t) % 1 < 0.28
        for x in range(W):
            across = abs(((x - 36) / (y - 5.5) * 1.6 + 100.5) % 1 - 0.5) < 0.09 * 1.4
            if line or across:
                dot(img, x, y, "#30D8FF" if line else "#C040FF", 0.75)
    quiet(img, 16, 0.42, 24)
    r = random.Random(3)
    for _ in range(14):
        dot(img, r.randrange(W), r.randrange(7), "#FFFFFF", 0.2 + 0.4 * max(0, wave(t, 2, r.random())))
    c = {"w": "#F4F6FF", "W": "#B4BCE0", "g": "#7880B0", "k": "#282C48"}
    sprite(img, [
        "...ww.....ww...",
        "..wwwwwwwwwww..",
        ".wwkwwwwwwwwwW.",
        ".wkkkwwggwwwwW.",
        "wwwkwwwwwwwwwWW",
        "wwwwwwwwwwwwwWW",
        "wwwWWWWWWWWwwWW",
        "wwW.........wWW",
        "wW...........WW",
    ], c, 0, 3 + round(0.5 + 0.5 * wave(t)), 0.6)
    top = 3 + round(0.5 + 0.5 * wave(t))
    for n, (x, y, color) in enumerate(((11, 2, "#FFD030"), (10, 3, "#30C8FF"), (12, 3, "#FF4060"), (11, 4, "#40E070"))):
        on = int(t * 8) % 4 == n
        dot(img, x, top + y, color)
        if on:
            glow(img, x, top + y, 3.5, color, 0.8)
    return img


def product_launch(t):
    """A rocket on its way up."""
    img = ramp((X / 72 + (15 - Y) / 50) / 1.3, (0, "#2038A8"), (0.5, "#181C70"), (1, "#30105C"))
    glow(img, 7, 15, 11, "#FF7020", 0.6 + 0.15 * wave(t, 6))
    quiet(img, 16, 0.5, 26)
    drift(img, t, 17, 26, ["#FFFFFF", "#A0C8FF", "#FFE0A0"], down=2, alpha=0.6)
    c = {"w": "#FFFFFF", "W": "#C0CCE8", "g": "#8898C0", "r": "#FF4838", "R": "#C02020", "b": "#40C8FF", "B": "#1878C8"}
    x = round(0.6 * wave(t, 3))
    sprite(img, [
        ".....r.....",
        "....rrR....",
        "...wwwWg...",
        "...wwwWg...",
        "...wbBWg...",
        "...wbBWg...",
        "...wwwWg...",
        "..rwwwWgR..",
        ".rrwwwWgRR.",
        ".r.gggggR.R"[:11],
    ], c, 2 + x, 0, 0.45)
    for i in range(-2, 3):
        n = 5.2 - abs(i) * 1.7 + 1.2 * wave(t, 8, i * 0.27)
        for k in range(max(0, int(n))):
            dot(img, 7 + x + i, 10 + k, ("#FFFFE0", "#FFE040", "#FF9820", "#FF5010", "#C02808", "#801808")[min(5, k + abs(i))], 0.95)
    return img


def deadline(t):
    """An alarm clock that rings, over a warning glow."""
    pulse = 0.5 + 0.5 * wave(t, 2)
    img = ramp((X / 72 + Y / 40) / 1.4, (0, "#E04010"), (0.5, "#A01818"), (1, "#480828")) * (0.8 + 0.25 * pulse)
    stripes = ((X + Y + int(t * 32)) % 8 < 4) & ((Y < 1) | (Y > 14))
    quiet(img, 16, 0.5, 26)
    blend(img, "#181010", ((Y < 1) | (Y > 14)).astype(float) * 0.9)
    blend(img, "#FFC020", stripes.astype(float) * 0.85)
    ring = (t * 2) % 1 < 0.45
    x = (1 if int(t * 50) % 2 else -1) if ring else 0
    cx = 8 + x * 0.6
    for bx in (3.6, 12.4):
        blend(img, "#FFD040", disc(bx + x * 0.6, 3.0, 1.9))
    blend(img, "#30080C", disc(cx + 1, 9.6, 5.7) * 0.5)
    blend(img, ramp((Y - 3) / 11, (0, "#FFE070"), (1, "#E08010")), disc(cx, 8.6, 5.7))
    blend(img, ramp((Y - 4) / 9, (0, "#FFFFFF"), (1, "#D8DCF0")), disc(cx, 8.6, 4.2))
    dot(img, cx - 4, 14, "#C07010")
    dot(img, cx + 4, 14, "#C07010")
    a = TAU * t - TAU / 4
    for k in range(4):
        dot(img, cx + k * math.cos(a), 8.6 + k * math.sin(a), "#E02020")
    for k in range(3):
        dot(img, cx, 8.6 - k, "#282038")
    return img


def last_school_day(t):
    """The school bus, off into a sunny summer."""
    img = vertical((0, "#1888E0"), (0.7, "#80D8F8"), (1, "#C8F0C0"))
    glow(img, 0, 0, 12, "#FFF080", 0.6)
    turn = np.arctan2(Y, X) * 14 / TAU * 2 + 2 * t
    rays = (np.cos(TAU * turn) > 0.2) & (np.hypot(X, Y) < 9)
    blend(img, "#FFF4A0", rays * 0.35)
    blend(img, "#FFE850", disc(0, 0, 3.4))
    grass = 11.5 - 0.9 * np.sin(TAU * (X * 3 / 72 + t))
    blend(img, "#48B848", np.clip(Y - grass + 0.5, 0, 1))
    quiet(img, 17, 0.42, 26)
    drift(img, t, 31, 10, ["#FFFFFF", "#FFE060", "#FF90B0"], down=-1, across=-1, alpha=0.5, left=18)
    blend(img, "#383C48", (Y >= 14).astype(float))
    for x in range(W):
        if (x + int(t * 72)) % 9 < 4:
            dot(img, x, 15, "#FFFFFF", 0.7 if x < 18 else 0.3)
    c = {"y": "#FFC820", "Y": "#E89010", "l": "#FFE878", "b": "#90E0FF", "B": "#50A8D8", "k": "#282420", "r": "#FF4030", "w": "#FFFFFF"}
    bob = 1 if (t * 8) % 1 < 0.2 else 0
    sprite(img, [
        ".lllllllllll...",
        "lyyyyyyyyyyyY..",
        "ybByBbybBybbY..",
        "ybByBbybBybbY..",
        "yyyyyyyyyyyyyyl",
        "kkkkkkkkkkyyyyw",
        "yyyyyyyyyyyyyYY",
        "YYYYYYYYYYYYYYk",
    ], c, 0, 5 - bob, 0.4)
    for cx in (3, 11):
        blend(img, "#14141C", disc(cx, 13, 1.8))
        dot(img, cx, 13, "#D0D4E0")
        a = TAU * t * 8
        dot(img, cx + math.cos(a), 13 + math.sin(a), "#606880", 0.8)
    return img


SCENES = {scene.__name__: (scene, 4) for scene in (
    vacation, birthday, work_trip, album, film, concert, wedding, holiday, game_day, new_baby, graduation, moving_day,
    retirement, race_day, video_game, product_launch, deadline, last_school_day, custom)}

# The moment that the Simple style holds still, where 0.12 is not the best one.
STILL = {"film": 0.3, "deadline": 0.3, "custom": 0.4}

SHELL = random.Random(11)
SHOW = [(SHELL.uniform(4, 68), SHELL.uniform(2, 11), (k + SHELL.uniform(-0.2, 0.2)) / 17, SHELL.uniform(9, 14),
         SHELL.choice([("#FFFFFF", "#FFD040", "#FF6010"), ("#FFFFFF", "#60E0FF", "#2060FF"), ("#FFFFFF", "#FF80C8", "#E02080"),
                       ("#FFFFFF", "#90FF80", "#10A850"), ("#FFFFFF", "#D090FF", "#7030F0")])) for k in range(17)]


def fireworks(t):
    """The finish of every theme: shells climb, burst, and rain down over a night sky. A loop of 6 seconds."""
    img = vertical((0, "#04041C"), (0.6, "#14104C"), (1, "#3A1868"))
    for i in range(16):
        x, y = (i * 29 + 5) % W, (i * 7 + 2) % 12
        blend(img[y:y + 1, x:x + 1], "#C0C8FF", np.array([[0.3 + 0.2 * wave(t, 3, i * 0.17)]]))
    for n, (x0, y0, at, r, (hot, mid, cool)) in enumerate(SHOW):
        age = ((t - at) % 1) * 6
        if age > 5.6:  # the climb
            k = (age - 5.6) / 0.4
            for tail in range(4):
                y = H - (H - y0) * k + tail
                if 0 <= int(y) < H:
                    blend(img[int(y):int(y) + 1, int(x0):int(x0) + 1], "#FFD890", np.array([[0.9 - tail * 0.22]]))
        elif age < 1.7:
            k = age / 1.7
            if age < 0.2:
                glow(img, x0, y0, 16, mid, 1.3 * (1 - age / 0.2))
            reach = r * (1 - (1 - k) ** 3)
            for ring, count in ((1.0, 14), (0.55, 8)):
                for s in range(count):
                    a = TAU * (s + 0.5 * n) / count
                    for trail in range(3):
                        rr = reach * ring * (1 - trail * 0.13)
                        x, y = x0 + rr * math.cos(a), y0 + rr * math.sin(a) * 0.8 + 3.5 * k * k
                        i, j = int(round(x)), int(round(y))
                        if 0 <= i < W and 0 <= j < H:
                            color = ramp(np.array(k), (0, hot), (0.3, mid), (1, cool))
                            twinkle = 0.55 + 0.45 * math.sin(s * 2.4 + age * 26) if k > 0.55 else 1
                            blend(img[j:j + 1, i:i + 1], color, np.array([[(1 - k) ** 0.6 * (1 - trail * 0.32) * twinkle]]))
    return img
