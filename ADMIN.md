# Admin And Delivery

The delivery desk lives at `/admin`. It is `noindex`, password protected, and
nothing links to it from the public site.

## What It Does

1. You upload the finished work to Google Drive, exactly as you already do.
2. You paste the Drive link into the form and write the email around it.
3. On send it grants the client's address view access, suppresses Google's own
   notification, renders the branded template and sends it from
   `creative.mdwriters@gmail.com` through the Gmail API.

Replies land in the normal inbox, because the mail really is from that account.

## Why The File Is Not Uploaded Through The Site

Vercel caps a serverless request body at about 4.5 MB. A full-colour print
interior is routinely 20 MB and a photo set can be 100 MB. Uploading through
Drive and pasting the link sidesteps the limit entirely and keeps your existing
habit intact.

## Setup, Once

### 1. Password and session secret

```bash
node scripts/hash-password.mjs "a long password you will remember"
```

Put the two lines it prints into `.env` and into the Vercel project's
environment variables.

### 2. Google OAuth client

In the Google Cloud console, on the project you want to own this:

- Enable the **Google Drive API** and the **Gmail API**.
- OAuth consent screen: External, publishing status can stay in Testing, and
  add `creative.mdwriters@gmail.com` as a test user.
- Credentials → Create credentials → OAuth client ID → **Web application**.
- Authorised redirect URIs, both of them:
  - `http://localhost:4321/api/google/callback`
  - `https://mdwriters.vercel.app/api/google/callback`

Copy the client id and secret into `.env`.

> In Testing mode a refresh token expires after seven days. Once the flow is
> working, publish the consent screen so the token stops expiring. The scopes
> are sensitive, so Google may ask questions; until then, re-running step 3
> takes a minute.

### 3. Refresh token

Run `npm run dev`, sign in at `/admin`, then visit `/api/google/auth`. Consent
as `creative.mdwriters@gmail.com`. The callback prints the refresh token once.
Put it in `.env` as `GOOGLE_REFRESH_TOKEN` and in Vercel, then redeploy.

## The Email Template

Source: `src/emails/delivery.html`. Plain HTML with `{{TOKEN}}` placeholders so
the same file serves the live preview, the sender, and the offline renderer.

To eyeball it with sample data and get a PNG:

```bash
python emails/preview.py delivery.html
```

Tables only, inline styles, a VML button for Outlook, a hidden preheader, a
dark-mode variant and a mobile breakpoint. A plain-text part is generated
automatically at send time, which matters for spam scoring.

## Fields

| Field | Notes |
|---|---|
| Greeting | Written in full, e.g. `Dear Mrs. Adeyemi` |
| Client email | The only address the file is shared with |
| Drive link | Full link or bare file id, both work |
| Link in the email | Optional override, defaults to the Drive link |
| Deliverables | One per line: `Name \| description \| size`. Blank lists the Drive file alone |
| Opening | The part they actually read. Keep it specific |

## If Something Fails

Errors report how far the run got. If it says shared but not sent, re-sending
is safe: granting the same permission twice is a no-op.
