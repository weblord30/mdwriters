#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cookbook sample: twelve pages of a home-cooking book.

Art-directed around ingredients rather than plated hero shots. That was a
decision, not a compromise: the free photography libraries have no styled
plated food worth printing, and an ingredient-led cookbook is a real style in
its own right. Every photograph is Creative Commons, credited properly on the
last page the way a printed book does it.

Nothing inside identifies who typeset it. It should read as a book.

    python samples/cookbook.py
"""
import os, sys, json, subprocess, tempfile

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, 'img')
OUT_DIR = os.path.join(os.path.dirname(HERE), 'public', 'samples')
os.makedirs(OUT_DIR, exist_ok=True)

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(EDGE):
    EDGE = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'

PAGE_W_IN, PAGE_H_IN = 7.5, 9.25        # a cookbook is wider than a novel
CREAM = (0.984, 0.976, 0.961)

TITLE = 'Pepper And Patience'
SUB = 'Everyday Cooking, And The Time It Actually Takes'
AUTHOR = 'Marin Delacroix'
IMPRINT = 'Copper Pot Press'
CITY = 'London'
YEAR = '2026'
CHAPTER_NO = 'One'
CHAPTER = 'Build The Base First'

CREDITS = json.load(open(os.path.join(IMG, 'CREDITS.json'), encoding='utf-8'))
CREDIT_BY = {c['stem']: c for c in CREDITS}


def img(stem):
    return 'file:///' + os.path.join(IMG, stem + '.jpg').replace('\\', '/')


CHAPTER_INTRO = """Nothing in this chapter is a recipe yet. It is the half hour before the recipe, the part that gets rushed and then blamed on the pepper.

A base is three things cooked past the point where you think they are done: pepper, onion, tomato. Every soup and most stews in this book begin there, and the difference between a pot that tastes thin and one that tastes like somebody's mother made it is almost always twelve more minutes at this stage.

Make it in quantity. It keeps a week in the fridge and three months in the freezer, and having it already made is the difference between cooking on a Wednesday and ordering in.

Buy the peppers the day you cook them if you can. They go soft in the bag by the third day, and a soft pepper makes a base that tastes faintly of nothing."""

R1_TITLE = 'The Base, Made Properly'
R1_HEAD = """The one recipe here you will make more than once a month. The quantities look large. They are not: this is four dinners, and it reduces by half."""
R1_META = [('Makes', 'About 1.2 litres'), ('Active', '20 minutes'), ('Total', '1 hour 10'), ('Keeps', '1 week, or 3 months frozen')]
R1_ING = [
    ('6', 'red peppers, seeded'),
    ('2', 'hot chillies, fewer if you are feeding children'),
    ('3', 'large red onions, one reserved'),
    ('8', 'plum tomatoes, or 1 tin of good chopped'),
    ('180 ml', 'a plain oil, not olive'),
    ('2 tbsp', 'tomato paste'),
    ('1 tsp', 'dried thyme'),
    ('2', 'bay leaves'),
    ('', 'Salt, to taste, then a little more'),
]
R1_STEPS = [
    'Blend the peppers, chillies, two onions and the tomatoes until smooth. Add no water; if the blender complains, work in two batches rather than loosening it.',
    'Pour the blend into a wide pan over a medium heat, uncovered, and leave it thirty to forty minutes, stirring now and then. It is ready for the next step when the volume has dropped by a third and the colour has gone from pink to dull brick.',
    'Meanwhile, dice the reserved onion. Heat the oil in a second pan until a scrap of it sizzles, then cook the onion until soft and just colouring at the edges, about eight minutes.',
    'Add the tomato paste and fry it in the oil for two full minutes. This step is short and it is the one people skip. Fried paste tastes of tomato; unfried paste tastes of tin.',
    'Tip the reduced pepper into the oil. It will spit. Add the thyme, bay and salt.',
    'Now the patience. Low heat, stirring every few minutes, thirty to forty minutes more, until the oil separates and floats clear and red on the surface. There is no shortcut to it.',
    'Taste. It should taste cooked, not raw. Salt again if not, then cool and store.',
]
R1_NOTE = 'If the oil has not separated it is not ready, whatever the clock says. The reverse holds too: once it has, you can stop.'

R2_TITLE = 'Clear Broth, For A Cold Or A Long Day'
R2_HEAD = """Not built on the base. This one is clear, thin and aggressive, and it is finished in the time it takes to lay the table. The spice is the whole dish, so buy it from somebody who sells a lot of it."""
R2_META = [('Serves', '4'), ('Active', '15 minutes'), ('Total', '35 minutes')]
R2_ING = [
    ('1 kg', 'meat on the bone, or firm fish steaks'),
    ('2 tbsp', 'whole spice, coarsely ground'),
    ('1', 'onion, quartered'),
    ('2', 'hot chillies, whole and pricked'),
    ('1 handful', 'basil, or any soft green herb'),
    ('1', 'stock cube'),
    ('1.2 litres', 'water'),
    ('', 'Salt'),
]
R2_STEPS = [
    'Put the meat, onion, stock cube and half the spice in a pot with the water. Bring to a boil, then down to a simmer.',
    'Simmer until the meat gives when pressed: forty minutes on the bone, eight for fish. Skim whatever rises.',
    'Add the rest of the spice and the whole chillies. Simmer ten minutes more. Do not burst them unless you mean it.',
    'Off the heat, tear in the herbs. Cover for two minutes, then serve, with the chillies left in the pot.',
]
R2_NOTE = 'Fish needs the spice added at the start instead, or it tastes like boiled fish wearing a hat.'

TECH_TITLE = 'Knowing When The Oil Has Broken'
TECH_INTRO = """Half the recipes you will ever read say cook until the oil separates, and not one of them tells you what that looks like. Here it is."""
TECH = [
    ('What You Are Watching For',
     'A clear, deep red oil rising and pooling at the edges of the pan and in the tracks your spoon leaves. Not a sheen across the whole surface. Distinct pools you could spoon off.'),
    ('Why It Matters',
     'Until the water has gone, the pepper is boiling. Only once it has gone does the pepper begin to fry, and frying is where the flavour that tastes cooked rather than raw comes from.'),
    ('The Common Mistake',
     'Adding water to stop it catching. That resets the clock. If it is catching, lower the heat and stir more often, but do not add liquid.'),
    ('If It Will Not Break',
     'Either there is too little oil, or the heat is too low to drive the water off. Add oil before you add heat; scorched pepper cannot be rescued.'),
]

CONTENTS = [
    ('One', 'Build The Base First', '11'),
    ('Two', 'Rice, And The Argument About It', '34'),
    ('Three', 'Soups That Take A Sunday', '61'),
    ('Four', 'Things Fried Standing Up', '96'),
    ('Five', 'What To Do With What Is Left', '122'),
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


def credit_line(stem):
    c = CREDIT_BY[stem]
    return f"{c['title']} by {c['creator']}, {c['licence']}"


HTML = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Archivo:wght@400;500;600;700&display=swap">
<style>
  @page {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0.8in 0.8in 0.68in 0.85in; }}
  /* A plate gets its own page box with no margin. Named pages are the only
     thing in Chrome's print path that lets an image reach the trim edge. */
  @page plate {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0; }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; padding: 0; }}
  body {{
    font-family: 'Source Serif 4', Georgia, serif;
    color: #1f1b16; font-size: 10.2pt; line-height: 1.5;
    -webkit-font-smoothing: antialiased;
  }}
  p {{ margin: 0; }}
  p + p {{ margin-top: 7pt; }}

  .sheet {{ height: calc({PAGE_H_IN}in - 1.48in); break-after: page;
            display: flex; flex-direction: column; }}
  .mid {{ justify-content: center; text-align: center; }}
  .end {{ justify-content: flex-end; }}

  /* ---------- a full-bleed plate needs to escape the page margin ---------- */
  .bleed {{
    page: plate;
    break-after: page;
    position: relative;
    width: {PAGE_W_IN}in; height: {PAGE_H_IN}in;
    overflow: hidden;
  }}
  .bleed img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .bleed .veil {{
    position: absolute; inset: 0;
    background: linear-gradient(to bottom, rgba(18,14,10,.06) 0%, rgba(18,14,10,.14) 38%, rgba(18,14,10,.88) 100%);
  }}
  .bleed .cap {{
    position: absolute; left: 0.85in; right: 0.85in; bottom: 0.78in; color: #fbf7f0;
  }}
  .bleed .cno {{
    font-family: 'Archivo', sans-serif; font-size: 7.6pt; font-weight: 700;
    letter-spacing: .34em; text-transform: uppercase; color: #e8c86a;
  }}
  .bleed h1 {{
    font-family: 'Playfair Display', serif; font-weight: 600; font-size: 31pt;
    line-height: 1.06; margin: 9pt 0 0; letter-spacing: -.01em;
  }}

  /* ---------- front matter ---------- */
  .ht {{ font-family: 'Playfair Display', serif; font-size: 12pt; letter-spacing: .1em;
         text-transform: uppercase; color: #6f6557; }}
  .tp {{ justify-content: space-between; text-align: center; padding-top: 1in; }}
  .tp h1 {{ font-family: 'Playfair Display', serif; font-weight: 700; font-size: 36pt;
            line-height: 1.02; margin: 0; letter-spacing: -.02em; }}
  .tp .sub {{ font-family: 'Archivo', sans-serif; font-size: 7.6pt; font-weight: 600;
              letter-spacing: .2em; text-transform: uppercase; color: #8d8275; margin-top: 14pt; }}
  .tp .by {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 14pt; margin-bottom: 26pt; }}
  .tp .imp {{ font-family: 'Archivo', sans-serif; font-size: 7.4pt; font-weight: 700;
              letter-spacing: .26em; text-transform: uppercase; line-height: 2; }}
  .tp .imp span {{ font-weight: 500; color: #9a9083; }}
  .rule {{ width: 42pt; height: 1px; background: #c9a227; margin: 16pt auto; }}
  .fine {{ font-size: 7.4pt; line-height: 1.7; color: #6f6557; }}
  .fine + .fine {{ margin-top: 8pt; }}

  /* ---------- contents ---------- */
  h2.part {{
    font-family: 'Archivo', sans-serif; font-size: 8pt; font-weight: 700;
    letter-spacing: .26em; text-transform: uppercase; color: #8a6508; margin: 0 0 22pt;
  }}
  .toc {{ list-style: none; margin: 0; padding: 0; }}
  .toc li {{ display: flex; align-items: baseline; gap: 10pt; padding: 11pt 0; border-bottom: 1px solid #e7dfd0; }}
  .toc .n {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 10pt;
             color: #a9873a; min-width: 42pt; }}
  .toc .t {{ font-family: 'Playfair Display', serif; font-size: 13pt; flex: 1; }}
  .toc .p {{ font-family: 'Archivo', sans-serif; font-size: 8.5pt; color: #9a9083; }}

  /* ---------- recipes ---------- */
  .rtitle {{ font-family: 'Playfair Display', serif; font-weight: 600; font-size: 19pt;
             line-height: 1.1; margin: 0 0 8pt; max-width: 18em; }}
  .rhead {{ font-family: 'Playfair Display', serif; font-style: italic; font-size: 10.6pt;
            line-height: 1.45; color: #4a4136; max-width: 36em; }}
  .meta {{ display: flex; flex-wrap: wrap; gap: 0 26pt; margin: 14pt 0 0;
           padding: 7pt 0; border-top: 1px solid #c9a227; border-bottom: 1px solid #e7dfd0; }}
  .meta div {{ }}
  .meta dt {{ font-family: 'Archivo', sans-serif; font-size: 6.6pt; font-weight: 700;
              letter-spacing: .18em; text-transform: uppercase; color: #9a9083; }}
  .meta dd {{ margin: 2pt 0 0; font-size: 9.4pt; font-weight: 600; }}

  /* Chrome fragments a flex container badly, stranding a last step on its own
     page while an inch of the current one sits empty. Keep the row whole. */
  .cols {{ display: flex; gap: 24pt; margin-top: 15pt; align-items: flex-start;
           break-inside: avoid; }}
  .ing {{ width: 1.98in; flex: none; }}
  .ing h3, .steps-h {{
    font-family: 'Archivo', sans-serif; font-size: 6.8pt; font-weight: 700;
    letter-spacing: .2em; text-transform: uppercase; color: #8a6508; margin: 0 0 9pt;
  }}
  /* Quantity runs inline with the item, hanging-indented. A separate quantity
     column looks like a table with a hole in it: "6" leaves two-thirds of the
     column empty, and an item with no quantity leaves the slot blank. */
  .ing ul {{ list-style: none; margin: 0; padding: 0; }}
  .ing li {{
    font-size: 9.3pt; line-height: 1.42; padding: 0 0 6.5pt 9pt;
    text-indent: -9pt;
  }}
  .ing li b {{ font-weight: 600; font-variant-numeric: tabular-nums lining-nums; }}
  .ing li i {{ font-style: normal; color: #5a5146; }}
  .method {{ flex: 1; }}
  ol.steps {{ margin: 0; padding: 0; list-style: none; counter-reset: st; }}
  ol.steps li {{
    counter-increment: st; position: relative; padding: 0 0 7pt 24pt;
    font-size: 9.4pt; line-height: 1.44;
  }}
  ol.steps li::before {{
    content: counter(st, decimal-leading-zero); position: absolute; left: 0; top: 1pt;
    font-family: 'Archivo', sans-serif; font-size: 8pt; font-weight: 700; color: #c9a227;
    letter-spacing: .06em;
  }}
  .note {{
    margin-top: 10pt; padding: 9pt 11pt; background: #f4efe4; border-left: 2px solid #c9a227;
    font-size: 9pt; line-height: 1.5; color: #4a4136;
  }}
  .note b {{
    font-family: 'Archivo', sans-serif; font-size: 6.6pt; font-weight: 700;
    letter-spacing: .2em; text-transform: uppercase; color: #8a6508;
    display: block; margin-bottom: 4pt;
  }}

  /* ---------- a framed plate inside the text block ---------- */
  figure {{ margin: 0 0 16pt; break-inside: avoid; }}
  figure img {{ width: 100%; height: 2.55in; object-fit: cover; display: block; }}
  figcaption {{
    font-family: 'Archivo', sans-serif; font-size: 6.9pt; color: #8d8275;
    margin-top: 6pt; line-height: 1.5;
  }}

  /* ---------- technique ---------- */
  .tech {{ list-style: none; margin: 16pt 0 0; padding: 0; }}
  .tech li {{ padding: 10pt 0; border-top: 1px solid #e7dfd0; break-inside: avoid; }}
  .tech li:last-child {{ border-bottom: 1px solid #e7dfd0; }}
  .tech h4 {{ font-family: 'Playfair Display', serif; font-size: 12pt; font-weight: 600; margin: 0 0 4pt; }}
  .tech p {{ font-size: 9.3pt; line-height: 1.46; max-width: 40em; }}

  .intro p:first-child::first-letter {{
    float: left; font-family: 'Playfair Display', serif; font-size: 34pt;
    line-height: .78; padding: 2pt 6pt 0 0; color: #8a6508;
  }}

  .unused-strip {{ display: flex; gap: 14pt; margin-top: 13pt; break-inside: avoid; }}
  .strip figure {{ flex: 1; margin: 0; }}
  .strip img {{ height: 1.15in; }}
  .strip figcaption {{ margin-top: 5pt; }}

  /* ---------- credits ---------- */
  .cred h2 {{ font-family: 'Playfair Display', serif; font-size: 15pt; font-weight: 600; margin: 0 0 4pt; }}
  .cred .sub {{ font-size: 8.6pt; color: #6f6557; margin-bottom: 14pt; }}
  .cred ul {{ list-style: none; margin: 0; padding: 0; }}
  .cred li {{ font-size: 8.2pt; line-height: 1.55; padding: 6pt 0; border-top: 1px solid #ece4d6; color: #4a4136; }}
  .cred li span {{ font-family: 'Archivo', sans-serif; font-size: 6.6pt; font-weight: 700;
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
  <p class="fine">Copyright &#169; {YEAR} by {AUTHOR}. The moral right of the author
  has been asserted. All rights reserved.</p>
  <p class="fine">Photographs are reproduced under Creative Commons licences and are
  credited in full on page 12.</p>
  <p class="fine">Set in Playfair Display, Source Serif 4 and Archivo.<br>
  Printed on cream 80gsm. 7&#189; &#215; 9&#188; inches.</p>
</section>

<section class="sheet">
  <h2 class="part">Contents</h2>
  <ul class="toc">
    {''.join(f'<li><span class="n">{n}</span><span class="t">{t}</span><span class="p">{p}</span></li>' for n, t, p in CONTENTS)}
  </ul>
</section>

<div class="bleed">
  <img src="{img('chillies')}" alt="">
  <div class="veil"></div>
  <div class="cap"><p class="cno">Chapter {CHAPTER_NO}</p><h1>{CHAPTER}</h1></div>
</div>

<section class="intro" style="break-after:page">
  {paras(CHAPTER_INTRO)}
  <figure style="margin-top:22pt">
    <img src="{img('spice-bowls')}" alt="" style="height:3.7in">
    <figcaption>Buy spice where it moves. A stall that sells out by Friday is
    selling you something that was ground this week.</figcaption>
  </figure>
</section>

<section style="break-after:page">
  <h2 class="rtitle">{R1_TITLE}</h2>
  <p class="rhead">{R1_HEAD}</p>
  <dl class="meta">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in R1_META)}</dl>
  <div class="cols">
    <div class="ing">
      <h3>Ingredients</h3>
      <ul>{''.join(f'<li><b>{q}</b> {d}</li>' if q else f'<li><i>{d}</i></li>' for q, d in R1_ING)}</ul>
      <div class="note"><b>If In Doubt</b>{R1_NOTE}</div>
    </div>
    <div class="method">
      <p class="steps-h">Method</p>
      <ol class="steps">{''.join(f'<li>{s}</li>' for s in R1_STEPS)}</ol>
    </div>
  </div>
</section>

<div class="bleed">
  <img src="{img('tomatoes')}" alt="">
  <div class="veil" style="background:linear-gradient(to bottom,rgba(18,14,10,.04) 36%,rgba(18,14,10,.84))"></div>
  <div class="cap"><h1 style="font-size:18pt;max-width:15em">The tomatoes do the sweetening.
    The pepper takes the credit.</h1></div>
</div>

<section style="break-after:page">
  <h2 class="rtitle">{R2_TITLE}</h2>
  <p class="rhead">{R2_HEAD}</p>
  <dl class="meta">{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in R2_META)}</dl>
  <div class="cols">
    <div class="ing">
      <h3>Ingredients</h3>
      <ul>{''.join(f'<li><b>{q}</b> {d}</li>' if q else f'<li><i>{d}</i></li>' for q, d in R2_ING)}</ul>
    </div>
    <div class="method">
      <p class="steps-h">Method</p>
      <ol class="steps">{''.join(f'<li>{s}</li>' for s in R2_STEPS)}</ol>
      <div class="note"><b>If In Doubt</b>{R2_NOTE}</div>
    </div>
  </div>
</section>

<section style="break-after:page">
  <h2 class="rtitle">{TECH_TITLE}</h2>
  <p class="rhead">{TECH_INTRO}</p>
  <ul class="tech">
    {''.join(f'<li><h4>{t}</h4><p>{b}</p></li>' for t, b in TECH)}
  </ul>
  <figure style="margin-top:16pt">
    <img src="{img('onion')}" alt="" style="height:1.45in">
    <figcaption>Red onion, cut across. The rings nearest the centre are the
    sweetest, and the first to catch.</figcaption>
  </figure>
</section>

<section class="cred">
  <h2>Picture Credits</h2>
  <p class="sub">Every photograph in this book is reproduced under a Creative
  Commons licence. Licence terms are available at creativecommons.org.</p>
  <ul>
    <li><span>Chapter Opener</span>{credit_line('chillies')}</li>
    <li><span>Spice Stall</span>{credit_line('spice-bowls')}</li>
    <li><span>Tomatoes Plate</span>{credit_line('tomatoes')}</li>
    <li><span>Aromatics</span>{credit_line('onion')}</li>
  </ul>
</section>

</body></html>
"""


def build():
    hp = os.path.join(tempfile.gettempdir(), 'mdw-sample-cookbook.html')
    open(hp, 'w', encoding='utf-8').write(typographic(HTML))
    raw = os.path.join(tempfile.gettempdir(), 'mdw-sample-cookbook-raw.pdf')
    subprocess.run([
        EDGE, '--headless=old', '--disable-gpu', '--no-sandbox',
        '--no-pdf-header-footer',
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

    GREY = (0.52, 0.48, 0.42)
    # A plate is a page an image covers edge to edge. Detecting it beats
    # hardcoding page numbers, which go stale the moment the copy reflows.
    PLATE_PAGES = set()
    for i, page in enumerate(doc):
        r = page.rect
        for b in page.get_image_info():
            ib = pymupdf.Rect(b['bbox'])
            if ib.width > r.width * .95:
                PLATE_PAGES.add(i + 1)
                break
    for i, page in enumerate(doc):
        n = i + 1
        if n < 7 or n in PLATE_PAGES:
            continue
        r = page.rect
        page.insert_text((r.width / 2 - 6, r.height - 40), str(n),
                         fontname='tiro', fontsize=8.5, color=GREY)

    doc.set_toc([[1, TITLE, 3], [1, 'Contents', 5], [1, f'{CHAPTER_NO}. {CHAPTER}', 6],
                 [2, R1_TITLE, 8], [2, R2_TITLE, 10], [2, TECH_TITLE, 11],
                 [2, 'Picture Credits', 12]])
    doc.set_metadata({'title': TITLE, 'author': AUTHOR, 'subject': SUB,
                      'keywords': 'cookbook, home cooking, recipes'})

    out = os.path.join(OUT_DIR, 'cookbook-chapter.pdf')
    doc.save(out, garbage=4, deflate=True)
    doc.close()
    print(f'{out}  {len(pymupdf.open(out))} pages  {os.path.getsize(out)/1024:.0f} KB')


if __name__ == '__main__':
    build()
