#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Travel guide sample: sixteen pages of one destination chapter.

A guide chapter has to do several jobs on the same spread: orient you, show
you where things are, tell you what an hour costs, and still read like
something written by a person. This sets all of that in one typographic
system.

The map is drawn, not fetched. A guide that pastes in a screenshot of someone
else's map is a guide that cannot be printed, and it never matches the book's
own palette or typefaces.

    python samples/travel.py
"""
import os, sys, json, subprocess, tempfile

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'img-travel')
OUT_DIR = os.path.join(os.path.dirname(HERE), 'public', 'samples')
os.makedirs(OUT_DIR, exist_ok=True)

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(EDGE):
    EDGE = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'

PAGE_W_IN, PAGE_H_IN = 6.0, 9.0
CREAM = (0.984, 0.976, 0.961)

TITLE = 'The Slow Guide To Porto'
SUB = 'Four Days On Foot, And What They Cost'
AUTHOR = 'Esme Warrender'
IMPRINT = 'Northbank Press'
CITY = 'London'
YEAR = '2026'
CHAPTER_NO = 'Three'
CHAPTER = 'Ribeira And The River'

CREDITS = json.load(open(os.path.join(IMG, 'CREDITS.json'), encoding='utf-8'))
CREDIT_BY = {c['stem']: c for c in CREDITS}


def img(stem):
    return 'file:///' + os.path.join(IMG, stem + '.jpg').replace('\\', '/')


PLATE_TITLES = {
    'bridge': 'Ponte Luis I And The Douro',
    'houses': 'Houses On The Ribeira Quay',
    'azulejo': 'Azulejo Facade, Capela das Almas',
    'lello': 'Livraria Lello, Exterior',
}


def credit_line(stem):
    c = CREDIT_BY[stem]
    return f"{PLATE_TITLES.get(stem, c['title'])} by {c['creator']}, {c['licence']}"


CONTENTS = [
    ('One', 'Before You Go', '9'),
    ('Two', 'Arriving, And The First Hour', '21'),
    ('Three', 'Ribeira And The River', '38'),
    ('Four', 'Uphill: Clerigos To Carmo', '66'),
    ('Five', 'Across The Water', '88'),
    ('Six', 'Four Days, Four Shapes', '104'),
]

INTRO = """Ribeira is the part of the city every photograph is taken of, which is usually a reason to go somewhere else. Not here. The quarter is small enough to cross in eleven minutes and steep enough that you will not, and almost everything that makes the city worth four days is inside it or visible from it.

What follows is the quarter on foot, in the order the light suits it. Mornings belong to the riverfront, when the cafes are putting chairs out and the tour boats are still tied up. Afternoons belong to the streets behind, which are shaded and almost empty while everyone else is on the water. The bridge is for the hour before sunset, and you should walk the top deck rather than the bottom one.

Prices in this chapter were checked in March and are given in euros. Where something is free, it says free rather than nothing.

One warning, since every other guide buries it. The quarter is beautiful and it is also a working neighbourhood of about two thousand people, most of whom are trying to get up the same staircase you are standing on taking a photograph of."""

GLANCE = [
    ('Time Needed', 'One full day, or two unhurried ones'),
    ('Best Hours', '08:00 to 11:00, then 16:00 onwards'),
    ('Walking', 'Roughly 4 km, almost all of it on a slope'),
    ('Budget', '€38 a person, including one sit-down meal'),
    ('Hardest Part', 'The climb from the quay to the upper deck'),
    ('Skip If', 'You have one day only and prefer the coast'),
]

ORIENT = """Think of the quarter as three shelves. The quay is the bottom shelf, flat and loud. The lanes behind it are the middle shelf, reached by stairs that are not signposted and do not appear shorter the second time. The cathedral terrace is the top shelf, and from it you can see everything you are about to walk through.

Every route in this chapter starts at the bottom and ends at the top, because the alternative is arriving at the viewpoint too tired to look at it."""

PINS = [
    ('1', 'Cais da Ribeira', 'The quay itself. Walk it before nine.'),
    ('2', 'Praca da Ribeira', 'The square behind, with the fountain.'),
    ('3', 'Ponte Luis I', 'Upper deck for the view, lower to cross.'),
    ('4', 'Se do Porto', 'The cathedral terrace, and the long view.'),
    ('5', 'Capela das Almas', 'Tiled end to end. Ten minutes, no more.'),
    ('6', 'Livraria Lello', 'Timed ticket, bought the night before.'),
]

DAY = [
    ('08:10', 'Coffee On The Quay',
     'Anywhere with chairs facing the water. The bill will be under three euros and nobody will hurry you.'),
    ('08:40', 'Walk East Along The Water',
     'As far as the last moored boat, then turn and come back. Twenty minutes, and it is the only time the quay is quiet.'),
    ('09:30', 'Up Into The Lanes',
     'Take any staircase heading away from the river. They all arrive somewhere useful, and the washing strung between the buildings is not staged.'),
    ('11:00', 'The Cathedral Terrace',
     'Free to stand on. The cloister is three euros and worth it for the tiled walls rather than the building.'),
    ('13:00', 'Lunch, Sitting Down',
     'Away from the water the same plate costs about forty per cent less. Twelve to sixteen euros with a glass of wine.'),
    ('15:30', 'The Tiled Chapel',
     'A short walk north. Stand across the street to see the whole facade at once, which is the point of it.'),
    ('17:40', 'The Bridge, Upper Deck',
     'Cross on foot. Trains share the deck and pass slowly, close, and without drama. Forty minutes return.'),
]

COSTS = [
    ('Coffee, standing', '€0.80'),
    ('Coffee, sitting outside', '€2.60'),
    ('Cathedral cloister', '€3.00'),
    ('Bookshop, timed ticket', '€8.00'),
    ('Lunch away from the water', '€12 to €16'),
    ('Lunch on the quay', '€19 to €26'),
    ('River crossing by boat', '€2.00'),
    ('A day of all of it', 'About €38'),
]

EAT = [
    ('On The Quay', '€19 to €26',
     'You are paying for the water, and everybody knows it. Worth doing once, at the end of a day rather than the start, and worth booking if you want a table at the front.'),
    ('One Street Back', '€12 to €16',
     'The same kitchens, frequently the same suppliers, forty per cent less. Look for a handwritten board rather than a printed menu in four languages.'),
    ('The Covered Market', '€6 to €9',
     'Lunch standing up, which is how most of the city eats it. Busiest between one and two, and better for that.'),
    ('A Bottle And A Bench', 'Under €8',
     'Entirely respectable here. Buy at any grocer, sit on the steps above the quay, and you will not be the only one.'),
]

AFTER = """The lodges across the water stop admitting at seven, which catches people out, because the bridge looks like a five-minute walk and is not. If you want to see one, go before the cathedral rather than after it.

Missing them is not a loss. The walk back across the upper deck at dusk is the better half of the evening, the quay lights come on from below, and the whole quarter rearranges itself into the version of it that ends up on postcards.

Dinner, if you have not eaten already, is the one meal where the quay is worth the premium. You are not paying for the food, you are paying for ninety minutes of the thing you came to look at, and ninety minutes is roughly what one of those tables buys you.

Last thing: the lanes are not lit to the standard the quay is. This is not a safety problem, it is a footing problem, and a phone torch for the final two minutes is worth more than any amount of local knowledge. The stairs down are the same stairs you came up, and they are noticeably steeper in the dark than they were at nine in the morning."""

PRACTICAL = [
    ('Shoes', 'The lanes are cobbled and polished smooth by a century of feet. Smooth soles are a genuinely bad idea in rain.'),
    ('Cash', 'Cards are taken nearly everywhere. Keep ten euros in coins for the small places that would rather you did not pay four euros by card.'),
    ('Heat', 'There is no shade on the quay between noon and three. The lanes behind it are ten degrees kinder and almost empty at that hour.'),
    ('Crowds', 'The quay fills from about half past ten and empties again after seven. Neither end of the day is busy, and the difference between them is roughly an hour of queueing.'),
    ('Steps', 'There is no step-free route between the quay and the cathedral terrace. The funicular is the alternative, costs four euros, and takes two minutes.'),
]


def typographic(html):
    """Curl the quotes in the prose, and only in the prose.

    Straight quotes are the single clearest giveaway that a page was never
    typeset. This runs on the markup after the style block, so the CSS keeps
    its own quoting, and it skips anything inside a tag so attributes survive.
    """
    import re
    RSQUO, LDQUO, RDQUO, LSQUO = "’", "“", "”", "‘"
    head, sep, body = html.partition("</style>")
    parts = re.split(r"(<[^>]*>)", body)
    for i in range(0, len(parts), 2):
        t = parts[i]
        t = re.sub(r"(?<=[A-Za-z0-9])'", RSQUO, t)
        t = re.sub(r'"(?=\S)', LDQUO, t)
        t = t.replace('"', RDQUO)
        t = t.replace("'", LSQUO)
        parts[i] = t
    return head + sep + "".join(parts)


def paras(t):
    return '\n'.join(f'<p>{p.strip()}</p>' for p in t.strip().split('\n\n'))


# ---------------------------------------------------------------------------
# The map. Drawn by hand in SVG so it carries the book's own palette and
# typefaces, prints at any size, and needs no attribution to a tile provider.
# ---------------------------------------------------------------------------
def map_svg():
    """A drawn map of the quarter.

    The first version put the quay pins in the river, because the water was
    filled to a curve the pins were placed past, and drew the bridge as an
    arch under the blocks, which made it read as a spider. The land, the quay
    strip and the water are now three explicit bands, every pin is placed in
    the band it belongs to, and the bridge crosses water only.
    """
    W, H = 520, 580
    INK, LINE = '#3b342a', '#cfc4ae'
    BANK, QUAY = 436, 462          # land ends, quay strip ends, water begins
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">']

    # land, quay, water as three bands, so nothing can sit in the wrong one
    out.append(f'<rect x="0" y="0" width="{W}" height="{BANK}" fill="#f6f1e6"/>')
    out.append(f'<rect x="0" y="{BANK}" width="{W}" height="{QUAY - BANK}" fill="#e8dcc4"/>')
    out.append(f'<rect x="0" y="{QUAY}" width="{W}" height="{H - QUAY}" fill="#dde7e4"/>')
    out.append(f'<line x1="0" y1="{BANK}" x2="{W}" y2="{BANK}" stroke="{LINE}" stroke-width="1"/>')
    out.append(f'<line x1="0" y1="{QUAY}" x2="{W}" y2="{QUAY}" stroke="#b4c5be" stroke-width="1.2"/>')
    out.append(f'<text x="352" y="{QUAY - 8}" class="mk">CAIS DA RIBEIRA</text>')
    out.append(f'<text x="384" y="{QUAY + 74}" class="mw">RIO DOURO</text>')

    # streets first, so the blocks sit between them
    for y in (170, 258, 348):
        out.append(f'<path d="M 0 {y} Q 260 {y - 16}, {W} {y}" fill="none" '
                   f'stroke="#e3d9c6" stroke-width="7"/>')
    for x in (150, 300, 420):
        out.append(f'<path d="M {x} {BANK} L {x - 14} 30" fill="none" '
                   f'stroke="#e3d9c6" stroke-width="6"/>')

    blocks = [(28, 372, 96, 52), (140, 372, 132, 52), (288, 372, 104, 52), (408, 372, 86, 52),
              (28, 282, 96, 52), (140, 282, 132, 52), (288, 282, 104, 52), (408, 282, 86, 52),
              (34, 194, 92, 52), (146, 194, 126, 52), (292, 194, 100, 52), (410, 194, 82, 52),
              (40, 104, 88, 54), (152, 104, 120, 54), (296, 104, 96, 54), (412, 104, 78, 54),
              (46, 38, 84, 48), (158, 38, 112, 48), (300, 38, 92, 48)]
    import random
    random.seed(7)
    for x, y, w, h in blocks:
        dx, dy = random.uniform(-3, 3), random.uniform(-2.5, 2.5)
        dw, dh = random.uniform(-7, 5), random.uniform(-4, 3)
        out.append(f'<rect x="{x + dx:.1f}" y="{y + dy:.1f}" width="{w + dw:.1f}" '
                   f'height="{h + dh:.1f}" rx="1.5" fill="#ece4d2" '
                   f'stroke="{LINE}" stroke-width=".9"/>')

    # the bridge: over water only, two decks and one arch beneath
    bx = 318
    out.append(f'<line x1="{bx}" y1="{QUAY - 2}" x2="{bx}" y2="{H}" stroke="#8a6508" stroke-width="3"/>')
    out.append(f'<path d="M {bx - 52} {H - 24} Q {bx} {QUAY + 14}, {bx + 52} {H - 24}" '
               f'fill="none" stroke="#b08c2a" stroke-width="1.4"/>')
    out.append(f'<text x="{bx - 94}" y="{QUAY + 26}" class="mk">PONTE LUIS I</text>')

    # pins, each in the band it belongs to
    pins = [(72, 449), (196, 449), (bx, 492), (330, 330), (452, 232), (214, 130)]

    # route: quay, along the quay, onto the bridge, then up through the streets
    out.append(f'<path d="M 72 449 L 196 449 L {bx} 449 L {bx} 492 M {bx} 449 '
               f'L 330 400 L 330 330 L 392 300 L 452 232 L 452 160 L 300 140 L 214 130" '
               f'fill="none" stroke="#c9a227" stroke-width="2" stroke-dasharray="5 4" '
               f'stroke-linecap="round" stroke-linejoin="round"/>')

    for i, (x, y) in enumerate(pins, start=1):
        out.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#c9a227" stroke="#fffdf7" stroke-width="1.4"/>')
        out.append(f'<text x="{x}" y="{y + 3.5}" class="mp">{i}</text>')

    # scale and north, on a cleared patch so they never sit over the water
    out.append(f'<rect x="10" y="{H - 40}" width="166" height="30" fill="#fffdf7" opacity=".92"/>')
    out.append(f'<text x="20" y="{H - 19}" class="mk">0</text>')
    out.append(f'<line x1="30" y1="{H - 23}" x2="130" y2="{H - 23}" stroke="{INK}" stroke-width="1.1"/>')
    out.append(f'<line x1="30" y1="{H - 27}" x2="30" y2="{H - 19}" stroke="{INK}" stroke-width="1.1"/>')
    out.append(f'<line x1="130" y1="{H - 27}" x2="130" y2="{H - 19}" stroke="{INK}" stroke-width="1.1"/>')
    out.append(f'<text x="136" y="{H - 19}" class="mk">300 M</text>')

    out.append('<path d="M 492 32 L 492 8 M 492 8 L 487 16 M 492 8 L 497 16" '
               'stroke="#3b342a" stroke-width="1.2" fill="none"/>')
    out.append('<text x="492" y="44" class="mk" text-anchor="middle">N</text>')

    out.append('</svg>')
    return chr(10).join(out)


HTML = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Archivo:wght@400;500;600;700&display=swap">
<style>
  @page {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0.78in 0.66in 0.66in 0.72in; }}
  /* A plate gets its own page box with no margin: the only way an image
     reaches the trim edge in Chrome's print path. */
  @page plate {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0; }}

  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; padding: 0; }}
  body {{
    font-family: 'Source Serif 4', Georgia, serif;
    color: #211d18; font-size: 9.6pt; line-height: 1.5;
    -webkit-font-smoothing: antialiased;
  }}
  p {{ margin: 0; }}
  p + p {{ margin-top: 6.5pt; }}

  .sheet {{ height: calc({PAGE_H_IN}in - 1.44in); break-after: page;
            display: flex; flex-direction: column; }}
  .mid {{ justify-content: center; text-align: center; }}
  .end {{ justify-content: flex-end; }}
  section {{ break-after: page; }}

  .bleed {{
    page: plate; break-after: page; position: relative;
    width: {PAGE_W_IN}in; height: {PAGE_H_IN}in; overflow: hidden;
  }}
  .bleed img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .bleed .veil {{
    position: absolute; inset: 0;
    background: linear-gradient(to bottom, rgba(16,13,9,.10) 0%, rgba(16,13,9,.16) 40%, rgba(16,13,9,.88) 100%);
  }}
  .bleed .cap {{ position: absolute; left: 0.72in; right: 0.72in; bottom: 0.7in; color: #fbf7f0; }}
  .bleed .cno {{
    font-family: 'Archivo', sans-serif; font-size: 7.2pt; font-weight: 700;
    letter-spacing: .34em; text-transform: uppercase; color: #e8c86a;
  }}
  .bleed h1 {{
    font-family: 'Playfair Display', serif; font-weight: 600; font-size: 27pt;
    line-height: 1.06; margin: 8pt 0 0; letter-spacing: -.01em;
  }}
  .bleed .sub {{
    font-family: 'Source Serif 4', serif; font-style: italic; font-size: 10.4pt;
    margin-top: 7pt; color: #ede4d5; max-width: 22em;
  }}

  /* front matter */
  .ht {{ font-family: 'Playfair Display', serif; font-size: 11pt; letter-spacing: .1em;
         text-transform: uppercase; color: #6f6557; }}
  .tp {{ justify-content: space-between; text-align: center; padding-top: .8in; }}
  .tp h1 {{ font-family: 'Playfair Display', serif; font-weight: 700; font-size: 29pt;
            line-height: 1.04; margin: 0; letter-spacing: -.02em; }}
  .tp .sub {{ font-family: 'Archivo', sans-serif; font-size: 7pt; font-weight: 600;
              letter-spacing: .2em; text-transform: uppercase; color: #8d8275; margin-top: 13pt; }}
  .tp .by {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 13pt;
             margin-bottom: 24pt; }}
  .tp .imp {{ font-family: 'Archivo', sans-serif; font-size: 7pt; font-weight: 700;
              letter-spacing: .26em; text-transform: uppercase; line-height: 2; }}
  .tp .imp span {{ font-weight: 500; color: #9a9083; }}
  .rule {{ width: 38pt; height: 1px; background: #c9a227; margin: 15pt auto; }}
  .fine {{ font-size: 7pt; line-height: 1.7; color: #6f6557; }}
  .fine + .fine {{ margin-top: 7pt; }}

  h2.part {{
    font-family: 'Archivo', sans-serif; font-size: 7.6pt; font-weight: 700;
    letter-spacing: .26em; text-transform: uppercase; color: #8a6508; margin: 0 0 20pt;
  }}
  .toc {{ list-style: none; margin: 0; padding: 0; }}
  .toc li {{ display: flex; align-items: baseline; gap: 9pt; padding: 10pt 0;
             border-bottom: 1px solid #e7dfd0; }}
  .toc .n {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 9.4pt;
             color: #a9873a; min-width: 38pt; }}
  .toc .t {{ font-family: 'Playfair Display', serif; font-size: 12pt; flex: 1; }}
  .toc .p {{ font-family: 'Archivo', sans-serif; font-size: 8pt; color: #9a9083; }}
  .toc li.here .t {{ color: #8a6508; }}

  h2.sh {{
    font-family: 'Playfair Display', serif; font-size: 16pt; font-weight: 600;
    margin: 0 0 10pt; line-height: 1.14; letter-spacing: -.01em;
  }}
  h3.ssh {{
    font-family: 'Archivo', sans-serif; font-size: 7.4pt; font-weight: 700;
    letter-spacing: .2em; text-transform: uppercase; color: #8a6508; margin: 0 0 9pt;
  }}
  .lede {{ font-family: 'Playfair Display', serif; font-style: italic;
           font-size: 11pt; line-height: 1.45; color: #4a4136; margin-bottom: 12pt; }}
  .intro p:first-child::first-letter {{
    float: left; font-family: 'Playfair Display', serif; font-size: 31pt;
    line-height: .78; padding: 2pt 6pt 0 0; color: #8a6508;
  }}

  /* at a glance */
  .glance {{ border-top: 1.5px solid #c9a227; border-bottom: 1px solid #e0d7c6;
             padding: 10pt 0 2pt; margin: 0 0 16pt; }}
  .glance dl {{ margin: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 0 18pt; }}
  .glance div {{ padding-bottom: 9pt; }}
  .glance dt {{ font-family: 'Archivo', sans-serif; font-size: 6.4pt; font-weight: 700;
                letter-spacing: .18em; text-transform: uppercase; color: #9a9083; }}
  .glance dd {{ margin: 2pt 0 0; font-size: 9pt; line-height: 1.38; }}

  /* map */
  .mapwrap {{ margin: 0; }}
  .mapwrap svg {{ width: 100%; height: auto; display: block; }}
  .mw {{ font-family: 'Archivo', sans-serif; font-size: 9px; font-weight: 600;
         letter-spacing: .22em; fill: #8fa49c; }}
  .mp {{ font-family: 'Archivo', sans-serif; font-size: 9.5px; font-weight: 700;
         fill: #fffdf7; text-anchor: middle; }}
  .mk {{ font-family: 'Archivo', sans-serif; font-size: 7.5px; font-weight: 600;
         letter-spacing: .12em; fill: #6f6557; }}
  .key {{ list-style: none; margin: 13pt 0 0; padding: 0;
          display: grid; grid-template-columns: 1fr 1fr; gap: 7pt 16pt; }}
  .key li {{ display: flex; gap: 7pt; align-items: baseline; font-size: 8.4pt; line-height: 1.34; }}
  .key b {{
    font-family: 'Archivo', sans-serif; font-size: 7pt; font-weight: 700; color: #fffdf7;
    background: #c9a227; width: 13pt; height: 13pt; border-radius: 50%;
    display: inline-flex; align-items: center; justify-content: center; flex: none;
  }}
  .key i {{ font-style: normal; display: block; color: #6f6557; font-size: 7.8pt; }}
  .key strong {{ font-weight: 600; }}

  /* itinerary */
  .day {{ list-style: none; margin: 0; padding: 0; }}
  .day li {{ display: grid; grid-template-columns: 44pt 1fr; gap: 12pt;
             padding: 9pt 0; border-top: 1px solid #e7dfd0; break-inside: avoid; }}
  .day li:last-child {{ border-bottom: 1px solid #e7dfd0; }}
  .day time {{ font-family: 'Archivo', sans-serif; font-size: 8pt; font-weight: 700;
               color: #8a6508; font-variant-numeric: tabular-nums; padding-top: 1pt; }}
  .day h4 {{ font-family: 'Playfair Display', serif; font-size: 11pt; font-weight: 600; margin: 0 0 2pt; }}
  .day p {{ font-size: 8.8pt; line-height: 1.44; color: #4a4136; }}

  /* costs */
  .costs {{ width: 100%; border-collapse: collapse; margin-top: 4pt; }}
  .costs td {{ padding: 6.5pt 0; border-bottom: 1px solid #ece4d6; font-size: 9pt; }}
  .costs td:last-child {{ text-align: right; font-weight: 600;
                          font-variant-numeric: tabular-nums lining-nums; white-space: nowrap; }}
  .costs tr:last-child td {{ border-bottom: 0; border-top: 1.2px solid #c9a227;
                             padding-top: 8pt; color: #8a6508; }}

  .eat {{ list-style: none; margin: 0; padding: 0; }}
  .eat li {{ padding: 10pt 0; border-top: 1px solid #e7dfd0; break-inside: avoid; }}
  .eat li:last-child {{ border-bottom: 1px solid #e7dfd0; }}
  .eat__h {{ display: flex; align-items: baseline; justify-content: space-between; gap: 10pt; }}
  .eat h4 {{ font-family: 'Playfair Display', serif; font-size: 11.5pt; font-weight: 600; margin: 0; }}
  .eat__h span {{
    font-family: 'Archivo', sans-serif; font-size: 7.6pt; font-weight: 700;
    color: #8a6508; white-space: nowrap;
    font-variant-numeric: tabular-nums lining-nums;
  }}
  .eat p {{ margin-top: 3pt; font-size: 8.8pt; line-height: 1.46; color: #4a4136; }}

  /* practical */
  .prac {{ list-style: none; margin: 0; padding: 0; }}
  .prac li {{ padding: 9pt 0; border-top: 1px solid #e7dfd0; break-inside: avoid; }}
  .prac li:last-child {{ border-bottom: 1px solid #e7dfd0; }}
  .prac h4 {{ font-family: 'Archivo', sans-serif; font-size: 7.4pt; font-weight: 700;
              letter-spacing: .18em; text-transform: uppercase; color: #8a6508; margin: 0 0 3pt; }}
  .prac p {{ font-size: 8.8pt; line-height: 1.46; color: #4a4136; }}

  .tip {{
    margin-top: 14pt; padding: 10pt 12pt; background: #f4efe4; border-left: 2px solid #c9a227;
    font-size: 8.8pt; line-height: 1.48; color: #4a4136; break-inside: avoid;
  }}
  .tip b {{
    font-family: 'Archivo', sans-serif; font-size: 6.4pt; font-weight: 700;
    letter-spacing: .2em; text-transform: uppercase; color: #8a6508;
    display: block; margin-bottom: 4pt;
  }}

  figure {{ margin: 14pt 0 0; break-inside: avoid; }}
  figure img {{ width: 100%; height: 2.3in; object-fit: cover; display: block; }}
  figcaption {{ font-family: 'Archivo', sans-serif; font-size: 6.6pt; color: #8d8275;
                margin-top: 5pt; line-height: 1.5; }}

  .cred h2 {{ font-family: 'Playfair Display', serif; font-size: 14pt; font-weight: 600; margin: 0 0 4pt; }}
  .cred .sub {{ font-size: 8.2pt; color: #6f6557; margin-bottom: 13pt; }}
  .cred ul {{ list-style: none; margin: 0; padding: 0; }}
  .cred li {{ font-size: 7.8pt; line-height: 1.55; padding: 6pt 0;
              border-top: 1px solid #ece4d6; color: #4a4136; }}
  .cred li span {{ font-family: 'Archivo', sans-serif; font-size: 6.3pt; font-weight: 700;
                   letter-spacing: .16em; text-transform: uppercase; color: #9a9083; display: block; }}
</style></head><body>

<section class="sheet mid"><p class="ht">{TITLE}</p></section>
<section class="sheet"></section>

<section class="sheet tp">
  <div><h1>{TITLE}</h1><div class="rule"></div><p class="sub">{SUB}</p></div>
  <div><p class="by">{AUTHOR}</p><p class="imp">{IMPRINT}<br><span>{CITY}</span></p></div>
</section>

<section class="sheet end">
  <p class="fine">First published by {IMPRINT}, {CITY}, {YEAR}</p>
  <p class="fine">Copyright &#169; {YEAR} by {AUTHOR}. The moral right of the
  author has been asserted. All rights reserved.</p>
  <p class="fine">Prices, opening hours and transport details were checked before
  publication and will change. Nothing in this book is a recommendation to
  travel against official advice.</p>
  <p class="fine">Photographs are reproduced under Creative Commons licences and
  are credited in full on page 16. Maps drawn for this edition.</p>
  <p class="fine">Set in Playfair Display, Source Serif 4 and Archivo.<br>
  6 &#215; 9 inches.</p>
</section>

<section>
  <h2 class="part">Contents</h2>
  <ul class="toc">
    {''.join(f'<li class="{"here" if t == CHAPTER else ""}"><span class="n">{n}</span>'
             f'<span class="t">{t}</span><span class="p">{p}</span></li>'
             for n, t, p in CONTENTS)}
  </ul>
</section>

<div class="bleed">
  <img src="{img('bridge')}" alt="">
  <div class="veil"></div>
  <div class="cap">
    <p class="cno">Chapter {CHAPTER_NO}</p>
    <h1>{CHAPTER}</h1>
    <p class="sub">The quay, the lanes behind it, and the only bridge worth
    crossing on foot.</p>
  </div>
</div>

<section class="intro">
  {paras(INTRO)}
  <figure>
    <img src="{img('houses')}" alt="" style="height:2.85in">
    <figcaption>The quay from the water. Every building on it is narrow because
    it was taxed on its frontage.</figcaption>
  </figure>
</section>

<section>
  <h2 class="sh">At A Glance</h2>
  <div class="glance">
    <dl>{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in GLANCE)}</dl>
  </div>
  <h3 class="ssh">Getting Your Bearings</h3>
  {paras(ORIENT)}
  <div class="tip"><b>One Thing First</b>Buy the bookshop ticket the night
  before. It is the only thing in the quarter that regularly sells out, and the
  queue without one runs to an hour in the middle of the day.</div>
</section>

<section>
  <h2 class="sh">The Quarter On Foot</h2>
  <div class="mapwrap">{map_svg()}</div>
  <ul class="key">
    {''.join(f'<li><b>{n}</b><span><strong>{t}</strong><i>{d}</i></span></li>'
             for n, t, d in PINS)}
  </ul>
</section>

<section>
  <h2 class="sh">One Day, In Order</h2>
  <p class="lede">The times are not a schedule. They are the hours each of these
  is best at, which is a different thing and the reason the walk is shaped
  this way.</p>
  <ul class="day">
    {''.join(f'<li><time>{t}</time><div><h4>{h}</h4><p>{b}</p></div></li>'
             for t, h, b in DAY)}
  </ul>
</section>

<div class="bleed">
  <img src="{img('azulejo')}" alt="">
  <div class="veil" style="background:linear-gradient(to bottom,rgba(16,13,9,.04) 40%,rgba(16,13,9,.90))"></div>
  <div class="cap"><h1 style="font-size:17pt;max-width:15em">Twenty thousand tiles,
    and no entry charge.</h1></div>
</div>

<section>
  <h2 class="sh">Where To Eat</h2>
  <p class="lede">Four price brackets, all of them within six minutes of each
  other. The difference between the top and the bottom is almost entirely the
  view.</p>
  <ul class="eat">
    {''.join(f'<li><div class="eat__h"><h4>{t}</h4><span>{c}</span></div><p>{b}</p></li>'
             for t, c, b in EAT)}
  </ul>
  <div class="tip"><b>Worth Knowing</b>Lunch is the serious meal here and is
  priced accordingly: the same dish at eight in the evening is routinely a
  third more than it was at one in the afternoon.</div>
</section>

<section>
  <h2 class="sh">What A Day Costs</h2>
  <p class="lede">Checked in March, in euros, per person. The gap between the
  first two lines is the whole economics of the quarter.</p>
  <table class="costs">
    {''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in COSTS)}
  </table>
  <p style="margin-top:14pt">Three of those eight lines are optional and one of
  them, the boat, is the best two euros in the chapter. Strip the day back to
  coffee, the cathedral terrace and a lunch one street back and it comes in
  under twenty, without feeling like a day spent avoiding things.</p>
  <p>What moves the number is almost never the sights. It is how many times you
  sit down within sight of the water, which is a decision you make eight or
  nine times without noticing.</p>
  <div class="tip"><b>The Only Real Trap</b>A table with a view, a menu with
  photographs on it and a waiter outside holding it. Any two of those three is
  a bad sign. All three and you are about to pay twenty-six euros for a plate
  that costs twelve ninety a hundred metres uphill.</div>
</section>

<section>
  <h2 class="sh">After Dark</h2>
  {paras(AFTER)}
</section>

<section>
  <h2 class="sh">Practical Notes</h2>
  <ul class="prac">
    {''.join(f'<li><h4>{t}</h4><p>{b}</p></li>' for t, b in PRACTICAL)}
  </ul>
  <figure>
    <img src="{img('lello')}" alt="" style="height:2.25in">
    <figcaption>The bookshop from outside, which is free, and the half of it
    most people photograph anyway.</figcaption>
  </figure>
</section>

<section class="cred">
  <h2>Picture Credits</h2>
  <p class="sub">Photographs are reproduced under Creative Commons licences.
  Licence terms are available at creativecommons.org. Maps were drawn for this
  edition and are the publisher's own.</p>
  <ul>
    <li><span>Chapter Opener</span>{credit_line('bridge')}</li>
    <li><span>The Quay</span>{credit_line('houses')}</li>
    <li><span>Tiled Facade</span>{credit_line('azulejo')}</li>
    <li><span>Bookshop Exterior</span>{credit_line('lello')}</li>
  </ul>
</section>

</body></html>
"""


def build():
    hp = os.path.join(tempfile.gettempdir(), 'mdw-sample-travel.html')
    open(hp, 'w', encoding='utf-8').write(typographic(HTML))
    raw = os.path.join(tempfile.gettempdir(), 'mdw-sample-travel-raw.pdf')
    subprocess.run([
        EDGE, '--headless=old', '--disable-gpu', '--no-sandbox', '--no-pdf-header-footer',
        f'--user-data-dir={os.path.join(tempfile.gettempdir(), "mdw-edge-pdf")}',
        '--virtual-time-budget=30000',
        f'--print-to-pdf={raw}', f'file:///{hp.replace(chr(92), "/")}'
    ], check=False, capture_output=True, timeout=240)

    if not os.path.exists(raw):
        print('FAILED: no PDF')
        return

    doc = pymupdf.open(raw)
    for page in doc:
        page.draw_rect(page.rect, color=None, fill=CREAM, overlay=False)

    GREY, RULE = (0.52, 0.48, 0.42), (0.80, 0.76, 0.68)
    plates = set()
    for i, page in enumerate(doc):
        for b in page.get_image_info():
            if b['bbox'][2] - b['bbox'][0] > page.rect.width * .95:
                plates.add(i + 1)
                break

    for i, page in enumerate(doc):
        n = i + 1
        if n < 7 or n in plates:
            continue
        r = page.rect
        page.insert_text((r.width / 2 - 6, r.height - 34), str(n),
                         fontname='tiro', fontsize=8, color=GREY)
        verso = n % 2 == 0
        head = ' '.join((TITLE if verso else CHAPTER).upper())
        page.insert_text((50, 42), head, fontname='helv', fontsize=5.6, color=GREY)
        page.draw_line(pymupdf.Point(50, 50), pymupdf.Point(r.width - 48, 50),
                       color=RULE, width=0.5)

    doc.set_toc([[1, TITLE, 3], [1, 'Contents', 5],
                 [1, f'{CHAPTER_NO}. {CHAPTER}', 6],
                 [2, 'At A Glance', 8], [2, 'The Quarter On Foot', 9],
                 [2, 'One Day, In Order', 10],
                 [2, 'Where To Eat', 12],
                 [2, 'What A Day Costs', 13], [2, 'After Dark', 14],
                 [2, 'Practical Notes', 15], [2, 'Picture Credits', 16]])
    doc.set_metadata({'title': TITLE, 'author': AUTHOR, 'subject': SUB,
                      'keywords': 'travel guide, city guide, walking'})

    out = os.path.join(OUT_DIR, 'travel-guide-chapter.pdf')
    doc.save(out, garbage=4, deflate=True)
    doc.close()
    print(f'{out}  {len(pymupdf.open(out))} pages  {os.path.getsize(out) / 1024:.0f} KB')


if __name__ == '__main__':
    build()
