#!/usr/bin/env python3
"""Champions Home Care — lead email relay.

The champions-lead Edge Function stores every website submission in the
Champions Supabase project (public.leads). No mail-provider key exists on
Sam's stack for a function-side send, so this relay runs on the VM (cron,
every 5 minutes): it reads rows with alerted_at null, emails each one to
Sam's inbox through the Gmail connector, and stamps alerted_at only after
a successful send. A failed send leaves the row unstamped, so the next run
retries it — a stored lead is never dropped.

Usage: relay.py [--dry-run]
Prints a one-line JSON summary. Exit code 1 if any send failed.
"""
import json
import subprocess
import sys

REF = "efbmvfelhxqtiutaowpr"
HELPER = "/home/hatch/workspace/custom-connectors/custom.supabase/bin/supabase_api.py"
GMAIL_CLI = "/opt/hatch/bin/hatch_gws_cli"
# sammacent — Sam's business Gmail account, verified sending Dec 22, 2026.
SENDER_ACCOUNT = "edd6031d09c6481cb3d0a27bc203ca0b"
RECIPIENT = "samdford1@gmail.com"


def query(sql):
    out = subprocess.run(
        ["python3", HELPER, "query", "--ref", REF, "--sql", sql],
        capture_output=True, text=True, timeout=120,
    )
    if out.returncode != 0:
        raise RuntimeError(f"supabase query failed: {out.stderr.strip()[:300]}")
    return json.loads(out.stdout)


def compose(row):
    ref = f"CHC-{row['id']}"
    if row["kind"] == "consultation":
        subject = f"New Champions consultation request — {row['name']}"
        lines = [
            f"A new consultation request came in from the Champions Home Care website.",
            f"Reference: {ref}",
            f"Received (UTC): {row['created_at']}",
            "",
            f"Name: {row['name']}",
            f"Phone: {row['phone'] or ''}",
            f"Who needs care: {row['who_needs_care'] or ''}",
            f"Help needed most: {row['help_type'] or ''}",
            f"Best time to call: {row['best_time'] or ''}",
            f"Notes: {row['notes'] or ''}",
        ]
    else:
        subject = f"New Champions caregiver application — {row['name']}"
        lines = [
            f"A new caregiver application came in from the Champions Home Care website.",
            f"Reference: {ref}",
            f"Received (UTC): {row['created_at']}",
            "",
            f"Name: {row['name']}",
            f"Phone: {row['phone'] or ''}",
            f"Email: {row['email'] or ''}",
            f"Where in Houston they live: {row['area'] or ''}",
            f"Experience: {row['experience'] or ''}",
            f"Notes: {row['notes'] or ''}",
        ]
    return subject, "\n".join(lines)


def main():
    dry_run = "--dry-run" in sys.argv
    rows = query(
        "select id, kind, name, phone, email, who_needs_care, help_type, "
        "best_time, area, experience, notes, created_at from public.leads "
        "where alerted_at is null order by id;"
    )
    sent, failed = [], []
    for row in rows:
        subject, body = compose(row)
        if dry_run:
            sent.append({"id": row["id"], "subject": subject, "dry_run": True})
            continue
        proc = subprocess.run(
            [GMAIL_CLI, "gmail", "+send", "--to", RECIPIENT,
             "--subject", subject, "--body", body,
             "--account", SENDER_ACCOUNT],
            capture_output=True, text=True, timeout=180,
        )
        if proc.returncode != 0:
            failed.append({"id": row["id"],
                           "error": (proc.stderr or proc.stdout).strip()[:300]})
            continue
        query(f"update public.leads set alerted_at = now() where id = {int(row['id'])};")
        sent.append({"id": row["id"], "subject": subject})
    print(json.dumps({"pending_found": len(rows), "sent": sent, "failed": failed}))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
