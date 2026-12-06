# -*- coding: utf-8 -*-
"""Builds the two share flyers. 1080x1350 (4:5), rendered at 2x, which is the
one ratio that survives WhatsApp, Instagram and a Facebook group uncropped."""
import io, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qr import qr_svg

HERE = os.path.dirname(os.path.abspath(__file__))
EDGE = r"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
SITE = 'https://mdwriters.vercel.app'
WA   = 'wa.me/2347070335742'

FONTS = ('https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700'
         '&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600'
         '&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&display=swap')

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
body{
  background:#14110d; color:#f3efe7;
  font-family:'Source Serif 4',Georgia,serif;
  display:flex; flex-direction:column;
  padding:62px 64px 54px;
  position:relative; overflow:hidden;
}
/* a warm bloom behind the headline, so the ink is not flat black */
body::before{content:'';position:absolute;inset:-28% -20% 42% -20%;
  background:radial-gradient(ellipse at 50% 38%,rgba(184,134,11,.21),transparent 62%);}
.wrap{position:relative;z-index:1;display:flex;flex-direction:column;height:100%}
.top{display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:13px}
.mark{width:40px;height:40px}
.wordmark{font-family:'Archivo',sans-serif;font-weight:700;font-size:23px;
  letter-spacing:.17em;color:#f5f1ea}
.badge{font-family:'Archivo',sans-serif;font-size:13px;font-weight:600;
  letter-spacing:.2em;color:#14110d;background:#d4a017;
  padding:8px 15px;border-radius:2px}
.badge--quiet{background:transparent;color:#cdbb92;border:1px solid #3c342a}
.orn{display:flex;align-items:center;gap:12px;margin:52px 0 26px}
.orn::before{content:'';width:46px;height:1px;background:#4a4134}
.orn i{width:7px;height:7px;background:#d4a017;transform:rotate(45deg)}
.orn::after{content:'';flex:1;height:1px;background:linear-gradient(90deg,#4a4134,transparent)}
.eyebrow{font-family:'Archivo',sans-serif;font-size:14px;font-weight:600;
  letter-spacing:.26em;color:#c2a65f;text-transform:uppercase}
h1{font-family:'Playfair Display',serif;font-weight:600;font-size:76px;
  line-height:1.03;letter-spacing:-.012em;margin-top:22px;color:#f7f3ec}
h1 em{font-style:italic;color:#e3bd55;font-weight:500}
.lede{font-size:25px;line-height:1.52;color:#bdb3a4;margin-top:26px;max-width:830px}
.rule{height:1px;background:#332c23;margin:38px 0 0}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px 44px;margin-top:34px}
.it{display:flex;gap:13px;align-items:flex-start}
.it span{color:#d4a017;font-size:19px;line-height:1.5;flex:none}
.it p{font-size:22px;line-height:1.5;color:#ddd5c8}
.colh{font-family:'Archivo',sans-serif;font-size:13px;font-weight:600;
  letter-spacing:.22em;color:#8d8171;text-transform:uppercase;margin-bottom:16px}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:46px;margin-top:36px}
.cols li{list-style:none;font-size:21px;line-height:1.85;color:#ddd5c8}
.cols li::before{content:'';display:inline-block;width:5px;height:5px;
  background:#b8860b;transform:rotate(45deg);margin-right:13px;vertical-align:3px}
.price{display:flex;gap:40px;margin-top:34px;align-items:flex-end}
.price div{display:flex;flex-direction:column;gap:5px}
.price .k{font-family:'Archivo',sans-serif;font-size:12px;font-weight:600;
  letter-spacing:.2em;color:#8d8171;text-transform:uppercase}
.price .v{font-family:'Playfair Display',serif;font-size:40px;color:#f0e6d2}
.price .n{font-size:18px;color:#9a9083;padding-bottom:8px}
.foot{display:flex;align-items:center;gap:28px;margin-top:40px;
  border-top:1px solid #332c23;padding-top:30px}
.qr{width:212px;height:212px;flex:none;background:#fbf8f2;padding:11px;border-radius:4px}
.qr svg{display:block;width:100%;height:100%}
.fc{flex:1}
.scan{font-family:'Archivo',sans-serif;font-size:14px;font-weight:600;
  letter-spacing:.2em;color:#d4a017;text-transform:uppercase}
.fc h3{font-family:'Playfair Display',serif;font-size:31px;font-weight:600;
  color:#f3efe7;margin-top:9px;line-height:1.25}
.fc p{font-size:19px;color:#a89e90;margin-top:11px;line-height:1.5}
.fc b{color:#ded5c6;font-weight:600}
.share{font-family:'Archivo',sans-serif;font-size:13px;font-weight:600;
  letter-spacing:.18em;color:#a2927a;text-transform:uppercase;
  margin-top:26px;text-align:center}
'''


def page(body):
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link rel="stylesheet" href="{FONTS}">'
            f'<style>{CSS}</style></head><body><div class="wrap">{body}</div></body></html>')


# ----------------------------------------------------------------- flyer one
GHOST_ITEMS = [
    'Written In Your Voice, From Your Notes Or A Call',
    'Cookbooks, Memoirs, Guides, Business, Children&rsquo;s',
    'Typeset And Print-Ready, Not A Rough Draft',
    'Cover Built To Your Exact Spine Width',
    'Clickable Contents, Real Index, Custom Maps',
    'Corrections Always Free, For As Long As It Takes',
]

ghost = f'''
<div class="top">
  <div class="brand">{MARK}<div class="wordmark">MD WRITERS</div></div>
  <div class="badge">THIS DECEMBER</div>
</div>
<div class="mid">
  <div class="orn"><i></i></div>
  <p class="eyebrow">Ghostwriting &amp; Publishing</p>
  <h1>Finish The Year<br/>With <em>Your Name</em><br/>On A Book.</h1>
  <p class="lede">You talk. We write it, design it and hand you files that are
  ready to print or upload. A real book, not a document with a cover on it.</p>
  <div class="grid">
    {''.join(f'<div class="it"><span>&#9670;</span><p>{t}</p></div>' for t in GHOST_ITEMS)}
  </div>
  <div class="price">
    <div><span class="k">Standard From</span><span class="v">&#8358;8,000</span></div>
    <div><span class="k">Premium From</span><span class="v">&#8358;16,000</span></div>
    <span class="n">Five Titles Or More, Discounts Apply</span>
  </div>
</div>
<div class="foot">
  <div class="qr">{qr_svg(SITE)}</div>
  <div class="fc">
    <p class="scan">Scan To See The Work</p>
    <h3>mdwriters.vercel.app</h3>
    <p>Four full sample chapters to read, every price in the open, and a
    WhatsApp button that reaches a person. <b>{WA}</b></p>
  </div>
</div>
'''

# ----------------------------------------------------------------- flyer two
WRITING = ['Full Project Write-Up', 'Chapter By Chapter', 'Proposal Writing',
           'Editing &amp; Formatting', 'Defence Slides', 'SIWES / SWEP Reports']
BUILD = ['Data Collection', 'SPSS, Python Or R', 'Web Applications',
         'Mobile Apps &amp; PWA', 'Machine Learning', 'System Documentation']

acad = f'''
<div class="top">
  <div class="brand">{MARK}<div class="wordmark">MD WRITERS</div></div>
  <div class="badge badge--quiet">NOW TAKING PROJECTS</div>
</div>
<div class="mid">
  <div class="orn"><i></i></div>
  <p class="eyebrow">Academic Writing &amp; Project Development</p>
  <h1>The Write-Up<br/><em>And</em> The Working<br/>Project.</h1>
  <p class="lede">Most places do one or the other. You write the code and nobody
  can explain it, or you get a beautiful document describing a system that does
  not exist. We do both, from one place.</p>
  <div class="cols">
    <div>
      <p class="colh">The Document</p>
      <ul>{''.join(f'<li>{t}</li>' for t in WRITING)}</ul>
    </div>
    <div>
      <p class="colh">Data &amp; Implementation</p>
      <ul>{''.join(f'<li>{t}</li>' for t in BUILD)}</ul>
    </div>
  </div>
  <div class="price">
    <div><span class="k">Pricing</span><span class="v">Quoted By Scope</span></div>
    <span class="n">Your Department, Your Topic, Your Supervisor&rsquo;s List.<br/>
    Broken Into Parts, So You Can Drop What You Will Do Yourself.</span>
  </div>
</div>
<div class="foot">
  <div class="qr">{qr_svg(SITE + '/academic')}</div>
  <div class="fc">
    <p class="scan">Scan For The Full List</p>
    <h3>mdwriters.vercel.app/academic</h3>
    <p>Chapter by chapter, or the whole thing. Pay as your supervisor returns
    corrections. <b>{WA}</b></p>
  </div>
</div>
<p class="share">Know Someone In Their Final Year? Please Share This.</p>
'''


def render(name, html):
    hp = os.path.join(HERE, name + '.html')
    io.open(hp, 'w', encoding='utf-8').write(html)
    out = os.path.join(HERE, name + '.png').replace('\\', '/')
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=2', '--window-size=1080,1350',
                    '--virtual-time-budget=12000', '--screenshot=' + out,
                    'file:///' + hp.replace('\\', '/')],
                   capture_output=True)
    print(name, os.path.getsize(out) if os.path.exists(out) else 'MISSING')


render('flyer-ghostwriting', page(ghost))
render('flyer-academic', page(acad))
