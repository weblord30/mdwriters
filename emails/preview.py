"""Fill an MD Writers email template with sample data and render a PNG preview.

    python preview.py delivery.html
"""
import sys, os, subprocess, glob, shutil

HERE = os.path.dirname(os.path.abspath(__file__))

SAMPLE = {
    "CLIENT_NAME":   "Dear Mrs. Adeyemi",
    "CLIENT_EMAIL":  "t.adeyemi@example.com",
    "PROJECT_TITLE": "Everyday Slow Cooking: 100 Recipes Worth The Wait",
    "FORMAT":        "6 x 9 in, full colour, print and Kindle",
    "EXTENT":        "148 pages, 41,200 words",
    "TIER":          "PREMIUM",
    "DELIVERY_DATE": "6 December 2026",
    "LINK_EXPIRY":   "30 days",
    "ACCESS_NOTE":   "Signed in as someone else? Switch accounts, or tell me and I will reshare.",
    "DOWNLOAD_URL":  "https://mdwriters.vercel.app/d/sample",
    "WHATSAPP_URL":  "https://wa.me/2347070335742",
    "SITE_URL":      "https://mdwriters.vercel.app",
    "REPLY_EMAIL":   "creative.mdwriters@gmail.com",
    "SENDER_NAME":   "Mustapha Sulaimon",
    "SENDER_ROLE":   "Founder",
    "YEAR":          "2026",
    "OPENING_LINE": (
        "It is finished. Every recipe tested on the page, every chapter in your voice, "
        "and the whole book laid out and ready for Amazon. I have included the print "
        "interior, the Kindle file, and the cover wrap built to the exact spine width "
        "for 148 pages, so there is nothing left to calculate before you upload."
    ),
    "REVISION_TERMS": (
        "Two rounds are included and the clock has not started. Read it at your own pace, "
        "gather everything in one note, and send it whenever you are ready. Small "
        "corrections come back within 48 hours."
    ),
    "SIGNOFF_LINE": (
        "Thank you for trusting me with these recipes. It was a privilege to write "
        "them down properly."
    ),
}

DELIVERABLES = [
    ("Print Interior",   "PDF, 6 x 9 in with bleed, 148pp",        "18.4 MB"),
    ("Kindle Edition",   "EPUB, reflowable, linked contents",       "4.1 MB"),
    ("Cover Wrap",       "PDF, 12.58 x 9.25 in, spine 0.333 in",    "22.7 MB"),
    ("Recipe Photography", "41 images, licensed, credits included", "96.2 MB"),
    ("KDP Upload Sheet", "Keywords, categories, blurb, pricing",    "DOCX"),
]

ROW = """
<tr>
  <td width="26" valign="top" style="padding:0 0 15px 0;">
    <span class="gold" style="font-family:Georgia,serif; font-size:12px; color:#b8860b;">&#9670;</span>
  </td>
  <td valign="top" style="padding:0 0 15px 0;">
    <div class="t-fg" style="font-family:'Segoe UI',Arial,sans-serif; font-size:13.5px; font-weight:700; color:#1c1917;">{name}</div>
    <div class="t-mute" style="font-family:'Segoe UI',Arial,sans-serif; font-size:12px; line-height:19px; color:#8c8278; padding-top:3px;">{desc}</div>
  </td>
  <td valign="top" align="right" style="padding:0 0 15px 0;">
    <span class="t-mute" style="font-family:'Segoe UI',Arial,sans-serif; font-size:11px; color:#9a9086;">{size}</span>
  </td>
</tr>"""


def render(template_path, out_html):
    html = open(template_path, encoding="utf-8").read()
    rows = "".join(ROW.format(name=n, desc=d, size=s) for n, d, s in DELIVERABLES)
    html = html.replace("{{DELIVERABLES_ROWS}}", rows)
    for key, val in SAMPLE.items():
        html = html.replace("{{%s}}" % key, val)
    open(out_html, "w", encoding="utf-8").write(html)
    return out_html


def shoot(html_path, png_path, width=680):
    edge = None
    for c in glob.glob(r"C:\Program Files*\Microsoft\Edge\Application\msedge.exe"):
        edge = c
        break
    if not edge:
        edge = shutil.which("msedge") or shutil.which("chrome")
    if not edge:
        print("No Edge/Chrome found; open the HTML manually.")
        return None
    subprocess.run([
        edge, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=2",
        "--window-size=%d,2400" % width,
        "--screenshot=" + png_path,
        html_path,
    ], check=False, capture_output=True, timeout=120)
    return png_path if os.path.exists(png_path) else None


if __name__ == "__main__":
    tpl = sys.argv[1] if len(sys.argv) > 1 else "delivery.html"
    tpl = os.path.join(HERE, "..", "src", "emails", tpl)
    stem = os.path.splitext(os.path.basename(tpl))[0]
    out_dir = os.path.join(HERE, "_preview")
    os.makedirs(out_dir, exist_ok=True)
    html = render(tpl, os.path.join(out_dir, stem + "-preview.html"))
    print("HTML:", html)
    png = shoot(html, os.path.join(out_dir, stem + "-preview.png"))
    print("PNG :", png)
