#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Business Book Chapter: a ten-page sample for the MD Writers portfolio.

Written and designed in house, so it can be shown at full resolution without
anyone's confidentiality paying for it. Everything on the page is type or
drawn vector: nothing here carries a licence.

Same pipeline as the KDP books. Paged-media HTML, Edge headless to PDF, then
PyMuPDF for the cream bleed fill, the folios and the outline.

    python samples/business.py
"""
import os, re, sys, subprocess, tempfile

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(os.path.dirname(HERE), 'public', 'samples')
os.makedirs(OUT_DIR, exist_ok=True)

EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if not os.path.exists(EDGE):
    EDGE = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'

# 6 x 9 inches at 96 CSS px per inch.
PAGE_W_IN, PAGE_H_IN = 6.0, 9.0
CREAM = (0.980, 0.972, 0.957)

TITLE = 'The Quiet Quarter'
SUB = 'Why The Business You Can Describe In One Sentence Is The One That Survives'
AUTHOR = 'O. R. Fasanya'
IMPRINT = 'Northbank Press'
CITY = 'London'
YEAR = '2026'
CHAPTER_NO = 'Chapter Four'
CHAPTER = 'The Cost Of Being Interesting'

# --------------------------------------------------------------------------
# Copy. Written for this sample, not lifted from a client book.
# --------------------------------------------------------------------------
OPENING = """There is a moment in the life of most small companies when being interesting starts to cost more than it earns. It arrives quietly. Nobody announces it. One quarter you are a business that does one thing, and the next you are a business that does that thing plus four others, each of which seemed sensible on the day it was agreed."""

BODY_1 = """The four others are rarely bad ideas. That is what makes them dangerous. A bad idea is refused in the meeting it is raised in. A good idea that belongs to a different company is adopted, resourced, and quietly carried for two years before anyone asks what it earned.

Ask a founder what their company does and listen to how long the answer takes. Under ten seconds, and the business has a spine. Past thirty, and you are listening to a list. The list is not a strategy. It is a record of every opportunity that was never declined.

I have sat in that conversation more times than I can count, and the shape of it almost never changes. It begins confidently. The founder names the thing the company is known for, and names it well. Then there is a pause, and the pause is where the trouble lives, because what follows the pause is the word and. And we also do. And we picked up. And there is a client who asked us to. Each one arrived attached to a reason, and every reason was good on the day.

What nobody does is go back and check whether the reason survived the year. Reasons have a short shelf life. The client who asked moved on. The market that looked open got crowded. The person who championed it left. The activity, though, is still on the calendar, still consuming a Tuesday, still being counted as part of what the company is."""

PULL = 'A bad idea is refused in the meeting it is raised in. A good idea that belongs to a different company is carried for two years.'

BODY_2 = """This matters most at the size where everyone is still doing several jobs. A fifty-person company can absorb a distraction inside a department, where it shows up as a line in someone's budget and gets reviewed once a year. A six-person company absorbs it inside a person. That person is usually the most capable one you have, which is to say the one who was already carrying the thing that actually works.

So the cost never appears as a cost. It appears as tiredness. It appears as the good work going out a week later than it used to, and nobody being able to say exactly why. By the time it is visible in the numbers it has been visible in the team for about nine months.

There is a second cost, quieter than the first. A company that does five things cannot be recommended. Recommendation requires a sentence, and a sentence requires a single subject. When somebody asks your best client who they should talk to, your best client needs to be able to answer in the time it takes to pour a drink. If the honest answer is it depends what you need, you have been removed from the conversation without ever hearing it happen.

The fix is not focus as a slogan. Focus as a slogan produces an away day, a set of values on a wall, and no change whatsoever to the calendar. Everyone agrees, everyone feels better, and on Monday the same five things get done by the same four people.

The fix is subtraction, written down, with names against it and dates beside the names. It is duller than a strategy day and it is the only version that has ever worked in a company of this size."""

FRAMEWORK_INTRO = """The exercise below takes an afternoon and survives contact with an actual balance sheet, which is more than can be said for most frameworks. Put every line of activity through it honestly and the answer is usually uncomfortable and always clear.

Do it on paper, on a wall, with the people who do the work in the room. Do not do it in a spreadsheet alone, because a spreadsheet lets you keep a line alive by typing a number you hope for into the cell next to it."""

STEPS = [
    ('Name It',
     'Write every activity the company currently does on its own line. Not departments, activities. If two people would describe the same line differently, it is two lines.'),
    ('Price It',
     'Against each line, the revenue it produced in the last twelve months and the hours it consumed. Estimate the hours if you must, but estimate them high. Nobody has ever overstated the cost of their favourite project.'),
    ('Rank It',
     'Sort by revenue per hour. Resist the urge to adjust for potential. Potential is what the bottom of this list has always been made of.'),
    ('Cut It',
     'Draw a line under the top third. Everything below it needs either a named owner and a date by which it will move up, or a date on which it stops.'),
]

CASE_TITLE = 'A Printer With Nine Staff'
CASE = """A commercial printer with nine staff ran this exercise over two afternoons. Eleven activities went on the wall. Large-format signage, twelve per cent of the hours, produced forty-one per cent of the revenue. Branded stationery, which the founder had started the business doing and still described first when anyone asked, produced four per cent on nineteen per cent of the hours.

They did not close stationery. They stopped selling it, kept it for existing clients at a higher price, and moved two people onto signage. Revenue in the following year was up thirty-one per cent on the same headcount and the same floor.

The founder's own account of the hardest part is worth repeating: it was not the maths, and it was not the staff. It was that stationery was the part of the business he enjoyed explaining."""

CLOSE = """That last line is the one to sit with, because it is the real obstacle and it is never on the agenda. The activity that has to go is almost always the one with a story attached. It was the first thing the company sold. It was the contract that paid the rent that year. It is the part the founder can explain at a party without anybody’s eyes glazing over.

None of that is a business reason. All of it is a reason the decision gets deferred, year after year, in companies that can afford it least.

So write the list, price it honestly, and then look at what sits below the line and ask one question of each item: if this did not exist today, would we start it? Not would we miss it. Not was it good to us once. Would we start it, now, with the people and the money we actually have.

Almost nothing below the line survives that question. The handful of things that do are the ones worth keeping, and now you can say why, which means you can resource them properly instead of letting them run on sentiment.

Subtraction is unglamorous and nobody writes a profile about it. It is also the only lever at this size that costs nothing to pull and works in the quarter you pull it.

The company that can be described in one sentence is not a simpler company. It is a company that has already had this argument."""

SUMMARY = [
    'Being interesting has a price, and it is usually paid by the part of the business that works.',
    'If describing the company takes longer than thirty seconds, you are reading a list of undeclined opportunities.',
    'Rank every activity by revenue per hour, and ignore potential while you do it.',
    'Everything below the top third needs an owner and a date, or an end date.',
    'Subtraction costs nothing and works inside one quarter.',
]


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


def paras(text):
    return '\n'.join(f'<p>{p.strip()}</p>' for p in text.strip().split('\n\n'))


def first_para_dropcap(text):
    """Drop cap on the opening word only. Set as a span, not ::first-letter,
    because print engines disagree about ::first-letter inside a float."""
    t = text.strip()
    # Drop cap, then the next few words in small caps. Standard book practice
    # and it stops the cap from floating unsupported.
    rest = t[1:]
    cut = rest.find(' ', 24)
    lead, tail = (rest[:cut], rest[cut:]) if cut > 0 else (rest, '')
    return (f'<p class="opener"><span class="dc">{t[0]}</span>'
            f'<span class="lead">{lead}</span>{tail}</p>')


# Framework diagram, drawn rather than fetched: four stacked bars whose width
# carries the meaning, so it still reads in greyscale.
def diagram_svg():
    """Paired bars: revenue against hours, one pair per activity.

    The first version put a SHARE OF HOURS heading at the top right with
    nothing beneath it, and left the hours bar thin, pale and unlabelled, so
    the comparison the figure exists to make was the one thing you could not
    read. Both series are now the same weight, both carry their number, and a
    legend says which is which.
    """
    rows = [('Large-Format Signage', 41, 12),
            ('Carton And Packaging', 28, 22),
            ('Flyers And Short Run', 17, 24),
            ('Branded Stationery', 4, 19)]
    X0, SCALE, RH = 158, 6.4, 40
    W = 520
    H = 30 + len(rows) * RH
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">']

    out.append('<rect x="158" y="3" width="9" height="9" class="bar"/>')
    out.append('<text x="172" y="11" class="dk">SHARE OF REVENUE</text>')
    out.append('<rect x="296" y="3" width="9" height="9" class="bar2"/>')
    out.append('<text x="310" y="11" class="dk">SHARE OF HOURS</text>')

    for i, (label, rev, hrs) in enumerate(rows):
        y = 28 + i * RH
        out.append(f'<text x="0" y="{y + 15}" class="dl">{label}</text>')
        out.append(f'<line x1="{X0}" y1="{y - 3}" x2="{X0}" y2="{y + 25}" class="axis"/>')
        for j, (val, cls) in enumerate(((rev, 'bar'), (hrs, 'bar2'))):
            by = y + j * 13
            out.append(f'<rect x="{X0}" y="{by}" width="{max(val * SCALE, 1.5):.1f}" '
                       f'height="10" class="{cls}"/>')
            out.append(f'<text x="{X0 + val * SCALE + 6:.1f}" y="{by + 8.4:.1f}" '
                       f'class="dv {cls}v">{val}%</text>')
    out.append(f'<line x1="0" y1="{H - 1}" x2="{W}" y2="{H - 1}" class="axis"/>')
    out.append('</svg>')
    return chr(10).join(out)


HTML = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,400;1,500&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=Archivo:wght@400;500;600;700&display=swap">
<style>
  /* Margins live on @page, so body copy flows and fills each sheet the way a
     book does. Pinning one block per page left pages two-thirds empty. */
  @page {{ size: {PAGE_W_IN}in {PAGE_H_IN}in; margin: 0.95in 0.72in 0.82in 0.8in; }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; padding: 0; }}
  body {{
    font-family: 'Source Serif 4', Georgia, serif;
    color: #1d1a16;
    background: #fav;
    font-size: 10.6pt;
    line-height: 1.52;
    -webkit-font-smoothing: antialiased;
  }}
  /* A sheet is a page given over to one thing: half title, colophon. */
  .sheet {{
    height: calc({PAGE_H_IN}in - 1.77in);
    break-after: page;
    display: flex;
    flex-direction: column;
  }}
  .sheet--mid {{ justify-content: center; text-align: center; }}
  .sheet--end {{ justify-content: flex-end; padding-bottom: .4in; }}
  .flow {{ break-before: page; }}

  /* Nothing should be orphaned across a page break. */
  p {{ orphans: 2; widows: 2; }}
  h2.sh, .case, .summary, figure, .steps li {{ break-inside: avoid; }}
  h2.sh {{ break-after: avoid; }}

  p {{ margin: 0; text-align: justify; hyphens: auto; }}
  p + p {{ text-indent: 1.15em; }}
  .opener {{ text-indent: 0; }}
  .opener .lead {{
    font-variant-caps: all-small-caps; letter-spacing: .07em;
  }}
  .dc {{
    float: left;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 38pt; line-height: .78;
    padding: 2pt 5pt 0 0;
    color: #8a6508;
  }}

  /* ---- half title ---- */
  /* half title: the title alone, small, high on the page */
  .ht {{
    font-family: 'Playfair Display', serif; font-size: 13pt; font-weight: 500;
    letter-spacing: .09em; text-transform: uppercase; color: #6d6456;
    text-align: center;
  }}

  /* title page */
  .sheet--title {{ justify-content: space-between; text-align: center; padding-top: 1.1in; }}
  .sheet--title h1 {{
    font-family: 'Playfair Display', serif; font-weight: 700;
    font-size: 33pt; line-height: 1.04; margin: 0; letter-spacing: -.015em;
  }}
  .sheet--title .sub {{
    font-family: 'Archivo', sans-serif; font-size: 7.4pt; font-weight: 600;
    letter-spacing: .19em; text-transform: uppercase; color: #8d8275;
    margin: 0 auto; max-width: 20em; line-height: 1.9;
  }}
  .sheet--title .byline {{
    font-family: 'Playfair Display', serif; font-size: 13.5pt;
    font-style: italic; color: #2a251e; margin-bottom: 28pt;
  }}
  .sheet--title .imprint {{
    font-family: 'Archivo', sans-serif; font-size: 7.4pt; font-weight: 700;
    letter-spacing: .26em; text-transform: uppercase; color: #1d1a16; line-height: 2;
  }}
  .sheet--title .imprint span {{ font-weight: 500; color: #9a9083; letter-spacing: .22em; }}
  .rule {{ width: 44pt; height: 1px; background: #c9b27a; margin: 18pt auto; }}

  /* copyright */
  .fine {{
    text-align: left; font-size: 7.6pt; line-height: 1.7; color: #6d6456;
    text-indent: 0 !important;
  }}
  .fine + .fine {{ margin-top: 9pt; }}

  /* epigraph */
  .sheet--epi {{ justify-content: center; }}
  .sheet--epi blockquote {{ margin: 0 auto; max-width: 20em; text-align: center; }}
  .sheet--epi p {{
    font-family: 'Playfair Display', serif; font-style: italic;
    font-size: 12.5pt; line-height: 1.5; color: #3b342a; text-align: center;
  }}
  .sheet--epi cite {{
    display: block; margin-top: 14pt; font-style: normal;
    font-family: 'Archivo', sans-serif; font-size: 7pt; font-weight: 600;
    letter-spacing: .2em; text-transform: uppercase; color: #9a9083;
  }}

  /* ---- chapter opener ---- */
  .copen {{ padding-top: 1.05in; break-before: page; }}
  .cno {{
    font-family: 'Playfair Display', serif; font-size: 10pt; font-weight: 500;
    font-style: italic; letter-spacing: .34em; text-transform: uppercase;
    color: #a9873a;
  }}
  .cno::before {{
    content: ''; display: block; width: 26pt; height: 2px;
    background: #c9a227; margin-bottom: 13pt;
  }}
  .ctitle {{
    font-family: 'Playfair Display', serif; font-weight: 600;
    font-size: 23pt; line-height: 1.14; margin: 10pt 0 0; max-width: 11em;
  }}
  .cdash {{ width: 34pt; height: 1px; background: #c9b27a; margin: 16pt 0 20pt; }}

  /* ---- furniture ---- */
  h2.sh {{
    font-family: 'Archivo', sans-serif; font-size: 8pt; font-weight: 700;
    letter-spacing: .2em; text-transform: uppercase; color: #8a6508;
    margin: 20pt 0 8pt;
  }}
  .pull {{
    margin: 20pt 0; padding: 0 0 0 14pt;
    border-left: 2px solid #c9b27a;
    font-family: 'Playfair Display', serif; font-style: italic;
    font-size: 14pt; line-height: 1.35; color: #3b342a; text-align: left;
  }}
  .case {{
    margin: 20pt 0; padding: 15pt 16pt 16pt;
    background: #f3eee3; border-top: 2px solid #8a6508;
  }}
  .case .lbl {{
    font-family: 'Archivo', sans-serif; font-size: 6.8pt; font-weight: 700;
    letter-spacing: .22em; text-transform: uppercase; color: #8a6508;
  }}
  .case h3 {{
    font-family: 'Playfair Display', serif; font-size: 13pt; font-weight: 600;
    margin: 5pt 0 9pt;
  }}
  .case p {{ font-size: 9.6pt; line-height: 1.5; }}

  .steps {{ margin: 16pt 0 0; padding: 0; list-style: none; counter-reset: s; }}
  .steps li {{
    counter-increment: s; position: relative;
    padding: 11pt 0 11pt 34pt; border-top: 1px solid #e0d7c6;
  }}
  .steps li:last-child {{ border-bottom: 1px solid #e0d7c6; }}
  .steps li::before {{
    content: counter(s, decimal-leading-zero);
    position: absolute; left: 0; top: 11pt;
    font-family: 'Playfair Display', serif; font-size: 12pt; font-weight: 700; color: #c9a227;
  }}
  .steps h4 {{ font-family: 'Archivo', sans-serif; font-size: 9pt; font-weight: 700; margin: 0 0 3pt; letter-spacing: .02em; }}
  .steps p {{ font-size: 9.5pt; line-height: 1.46; text-align: left; }}

  figure {{ margin: 20pt 0; }}
  figure svg {{ width: 100%; height: auto; display: block; }}
  .dk {{ font-family: 'Archivo', sans-serif; font-size: 6.4px; font-weight: 700; letter-spacing: .18em; fill: #9a9083; }}
  .dl {{ font-family: 'Archivo', sans-serif; font-size: 8.4px; font-weight: 500; fill: #3b342a; }}
  .dv {{ font-family: 'Archivo', sans-serif; font-size: 8px; font-weight: 700; fill: #8a6508; }}
  .bar {{ fill: #c9a227; }}
  .bar2 {{ fill: #b9ab8f; }}
  .axis {{ stroke: #ddd3c0; stroke-width: .8; }}
  .barv {{ fill: #8a6508; }}
  .bar2v {{ fill: #7d7158; }}
  .fnum {{
    font-weight: 700; color: #8a6508; letter-spacing: .1em; text-transform: uppercase;
  }}
  figcaption {{
    font-family: 'Archivo', sans-serif; font-size: 7.2pt; color: #8d8275;
    line-height: 1.5; margin-top: 7pt; letter-spacing: .01em;
  }}

  .summary {{
    margin-top: 22pt; padding: 15pt 16pt 16pt;
    border: 1px solid #ddd3c0;
  }}
  .summary .lbl {{
    font-family: 'Archivo', sans-serif; font-size: 6.8pt; font-weight: 700;
    letter-spacing: .22em; text-transform: uppercase; color: #8a6508;
  }}
  .summary ul {{ margin: 10pt 0 0; padding: 0; list-style: none; }}
  .summary li {{
    position: relative; padding-left: 15pt; font-size: 9.5pt;
    line-height: 1.5; margin-bottom: 7pt;
  }}
  .summary li:last-child {{ margin-bottom: 0; }}
  .summary li::before {{
    content: '\\25C6'; position: absolute; left: 0; top: -1pt;
    font-size: 6pt; color: #c9a227;
  }}

  .brk {{ text-align: center; color: #c9a227; margin: 15pt 0; font-size: 8pt; letter-spacing: .8em; }}

  /* ---- colophon ---- */
  .sheet--end p {{ text-align: left; font-size: 8.6pt; line-height: 1.62; color: #5d5447; }}
  .sheet--end p + p {{ text-indent: 0; margin-top: 9pt; }}
  .sheet--end .mark {{
    font-family: 'Archivo', sans-serif; font-size: 8pt; font-weight: 700;
    letter-spacing: .26em; text-transform: uppercase; color: #1d1a16; margin-bottom: 14pt;
  }}
</style></head>
<body>

<!-- half title -->
<section class="sheet sheet--mid">
  <p class="ht">{TITLE}</p>
</section>

<section class="sheet"></section>

<!-- title page -->
<section class="sheet sheet--title">
  <div>
    <h1>{TITLE}</h1>
    <div class="rule"></div>
    <p class="sub">{SUB}</p>
  </div>
  <div>
    <p class="byline">{AUTHOR}</p>
    <p class="imprint">{IMPRINT}<br><span>{CITY}</span></p>
  </div>
</section>

<!-- copyright -->
<section class="sheet sheet--end">
  <p class="fine">First published by {IMPRINT}, {CITY}, {YEAR}</p>
  <p class="fine">Copyright &#169; {YEAR} by {AUTHOR}</p>
  <p class="fine">The moral right of the author has been asserted. All rights
  reserved. No part of this publication may be reproduced, stored in a
  retrieval system or transmitted in any form without the prior written
  permission of the publisher.</p>
  <p class="fine">The case described in these pages is drawn from the author&#8217;s
  consulting practice. Identifying details have been changed.</p>
  <p class="fine">Set in Playfair Display, Source Serif 4 and Archivo.<br>
  Printed on cream 60gsm. 6 &#215; 9 inches.</p>
</section>

<!-- epigraph -->
<section class="sheet sheet--epi">
  <blockquote>
    <p>&#8220;Perfection is attained not when there is nothing more to add,
    but when there is nothing left to take away.&#8221;</p>
    <cite>Antoine de Saint-Exup&#233;ry</cite>
  </blockquote>
</section>

<article class="copen">
  <p class="cno">Four</p>
  <h1 class="ctitle">The Cost Of Being Interesting</h1>
  <div class="cdash"></div>

  {first_para_dropcap(OPENING)}
  {paras(BODY_1)}

  <div class="pull">{PULL}</div>

  {paras(BODY_2)}

  <h2 class="sh">The Subtraction Audit</h2>
  {paras(FRAMEWORK_INTRO)}

  <ol class="steps">
    {''.join(f'<li><h4>{t}</h4><p>{b}</p></li>' for t, b in STEPS)}
  </ol>

  <figure>
    {diagram_svg()}
    <figcaption><span class="fnum">Figure 4.1</span>&#8195;Eleven activities,
    the top four by revenue shown. Read each pair against itself: signage earns
    forty-one per cent of the revenue on twelve per cent of the hours, and
    stationery, the line the founder described first to anyone who asked, earns
    four on nineteen.</figcaption>
  </figure>

  <div class="case">
    <p class="lbl">In Practice</p>
    <h3>{CASE_TITLE}</h3>
    {paras(CASE)}
  </div>

  {paras(CLOSE)}

  <div class="brk">&#9670;&#8195;&#9670;&#8195;&#9670;</div>

  <div class="summary">
    <p class="lbl">The Chapter In Five Lines</p>
    <ul>{''.join(f'<li>{s}</li>' for s in SUMMARY)}</ul>
  </div>
</article>

</body></html>
"""


def build():
    html_path = os.path.join(tempfile.gettempdir(), 'mdw-sample-business.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(typographic(HTML).replace('#fav', '#faf8f5'))

    raw = os.path.join(tempfile.gettempdir(), 'mdw-sample-business-raw.pdf')
    profile = os.path.join(tempfile.gettempdir(), 'mdw-edge-pdf')
    subprocess.run([
        EDGE, '--headless=old', '--disable-gpu', '--no-sandbox',
        '--no-pdf-header-footer', f'--user-data-dir={profile}',
        '--virtual-time-budget=20000',
        f'--print-to-pdf={raw}', f'file:///{html_path.replace(chr(92), "/")}'
    ], check=False, capture_output=True, timeout=180)

    if not os.path.exists(raw):
        print('FAILED: Edge produced no PDF')
        return None

    doc = pymupdf.open(raw)

    # Edge leaves the area outside the content white. Fill every page with the
    # cream first, underneath what is already drawn, so a full-bleed trim has
    # no white hairline at the edge.
    for i, page in enumerate(doc):
        page.draw_rect(page.rect, color=None, fill=CREAM, overlay=False)

    # Running heads and folios. Real books carry them, and their absence is
    # the fastest way a PDF reads as a document rather than a book.
    # Front matter is unnumbered, and a chapter opener never takes a head.
    FIRST_TEXT_PAGE = 6          # the chapter opener
    GREY = (0.52, 0.48, 0.42)
    RULE = (0.80, 0.76, 0.68)

    for i, page in enumerate(doc):
        n = i + 1
        if n < FIRST_TEXT_PAGE:
            continue
        r = page.rect
        verso = (n % 2 == 0)

        # Folio, centred under the text block: quieter than an outer corner
        # and it survives a page that ends short.
        page.insert_text((r.width / 2 - 6, r.height - 40), str(n),
                         fontname='tiro', fontsize=8.5, color=GREY)

        if n == FIRST_TEXT_PAGE:
            continue

        head = TITLE.upper() if verso else CHAPTER.upper()
        head = ' '.join(head)          # letterspaced, the old way
        fs = 6.4
        w = pymupdf.get_text_length(head, fontname='helv', fontsize=fs)
        x = 56 if verso else r.width - 50 - w
        page.insert_text((x, 56), head, fontname='helv', fontsize=fs, color=GREY)
        y = 64
        page.draw_line(pymupdf.Point(56, y), pymupdf.Point(r.width - 50, y),
                       color=RULE, width=0.4)

    doc.set_toc([[1, TITLE, 3], [1, CHAPTER, 7]])
    doc.set_metadata({
        'title': f'{TITLE} \u2014 Sample Chapter',
        'author': AUTHOR,
        'subject': SUB,
        'keywords': 'business, strategy, small business',
    })

    out = os.path.join(OUT_DIR, 'mdwriters-business-chapter.pdf')
    doc.save(out, garbage=4, deflate=True)
    doc.close()
    print(f'{out}  {len(pymupdf.open(out))} pages  '
          f'{os.path.getsize(out) / 1024:.0f} KB')
    return out


if __name__ == '__main__':
    build()
