#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Memoir sample: the opening eight pages of a first chapter.

A memoir is the hardest of the four to set, because almost nothing on the
page is structural. There are no boxes, no tables, no numbered steps to hang
a layout on: there is a column of prose, and the pacing has to come from the
typography itself. So this sample is about four decisions and nothing else:
where the chapter starts on the page, how the first paragraph is marked, how
a passage of time is shown, and where the single photograph goes.

The plate carries no faces. A fabricated memoir has no business presenting a
real, identifiable person as somebody's mother.

    python samples/memoir.py
"""
import os, sys, json, subprocess, tempfile

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'img-memoir')
OUT_DIR = os.path.join(os.path.dirname(HERE), 'public', 'samples')
os.makedirs(OUT_DIR, exist_ok=True)

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(EDGE):
    EDGE = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'

PAGE_W_IN, PAGE_H_IN = 5.5, 8.5
CREAM = (0.984, 0.976, 0.961)

TITLE = 'Everything We Did Not Say'
SUB = 'A Memoir'
AUTHOR = 'Nell Abercrombie'
IMPRINT = 'Northbank Press'
CITY = 'London'
YEAR = '2026'
CHAPTER_NO = 'One'
CHAPTER = 'The House With The Wrong Windows'

CREDITS = json.load(open(os.path.join(IMG, 'CREDITS.json'), encoding='utf-8'))
CREDIT_BY = {c['stem']: c for c in CREDITS}
PLATE_TITLES = {'fog': 'Trees In Fog'}


def img(stem):
    return 'file:///' + os.path.join(IMG, stem + '.jpg').replace('\\', '/')


def credit_line(stem):
    c = CREDIT_BY[stem]
    return f"{PLATE_TITLES.get(stem, c['title'])} by {c['creator']}, {c['licence']}"


EPIGRAPH = ('A house is not a thing you leave. It is a thing that keeps '
            'happening to you, at intervals, for the rest of your life.')
EPIGRAPH_BY = 'Overheard, and never attributed'

# -- part one: the opening, before the first break ---------------------------
OPEN_1 = """We moved into the house in the second week of October, and by the end of that month my mother had stopped calling it the new house and started calling it the house, which was how we knew she had decided to be unhappy in it."""

OPEN = """It was not a bad house. I want to be fair to it, because for a long time I was not. It had a slate roof that held, a stove that drew properly once you learned its moods, and a garden that had been somebody's project and was now a long argument with brambles. What it had, and what my mother could never forgive it for, were the wrong windows.

The previous owners had replaced them all in the same year, every one, with white frames that did not open the way the old ones had. They were perfectly good windows. They sealed, they did not rattle, and in January that mattered more than my mother was ever willing to admit. But they sat in the stone like a thing that had been posted through a letterbox, and she could not look at the front of the house without seeing them.

"They've put the wrong eyes in it," she said, the first week, standing at the end of the drive with a box of saucepans still in her arms.

My father said the house was warm. He said it in the tone he used for ending conversations, which was not unkind and was not quite patient either, and it worked, in the way that it always worked: she did not reply and she did not stop thinking it. That was the arrangement they had. He would say a true thing that was not the thing being discussed, and she would let him, and the thing being discussed would go and wait somewhere until it could be raised again in eleven years.

I unpacked my own boxes, because I had asked to, and then sat on the floor of a room that was a third larger than my old one and understood, in the wordless way children understand things, that I was expected to be pleased. I was pleased. That was the difficulty of it. I liked the house immediately and I knew better than to say so at dinner, and I have wondered since whether that was the first properly adult calculation I ever made.

For the first fortnight the hall smelled of other people. Not unpleasantly: a cupboard smell, paper and old coats, the particular staleness a building acquires when it has been shut up between owners. My mother washed every surface in it twice. The smell went in the third week and I remember minding, which I did not mention either."""

# -- part two: after the first ornament --------------------------------------
MID = """What I remember of that first winter is mostly weather, which is what you remember when you are nine and nothing else has happened yet.

The field behind the house filled with fog three or four mornings a week, and it filled from the bottom up, so that for about twenty minutes the trees along the far hedge stood with their trunks gone and only their heads showing. I used to watch it from the landing window, which was one of the wrong windows, and it never occurred to me to tell anybody, because at nine you have not yet learned that other people are not also watching.

My father left at ten past seven. The car made a particular sound on the gravel going out, two notes, like somebody clearing their throat, and after it my mother would go back to bed for an hour. I know this now. I did not know it then, and when I worked it out, years later, sitting in a different kitchen with a cup of tea going cold in front of me, it rearranged the whole of that winter in about four seconds.

There is a version of this story where that is the tragedy, and I have heard myself tell it that way, usually late, usually to somebody I was trying to be interesting for. It is not quite true. She was not sad every morning. She was sad on some of them, and on the others she was simply tired, and the reason I cannot tell which is which is that I was nine and in the next room and had no idea anything was happening at all.

What I can tell you is that she never once came downstairs without having done her hair."""

# -- part three: after the plate ---------------------------------------------
END = """The second spring, my father cut back the brambles. He did it over a single weekend, which was not how anybody else would have done it, and by the Sunday evening his forearms were a mess and the garden had a shape.

Underneath, at the far end, there was a wall nobody had known about. Not a ruin, nothing romantic. A low wall, two feet of it, the remains of something that had stood there before the house and been made use of afterwards. My mother came out to look at it in her gardening coat, and the two of them stood there for a while not saying anything, and then she said it was probably a pigsty, and he said it probably was.

That was the whole conversation. I was eleven by then and had started to notice conversations, and I remember thinking, with the enormous condescension available to an eleven-year-old, that they had nothing to say to one another.

It took me until my thirties to understand what I had actually watched. Two people who had moved into a house they could not fully afford, in a part of the country neither of them was from, after something had happened that nobody was going to explain to me, standing together in the cold looking at the first thing that had gone right. Neither of them needed it said. That is not the absence of a conversation. That is the whole of one, and it had taken a year and a half and a weekend of brambles to arrive at it.

I have the photograph from that spring somewhere. The wall is in it, and the edge of the house, and the windows."""

PLATE_CAP = """The field behind the house, most mornings of that first winter. It filled from the bottom up."""


def typographic(html):
    """Curl the quotes in the prose, and only in the prose.

    Straight quotes are the single clearest giveaway that a page was never
    typeset. This runs on the markup after the style block, so CSS keeps its
    own quoting, and it skips anything inside a tag so attributes survive.
    """
    import re
    RSQUO, LDQUO, RDQUO, LSQUO = "’", "“", "”", "‘"
    head, sep, body = html.partition('</style>')
    parts = re.split(r'(<[^>]*>)', body)
    for i in range(0, len(parts), 2):
        t = parts[i]
        t = re.sub(r"(?<=[A-Za-z0-9])'", RSQUO, t)
        t = re.sub(r'"(?=[^ ])', LDQUO, t)
        t = t.replace('"', RDQUO)
        t = t.replace("'", LSQUO)
        parts[i] = t
    return head + sep + ''.join(parts)


def paras(t):
    return '\n'.join(f'<p>{p.strip()}</p>' for p in t.strip().split('\n\n'))


# Drawn in CSS rather than set as a character. A fleuron depends on a glyph
# the font may not have, and Playfair does not: it fell back to a blob.
ORNAMENT = '<div class="orn"><i></i></div>'

HTML = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Archivo:wght@500;600;700&display=swap">
<style>
  @page {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0.82in 0.62in 0.7in 0.68in; }}
  @page plate {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0; }}

  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; padding: 0; }}
  body {{
    font-family: 'Source Serif 4', Georgia, serif;
    color: #211d18; font-size: 10.1pt; line-height: 1.58;
    text-align: justify; hyphens: auto;
    -webkit-font-smoothing: antialiased;
  }}

  /* A memoir is a column of prose, so the indent does the work the blank line
     does on screen. First paragraph after any break is never indented. */
  p {{ margin: 0; text-indent: 1.1em; }}
  p.flush, .open p:first-of-type, .after p:first-of-type {{ text-indent: 0; }}

  .sheet {{ height: calc({PAGE_H_IN}in - 1.52in); break-after: page;
            display: flex; flex-direction: column; }}
  .mid {{ justify-content: center; text-align: center; }}
  .end {{ justify-content: flex-end; }}
  section {{ break-after: page; }}
  .sheet p, .mid p, .end p {{ text-indent: 0; }}

  .ht {{ font-family: 'Playfair Display', serif; font-size: 10.5pt;
         letter-spacing: .12em; text-transform: uppercase; color: #6f6557; }}
  .tp {{ justify-content: space-between; text-align: center; padding-top: .7in; }}
  .tp h1 {{ font-family: 'Playfair Display', serif; font-weight: 700; font-size: 26pt;
            line-height: 1.06; margin: 0; letter-spacing: -.02em; }}
  .tp .sub {{ font-family: 'Archivo', sans-serif; font-size: 6.8pt; font-weight: 600;
              letter-spacing: .26em; text-transform: uppercase; color: #8d8275; margin-top: 12pt; }}
  .tp .by {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 12.5pt;
             margin-bottom: 22pt; }}
  .tp .imp {{ font-family: 'Archivo', sans-serif; font-size: 6.8pt; font-weight: 700;
              letter-spacing: .26em; text-transform: uppercase; line-height: 2; }}
  .tp .imp span {{ font-weight: 500; color: #9a9083; }}
  .rule {{ width: 34pt; height: 1px; background: #c9a227; margin: 14pt auto; }}
  .fine {{ font-size: 6.9pt; line-height: 1.72; color: #6f6557; text-align: left; }}
  .fine + .fine {{ margin-top: 7pt; }}

  .epi {{ justify-content: center; }}
  .epi blockquote {{
    margin: 0 auto; max-width: 20em;
    font-family: 'Playfair Display', serif; font-style: italic;
    font-size: 11.6pt; line-height: 1.52; color: #3b342a; text-align: left;
  }}
  .epi cite {{
    display: block; margin-top: 11pt; font-family: 'Archivo', sans-serif;
    font-style: normal; font-size: 6.8pt; font-weight: 600; letter-spacing: .18em;
    text-transform: uppercase; color: #9a9083;
  }}

  /* chapter opening: sunk head, the convention that tells a reader a chapter
     has started without needing to say so */
  .open {{ padding-top: 1.35in; }}
  .cno {{
    font-family: 'Archivo', sans-serif; font-size: 6.8pt; font-weight: 700;
    letter-spacing: .34em; text-transform: uppercase; color: #a9873a;
    text-align: center; margin-bottom: 11pt;
  }}
  .ctitle {{
    font-family: 'Playfair Display', serif; font-weight: 600; font-size: 17pt;
    line-height: 1.16; text-align: center; margin: 0 auto 7pt; max-width: 14em;
    letter-spacing: -.01em;
  }}
  .cdash {{ width: 30pt; height: 1px; background: #c9a227; margin: 0 auto 20pt; }}

  .drop::first-letter {{
    float: left; font-family: 'Playfair Display', serif; font-weight: 600;
    font-size: 40pt; line-height: .76; padding: 3pt 7pt 0 0; color: #8a6508;
  }}
  .lead {{
    font-variant-caps: all-small-caps; letter-spacing: .07em; font-weight: 600;
  }}

  .orn {{
    display: flex; align-items: center; justify-content: center; gap: 9pt;
    margin: 4pt 0 17pt; break-inside: avoid;
  }}
  .orn::before, .orn::after {{ content: ''; width: 32pt; height: 1px; background: #ded4c0; }}
  .orn i {{ width: 3.6pt; height: 3.6pt; background: #c9a227; transform: rotate(45deg); }}

  /* the plate: framed and matted rather than bled, because a memoir
     photograph is an object in the book, not a backdrop */
  .plate {{
    page: plate; break-after: page; margin: 0;
    width: {PAGE_W_IN}in; height: {PAGE_H_IN}in;
    background: #f2ece0;
    display: flex; flex-direction: column; justify-content: center;
    padding: 0.82in 0.68in;
  }}
  .plate img {{
    width: 100%; height: 4.35in; object-fit: cover; display: block;
    border: 5px solid #fffdf7; box-shadow: 0 1px 0 rgba(0,0,0,.14);
  }}
  .plate figcaption {{
    margin-top: 13pt; font-family: 'Source Serif 4', serif; font-style: italic;
    font-size: 8.6pt; line-height: 1.5; color: #5a5146; text-align: left;
  }}
  .plate .crd {{
    margin-top: 9pt; font-family: 'Archivo', sans-serif; font-style: normal;
    font-size: 6.2pt; line-height: 1.5; color: #9a9083; letter-spacing: .02em;
    text-align: left; text-indent: 0;
  }}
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
  <p class="fine">This is a work of memory. Some names and identifying details
  have been changed, and some conversations are reconstructed as the author
  remembers them rather than as a record of what was said.</p>
  <p class="fine">The photograph on page 7 is reproduced under a Creative
  Commons licence and is credited where it appears.</p>
  <p class="fine">Set in Playfair Display and Source Serif 4.<br>
  5&#189; &#215; 8&#189; inches.</p>
</section>

<section class="sheet epi">
  <blockquote>{EPIGRAPH}<cite>{EPIGRAPH_BY}</cite></blockquote>
</section>

<section class="open">
  <p class="cno">Chapter {CHAPTER_NO}</p>
  <h1 class="ctitle">{CHAPTER}</h1>
  <div class="cdash"></div>
  <p class="drop"><span class="lead">We moved into the house</span> in the second
  week of October, and by the end of that month my mother had stopped calling it
  the new house and started calling it the house, which was how we knew she had
  decided to be unhappy in it.</p>
  {paras(OPEN)}
</section>

<section class="after">
  {ORNAMENT}
  {paras(MID)}
</section>

<figure class="plate">
  <img src="{img('fog')}" alt="">
  <figcaption>{PLATE_CAP}</figcaption>
  <p class="crd">{credit_line('fog')}. Reproduced under a Creative Commons
  licence; terms at creativecommons.org.</p>
</figure>

<section class="after">
  {ORNAMENT}
  {paras(END)}
</section>

</body></html>
"""


def build():
    hp = os.path.join(tempfile.gettempdir(), 'mdw-sample-memoir.html')
    open(hp, 'w', encoding='utf-8').write(typographic(HTML))
    raw = os.path.join(tempfile.gettempdir(), 'mdw-sample-memoir-raw.pdf')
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

    # A plate here is a matted page, not an edge-to-edge image, so it is found
    # by its tint rather than by image width.
    plates = set()
    for i, page in enumerate(doc):
        for b in page.get_image_info():
            if b['bbox'][2] - b['bbox'][0] > page.rect.width * .6 and \
               b['bbox'][3] - b['bbox'][1] > page.rect.height * .4:
                plates.add(i + 1)
                break

    OPENER = 6          # the chapter opener carries no running head
    for i, page in enumerate(doc):
        n = i + 1
        if n < OPENER or n in plates:
            continue
        r = page.rect
        page.insert_text((r.width / 2 - 5, r.height - 36), str(n),
                         fontname='tiro', fontsize=8, color=GREY)
        if n == OPENER:
            continue
        verso = n % 2 == 0
        head = ' '.join((TITLE if verso else AUTHOR).upper())
        page.insert_text((45, 42), head, fontname='helv', fontsize=5.4, color=GREY)
        page.draw_line(pymupdf.Point(45, 50), pymupdf.Point(r.width - 43, 50),
                       color=RULE, width=0.5)

    doc.set_toc([[1, TITLE, 3], [1, f'{CHAPTER_NO}. {CHAPTER}', 6]])
    doc.set_metadata({'title': TITLE, 'author': AUTHOR, 'subject': SUB,
                      'keywords': 'memoir, family, childhood'})

    out = os.path.join(OUT_DIR, 'memoir-opening.pdf')
    doc.save(out, garbage=4, deflate=True)
    doc.close()
    print(f'{out}  {len(pymupdf.open(out))} pages  {os.path.getsize(out) / 1024:.0f} KB')


if __name__ == '__main__':
    build()
