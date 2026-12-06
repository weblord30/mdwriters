# MD Writers: Rebuild Plan

Decided 6 Dec 2026. Repo `weblord30/mdwriters` (public), live at mdwriters.vercel.app.
Read this before touching the site.

## What This Is

MD Writers is the business arm: a ghostwriting and publishing house that also sells
the tools it uses on its own books. Two arms, one roof.

- **Done For You** — ghostwriting, editing, cover design, formatting, KDP publishing,
  translated editions, launch strategy.
- **Do It Yourself** — PubMate, the KDP research desk. More tools later.
- **Academic & Technical** — thesis writing, research support, and the
  implementation of programming projects, built by Redye Studio. A separate
  audience (students and researchers) on its own page, so it does not dilute the
  publishing brand. Added 6 Dec.

The bridge between them is the pitch: we are not an agency that bought software,
we are a publisher that built the tools. Each arm sells the other.

## Decisions Locked (6 Dec)

| Question | Call |
|---|---|
| Portfolio proof | **Fresh samples, purpose-built and short.** Owned outright, no KDP account behind them, no pen-name exposure. Anonymised detail from real work supports them. |
| Pricing | **Two tiers on every service.** Standard (clean Word-based interiors, simple covers) and Premium (the full designed treatment). |
| Tools | **PubMate only** for now. Section built so a second tool drops in without a redesign. |
| Stack | **Astro**, deployed to Vercel. |

## Why Fresh Samples, Not Real Titles

Mull & Iona, Koh Chang, Sal & Boa Vista and Annecy are published under four separate
pen names on four separate KDP accounts, deliberately unlinked. Showing them publicly
as MD Writers' work ties those identities to each other and to him, permanently.

So: build 3 or 4 **short** sample pieces (8 to 16 pages each) that exist only to show
style. They belong to MD Writers, carry no ASIN, and can be shown at full resolution
with no risk. Alongside them, anonymised craft detail from the real books: a map
treatment, a spine calculation, a typographic spread, described but not titled.

## Pricing Architecture

Every service gets two tiers. The entry tier stays genuinely affordable so the low
end of the market still converts. The premium tier is where the real capability lives
and should be priced like it.

**Standard** — clean, correct, unflashy. Word or Docs interior, straightforward
typography, simple cover, print-ready. The honest budget option.

**Premium** — designed. Full-colour 6x9 bleed interior, custom cartography, licensed
photography with a credits page, clickable TOC and index, drop caps and section
furniture, a cover wrap calculated to the exact spine, page-by-page visual QA.
Optionally a translated edition.

The current single-price grid (a business book at ₦20,000 next to a memoir at
₦150,000) reads as an error, not a range. Two named tiers fix that and make the
premium number make sense.

Exact figures to be set with him before the pricing page is written.

## Site Structure

```
/                   Home: positioning, both arms, proof, CTA
/services           Done For You. Every service, both tiers, what's included
/portfolio          Sample pieces at full resolution + anonymised craft detail
/pubmate            The product page. Features, tiers, Start Free into PubMate's own signup
/academic           Thesis writing, research support, project implementation (Redye Studio)
/pricing            Full price list, both tiers, add-ons. Replaces the modal
/about              Who we are, how we work, confidentiality and terms
/contact            Form + WhatsApp
```

Multi-page because the portfolio and the product page both need room to breathe, and
a single scroll cannot carry both arms without one burying the other.

## Build Order

1. **Scaffold** Astro on Vercel. Port the brand tokens. Kill the dead code.
2. **Design system** — tokens, type scale, components, dark mode, shrinking bottom nav
   on mobile per the standing rule.
3. **Home** — the positioning pass. This is the page that has to land.
4. **Services + Pricing** — two-tier architecture throughout.
5. **PubMate page** — feature case, tier table, Start Free handoff.
6. **Portfolio** — scaffold now, fill once the sample pieces are built.
7. **Sample pieces** — 3 or 4 short designed PDFs, built with the KDP pipeline.
8. **About, Contact, polish, QA.**

## Technical Debt To Clear

Carried over from the old site. All of it dies in the rebuild.

- `wa.me/7070335742` on the Memoir pricing card: missing country code, dead link.
- `2348082434420` on "View Full Portfolio": inconsistent with the other 20 links.
  **One phone number, defined once as a constant.**
- `pricing-list.pdf` referenced by the modal, does not exist. 404.
- `images/og-image.jpg` referenced by Open Graph, does not exist. Broken share preview
  on WhatsApp and LinkedIn, which is where the traffic comes from.
- Logo and favicon hotlinked to a Linktree CDN. Now saved to `brand/logo-source.jpeg`.
  **Needs redrawing as SVG**: the source is a 256px JPEG with artifacts and a baked
  background, unusable at hero size or on retina.
- `admin/` is a stub. Login stores a JWT and does nothing with it. Delete.
- `api/email/sendEmail.js` and `api/whatsapp/sendMessage.js` are 1 byte each. Delete.
- `.db/admins.json` committed with placeholder hashes; `JWT_SECRET` never set. Delete.
- `.env.local` committed to a public repo. Remove and add `.gitignore`.
- Testimonials are unattributed and unverifiable. Either source real ones with
  permission, or reframe as anonymised client quotes. Decide before launch.

## Brand

Keep. It already reads bookish and premium; it was just executed thinly.

| Token | Light | Dark |
|---|---|---|
| Background | `#faf8f5` warm cream | `#14110d` espresso |
| Foreground | `#1c1917` | `#f0ece4` |
| Accent | `#b8860b` antique gold | `#d4a017` |
| Surface | `#ffffff` | `#1f1b16` |

Type: Playfair Display (display) over Inter (body).
Logo: "MD WRITERS", heavy condensed sans, fountain-pen nib as the D, gold underline.

## Admin + Delivery (decided 6 Dec)

He already delivers by uploading to Google Drive and sharing the file with the
client's own email, so only that address can open it. Keep that. Automate it.

**One Google OAuth on his own account covers both halves:**

1. Files dropped into the admin page upload to a Drive project folder (Drive API).
2. The client's email is granted `reader` with `sendNotificationEmail: false`, so
   Google's generic notification never fires and the branded mail is the only one.
3. `webViewLink` becomes `DOWNLOAD_URL`.
4. The template sends through the **Gmail API** from his real delivery address.

Why this beats the earlier Vercel Blob idea: no 25MB attachment ceiling, no second
storage bill, files stay in the Drive he already organises, and sending through
Gmail's own API from his own address is the best deliverability available with no
app password, no Resend, and no domain verification.

**The access caveat, handled in the copy.** Per-recipient Drive sharing requires the
client to be signed in to the matching Google account. The template states this
plainly under the button and names the address, which turns a support headache into
a confidentiality selling point. If the client's address is not a Google account,
Google falls back to a one-time passcode; the `ACCESS_NOTE` token covers that case.

Delivery / sender address: **creative.mdwriters@gmail.com** (confirmed 6 Dec).
This is the account the Drive + Gmail OAuth is set up against.

Admin auth: hashed password, server-verified session. Not the old stub.

### Email templates

`emails/delivery.html` is built and visually QA'd in light and dark.
`emails/preview.py` fills sample data and screenshots via Edge headless.

Tokens: `CLIENT_NAME`, `CLIENT_EMAIL`, `PROJECT_TITLE`, `FORMAT`, `EXTENT`, `TIER`,
`DELIVERY_DATE`, `OPENING_LINE`, `DELIVERABLES_ROWS`, `DOWNLOAD_URL`, `LINK_EXPIRY`,
`ACCESS_NOTE`, `REVISION_TERMS`, `SIGNOFF_LINE`, `SENDER_NAME`, `SENDER_ROLE`,
`WHATSAPP_URL`, `SITE_URL`, `REPLY_EMAIL`, `YEAR`.

Still to build, same system: Quote/Proposal, Order Confirmed, Draft Ready For Review,
Revision Delivered, Payment Receipt.

Email build rules: tables only, critical CSS inline, 600px card, VML button for
Outlook, hidden preheader, dark-mode media query, mobile breakpoint. Render and
eyeball both modes before shipping any new template.

## Open Questions

1. Exact prices for both tiers across all services.
2. Testimonials: real and attributed, or anonymised?
3. What the 3 or 4 sample pieces should be. Suggest one cookbook spread, one travel
   guide chapter, one business-book chapter, one memoir opening, so each core service
   has a visible proof.
4. Custom domain, or stay on mdwriters.vercel.app? (Footer and sender
   currently tokenised to mdwriters.com.)
5. ~~Which Google account is the delivery address~~ Answered: creative.mdwriters@gmail.com
