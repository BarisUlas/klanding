"""The Dynamic Island on the home page: writes docs/css/island.css.

Places, sizes and movement are measured frame by frame on a recording of the real one (iPhone 17, iOS 27.3).
Sizes are in pixels of that recording, 3 to a point; 1em is 10 points. Times are in seconds."""

RUN = 5.0                 # the ring from empty to full
SMALL = 0.25 * RUN        # where the island gets small
CHECK = RUN + 0.35        # the checkmark, while it's small
GROW = CHECK + 1.02       # and large again
END = GROW + 3.0

# ms: width, height, top of the black shape
SHRINK = {0: (1122, 270, 42), 16: (1118, 266, 42), 33: (1096, 258, 41), 50: (998, 238, 40), 66: (966, 232, 40), 100: (844, 202, 40), 116: (784, 190, 39), 133: (726, 178, 39), 150: (674, 167, 39),
          183: (584, 149, 39), 200: (546, 142, 39), 216: (514, 136, 38), 233: (488, 131, 38), 266: (446, 123, 38), 283: (430, 120, 38), 300: (418, 118, 38), 333: (400, 114, 38), 350: (398, 114, 38),
          366: (400, 113, 39), 383: (408, 113, 39), 400: (420, 113, 39), 416: (443, 112, 40), 433: (459, 112, 40), 450: (476, 113, 40), 466: (492, 112, 41), 500: (522, 113, 41), 533: (540, 113, 41),
          566: (553, 113, 42), 600: (561, 113, 42), 633: (565, 112, 42), 700: (563, 111, 42), 766: (561, 110, 42), 833: (557, 110, 42), 880: (555, 110, 42)}
OPEN = {0: (555, 110, 42), 33: (561, 110, 42), 67: (571, 112, 41), 100: (582, 114, 40), 133: (595, 118, 38), 167: (608, 120, 37), 200: (620, 122, 36), 217: (625, 124, 35), 234: (656, 133, 35), 250: (757, 161, 37),
        267: (787, 170, 37), 283: (841, 186, 38), 300: (895, 203, 38), 317: (944, 216, 39), 333: (986, 228, 40), 350: (1022, 240, 40), 367: (1049, 248, 41), 384: (1065, 256, 41), 400: (1082, 260, 42), 417: (1096, 265, 42),
        433: (1106, 267, 42), 450: (1112, 269, 42), 467: (1118, 270, 42), 484: (1124, 271, 42), 500: (1129, 272, 42), 517: (1132, 273, 42), 584: (1128, 272, 42), 650: (1124, 271, 42), 700: (1122, 270, 42)}

em = lambda px: f"{px / 30:.3f}em"
def frames(name, points):
    out = {}
    for t, css in points: out[round(t / END * 100, 3)] = css
    return f"@keyframes {name} {{\n" + "".join(f"  {p:g}% {{ {css} }}\n" for p, css in sorted(out.items())) + "}\n"
def at(table, ms):
    k = sorted(table); a = max(x for x in k if x <= max(ms, k[0])); b = min((x for x in k if x >= ms), default=k[-1])
    f = 0 if a == b else (ms - a) / (b - a)
    return tuple(p + (q - p) * f for p, q in zip(table[a], table[b]))

shape = lambda w, h, y: f"width: {em(w)}; height: {em(h)}; top: {em(y)}"
pill = [(0, shape(1122, 270, 42))] + [(SMALL + m / 1000, shape(*v)) for m, v in SHRINK.items()] + [(GROW + m / 1000, shape(*v)) for m, v in OPEN.items()] + [(END, shape(1122, 270, 42))]

def look(o, blur, move): return f"opacity: {o:g}; filter: blur({blur / 10:.2f}em); transform: {move}"
big = lambda ms, t, o, b: look(o, b, f"scale({at(t, ms)[0] / 1122:.3f})")
large = ([(0, look(1, 0, "none")), (SMALL, look(1, 0, "none"))]
         + [(SMALL + m / 1000, big(m, SHRINK, o, b)) for m, o, b in ((33, 1, 0), (50, .92, 1.2), (66, .75, 2.2), (100, .4, 5.5), (133, .16, 7.5), (183, .03, 9), (200, 0, 8))]
         + [(GROW + m / 1000, big(m, OPEN, o, b)) for m, o, b in ((250, 0, 7), (267, .1, 6.5), (300, .2, 6), (333, .35, 5), (367, .5, 3.6), (400, .65, 2.6), (433, .8, 1.7), (467, .92, 1), (517, 1, .4), (567, 1, 0), (700, 1, 0))]
         + [(END, look(1, 0, "none"))])
def side(x):                                    # the small icon and ring follow the edges, and swell with the shape
    def grow(ms, o, b):
        p = (at(OPEN, ms)[1] - 110) / 160
        return look(o, b, f"translateX({x * p * 1.9:.3f}em) scale({1 + .75 * p:.3f})")
    return ([(0, look(0, 5, "none"))]
            + [(SMALL + m / 1000, look(o, b, f"scaleX({min(1, at(SHRINK, m)[0] / 555):.3f})")) for m, o, b in ((383, 0, 5), (416, .04, 5), (466, .1, 4.4), (516, .2, 3.6), (566, .35, 2.8), (600, .5, 2.2), (633, .7, 1.6), (666, .85, 1), (700, .95, .5), (750, 1, 0))]
            + [(GROW + m / 1000, grow(m, o, b)) for m, o, b in ((0, 1, 0), (100, 1, 0), (167, 1, 0), (217, 1, 0), (234, .97, .3), (250, .9, 1), (283, .68, 2.4), (300, .55, 3), (333, .3, 5), (350, .2, 6), (384, 0, 7))]
            + [(END, look(0, 5, "none"))])
# The status bar: how far each thing is from its place (px), when it shows and how blurred it is (points).
SHOWS = [(150, .04, 2.6), (183, .1, 2.4), (216, .15, 2), (233, .25, 1.7), (266, .45, 1.2), (283, .55, 1.1), (300, .65, 1), (333, .75, .7), (350, .87, .5), (383, .95, .3), (416, 1, .1), (433, 1, 0), (700, 1, 0)]
HIDES = [(0, 1, 0), (234, 1, 0), (250, .95, .3), (267, .85, .8), (283, .6, 1.3), (300, .4, 2), (317, .25, 2.5), (334, .1, 3), (350, 0, 3)]
CELL = [(150, .05, 2.6), (183, .15, 2.4), (233, .45, 1.7), (266, .6, 1.2), (300, .7, 1), (333, .65, 1), (366, .55, 1), (400, .45, 1.2), (416, .3, 1.5), (450, .2, 1.8), (483, .1, 2.2), (516, 0, 2.6)]
MOVES = {"time": ({150: 10, 183: 24, 216: 36, 233: 42, 266: 42, 300: 45, 333: 44, 350: 40, 366: 37, 383: 34, 400: 30, 416: 26, 433: 22, 450: 19, 466: 16, 500: 12, 533: 8, 566: 5, 600: 3, 650: 1, 700: 0},
                  {0: 0, 33: -1, 67: -2, 100: -6, 133: -9, 167: -12, 200: -16, 217: -18, 234: -23, 250: -29, 267: -36, 283: -42, 300: -50, 334: -60, 350: -63}),
         "wifi": ({150: 46, 183: 38, 216: 24, 233: 16, 266: 13, 300: 4, 333: 1, 350: 0, 400: -2, 450: -3, 533: -2, 600: -1, 700: 0},
                  {0: 0, 33: 1, 50: 3, 83: 6, 117: 9, 133: 11, 167: 14, 200: 17, 217: 19, 234: 24, 250: 43, 267: 59, 283: 81, 300: 95, 350: 110}),
         "battery": ({150: 40, 183: 33, 200: 28, 216: 24, 233: 18, 266: 15, 283: 14, 300: 10, 333: 9, 350: 8, 383: 5, 416: 3, 450: 1, 500: 0, 700: 0},
                     {0: 0, 33: 2, 50: 4, 67: 5, 100: 8, 133: 10, 167: 14, 200: 16, 217: 18, 234: 21, 250: 27, 267: 32, 283: 38, 300: 40, 350: 46}),
         "cell": ({150: 38, 183: 30, 233: 14, 266: 6, 300: -1, 350: -2, 400: -2, 416: 2, 450: 6, 516: 8}, None)}
def item(name):
    into, out = MOVES[name]; dx = lambda t, m: em(at({k: (v,) for k, v in t.items()}, m)[0])
    css = lambda o, b, x: f"opacity: {o:g}; filter: blur({b / 10:.2f}em); transform: translateX({x})"
    shown = [(SMALL + m / 1000, o, b, into, m) for m, o, b in (SHOWS if out else CELL)]
    ms = {m for m in into} | {m for *_, m in shown}
    def between(rows, m, i): return at({q[0]: (q[i],) for q in rows}, m)[0]
    rows = SHOWS if out else CELL
    res = [(0, css(0, 2.6, dx(into, 150))), (SMALL + .1, css(0, 2.6, dx(into, 150)))] + [(SMALL + m / 1000, css(round(between(rows, m, 1), 3), between(rows, m, 2), dx(into, m))) for m in sorted(ms)]
    if out: res += [(GROW + m / 1000, css(round(between(HIDES, m, 1), 3), between(HIDES, m, 2), dx(out, m))) for m in sorted(set(out) | {q[0] for q in HIDES})]
    return res + [(END, css(0, 2.6, dx(into, 150)))]

FADE = END - 0.4
run = lambda s: [(0, "stroke-dasharray: .1 100; opacity: 0"), (.02 * RUN, "stroke-dasharray: 2 100; opacity: 1"), (RUN, "stroke-dasharray: 100 100; opacity: 1"), (FADE, "stroke-dasharray: 100 100; opacity: 1"), (END - .06, "stroke-dasharray: 100 100; opacity: 0"), (END, "stroke-dasharray: 100 100; opacity: 0")]
def thinner(a, b): return [(0, f"stroke-width: {a}"), (CHECK + .08, f"stroke-width: {a}; animation-timing-function: ease-out"), (CHECK + .33, f"stroke-width: {b}"), (END, f"stroke-width: {b}")]
track = [(0, "opacity: 1"), (RUN, "opacity: 1"), (RUN + .01, "opacity: 0"), (FADE, "opacity: 0"), (END, "opacity: 1")]
stop = [(0, "opacity: 1; filter: blur(0)"), (CHECK, "opacity: 1; filter: blur(0)"), (CHECK + .22, "opacity: 0; filter: blur(.5em)"), (FADE, "opacity: 0; filter: blur(.5em)"), (END, "opacity: 1; filter: blur(0)")]
mark = lambda o, b, k: f"opacity: {o:g}; filter: blur({b / 10:g}em); transform: scale({k:g})"
tick = [(0, mark(0, 2, .9)), (CHECK, mark(0, 2, .9)), (CHECK + .067, mark(.3, 1.8, .94)), (CHECK + .117, mark(.6, 1.6, .98)), (CHECK + .167, mark(.85, 1.2, 1.03)), (CHECK + .25, mark(1, .5, 1.09)), (CHECK + .3, mark(1, .2, 1.08)), (CHECK + .4, mark(1, 0, 1.03)), (CHECK + .5, mark(1, 0, 1)),
        (FADE, mark(1, 0, 1)), (END - .06, mark(0, 4, 1)), (END, mark(0, 4, 1))]
draw = [(0, "stroke-dasharray: 1 100"), (CHECK, "stroke-dasharray: 1 100"), (CHECK + .067, "stroke-dasharray: 12 100"), (CHECK + .117, "stroke-dasharray: 38 100"), (CHECK + .167, "stroke-dasharray: 62 100"), (CHECK + .25, "stroke-dasharray: 100 100"), (END, "stroke-dasharray: 100 100")]

CSS = f"""/* Made by site/island.py from measurements of the real one. */
.phone-top {{ container-type: inline-size; position: relative; justify-self: center; width: min(402px, 100% - 4px); }}
.phone-top .stage {{ position: relative; height: 25.6em; font-size: 10px; font-size: calc(100cqw / 40.2); }}
.phone-top .stage > * {{ position: absolute; }}
.phone-top .edge {{ inset: -2px; border: 2px solid var(--ink-3); border-bottom: 0; border-radius: 6.4em 6.4em 0 0; }}
.phone-top .edge, .phone-top .apps {{ -webkit-mask-image: linear-gradient(#000 55%, transparent); mask-image: linear-gradient(#000 55%, transparent); }}
.phone-top .apps {{ inset: 0; padding: 7.9em 3.4em 0; margin: 0; gap: 2.2em 2.75em; align-content: start; }}
.phone-top .bar {{ color: var(--ink); opacity: 0; }}
.phone-top .time {{ left: {em(117.5)}; top: {em(67)}; line-height: 1; white-space: nowrap; font-family: -apple-system, "SF Pro Text", system-ui, sans-serif; }}
.phone-top .time span {{ display: block; font-size: 1.61em; line-height: 1.26; font-weight: 600; letter-spacing: -.0253em; }}
.phone-top .cell {{ left: {em(866)}; top: {em(79.5)}; width: {em(58)}; height: {em(36.5)}; }}
.phone-top .wifi {{ left: {em(943.75)}; top: {em(78)}; width: {em(51.75)}; height: {em(38)}; }}
.phone-top .battery {{ left: {em(1011.75)}; top: {em(79.5)}; width: {em(80)}; height: {em(37.5)}; }}
.island {{ left: 50%; translate: -50% 0; background: #000; border-radius: 4.5em; overflow: hidden; {shape(1122, 270, 42)}; }}
@supports (corner-shape: superellipse(1.2)) {{ .island {{ border-radius: 5.6em / 4.5em; corner-shape: superellipse(1.2); }} }}
.island > * {{ position: absolute; }}
.island .large {{ left: 50%; top: 0; width: 37.4em; height: 9em; margin-left: -18.7em; transform-origin: 50% 0; }}
.island .large > * {{ position: absolute; }}
.island .large img {{ left: 3.15em; top: 2.62em; width: 3.8em; height: 3.8em; border-radius: .9em; }}
.island .large div {{ left: 8.77em; top: 3.72em; white-space: nowrap; font-family: -apple-system, "SF Pro Text", system-ui, sans-serif; }}
.island .large strong {{ display: block; color: #fff; font-size: 1.7em; font-weight: 500; line-height: 1.1935; letter-spacing: -.0253em; }}
.island .large div span {{ display: block; color: #57575a; font-size: 1.4em; line-height: 1.1935; letter-spacing: -.0107em; }}
.island .large .ring {{ left: 29.93em; top: 2.19em; width: 4.68em; height: 4.68em; }}
.island .mini {{ top: 50%; opacity: 0; }}
.island img.mini {{ left: .78em; width: 2.17em; height: 2.17em; margin-top: -1.085em; border-radius: .5em; transform-origin: -.73em 50%; }}
.island .ring.mini {{ right: .62em; width: 2.4em; height: 2.4em; margin-top: -1.2em; transform-origin: calc(100% + .67em) 50%; }}
.ring svg {{ position: absolute; inset: 0; width: 100%; height: 100%; display: block; }}
.ring circle, .ring path {{ fill: none; stroke: #fff; stroke-width: 4.8; stroke-linecap: round; stroke-linejoin: round; }}
.ring .track {{ stroke: #333; }}
.ring .run {{ stroke-dasharray: 25 100; transform: rotate(-90deg); transform-origin: center; }}
.ring.mini circle {{ stroke-width: 5.4; }}
.ring rect {{ fill: #fff; }}
.ring path {{ stroke-width: 3.5; }}
.ring.mini path {{ stroke-width: 3.7; }}
.ring .tick {{ opacity: 0; }}
@media (prefers-reduced-motion: no-preference) {{
  .phone-top .bar, .island, .island .large, .island .mini, .ring svg, .ring circle, .ring path {{ animation: {END:g}s linear infinite; }}
  .phone-top .time {{ animation-name: isl-time; }}
  .phone-top .cell {{ animation-name: isl-cell; }}
  .phone-top .wifi {{ animation-name: isl-wifi; }}
  .phone-top .battery {{ animation-name: isl-battery; }}
  .island {{ animation-name: isl-pill; }}
  .island .large {{ animation-name: isl-large; }}
  .island img.mini {{ animation-name: isl-left; }}
  .island .ring.mini {{ animation-name: isl-right; }}
  .ring .track {{ animation-name: isl-track; }}
  .ring .run {{ animation-name: isl-run; }}
  .large .ring .run {{ animation-name: isl-run, isl-thin; }}
  .mini .run {{ animation-name: isl-run, isl-thin-mini; }}
  .ring .stop {{ animation-name: isl-stop; }}
  .ring .tick {{ animation-name: isl-tick; }}
  .ring path {{ animation-name: isl-draw; }}
}}
""" + frames("isl-pill", pill) + frames("isl-large", large) + frames("isl-left", side(1)) + frames("isl-right", side(-1)) + "".join(frames("isl-" + n, item(n)) for n in MOVES) + frames("isl-track", track) + frames("isl-run", run(0)) + frames("isl-thin", thinner(4.8, 2.8)) + frames("isl-thin-mini", thinner(5.4, 3.85)) + frames("isl-stop", stop) + frames("isl-tick", tick) + frames("isl-draw", draw)

circles = '<svg viewBox="0 0 46.8 46.8"><circle class="track" cx="23.4" cy="23.4" r="{r}"/><circle class="run" cx="23.4" cy="23.4" r="{r}" pathLength="100"/></svg>'
HTML = f'''<div class="phone-top" role="img" aria-label="Kompresso compressing a video in the Dynamic Island: large at first, small while other apps are used, then a checkmark when it’s done"><div class="stage" aria-hidden="true">
<div class="apps"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="edge"></div>
<div class="bar time"><span>09:41</span></div>
<svg class="bar cell" viewBox="0 0 58 36.5" fill="currentColor"><rect y="24" width="9.6" height="12.5" rx="2.7"/><rect x="16" y="17" width="9.6" height="19.5" rx="2.7"/><rect x="32" y="8.500" width="9.6" height="28" rx="2.7"/><rect x="48" width="9.6" height="36.5" rx="2.7"/></svg>
<svg class="bar wifi" viewBox="0 0 51.75 38" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="7.5" d="M3.75 13A31.100 31.100 0 0 1 48 13M12.700 22A19.800 19.800 0 0 1 39.050 22"/><path stroke-width="4.200" fill="currentColor" d="M20.900 30.100Q25.900 27.600 30.900 30.100L25.900 35.300Z"/></svg>
<svg class="bar battery" viewBox="0 0 80 37.5" fill="currentColor"><rect width="71.5" height="37.5" rx="11.500"/><path d="M73.500 10.700c3.700 1.200 6.200 4.300 6.200 8.050s-2.500 6.850-6.200 8.050z"/></svg>
<div class="island"><div class="large"><img src="assets/icon-180.png" alt="" width="38" height="38"><div><strong>Kompresso</strong><span>Compressing video...</span></div><span class="ring">{circles.format(r=21)}<svg class="stop" viewBox="0 0 46.8 46.8"><rect x="15.3" y="15.3" width="16.2" height="16.2" rx="4.2"/></svg><svg class="tick" viewBox="0 0 46.8 46.8"><path pathLength="100" d="M14.07 24.4L19 30.050Q20.450 31.800 21.650 30L32 15.310"/></svg></span></div>
<img class="mini" src="assets/icon-64.png" alt="" width="22" height="22"><span class="ring mini">{circles.format(r=20.6)}<svg class="tick" viewBox="0 0 46.8 46.8"><path pathLength="100" d="M14.360 24.570L19.300 30Q20.750 31.700 21.950 29.900L32 15.500"/></svg></span></div>
</div></div>'''
