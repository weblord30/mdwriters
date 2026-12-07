# -*- coding: utf-8 -*-
"""Builds the two share flyers. 1080x1350 (4:5) at 2x, the one ratio that posts
uncropped to WhatsApp status, Instagram and a Facebook group.

Loud on purpose: these compete in a feed, not on a wall. Big display type, one
gold slab per flyer as the eye's entry point, real pages from the sample books
as proof, and a solid gold footer so the QR reads as the obvious next move.
"""
import base64, io, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qr import qr_svg

HERE = os.path.dirname(os.path.abspath(__file__))
EDGE = r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
SITE = 'https://mdwriters.vercel.app'
WA   = 'wa.me/2347070335742'

FONTS = ('https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900'
         '&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600'
         '&family=Playfair+Display:ital,wght@0,500;0,600;0,700;0,800;0,900;1,600;1,700&display=swap')


def b64(name):
    with open(os.path.join(HERE, 'plates', name), 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode()


MARK = '''<svg viewBox="0 0 32 32" class="mark">
  <g transform="translate(10 4)" fill="none" stroke="#d4a017" stroke-width="2.1" stroke-linejoin="round">
    <path d="M6 0.9 L11.4 6.6 C11.9 10.1 9.8 14.1 6 17.1 C2.2 14.1 0.1 10.1 0.6 6.6 Z"/>
    <path d="M6 7.1 L6 17.1" stroke-linecap="round"/>
  </g>
  <circle cx="16" cy="9.6" r="1.5" fill="#d4a017"/>
  <rect x="8" y="25" width="16" height="1.6" fill="#d4a017"/>
</svg>'''

CSS = '''
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px}
body{background:#100e0a;color:#f5f1e9;font-family:'Source Serif 4',Georgia,serif;
  position:relative;overflow:hidden}
/* a gold wash top-left and a deep fade bottom-right, so the ink has direction */
body::before{content:'';position:absolute;width:1300px;height:1000px;left:-280px;top:-400px;
  background:radial-gradient(ellipse at center,rgba(212,160,23,.30),transparent 64%)}
body::after{content:'';position:absolute;inset:0;
  background:linear-gradient(160deg,transparent 40%,rgba(0,0,0,.55) 100%)}
.wrap{position:relative;z-index:2;height:100%;display:flex;flex-direction:column;
  padding:56px 62px 0}

/* ---------- masthead ---------- */
.top{display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:12px}
.mark{width:38px;height:38px}
.wordmark{font-family:'Archivo',sans-serif;font-weight:800;font-size:21px;
  letter-spacing:.19em;color:#f7f3ec}
.kicker{font-family:'Archivo',sans-serif;font-size:13px;font-weight:800;
  letter-spacing:.17em;color:#100e0a;background:#e9b324;padding:9px 16px;
  text-transform:uppercase;transform:rotate(-1.4deg);box-shadow:0 6px 22px rgba(233,179,36,.28)}
.kicker--quiet{background:transparent;color:#e3bd55;border:1.5px solid #6a5a35;
  transform:none;box-shadow:none}

/* ---------- headline ---------- */
.eyebrow{font-family:'Archivo',sans-serif;font-size:13.5px;font-weight:700;
  letter-spacing:.3em;color:#c9a94f;text-transform:uppercase;
  display:flex;align-items:center;gap:14px}
.eyebrow::after{content:'';flex:1;height:1px;
  background:linear-gradient(90deg,#6a5a35,transparent)}
h1{font-family:'Playfair Display',serif;font-weight:700;font-size:92px;
  line-height:.98;letter-spacing:-.021em;color:#fff;margin-top:20px}
h1 .slab{background:#e9b324;color:#100e0a;padding:0 14px 6px;
  display:inline-block;line-height:.94;transform:rotate(-.8deg);margin:4px 0}
h1 em{font-style:italic;color:#f0c95d;font-weight:700}
.lede{font-size:25px;line-height:1.5;color:#c6bcab;margin-top:26px;max-width:700px}
.lede b{color:#f2e9d6;font-weight:600}

/* ---------- books ---------- */
.books{position:absolute;right:-44px;top:392px;width:560px;height:520px;z-index:1}
.books img{position:absolute;border-radius:3px;
  box-shadow:0 30px 60px rgba(0,0,0,.72),0 0 0 1px rgba(255,255,255,.07)}
.books img:nth-child(1){width:244px;left:0;top:96px;transform:rotate(-9deg)}
.books img:nth-child(2){width:268px;left:150px;top:0;transform:rotate(3.5deg)}
.books img:nth-child(3){width:238px;left:338px;top:118px;transform:rotate(12deg)}

/* ---------- lists ---------- */
.stamp{position:absolute;left:152px;top:330px;width:186px;height:186px;border-radius:50%;
  background:#e9b324;color:#100e0a;transform:rotate(-11deg);z-index:4;
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  box-shadow:0 14px 40px rgba(0,0,0,.6);border:3px solid #100e0a;text-align:center}
.stamp b{font-family:'Playfair Display',serif;font-size:58px;font-weight:800;line-height:.9}
.stamp span{font-family:'Archivo',sans-serif;font-size:13px;font-weight:800;
  letter-spacing:.11em;text-transform:uppercase;line-height:1.3;margin-top:7px}
.ticks{margin-top:36px;display:flex;flex-direction:column;gap:15px;max-width:478px}
.tick{display:flex;gap:14px;align-items:flex-start}
.tick svg{width:23px;height:23px;flex:none;margin-top:4px}
.tick p{font-size:22px;line-height:1.38;color:#e2d9c9}
.tick b{color:#fff;font-weight:600}

.punch{font-family:'Playfair Display',serif;font-style:italic;font-weight:600;
  font-size:38px;line-height:1.22;color:#e9b324;margin-top:30px;max-width:520px;
  position:relative;z-index:3}
.panels{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px}
.panel{background:rgba(255,255,255,.045);border:1px solid rgba(233,179,36,.22);
  border-radius:5px;padding:22px 24px 24px}
.panel--lit{background:rgba(233,179,36,.1);border-color:rgba(233,179,36,.42)}
.panel h4{font-family:'Archivo',sans-serif;font-size:12.5px;font-weight:800;
  letter-spacing:.2em;color:#e9b324;text-transform:uppercase}
.panel li{list-style:none;font-size:19.5px;line-height:1.5;color:#ded5c5;
  margin-top:9px;padding-left:19px;position:relative}
.panel li::before{content:'';position:absolute;left:0;top:11px;width:6px;height:6px;
  background:#b8860b;transform:rotate(45deg)}
.panel li:first-of-type{margin-top:17px}

/* ---------- price strip ---------- */
.strip{display:flex;align-items:center;gap:28px;margin-top:34px;position:relative;z-index:3;
  background:rgba(16,14,10,.72);
  border-top:1px solid rgba(233,179,36,.26);
  border-bottom:1px solid rgba(233,179,36,.26);padding:17px 0}
.strip .k{font-family:'Archivo',sans-serif;font-size:11.5px;font-weight:800;
  letter-spacing:.2em;color:#9a8c6e;text-transform:uppercase;display:block}
.strip .v{font-family:'Playfair Display',serif;font-size:42px;font-weight:700;
  color:#fff;line-height:1.1}
.strip .v em{display:block;font-style:normal;font-family:'Archivo',sans-serif;
  font-size:14px;font-weight:800;letter-spacing:.17em;text-transform:uppercase;
  color:#e9b324;margin-top:5px}
.strip .sep{width:1px;height:48px;background:rgba(233,179,36,.26)}
.strip .n{font-size:18px;line-height:1.4;color:#a89c88;margin-left:auto;text-align:right}

/* ---------- gold footer ---------- */
.spacer{flex:1}
.foot{margin:0 -62px;background:#e9b324;color:#100e0a;
  padding:19px 62px;display:flex;align-items:center;gap:26px}
.qr{width:174px;height:174px;flex:none;background:#fff;padding:10px;border-radius:3px}
.qr svg{display:block;width:100%;height:100%}
.fc{flex:1}
.scan{font-family:'Archivo',sans-serif;font-size:13px;font-weight:800;
  letter-spacing:.2em;text-transform:uppercase;color:#6b4e06}
.fc h3{font-family:'Archivo',sans-serif;font-size:30px;font-weight:800;
  letter-spacing:-.01em;margin-top:7px;color:#100e0a}
.fc p{font-size:18.5px;line-height:1.45;color:#3d2f10;margin-top:9px}
.fc p b{font-weight:700;color:#100e0a}
.wa{display:inline-flex;align-items:center;gap:9px;margin-top:12px;
  background:#100e0a;color:#e9b324;padding:10px 17px;border-radius:3px;
  font-family:'Archivo',sans-serif;font-weight:700;font-size:18px;letter-spacing:.01em}
.wa svg{width:19px;height:19px}
.rail{display:flex;align-items:flex-start;gap:0;margin-top:28px;position:relative}
.rail::before{content:'';position:absolute;left:28px;right:28px;top:27px;height:2px;
  background:linear-gradient(90deg,#6a5a35,#e9b324,#6a5a35)}
.stage{flex:1;text-align:center;position:relative;z-index:2}
.stage i{display:flex;width:56px;height:56px;margin:0 auto;border-radius:50%;
  background:#100e0a;border:2px solid #e9b324;color:#e9b324;align-items:center;
  justify-content:center;font-family:'Archivo',sans-serif;font-weight:800;font-size:22px;
  font-style:normal}
.stage--on i{background:#e9b324;color:#100e0a}
.stage p{font-family:'Archivo',sans-serif;font-size:15px;font-weight:700;
  letter-spacing:.07em;text-transform:uppercase;color:#ded5c5;margin-top:13px}
.offer{margin-top:36px}
.offer h4{font-family:'Archivo',sans-serif;font-size:12.5px;font-weight:800;
  letter-spacing:.2em;color:#e9b324;text-transform:uppercase;margin-bottom:14px}
.offer ul{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px 26px}
.offer li{list-style:none;font-size:20px;line-height:1.35;color:#e4dbcb;
  padding-left:19px;position:relative}
.offer li::before{content:'';position:absolute;left:0;top:9px;width:6px;height:6px;
  background:#e9b324;transform:rotate(45deg)}
.build{font-family:'Playfair Display',serif;font-style:italic;font-weight:600;
  font-size:26px;color:#e9b324;margin-top:20px}
.depts{margin-top:30px;border-top:1px solid rgba(233,179,36,.22);padding-top:20px;
  font-family:'Archivo',sans-serif;font-size:15.5px;font-weight:600;letter-spacing:.09em;
  color:#bdae8e;text-transform:uppercase;line-height:1.75}
.depts b{color:#e9b324;font-weight:800}
.share{background:#e9b324;color:#100e0a !important;color:#e9b324;margin:0 -62px;
  font-family:'Archivo',sans-serif;font-size:15px;font-weight:900;
  letter-spacing:.14em;text-transform:uppercase;text-align:center;padding:15px;
  border-top:2px solid #100e0a}
'''

TICK = ('<svg viewBox="0 0 24 24" fill="none" stroke="#e9b324" stroke-width="2.4" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="m4 12.5 5 5L20 6.5"/></svg>')

WAICON = ('<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.4A10 10 0 1 0 12 2Zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-1.7-.1a12 12 0 0 1-5.6-4.9c-.4-.7-.7-1.5-.7-2.2 0-.8.4-1.4.8-1.7.2-.2.4-.3.6-.3h.5c.2 0 .4 0 .6.4l.8 1.9c.1.2 0 .4-.1.5l-.4.5c-.1.2-.3.3-.1.6.3.5.8 1.2 1.4 1.7.8.7 1.4.9 1.7 1 .2.1.4.1.5-.1l.7-.8c.2-.2.3-.2.5-.1l1.8.9c.2.1.4.2.4.3.1.2.1.6 0 1.2Z"/></svg>')


def page(body):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link rel="stylesheet" href="{FONTS}">'
            f'<style>{CSS}</style></head><body><div class="wrap">{body}</div></body></html>')


def ticks(items):
    return ''.join(f'<div class="tick">{TICK}<p>{t}</p></div>' for t in items)


# ============================================================ flyer one
GHOST = [
    '<b>Your name, a pen name, or your company&rsquo;s.</b> You decide what goes on the cover.',
    'Cookbooks, memoirs, business books, guides, children&rsquo;s books.',
    'Typeset, print-ready and KDP-ready. Not a draft with a cover on it.',
    '<b>Corrections are free. Always.</b> For as long as it takes.',
]

ghost = f'''
<div class="top">
  <div class="brand">{MARK}<div class="wordmark">MD WRITERS</div></div>
  <div class="kicker">Finish It Before The Year Does</div>
</div>
<div style="margin-top:46px">
  <p class="eyebrow">Ghostwriting &amp; Publishing</p>
  <h1>We Write It.<br/><span class="slab">You Own It.</span><br/>Any Name<br/>You Like.</h1>
</div>
<div class="books">
  <img src="{b64('bk-memoir.png')}" alt=""/>
  <img src="{b64('bk-cook.png')}" alt=""/>
  <img src="{b64('bk-travel.png')}" alt=""/>
  <div class="stamp"><b>4</b><span>Full Chapters<br/>Free To Read</span></div>
</div>
<div class="ticks">{ticks(GHOST)}</div>
<p class="punch">Nobody ever has<br/>to know we were here.</p>
<div class="spacer"></div>
<div class="strip">
  <div><span class="k">Standard From</span><span class="v">&#8358;8,000</span></div>
  <div class="sep"></div>
  <div><span class="k">Premium From</span><span class="v">&#8358;16,000</span></div>
  <p class="n">Five titles or more,<br/>discounts apply</p>
</div>
<div class="foot" style="margin-top:28px">
  <div class="qr">{qr_svg(SITE)}</div>
  <div class="fc">
    <p class="scan">Scan It. Read A Whole Chapter Free</p>
    <h3>mdwriters.vercel.app</h3>
    <p>Four full sample chapters, and every price in the open.</p>
    <span class="wa">{WAICON}{WA}</span>
  </div>
</div>
'''

# ============================================================ flyer two
OFFER = [
    'Full Project Write-Up', 'Chapter By Chapter', 'Proposal Writing',
    'Literature Review', 'Questionnaire Design', 'Data Collection',
    'Statistical Analysis', 'Editing &amp; Formatting', 'Referencing &amp; Citations',
    'Defence Slides', 'SIWES / SWEP Reports', 'Seminar Papers',
]

STAGES = [('1', 'Topic'), ('2', 'Proposal'), ('3', 'Chapters'),
          ('4', 'Data'), ('5', 'Defence')]

acad = f"""
<div class="top">
  <div class="brand">{MARK}<div class="wordmark">MD WRITERS</div></div>
  <div class="kicker">Now Taking Projects</div>
</div>
<div style="margin-top:42px">
  <p class="eyebrow">Academic Writing &amp; Project Development</p>
  <h1 style="font-size:100px">From Topic<br/><span class="slab">To Defence.</span></h1>
</div>
<p class="lede" style="max-width:900px;font-size:23.5px;margin-top:20px">
  Every department, every stage. Four hundred questionnaires or none at all. Take
  the whole project off your hands, or only the part that is holding you up.</p>
<div class="rail">
  {''.join(f'<div class="stage stage--on"><i>{n}</i><p>{t}</p></div>' for n, t in STAGES)}
</div>
<div class="offer" style="margin-top:26px">
  <h4>What We Take On</h4>
  <ul>{''.join(f'<li>{t}</li>' for t in OFFER)}</ul>
</div>
<p class="build">Need a working system, app or model as well? We build that too.</p>
<p class="depts" style="margin-top:18px;padding-top:17px">Education &middot; Sociology &middot; Mass Comm &middot; Nursing &middot;
  Accounting &middot; Business Admin &middot; Agriculture &middot; Law &middot;
  Political Science &middot; Engineering &middot; Computer Science &middot;
  <b>And Yours</b></p>
<div class="spacer"></div>
<div class="strip">
  <div><span class="k">Pricing</span><span class="v">Quoted By Scope
    <em>Not A Price List</em></span></div>
  <p class="n">Broken into parts, so you can drop<br/>anything you would rather do yourself</p>
</div>
<div class="foot" style="margin-top:22px">
  <div class="qr">{qr_svg(SITE + '/academic')}</div>
  <div class="fc">
    <p class="scan">Scan For The Full List</p>
    <h3>mdwriters.vercel.app/academic</h3>
    <p>Chapter by chapter works too, paid as your supervisor returns corrections.</p>
    <span class="wa">{WAICON}{WA}</span>
  </div>
</div>
<p class="share">Know Someone In Their Final Year? Please Share This</p>
"""


def render(name, html):
    hp = os.path.join(HERE, name + '.html')
    io.open(hp, 'w', encoding='utf-8').write(html)
    out = os.path.join(HERE, name + '.png').replace('\\', '/')
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=2', '--window-size=1080,1350',
                    '--virtual-time-budget=15000', '--screenshot=' + out,
                    'file:///' + hp.replace('\\', '/')], capture_output=True)
    print(name, os.path.getsize(out) if os.path.exists(out) else 'MISSING')


render('flyer-ghostwriting', page(ghost))
render('flyer-academic', page(acad))
