# Champions Home Care — Form Bridge (backend)

Built Dec 23, 2026 (~00:07–00:19 CT) for Sam's Dec 26, 2026 deadline: the Champions website must take caregiver applications and client consultation requests with nothing dropped. Follows the Sam Mac Cruises CRM bridge pattern (Dec 21, 2026): public POST endpoint → durable store → email to Sam's inbox.

This file covers the BACKEND only. No website files were touched by this build. The front-end wiring is Chad's step, specified exactly at the end of this file.

## Supabase project

- Name: Champions Home Care (its OWN project — Champions leads never live in another business's project)
- Project ref: `efbmvfelhxqtiutaowpr`
- Org: Sam's org (`yhxkxuckjszolvdwmska`)
- Region: us-east-1
- Status at creation: ACTIVE_HEALTHY (created 2026-12-23 via the Supabase Management API, using the custom.supabase connector credential)
- The project's database password was randomly generated during API creation and was not stored anywhere. Nothing in this bridge needs it (all access runs through the Management API token or the function's service role key).

## Table: public.leads

| Column | Type | Notes |
| --- | --- | --- |
| id | bigint identity | primary key |
| created_at | timestamptz | default now() |
| kind | text | 'consultation' or 'application' (check constraint) |
| name | text | required (enforced by the endpoint) |
| phone | text | required in practice (endpoint enforces) |
| email | text | nullable |
| who_needs_care | text | nullable — consultation `who` |
| help_type | text | nullable — consultation `help` |
| best_time | text | nullable — consultation `time` |
| area | text | nullable — application "Where in Houston do you live?" |
| experience | text | nullable — application experience/message |
| notes | text | nullable |
| status | text | default 'new' |
| source | text | default 'champions-site' |
| alerted_at | timestamptz | nullable — stamped by the email relay after a successful send |

RLS: ON. Exactly one policy: `anon_insert_only` — FOR INSERT TO anon WITH CHECK (true). Anon can insert only; the Edge Function inserts with the service role key, which Supabase injects into the function environment automatically. No key is stored in this repo or in the website code.

## Endpoint: champions-lead Edge Function

- URL: `https://efbmvfelhxqtiutaowpr.supabase.co/functions/v1/champions-lead`
- Status: ACTIVE, version 1, verify_jwt = false (public form endpoint; validation + honeypot are the guards)
- Source: `~/workspace/champions-concepts/bridge/champions-lead/index.ts`; deploy script: `~/workspace/champions-concepts/bridge/deploy_function.py` (Management API multipart deploy, same route the Cruises bridge used)
- Method: POST only (OPTIONS handled for CORS preflight)
- CORS: reflects the request origin only when it is one of `https://sammacford.github.io`, `https://championshomecaretx.com`, `https://www.championshomecaretx.com`; otherwise falls back to the GitHub Pages origin
- Body limit: 16 KB (HTTP 413 over). Malformed JSON → HTTP 400.
- Validation: `kind` must be "consultation" or "application"; `name` required; `phone` required with at least 7 digits; a present email must look like an email address. Failures return HTTP 400 with a JSON error code (`kind_required`, `name_required`, `phone_required`, `email_invalid`).
- Honeypot: a hidden field named `website`. If it arrives filled, the function returns `{"ok": true}` and stores NOTHING.
- Success: HTTP 200, body `{"ok": true, "ref": "CHC-<id>"}` — the front-end can show the ref as the visitor's confirmation reference.
- Field length caps: kind 20, name 200, phone 60, email 200, who 100, help 200, time 100, area 200, notes/experience 2000 characters.

Accepted JSON keys:
- Consultation: `kind`, `name`, `phone`, `who`, `help`, `time`, `notes` (also accepts `message` as an alias for `notes`), `website` (honeypot, always empty)
- Application: `kind`, `name`, `phone`, `email` (optional), `area`, `experience` (also accepts `message` as an alias), `notes`, `website` (honeypot, always empty)

## Email leg: VM relay (why, and how it works)

Sam's stack has no mail-provider API key a Supabase function can use (the Friend stack's Resend key exists only inside that service's Render environment and is not retrievable from here), so the function stores and the alert email is sent by a relay on this VM:

- Script: `~/workspace/champions-concepts/bridge/relay.py`
- Schedule: cron job `champions-lead-email-relay`, every 5 minutes, owner goal:sam-mac-companion
- Each run: reads rows with `alerted_at IS NULL` via the custom.supabase helper, sends each to **samdford1@gmail.com** through the Gmail connector from the sammacent account (verified sending Dec 22, 2026), then stamps `alerted_at`. A failed send leaves the row unstamped and the next run retries — a stored lead is never dropped.
- Subjects, exactly: `New Champions consultation request — <name>` / `New Champions caregiver application — <name>`. The body carries the full submission plus the CHC reference.
- Steady-state alert latency is therefore up to ~5 minutes after a submission. The durable store is the guarantee; the email is the alert. Upgrade path if Sam ever wants the send inside the function: put a Resend API key in the function's secrets and add the send call — the endpoint, table, and front-end do not change.

## End-to-end proof (Dec 23, 2026, ~00:16–00:18 CT)

All through the real public endpoint, the real database, and the real mailbox:

1. POST consultation (TEST data, Origin https://sammacford.github.io) → HTTP 200 `{"ok": true, "ref": "CHC-1"}`.
2. POST application (TEST data, Origin https://championshomecaretx.com) → HTTP 200 `{"ok": true, "ref": "CHC-2"}`.
3. POST with the honeypot `website` filled → HTTP 200 `{"ok": true}` with NO ref; the read-back showed it stored nothing.
4. POST with a name but no phone → HTTP 400 `{"ok": false, "error": "phone_required"}`.
5. CORS preflight from https://sammacford.github.io → HTTP 204 with `Access-Control-Allow-Origin: https://sammacford.github.io`.
6. Service-role read-back showed exactly the two TEST rows, every submitted field intact (consultation: who "My parent", help "Personal care", time "Morning"; application: area "Katy", email, experience), status 'new', source 'champions-site'.
7. Relay run: sent both emails to samdford1@gmail.com — Gmail message ids `1a2a18c11d357f28` (consultation, subject "New Champions consultation request — TEST Tiffany — delete me") and `1a2a18c1e1b93c9e` (application, subject "New Champions caregiver application — TEST Tiffany — delete me"), verified in the sender account's sent mail; `alerted_at` stamped on both rows (2026-12-23 06:17:22 / 06:17:25 UTC).
8. The two TEST rows were then deleted and the table confirmed empty (count = 0); a follow-up relay run found 0 pending and sent nothing (no duplicates).

Proof boundary: the sent copies prove dispatch into Gmail addressed to samdford1@gmail.com. Reading Sam's samdford1 inbox back through the connector is not currently possible (that account's Gmail connection has needed reauthorization since Dec 21) — inbox-side confirmation rides Sam reconnecting that account, which is already an open item with him.

## Front-end wiring — EXACT changes for Chad (the only website work left)

Endpoint for both forms: `https://efbmvfelhxqtiutaowpr.supabase.co/functions/v1/champions-lead` — POST, `Content-Type: application/json`, no API key or login needed.

### 1. Consultation form (index.html — the form inside #consultation)

Today its onsubmit builds an `sms:` link to (346) 207-2323 and sends NOTHING to Champions. Replace that handler: keep collecting the same FormData fields (the form's existing field names already match the endpoint — `who`, `help`, `time`, `name`, `phone`, `notes`), and POST them as JSON with `kind: "consultation"` and the honeypot `website: ""`. No field renames needed on this form. On success show the existing thank-you/feedback area (and the returned ref, e.g. "Your reference: CHC-7"); on failure, keep the current fallback text that tells the visitor to call (346) 207-2323, and leave the form filled so they can retry. Remove the `sms:` redirect entirely.

```js
document.querySelector('#consultation form').onsubmit = async (e) => {
  e.preventDefault();
  const f = Object.fromEntries(new FormData(e.target));
  try {
    const res = await fetch("https://efbmvfelhxqtiutaowpr.supabase.co/functions/v1/champions-lead", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        kind: "consultation",
        name: f.name, phone: f.phone,
        who: f.who, help: f.help, time: f.time, notes: f.notes,
        website: "" // honeypot — always empty
      })
    });
    const data = await res.json();
    if (!res.ok || !data.ok) throw new Error(data.error || "send_failed");
    // success: show the existing #feedback block; include data.ref if you show a reference
    document.querySelector('#feedback').hidden = false;
  } catch (err) {
    // failure: show the call-us fallback, keep the visitor's entries in place
    document.querySelector('#feedback').hidden = false;
  }
};
```

(Chad: set the feedback wording on success vs failure as part of the wiring — the endpoint distinguishes them via the HTTP status; the current single feedback text is the texting-app wording and needs replacing either way.)

### 2. Caregiver application form (caregiver-jobs.html — #jobForm)

Today its submit handler only shows the thanks box and drops the data. The inputs have ids but no `name` attributes (`#jname`, `#jphone`, `#jarea`, `#jexp`) — either read the values by id in the handler (no HTML change needed) or add matching names. POST JSON with `kind: "application"` and the honeypot. There is no email field on this form; the endpoint accepts one optionally if Chad ever adds it, but do NOT add fields as part of this wiring — send exactly what the form collects today.

```js
var f = document.getElementById('jobForm');
f.addEventListener('submit', function (e) {
  e.preventDefault();
  if (!f.checkValidity()) { f.reportValidity(); return; }
  fetch("https://efbmvfelhxqtiutaowpr.supabase.co/functions/v1/champions-lead", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      kind: "application",
      name: document.getElementById('jname').value,
      phone: document.getElementById('jphone').value,
      area: document.getElementById('jarea').value,
      experience: document.getElementById('jexp').value,
      website: "" // honeypot — always empty
    })
  }).then(function (res) { return res.json().then(function (data) {
    if (!res.ok || !data.ok) throw new Error(data.error || "send_failed");
    document.getElementById('jobThanks').classList.add('show');
    f.querySelector('button[type="submit"]').textContent = 'Request received ✓';
  }); }).catch(function () {
    // failure: tell the applicant to call (346) 207-2323 and leave the form filled for a retry
  });
});
```

### 3. Nothing else changes

No other pages, no design changes, no new fields. The ZIP checker and everything else on both pages stay exactly as they are.
