# Champions Care Manager — Phoebe Directions

**Author:** Claude (Sam Mac Ford's team)
**Date:** Wednesday, December 23, 2026
**For:** Sam Mac Ford, owner, Champions Home Care (Houston) — via Tiffany
**Purpose:** Put every Phoebe capability into the OFFICE side of Champions Care Manager, with complete directions for using it day to day (Part A), concrete improvements for Champions (Part B), and the exact directions an AI builder needs to build it (Part C).

## How to read this document

- **Part A** is the office manual. It tells the Champions office, step by step, how each Phoebe capability is used day to day — who does what, what the office sees, what happens from the trigger to the close, the escalation path, and the human-approval settings.
- **Part B** is the improvement list. For each capability, a concrete addition or extension for Champions specifically — a small Houston agency that is restarting and growing — beyond what Phoebe itself offers.
- **Part C** is the build spec. It is written so an AI builder who knows nothing about Phoebe or Champions can build all of it into the Office side of Care Manager from this document alone: screens, data fields, rules, message and call flows, matching logic, memory/profile fields, escalation rules, and acceptance checks.

## The facts this document stands on

### Champions Home Care (the agency)

- A local Houston home care agency, restarting and growing. Phone: (346) 207-2323. Office hours: 10 AM–6 PM.
- Services: companion care, personal care, Alzheimer's & dementia care, respite care, 24-hour care, transitional / post-hospital care, end-of-life support, veteran care.
- The offer: a free in-home consultation that produces a specific written quote; care can start with just a few hours a week; no long-term contracts — pay only for the help you need.
- Caregiver pay: CNA $17/hr, LVN $30/hr, RN $48/hr. No client charge rate is printed anywhere in the system.
- The customers are Houston families; the person paying is usually the client's family member (son, daughter, spouse).

### Champions Care Manager (the system this goes into)

- A private, login-only office system, built on Supabase, modeled on AxisCare. It opens on three doors — Patient, Caregiver, Office — and each door has an email + password sign-in. The signed-in identity decides what the person sees: a family sees only their person; a caregiver sees only their own shifts and hours; the office sees everything.
- Already built (13 parts): (1) client records; (2) staff notes per client; (3) staff work hours; (4) weekly family update by email; (5) hiring pipeline — Applied → Interview → Background check → Documents → Hired — with the three Texas checks (criminal history, Employee Misconduct Registry, Nurse Aide Registry); (6) license & ID vault with expiration dates and lapse warnings; (7) caregiver mid-shift note-taking on her phone — task check-offs + add-a-note, timestamped, running visit log, offline capture; (8) GPS location-verified clock-in/out (EVV — the clock-in only works when the phone's GPS shows the caregiver is at the client's address, same at clock-out); (9) automatic paid-clock cutoff at the scheduled end — hours never run past the schedule, and a cutoff raises an office exception for review; (10) family/payer weekly payment on the website (Stripe — the week's verified hours × the agreed rate from the written quote); (11) family daily-notes view (the family/payer's own login showing only their person's current daily notes); (12) family notes to the office inbox; (13) a caregiver hours panel (hours this week and total for the year).
- Phoebe's capabilities belong in the OFFICE side only. The Patient door and the Caregiver door do not get Phoebe controls. The office sees and controls all of it.

### Phoebe (the model for these capabilities)

- Phoebe (phoebe.work) is an AI teammate for home care agencies — an AI scheduler/receptionist that works by voice call and text. Venture-backed ($9.5M), live in 800–1,000+ home care offices, HIPAA-compliant. It integrates with EHRs (WellSky, AxisCare, HHAeXchange, AlayaCare, Generations), phone systems, and team chat (Slack, Teams, Google Chat, iMessage, WhatsApp).
- Pricing (context only): Free tier $0 — unlimited callout coverage, 24/7 receptionist, team chat, Memory Keeper, clock reconciliation, active-caregiver engagement. Pro from $850/month — full schedule coverage, full autonomy, bench reactivation, confirmations, briefings. Enterprise custom.
- **Build vs. buy — read this first.** This document describes Phoebe's capabilities as the model, and Part C directs the builder to build them natively into the Office side of Champions Care Manager. Where a capability sits in Phoebe's Free tier vs. its Pro tier, the document says so, so Sam can decide whether to build it, buy Phoebe, or both. Part C as written is a build spec for Care Manager; it does not depend on buying Phoebe. Nothing in this document sends Champions client or caregiver data to any outside party unless Sam chooses to connect Phoebe itself.

### The nine capabilities (all of them are in this document)

1. Callout coverage (core). 2. Scheduler. 3. Receptionist (24/7). 4. Timekeeper. 5. Memory Keeper. 6. Engagement. 7. Confirmations. 8. Mass outreach. 9. Write-back.

### Names used in examples

Every person named in an example is marked EXAMPLE. Example clients: Margaret H. (The Heights), Robert T. (River Oaks), Elena R. (Bellaire), James W. (Memorial). Example caregivers: Angela M. (CNA), Priya S. (LVN), David O. (RN), Maria G. (CNA). Example family: Karen H. (Margaret H.'s daughter). No real client, caregiver, or family data is in this document.

---

## PART A — COMPLETE DIRECTIONS FOR USE

How to read Part A: each benefit follows the same shape — What it is · When it triggers · Who does what · Step by step (trigger to close) · What the office sees · Escalation path · Human-approval settings. "The system" below means the Phoebe capability as built into the Office side of Care Manager. "The office" means the person on duty in the Champions Houston office (office hours 10 AM–6 PM), or the on-call person after hours.

### A.1 — Callout coverage (core)

**What it is.** When a caregiver cannot make a shift, the system answers, captures the details, logs the callout, and instantly reaches out to ALL eligible caregivers at once by call and text (up to 50 parallel calls) to fill the shift. Phoebe's benchmark: 75% of shifts filled in under 15 minutes with no human involved.

**When it triggers.** (a) A caregiver calls or texts the Champions number to say she cannot make a shift (sick, emergency, car trouble, family matter). (b) The office marks a shift as "caregiver called out." (c) The Timekeeper (A.4) reports a caregiver as "can't make it" after a missed clock-in.

**Who does what.**
- The caregiver: calls or texts the callout (or replies to the system's message). She gives: who she is, which client and shift, the reason, when she knew, whether she can do a later shift or a partial shift, and a callback number.
- The system: answers (24/7), captures the details, logs the callout, marks the shift OPEN / UNCOVERED, contacts all eligible caregivers at once, records every reply, assigns the shift when one accepts (or proposes one for the office to approve), notifies the client and the family, and closes the callout — or escalates with a full summary.
- The office: watches the callout panel; approves the assignment if the setting is "Office approves"; handles the escalation (calls the client, offers a reschedule or a split shift) if no one accepts; reviews the summary when it closes.

**Step by step (trigger to close).**
1. The caregiver calls or texts the Champions number. The system answers at once (any hour) and asks, in plain language: "Who is calling out, which client and shift, what's the reason, when did you know, can you do a later shift or part of the shift, and what's the best number to reach you?" It confirms the details back to her ("So that's Angela M., Margaret H., today 9 AM to 12 PM, sick — is that right?").
2. The system logs the callout immediately — timestamp, caregiver, client, shift, reason, and the caregiver's own words — and marks the shift OPEN / UNCOVERED on the office dashboard. It flags the client (so the office sees at a glance that this client has an uncovered shift).
3. The system instantly contacts ALL eligible caregivers at once (parallel call + text, up to 50 at once). Eligible means: qualified for the care type, credentialed for it, background check cleared, license/ID current, not already booked at that time, in the service area, available, and not under a "do not contact" rule for this kind of shift. (The exact eligibility and order are in Part C, section C.4.)
4. Each contacted caregiver replies — Accept, Decline, or "Can't do this one, but I'm free later." The system records every reply in real time, with the time and the reason if one is given.
5. The first eligible caregiver who accepts is offered the shift. If the office-approval setting is "Office approves" (the default at first), the system holds the acceptance and shows it to the office to approve (one tap). If the setting is "Full auto" (when trusted), the system assigns the shift at once and notifies the office.
6. When a caregiver accepts and the shift is assigned: the system updates the schedule and the record, tells the client and the family contact (who the substitute is, when they will arrive, and that the regular caregiver called out sick), tells the office, and marks the callout CLOSED — with the full record of who was contacted, who accepted, and who declined.
7. If no one accepts within 15 minutes (the benchmark window), the system escalates to the office (see Escalation path below) with a full summary — and it keeps the shift open and keeps trying (it re-contacts caregivers who did not answer once more) while the office works the escalation.

**What the office sees.** A "Callouts" panel on the Office dashboard (and a "Callouts / Open shifts" screen) showing: the callout (caregiver, client, shift, reason, time reported), the shift status (OPEN / COVERED / ESCALATED / CLOSED), the live outreach (each caregiver contacted, with Accept / Decline / No answer and the time), and, when it closes or escalates, the full summary (who was contacted, who declined and why, what the options are). The client's record shows the callout and the substitute.

**Escalation path.**
- A caregiver accepts → assign (or office approves) → notify the client and family → close. No escalation.
- No one accepts in 15 minutes → the system contacts the office on-call person (call + text) with the full summary: who was contacted, who declined (and why), who did not answer, and the options. The office then: (a) calls the client/family to offer a reschedule or a shorter visit; (b) offers a split shift (two caregivers, two halves); (c) manually calls the next tier of caregivers (e.g., a different credential level, or someone farther away); or (d) if the client is high-needs, sends a senior caregiver or goes themselves.
- High-needs client (24-hour care, Alzheimer's/dementia, post-hospital, end-of-life) → the system contacts the office on-call person IN PARALLEL with the caregiver outreach (it does not wait 15 minutes), because a gap in that care is a safety issue.
- If the office on-call person does not answer in 10 minutes → the system tries the next person on the escalation list, then Sam.

**Human-approval settings.** A setting called "Callout auto-assign," with two modes. (i) "Office approves" (the default when Champions starts using this): the system finds caregivers and holds the first acceptance for the office to approve (one tap) before the shift is assigned and the client is told. (ii) "Full auto" (when trusted): the system assigns the first eligible acceptance with no human touch and notifies the office. Sam or the office can switch the mode per client — high-needs clients stay on "Office approves" longer. The office can also set the escalation window (default 15 minutes) and the parallel-call limit (default 50).

### A.2 — Scheduler

**What it is.** Full schedule coverage — multi-shift, recurring, new-client. The system identifies qualified caregivers the moment a shift opens, assigns the shift, updates the record, notifies the client, and brings the team the summary. Autonomy is configurable: a human approves the final assignment at first, then full autonomy when trusted. (Phoebe Pro tier.)

**When it triggers.** (a) A shift opens — a new client is added, a recurring pattern changes, a caregiver's availability changes, or a shift becomes open. (b) The office creates a shift manually. (c) A new-client intake is completed.

**Who does what.**
- The office: creates the shift (or the shift opens automatically from a recurring pattern / new-client intake); sets the care type, hours, address, and any client preferences; approves the assignment if the setting is "Office approves."
- The system: identifies qualified caregivers the moment the shift opens, ranks them, offers the shift, records replies, assigns the shift, updates the record, notifies the client/family, and sends the office a summary.
- The caregiver: accepts or declines the offered shift; if they decline, the system moves to the next.
- The client/family: is notified who is coming and when; for a first visit with a new caregiver, the family contact is told in advance.

**Step by step (trigger to close).**
1. A shift opens (manually by the office, automatically from a recurring pattern, or when a new-client intake is completed). The shift has: client, care type, date, start/end, address, and any preferences.
2. The system identifies qualified caregivers the moment the shift opens (eligibility in Part C, C.4) and ranks them (continuity, reliability, client preference, proximity, strength match, language).
3. The system offers the shift to the top-ranked caregivers — for a routine (non-urgent) shift, the top 3 in order, 10 minutes each; if none accepts, the next 3; for an urgent/same-day shift, all eligible in parallel (like a callout). The setting decides.
4. The caregiver accepts (or declines). If the top choice declines, the system moves to the next, and records the reason if given.
5. When a caregiver accepts: if the setting is "Office approves," the system holds the assignment for the office to approve (one tap). If "Full auto," it assigns at once. The system updates the schedule and the record, notifies the client/family (who is coming and when), and sends the office a summary.
6. For a recurring shift (e.g., every Mon/Wed/Fri 9 AM–12 PM), the system fills the whole pattern and flags any dates it could not fill.
7. For a new client: once intake is complete (care plan, hours, address, preferences), the system proposes a caregiver and a start date, and the office approves the first assignment.

**What the office sees.** A "Schedule" / "Open shifts" screen showing each open shift, the ranked caregiver list for it, who was offered, who accepted/declined, and the assignment summary. The schedule shows covered vs. open shifts at a glance.

**Escalation path.**
- A caregiver accepts → assign (or office approves) → notify client/family → close.
- No qualified caregiver accepts within the set time (30 minutes for a routine shift, 2 hours for a future-dated shift) → the system escalates to the office with the list of who was asked, why they declined, and the options (widen the criteria, split the shift, adjust the time, or call the client to reschedule).
- A new client's first shift has no qualified caregiver → the office is told at once (a new client must not wait).

**Human-approval settings.** A setting called "Scheduler autonomy," with two modes. (i) "Office approves" (the default at first): the system proposes, the office approves the final assignment. (ii) "Full autonomy" (when trusted): the system assigns and the office is notified. It can be set per client or per shift type — a new client's first shifts stay on "Office approves." The office can also set the offer window (default 10 minutes per caregiver for routine shifts) and how many are contacted at once (default 3 for routine, all for urgent).

### A.3 — Receptionist (24/7)

**What it is.** A 24/7 AI receptionist on the Champions number. It answers every call, handles callouts, scheduling questions, and clock-in issues; triages urgent vs. can-wait; and pulls in the team only when genuinely needed. (Phoebe Free tier.)

**When it triggers.** Any inbound call or text to the Champions number, any time — including nights and weekends when the office is closed (office hours 10 AM–6 PM).

**Who does what.**
- The caller (caregiver, client/family, new inquiry, vendor, other): calls or texts; the system identifies them by phone number and by what they say.
- The system: answers (24/7), identifies the caller and the reason, handles routine items on its own, routes callouts to A.1, scheduling questions to A.2, clock-in issues to A.4, books a callback or a free consultation for a new inquiry, and triages urgent vs. can-wait.
- The office: is contacted only when genuinely needed (urgent items, or a can-wait item that needs a human decision); reviews the morning inbox of can-wait items at 10 AM.

**Step by step (trigger to close).**
1. The system answers every call/text (24/7). It identifies the caller (by phone number and by what they say) as a caregiver, a client/family member, a new inquiry, or other.
2. It handles the reason:
   - Callout ("I can't make my shift") → routes to A.1 (callout coverage).
   - Scheduling question ("When is my next shift?" / "When is the caregiver coming?") → answers from the schedule, or routes to the scheduler.
   - Clock-in issue ("I can't clock in," "the GPS won't work") → walks the caregiver through it, or logs it for the office (and for the Timekeeper, A.4).
   - New inquiry (a family asking about care) → captures name, phone, who needs care, what kind of help, and books a callback or a free in-home consultation (date/time). It does NOT promise a price, a specific caregiver, or a start date — it books the consultation.
   - Urgent (a client emergency, a caregiver reporting a client is unwell or injured, a no-show with no cover, a same-day shift problem) → triages as URGENT and contacts the office on-call person immediately.
   - Can-wait (a general question, a future-date scheduling question, a compliment, a billing question) → logs it for the office to see in the morning.
3. It triages urgent vs. can-wait. Urgent = a client safety issue, a caregiver reporting a client is ill/injured, a no-show with no cover, a same-day shift problem. Can-wait = everything else.
4. It pulls in the team only when genuinely needed: for an urgent item it calls/texts the office on-call person; for a can-wait item it logs it for the next business day.
5. Every call/text is logged with a summary (who, what, what was done, what needs a human) and written back to the record (A.9).

**What the office sees.** An "Inbox" (Calls & messages) panel showing every inbound contact, the triage (Urgent / Can-wait), what the system did, and what needs a human. Urgent items are at the top and highlighted. The office sees the caller's words and the system's summary.

**Escalation path.**
- Urgent → the system contacts the office on-call person at once (call + text) and keeps trying until someone answers. If no one answers in 10 minutes → the next person on the escalation list, then Sam.
- Can-wait → logged for the morning; the office reviews it at 10 AM. If a can-wait item turns out to need a human decision (e.g., a family asking to change hours), the office handles it then.
- New inquiry → the system books the free consultation (or a callback) and the office sees it in the morning; the office confirms the consultation time.

**Human-approval settings.** The receptionist answers and handles routine items on its own (no approval needed). It NEVER promises something the office has not approved — it does not promise a specific caregiver, a price, or a start date; it books a callback or a consultation. The office sets the after-hours on-call person and the escalation order, and the "urgent" definition (which reasons count as urgent). The office can also set quiet hours for non-urgent outbound calls (e.g., no non-urgent calls to caregivers after 9 PM).

### A.4 — Timekeeper

**What it is.** Catches missed clock-ins/clock-outs the moment they happen and calls/texts the caregiver directly to reconcile. (Phoebe Free tier — "clock reconciliation.")

**When it triggers.** (a) A caregiver's scheduled clock-in time passes with no clock-in (grace period, default 15 minutes). (b) A scheduled clock-out time passes with no clock-out. (c) A clock-in/out is recorded but the GPS does not verify the caregiver is at the client's address (EVV failure).

**Who does what.**
- The system: watches every scheduled shift; the moment a clock-in/out is missed (or the GPS fails), it contacts the caregiver directly (call + text), records the reply, reconciles the hours, and flags anything it cannot reconcile for the office.
- The caregiver: replies (on her way / can't make it / left on time / still there / GPS problem) and confirms the hours.
- The office: reviews reconciliations, overrides any that are wrong, and handles the escalation (a caregiver who can't make it, or a GPS failure that can't be explained).

**Step by step (trigger to close).**
1. The system watches the schedule. The moment a clock-in is missed — 15 minutes past the scheduled start (the grace period) with no GPS-verified clock-in — it flags the shift "Missed clock-in" and contacts the caregiver directly (call + text, on her preferred channel): "You're scheduled for [client] at [time]. Are you on your way? Reply 1 if you're on your way, 2 if you can't make it."
2. The caregiver replies:
   - "On my way" (1) → the system notes it, tells the office the caregiver is en route, and keeps watching for the clock-in. When she clocks in, the shift proceeds and the late arrival is logged.
   - "Can't make it" (2) → this becomes a callout (routes to A.1, callout coverage).
   - No reply in 10 minutes → the system escalates to the office (the shift may be uncovered → A.1).
3. For a missed clock-out: at the scheduled end, if there is no clock-out, the system contacts the caregiver: "Your shift for [client] ended at [time]. Did you clock out? Reply 1 if you left on time, 2 if you're still there."
   - "Left on time" (1) → the hours are set to the scheduled end (consistent with the automatic paid-clock cutoff — hours never run past the schedule) and the shift is reconciled.
   - "Still there" (2) → the office is told (the caregiver is still at the client's home past the scheduled end) and the hours are reviewed by the office (the cutoff still applies to paid time unless the office approves an exception).
   - No reply → the hours are set to the scheduled end by the automatic cutoff, and the shift is flagged "clock-out unreconciled" for the office to review.
4. For an EVV/GPS failure (a clock-in/out was recorded but the GPS does not show the caregiver at the client's address): the system asks the caregiver to confirm her location ("Are you at [client's address]? Reply 1 for yes, 2 for no") and logs the GPS reading, the caregiver's reply, and the shift for the office to review. (The automatic cutoff and the office exception review still apply.)
5. Every reconciliation is logged — the caregiver's reply, the final hours, and who reconciled it — and the office sees it on the hours/payroll panel and in the shift's log.

**What the office sees.** A "Timekeeper" panel (Missed clock-ins / Missed clock-outs / EVV failures) showing each event, who was contacted, what they replied, the reconciled hours, and the status (reconciled / needs review / escalated). The office can change any reconciled hours (the change is logged).

**Escalation path.**
- Caregiver replies "on my way" → watch for the clock-in; if she still hasn't clocked in 30 minutes after the scheduled start → office (call the caregiver directly).
- Caregiver replies "can't make it" → A.1 (callout coverage).
- No reply in 10 minutes → office (the shift may be uncovered → A.1).
- GPS failure the caregiver can't explain → office reviews the shift, the GPS reading, and the hours.
- Caregiver still at the client's home past the scheduled end → office (review the hours and whether an exception to the cutoff is warranted).

**Human-approval settings.** The system contacts the caregiver and reconciles routine items on its own (no approval). The office reviews and can change any reconciled hours. The office sets: the missed-clock-in grace period (default 15 minutes), the no-reply escalation time (default 10 minutes), and the "still there" review (whether a caregiver still on site past the scheduled end auto-flags for the office — default yes).

### A.5 — Memory Keeper

**What it is.** Builds a living profile of every caregiver, client, and agency rule automatically from real conversations and behavior — no SOPs to write or maintain. It never contacts someone who said not to, and it remembers each caregiver's preferred channel (text, call, or both) and preferences from every past interaction. (Phoebe Free tier.)

**When it triggers.** Continuously — every conversation (call/text) and every action (a shift, a note, a clock-in, a preference, a decline) updates the profile automatically. There is no separate "run Memory Keeper" step.

**Who does what.**
- The system: reads every call/text and every action in Care Manager and updates the living profile for the caregiver, the client, and the agency. It enforces the memory (it never contacts someone who said not to; it uses the preferred channel; it matches caregivers to clients they liked and avoids ones they didn't).
- The caregiver/client/family: teach the system by what they say and do (their replies, their declines, their preferences). They don't fill in a form.
- The office: can view and edit any profile (correct a preference, add a rule, remove a "do not contact"), and can write an agency rule in plain language.

**Step by step (what it learns and how it is used).**
1. Caregiver profile — the system learns and stores: preferred contact channel (text, call, or both); best times to reach them; which clients they like / don't want; which shifts they accept / decline (and why); their reliability (on-time rate, callout rate); their skills and credentials; and any "do not contact" rule (e.g., "don't call me on Sundays," "don't text me after 9 PM," "don't offer me night shifts").
2. Client profile — the system learns and stores: preferences (same caregiver, language, gender if asked, time of day, routines); who they liked; who they didn't want back; care notes; and the family contact's preferences.
3. Agency rules — the office's standing rules (e.g., "never send a new caregiver to a dementia client alone on the first visit," "always confirm a 24-hour shift by phone, not just text," "don't contact caregivers on their day off unless it's urgent"). The system learns these from how the office acts, and the office can also write them in plain language.
4. The system ENFORCES the memory: it never contacts someone who said not to be contacted (for that channel, time, or shift type); it uses the preferred channel; it matches caregivers to clients they liked and avoids ones they didn't; it applies agency rules when matching and contacting.
5. The office can view and edit any profile. Every learned preference shows "learned from" (which conversation or action it came from) so the office can trust it — and correct it if it's wrong.

**What the office sees.** A "Memory" / "Profiles" panel for each caregiver and each client (their preferences, their history, their "do not contact" rules, with "learned from" on each), and an "Agency rules" list. The office can search a profile and edit any field.

**Escalation path.**
- A caregiver's "do not contact" rule would leave a shift uncovered and no one else is eligible → the system tells the office (it will NOT break the rule on its own) and the office decides whether to call that person manually (with the reason logged).
- The system learns something that conflicts with an existing rule or preference (e.g., a caregiver says two different things) → it flags the conflict for the office to resolve (it does not guess).

**Human-approval settings.** The system learns and applies preferences automatically (no approval). The office can edit or delete any learned preference or rule. A "do not contact" rule is NEVER overridden by the system — only a human can override it, and the override is logged with who did it and why. The office can set Memory Keeper to "suggest only" for a new caregiver or client (the system proposes preferences and the office confirms them) until the profile is trusted.

### A.6 — Engagement

**What it is.** Proactively checks in with active caregivers to refresh availability and preferences; reactivates the inactive/dormant bench back into rotation (Phoebe Pro tier for bench reactivation) so the bench grows without new hires. (Active-caregiver engagement is Phoebe Free tier; bench reactivation is Pro.)

**When it triggers.** (a) On a schedule — weekly for active caregivers, monthly for the dormant bench. (b) When a caregiver goes quiet (hasn't worked or replied in a set time).

**Who does what.**
- The system: sends the check-ins (text or call, per the caregiver's preferred channel), records replies, updates availability and preferences, reactivates dormant caregivers who say yes, and flags the ones who don't reply or who say they're leaving/unhappy.
- The caregiver: replies with availability and any preference changes; a dormant caregiver says yes (back in rotation), no/not now (check back later), or "don't contact me."
- The office: sets the check-in frequency and the "dormant" threshold; reviews the "unresponsive" and "leaving/unhappy" flags; calls any caregiver the system flags.

**Step by step (active).**
1. Each week (e.g., Monday morning), the system checks in with active caregivers (text or call, per their preferred channel): "Hi [name], checking in — are you available this week? Any days you can't do? Anything changed (transport, preferences)?"
2. The caregiver replies with their availability and any preference changes. The system updates their profile (Memory Keeper) and their availability on the schedule.
3. If a caregiver doesn't reply in 2 days, the system tries once more (the other channel if they have one). If still no reply, it flags them as "unresponsive" for the office.

**Step by step (dormant bench).**
1. The system identifies caregivers who haven't worked in 30+ days (the dormant bench) and who are still credentialed/background-checked.
2. It reaches out (per their preferred channel, respecting any "do not contact"): "Hi [name], we have shifts open and we'd love to have you back. Are you available? What days work?"
3. If they say yes, the system refreshes their availability and puts them back into rotation (they become eligible for matching). If they say no / not now, it asks when to check back and sets a reminder. If they say "don't contact me," it marks them do-not-contact and stops.
4. The bench grows without new hires (the point of this benefit).

**What the office sees.** An "Engagement" / "Bench" panel showing active caregivers (who replied, their availability), the dormant bench (who was contacted, who came back, who said no, who asked not to be contacted), and the bench size over time.

**Escalation path.**
- A caregiver says they're leaving / unhappy / have a complaint → the system flags it for the office (a human should call them — do not let a text conversation handle a resignation or a complaint).
- A dormant caregiver's credentials have lapsed → the system flags it (they can't be reactivated until the credential is renewed — link to the license/ID vault).
- A caregiver is unresponsive after two tries → the office is told (call them directly; they may have changed numbers).

**Human-approval settings.** The system sends the check-ins and reactivations on its own (no approval). The office sets the check-in frequency (default weekly for active, monthly for dormant) and the "dormant" threshold (default 30 days). The office reviews the "unresponsive" and "leaving/unhappy" flags. The office can pause engagement for a caregiver (e.g., someone on leave) so the system doesn't contact them.

### A.7 — Confirmations

**What it is.** Checks in with caregivers ahead of shifts to confirm attendance, answer questions, deliver proactive care-plan briefings, and spot problems before they become scrambles. (Phoebe Pro tier.)

**When it triggers.** Ahead of a shift — the day before (default 5 PM) and the morning of (default 2 hours before).

**Who does what.**
- The system: contacts the assigned caregiver (per their preferred channel), asks them to confirm, sends the care-plan briefing, records the reply, and flags any problem for the office.
- The caregiver: confirms, or says they can't make it, or flags a problem (wrong credential, can't lift, a client need they can't meet).
- The office: writes/approves the care-plan briefing template; handles a caregiver who can't make it (→ A.1) or who flags a problem (reassign or adjust the care plan).

**Step by step (trigger to close).**
1. The day before a shift (default 5 PM), the system contacts the assigned caregiver (per their preferred channel): "Hi [name], confirming your shift tomorrow with [client] at [time] — [address]. Reply 1 to confirm, 2 if you can't make it."
2. The caregiver replies:
   - Confirms (1) → the shift is marked "Confirmed" and the system sends a care-plan briefing (the client's key needs, routines, and any changes — e.g., "Mrs. H. asked for tea at 10, and she likes a walk to the mailbox").
   - Can't make it (2) → this becomes a callout (routes to A.1) — but with a full day's notice, which is better than a same-day callout.
   - No reply → the system tries again the morning of the shift (2 hours before), and if still no reply, flags it for the office.
3. The morning of the shift, the system sends a brief reminder with the care-plan briefing (if not already sent).
4. If the briefing reveals a problem (e.g., the caregiver says "I don't have the right credential for this client" or "I can't lift"), the system flags it for the office BEFORE the shift (so it doesn't become a scramble).

**What the office sees.** A "Confirmations" panel showing each upcoming shift, whether the caregiver confirmed, the briefing that was sent, and any problems flagged.

**Escalation path.**
- Caregiver can't make it → A.1 (callout coverage, but with a day's notice).
- Caregiver flags a problem (credential, lifting, client need) → office (reassign or adjust the care plan).
- No reply by 2 hours before the shift → office (call the caregiver directly).

**Human-approval settings.** The system sends confirmations and briefings on its own (no approval). The office writes/approves the care-plan briefing template (what's included) and sets the confirmation timing (default: day before at 5 PM + morning-of reminder 2 hours before). The office can turn off the morning reminder for a client/caregiver who finds it annoying.

### A.8 — Mass outreach

**What it is.** Blasts and briefings over SMS and voice to the whole workforce. (Phoebe — part of the core outreach; briefings are Pro tier.)

**When it triggers.** The office wants to reach the whole workforce (or a group) at once — a weather alert, a policy change, a training, a holiday schedule, an urgent need for a specific shift type, or a briefing.

**Who does what.**
- The office: writes the message (or picks a template), chooses the audience (all caregivers, active only, a credential group, a neighborhood, or a custom list) and the channel (SMS, voice, or both — per each caregiver's preferred channel), reviews a preview (who will get it, on which channel), and taps Send (or schedules it).
- The system: sends the blast (SMS and/or voice) to the whole group at once, respecting each caregiver's preferred channel and any "do not contact" rules (those caregivers are skipped and listed); collects replies and shows them to the office.
- The caregiver: receives the blast on their preferred channel and can reply (e.g., "I'm available" for a shift need, or a question).

**Step by step (trigger to close).**
1. The office writes the message (or picks a template) and chooses the audience and the channel.
2. The office reviews a preview (who will get it, on which channel, and who will be skipped because of a "do not contact" rule) and taps Send (or schedules it for a time).
3. The system sends the blast to the whole group at once. Caregivers who are under a "do not contact" rule for this kind of message are skipped and listed.
4. Caregivers can reply. The system collects replies and shows them to the office (e.g., who said "available," who asked a question).
5. The office sees delivery (sent, delivered, replied) and the replies.

**What the office sees.** A "Mass outreach" / "Blasts" panel showing the message, the audience, the channel, delivery status, and replies. Past blasts are listed with their results.

**Escalation path.**
- A caregiver replies with an urgent issue (e.g., "I can't work this week, my car broke down") → the system flags it for the office.
- A blast is about an urgent shift need and caregivers reply "available" → the system can route them to the scheduler (A.2) to be matched.
- A caregiver replies "don't contact me" → the system marks them do-not-contact for blasts and tells the office.

**Human-approval settings.** Mass outreach ALWAYS requires a human to write/approve and tap Send — the system never blasts on its own. The office sets who can send a blast (office staff only). The system enforces "do not contact" rules (skips those caregivers). The office can set a cap (e.g., no more than 2 blasts per week to the whole workforce, so caregivers don't tune out).

### A.9 — Write-back

**What it is.** Call/text conversation summaries written back into the agency's system of record.

**When it triggers.** After every call or text the system handles (a callout, a scheduling conversation, a clock-in reconciliation, a confirmation, an engagement check-in, a blast reply).

**Who does what.**
- The system: writes a summary (who, when, what was said/decided, what changed) back into Care Manager — attached to the right caregiver, client, and shift — and updates the profile (Memory Keeper) and the hours/payroll record if the conversation changed the hours.
- The office: reads the summary in the record; edits any summary that is wrong; reviews any summary flagged "needs review."

**Step by step (trigger to close).**
1. After a conversation ends, the system writes a summary (who, when, what was said/decided, what changed) back into the Care Manager's system of record — attached to the right caregiver, client, and shift.
2. The summary includes: the callout reason (if any), the shift assignment (if any), the caregiver's reply (accept/decline), the clock-in reconciliation (if any), and any preference or rule learned (which also updates Memory Keeper).
3. The office sees the summary in the client's record, the caregiver's record, and the shift's log (the running visit log / staff notes).
4. If the system couldn't understand something (e.g., the caregiver's reply was unclear), it flags the summary as "needs review" and the office corrects it.

**What the office sees.** The conversation summary in the client/caregiver/shift record, with a "needs review" flag if applicable. The office can edit any summary.

**Escalation path.**
- A summary flagged "needs review" goes to the office to correct.
- A conversation that involved an urgent item → the summary is also flagged urgent.

**Human-approval settings.** Write-back is automatic (no approval). The office can edit any summary. The system never deletes a summary — corrections are logged (who changed it, when, and what was changed).

---

## PART B — MAKE IT BETTER (for Champions specifically)

Champions is a small Houston agency that is restarting and growing. These are concrete additions and extensions for Champions — beyond what Phoebe itself offers. Each one names what to add and why it matters for this agency. They are written so the builder can build them (see Part C) and so the office can ask for them by name.

### B.1 — Callout coverage, made better

- **Client-risk tier.** For high-needs clients (24-hour care, Alzheimer's/dementia, post-hospital, end-of-life), contact the office on-call person IN PARALLEL with the caregiver outreach — not after 15 minutes. A gap in that care is a safety issue, and a small agency cannot afford to find out late.
- **Family notify.** When a callout affects a client, text the client's family contact (the person on file) that a substitute is being arranged and who it is. The family should not learn about a substitute at the door. (Phoebe notifies the client; Champions notifies the FAMILY contact, who is the payer and decision-maker.)
- **Split-shift fill.** If no single caregiver can cover the whole shift, offer to split it (e.g., 9 AM–12 PM and 12–3 PM) and fill each half. For a small agency with a thin bench, a split is often the only way a shift gets covered at all.
- **Urgent-cover premium.** For a same-day callout, offer the covering caregiver a small premium automatically (Sam sets it — e.g., +$2/hr), shown to the office. A small premium sharply raises the accept rate when the bench is thin.
- **Second call for the caregiver who called out.** After the shift is covered, text the caregiver who called out ("Hope you're feeling better — are you back for your next shift on [day]?"). A human touch that keeps a small agency's caregivers loyal.

### B.2 — Scheduler, made better

- **Continuity weighting.** Prefer the SAME caregiver for a client over a new one, even if the new one is slightly closer. For dementia and long-term clients, continuity matters more than speed. (Phoebe matches on qualification; Champions weights continuity heavily — see Part C, C.4 scoring.)
- **New-client first-visit pairing.** The first visit to a new client is always paired — a new caregiver goes with an experienced one (or the office does the first visit) — so a new client never gets a stranger alone on day one.
- **Drive-time check.** Use the caregiver's neighborhood and the client's address to estimate drive time, and do not assign a caregiver who would have to drive more than 45 minutes. Houston is big; a long drive means lateness and burnout.
- **Family intro for a new caregiver.** When a new caregiver is assigned to a client for the first time, text the family contact a short intro ("Maria G., CNA, will be with your mom on Tuesday at 9 AM") and let them reply if they have a concern.

### B.3 — Receptionist, made better

- **Houston local knowledge.** The receptionist knows Houston neighborhoods, the Texas Medical Center and its hospitals, and common landmarks, so it understands "my mom is at Methodist" or "we're in The Heights" without confusion.
- **Spanish.** Offer Spanish, and remember which caregivers and clients prefer Spanish. Houston has a large Spanish-speaking population; a receptionist that only speaks English will lose calls.
- **Free-consultation booking.** When a new family calls, book the free in-home consultation (date/time) directly — don't just take a message. The free consultation that produces a specific quote IS the Champions offer, so the receptionist should book it.
- **Callback promise with a time.** If the office can't answer, the receptionist tells the family exactly when they'll be called back (e.g., "We'll call you back by 11 AM today") and the system reminds the office — so a promise made is a promise kept.

### B.4 — Timekeeper, made better

- **GPS auto-reconcile.** If the GPS shows the caregiver IS at the client's home but the clock-in didn't register (a phone issue), auto-reconcile using the GPS as the proof — don't just ask the caregiver. The GPS is the evidence.
- **Family confirm for a missed clock-out.** If a caregiver forgets to clock out, text the client's family contact ("Did Maria leave at 12 PM? Reply 1 for yes") to confirm the end time — a second source for hours.
- **Late-pattern alert.** If a caregiver is late 3 times in 2 weeks, flag it for the office (a coaching conversation, not just a one-off reconciliation). For a small agency, patterns matter more than single events.
- **Payroll hold for unresolved time.** If a clock-in/out is still unresolved at payroll time, hold that caregiver's pay for those hours and flag it — so the office never pays wrong hours.

### B.5 — Memory Keeper, made better

- **Client routine memory.** Remember each client's daily routine (e.g., "Mrs. H. likes tea at 10, a walk to the mailbox, and the radio on") and put it in the care-plan briefing for any new caregiver — so a substitute knows the routine on day one.
- **Caregiver strength memory.** Remember what each caregiver is best at (e.g., "Maria is great with dementia clients," "David is best for post-hospital") and weight matching toward their strengths.
- **Family preference memory.** Remember the FAMILY contact's preferences (e.g., "Karen wants a text, not a call, and only between 9 AM and 6 PM") — the family is the payer, so their preferences matter too.
- **"Do not pair" memory.** If a client or a caregiver asked not to be paired again, remember it and never pair them (and show the office why).

### B.6 — Engagement, made better

- **Welcome-back.** When a dormant caregiver comes back, send a warm welcome and a refresher (any policy changes, any new clients) — so they don't feel like a stranger.
- **Birthday / work-anniversary check-in.** Wish caregivers a happy birthday and note their work anniversary. Small, human touches that keep a small agency's caregivers loyal. Retention is everything for a restarting agency.
- **Referral ask.** When a caregiver is happy and active, occasionally ask "Do you know a good caregiver who'd like to join us?" — the best hires come from caregiver referrals, and a small agency grows by referral.
- **Transport check.** Houston is car-dependent; ask caregivers if their transport is reliable (car, bus) and flag it if a caregiver's transport is a risk for a far-away client.

### B.7 — Confirmations, made better

- **Client confirmation too.** The day before a shift, text the CLIENT's family contact ("Maria G. will be with your mom tomorrow at 9 AM. Reply if anything changed.") — so the family knows who's coming and can flag a change (e.g., "Mom's doctor appointment moved to 10 AM").
- **Care-plan change highlight.** In the briefing, highlight any care-plan change since the caregiver's last visit (e.g., "New: Mrs. H. now takes her pills at 9 AM, not 8 AM") so the caregiver doesn't work from an old plan.
- **Houston weather check.** If severe weather is expected (flooding, extreme heat), warn the caregiver ("Heavy rain expected — leave early, and call if the roads are bad") and tell the office.
- **First-visit extra briefing.** For a caregiver's FIRST visit to a client, the briefing is longer (full routine, house notes, emergency contacts, family preferences) — not just the short version.

### B.8 — Mass outreach, made better

- **Hurricane / emergency template.** Houston has hurricanes and flooding. Pre-write an emergency blast ("Severe weather — check in: are you safe? Can you make your shift? Reply 1 if safe, 2 if you need help") that the office can send in one tap.
- **Credential-expiry blast.** When a credential is about to expire (from the license/ID vault), blast the affected caregivers ("Your CPR expires in 12 days — here's how to renew") — linking mass outreach to the vault.
- **Good-news / recognition blast.** When the agency hits a milestone or a caregiver does great work, send a thank-you / recognition blast. For a small agency, recognition keeps caregivers.
- **Reply routing.** Replies to a blast that are questions go to the office inbox (not lost); replies that are "available" for a shift need go to the scheduler.

### B.9 — Write-back, made better

- **Family-visible summary.** Write the summary in plain language the FAMILY can also see (in the family daily-notes view), not just office jargon — so the family sees what happened in plain words.
- **Billing / hours link.** If a conversation changes the hours (a shift was extended, a callout was covered), update the hours/payroll record automatically (not just the notes) — so billing and pay are right.
- **Complaint / compliment flag.** If a conversation contains a complaint or a compliment about a caregiver, flag it for the office (complaints need a human call; compliments should be recognized).
- **Spanish write-back.** If the conversation was in Spanish, write the summary in both Spanish and English (so the office and the family can both read it).

---

## PART C — THE EXACT AI BUILD DIRECTIONS

This is the spec to hand an AI builder. It assumes the builder is capable but knows nothing about Phoebe or Champions beyond this document. Build it into the Office side of Champions Care Manager (Supabase). Do not build anything for the Patient door or the Caregiver door. Phone first (stacked cards, no wide tables), desktop second. All example data is marked EXAMPLE. No client charge rate is printed anywhere. Caregiver pay: CNA $17/hr, LVN $30/hr, RN $48/hr.

### C.1 — What is being built (and in what order)

Build a "Phoebe" module into the OFFICE side of Champions Care Manager. It is Office-door only — the Patient door and the Caregiver door get no Phoebe controls and no Phoebe screens. The office signs in through the Office door (email + password) and sees everything below. All data lives in Supabase. The module uses the existing Care Manager records (clients, caregivers, shifts, notes, hours, documents, family contacts) and adds the tables in C.3.

Build order (do it in this order; each step must work before the next): (1) Data tables (C.3) + Settings. (2) Callout coverage + Inbox (receptionist) + Write-back (the core loop). (3) Timekeeper. (4) Scheduler + Confirmations. (5) Memory Keeper + Engagement. (6) Mass outreach. (7) Office dashboard "Phoebe" panel + acceptance checks (C.9).

### C.2 — Screens (Office side only)

All screens are under the Office door. Phone-first: stacked cards, no wide tables. Every screen shows EXAMPLE data marked EXAMPLE until real data is entered.

**1. Office dashboard — add a "Phoebe" / "Coverage" section** at the top (after the existing KPI cards and Alerts, before or with the open-visits list). It shows, as counts and as cards: open shifts right now (number) + the next shift that needs cover; callouts in progress (number) — each with client, shift, time since reported, and live outreach status; missed clock-ins / clock-outs right now (number); confirmations due today (number) + how many are confirmed / unconfirmed / no reply; bench (active caregivers, dormant caregivers, how many came back this month); inbox (urgent items + can-wait items). Each count is a link to its screen.

**2. Callouts / Open shifts screen.** A list of callouts (one card per callout): caregiver who called out, client, shift (date, start/end, care type, address/neighborhood), reason, time reported, status (OPEN / COVERED / ESCALATED / CLOSED), and the assigned substitute (when covered). For an OPEN callout: the live outreach list — each eligible caregiver contacted, with channel (call/text), time contacted, and response (Accept / Decline / No answer / Later), in real time. For a covered callout: the full summary (who was contacted, who declined and why, who accepted). Buttons: "Approve assignment" (when the setting is Office approves and an acceptance is held), "Offer split shift," "Call client," "Mark closed," "Escalate to Sam." A filter (All / Open / Covered / Escalated / Closed) and a search box (client or caregiver name).

**3. Schedule / Scheduler screen.** The schedule (list of shifts by day): each shift shows client, care type, date, start/end, assigned caregiver (or OPEN), and status (Scheduled / Confirmed / Open / Covered). For an OPEN shift: the ranked caregiver list (see C.4), who was offered, who accepted/declined, and the "Approve assignment" button (when Office approves). A "Create shift" form: client (pick), care type (pick), date, start/end, recurring (none / weekly — pick days), address (prefilled from the client), preferences/notes. Buttons: "Fill this shift" (run the scheduler), "Approve assignment," "Split shift," "Cancel shift."

**4. Inbox (Receptionist — Calls & messages) screen.** A list of inbound contacts (one card per call/text): caller (name/number, identified as caregiver / client / family / new inquiry / other), time, channel (call/text), the caller's words (or a transcript summary), the triage (URGENT / Can-wait), what the system did, and what needs a human. Urgent items are at the top, highlighted, and show the escalation status (who was contacted, whether they answered). Filters: All / Urgent / Can-wait / Needs a human / Handled. A search box. Buttons on each item: "Mark handled," "Call back," "Book free consultation" (for a new inquiry), "Create callout" (if it was a callout), "Reply."

**5. Timekeeper screen.** Three lists (or tabs): Missed clock-ins, Missed clock-outs, EVV/GPS failures. Each event (one card): shift (client, caregiver, date, start/end), what was missed, when it was detected, who was contacted, what they replied, the reconciled hours, and the status (Reconciled / Needs review / Escalated). Buttons: "Change hours" (edit the reconciled hours — the change is logged), "Call caregiver," "Mark reviewed." A "Late pattern" list: caregivers late 3+ times in 2 weeks (from Part B, B.4).

**6. Memory / Profiles screen.** A search box (caregiver or client name) and a list. Caregiver profile (one card per caregiver): name, role, phone, preferred channel (text/call/both), best times, availability, skills, credentials, reliability (on-time %, callout %), strengths, transport, language, status (active/dormant/unresponsive), "do not contact" rules (each with "learned from"), "do not pair" (which clients), and a history (recent shifts, callouts, confirmations). Client profile: name, address/neighborhood, care type, care plan, routine, preferences (same caregiver, language, gender if asked, time of day), who they liked / didn't want back, family contact (name, phone, preferred channel), risk tier (Standard / High-needs), and a history. Agency rules list: each rule in plain language, with category, who created it, and whether it is active. A form to add a rule ("Write a rule in plain language") and buttons to edit/delete a rule. Every learned preference shows "learned from" (which conversation or action). Buttons: "Edit," "Delete," "Add a preference."

**7. Engagement / Bench screen.** Active caregivers: who was checked in this week, who replied (and their availability), who is unresponsive. Dormant bench: who hasn't worked in 30+ days, who was contacted, who came back (and when), who said no/not now (and when to check back), who asked not to be contacted. Bench size over time (a simple count by week/month — no chart is required; a list of counts is enough). Buttons: "Check in now" (send a check-in to a caregiver), "Reactivate" (contact a dormant caregiver), "Pause engagement" (for a caregiver on leave).

**8. Confirmations screen.** A list of upcoming shifts (today and tomorrow): each shows client, caregiver, date/time, whether the caregiver confirmed (Confirmed / Can't make it / No reply), the briefing that was sent (and whether it was read), and any problem flagged. Buttons: "Send confirmation now," "Resend briefing," "Call caregiver," "Reassign" (if they can't make it → A.1).

**9. Mass outreach (Blasts) screen.** A "New blast" form: message (textbox, or pick a template), audience (All caregivers / Active only / a credential group / a neighborhood / custom list), channel (SMS / Voice / Both — per each caregiver's preferred channel), and a preview (who will get it, on which channel, and who will be skipped for a "do not contact" rule). A "Send" button (requires a human — the system never sends a blast on its own) and a "Schedule" option. A list of past blasts: message, audience, channel, sent time, sent by, delivery (sent / delivered / replied counts), and replies. Templates: a list of saved templates (including the hurricane/emergency template and the credential-expiry template from Part B, B.8) with "Use" buttons.

**10. Write-back / Activity log screen.** A list of conversation summaries (one card per conversation): who, when, channel, what was said/decided, what changed, and the links (caregiver, client, shift). Flags: "Needs review," "Urgent." Filters: All / Needs review / Urgent / By caregiver / By client. A search box. Buttons: "Edit summary," "Mark reviewed."

**11. Settings screen (Phoebe settings — Office only).** Autonomy: "Callout auto-assign" (Office approves / Full auto), "Scheduler autonomy" (Office approves / Full auto) — each can be set per client (a list of clients with their setting). Times: callout escalation window (default 15 min), missed-clock-in grace period (default 15 min), no-reply escalation (default 10 min), confirmation timing (day before at 5 PM + morning-of 2 hours before), engagement frequency (weekly active / monthly dormant), dormant threshold (default 30 days). Escalation: the on-call person (name, phone) and the escalation order (a list — person 1, person 2, then Sam), and the "urgent" definition (which reasons count as urgent). Channels and quiet hours: which channels the system uses (call, text, both) and quiet hours for non-urgent outbound calls (default none after 9 PM). Templates: the message/call templates (see C.5) — the office can edit any template. Limits: parallel-call limit (default 50), blast cap (default 2 per week to the whole workforce), urgent-cover premium (default $0 — Sam sets it; e.g., +$2/hr).

### C.3 — Data model (Supabase tables)

Use the existing Care Manager tables for clients, caregivers, shifts, notes, hours, documents, and family contacts. Add these tables (all fields listed; "id" is a unique key on every table; "created_at" and "updated_at" are timestamps on every table). All example data is marked EXAMPLE.

- **callouts:** id, shift_id, caregiver_id (the one who called out), client_id, reason (text), reason_code (sick / emergency / car / family / other), reported_at (timestamp), reported_via (call / text / office), status (open / covered / escalated / closed), assigned_caregiver_id (when covered), summary (text — who was contacted, who declined and why, who accepted), closed_at, closed_by (system / office / sam).
- **outreach_attempts:** id, callout_id (or shift_id for scheduler outreach), caregiver_id, channel (call / text), sent_at, response (accept / decline / no_answer / later), responded_at, response_text (the caregiver's own words, if any), response_reason (if given).
- **shifts (extend the existing shifts table):** add status (scheduled / confirmed / open / covered / callout / missed / completed / cancelled), risk_tier (standard / high_needs), assigned_via (office / system_auto / system_proposed), confirmed_at, briefing_sent (true/false), briefing_text, coverage_notes.
- **confirmations:** id, shift_id, caregiver_id, sent_at, channel (call / text), stage (day_before / morning_of), response (confirmed / cant_make_it / no_reply), responded_at, briefing_sent (true/false), briefing_text, problem_flag (true/false), problem_text.
- **messages (inbox):** id, direction (inbound / outbound), channel (call / text), from_phone, from_name, from_type (caregiver / client / family / new_inquiry / vendor / other), to_phone, to_name, summary (text), transcript (text, if a call), triage (urgent / can_wait), reason_code (callout / scheduling / clock_in / new_inquiry / billing / other), status (open / handled / needs_review), related_shift_id, related_client_id, related_caregiver_id, escalated_to (name/phone), escalated_at, handled_by, handled_at.
- **timekeeper_events:** id, shift_id, caregiver_id, client_id, type (missed_clock_in / missed_clock_out / gps_failure), scheduled_time, detected_at, grace_minutes, contacted_at, channel, caregiver_reply (on_my_way / cant_make_it / left_on_time / still_there / gps_confirm_yes / gps_confirm_no / no_reply), replied_at, reconciled_hours (number), reconciled_by (system / office), status (reconciled / needs_review / escalated), notes.
- **caregiver_profiles (extend the existing caregivers table, or a linked table):** caregiver_id, preferred_channel (text / call / both), best_contact_times (text), availability (JSON — days/times available), skills (list), strengths (list — e.g., dementia, post_hospital), transport (car / bus / other), transport_reliable (true/false), language (english / spanish / both), reliability_on_time_pct (number), reliability_callout_count (number), do_not_contact (JSON — a list of rules, each with: rule, scope [channel/time/shift_type], learned_from, created_at), do_not_pair_client_ids (list), status (active / dormant / unresponsive / on_leave), last_contacted_at, last_worked_at, engagement_paused (true/false).
- **client_profiles (extend the existing clients table, or a linked table):** client_id, routine (text — the daily routine), preferences (JSON — same_caregiver [true/false], language, gender, time_of_day), liked_caregiver_ids (list), do_not_want_caregiver_ids (list), family_contact_name, family_contact_phone, family_contact_email, family_preferred_channel (text / call / both), family_contact_hours (text, e.g., "9 AM–6 PM"), risk_tier (standard / high_needs).
- **agency_rules:** id, rule_text (plain language), category (matching / contacting / confirmation / other), created_by, active (true/false), learned_from (conversation/action, if learned rather than written).
- **engagement:** id, caregiver_id, type (weekly_checkin / dormant_reactivation / birthday / anniversary / referral_ask), sent_at, channel, response (text), responded_at, availability_update (JSON), status (replied / no_reply / reactivated / declined / do_not_contact / unhappy_flagged), next_check_back_at.
- **blasts:** id, message (text), template_id (if from a template), audience (text — who it was sent to, e.g., "all caregivers" or a filter), channel (sms / voice / both), sent_at, sent_by (office person), scheduled_at (if scheduled), sent_count, delivered_count, replied_count, status (sent / scheduled / cancelled).
- **blast_replies:** id, blast_id, caregiver_id, reply_text, replied_at, routed_to (office_inbox / scheduler / none), urgent_flag (true/false).
- **writebacks:** id, related_shift_id, related_client_id, related_caregiver_id, conversation_id (the message/call it came from), summary_text (plain language), summary_text_es (Spanish, if the conversation was in Spanish), needs_review (true/false), urgent (true/false), created_at, edited_by, edited_at.
- **settings (Phoebe settings — one row, or one row per key):** key, value. Keys: callout_auto_assign (office_approves / full_auto), scheduler_autonomy (office_approves / full_auto), callout_escalation_minutes (15), missed_clockin_grace_minutes (15), no_reply_escalation_minutes (10), confirmation_day_before_time (17:00), confirmation_morning_hours_before (2), engagement_active_days (7), engagement_dormant_days (30), dormant_threshold_days (30), parallel_call_limit (50), blast_cap_per_week (2), quiet_hours_start (21:00), urgent_cover_premium_per_hour (0), on_call_person (name/phone), escalation_order (JSON list), per_client_autonomy (JSON — client_id → office_approves/full_auto).

### C.4 — Matching logic (who is eligible for a shift, and in what order they are contacted)

This is the heart of the build. Get this exactly right.

**Eligibility (hard filters — a caregiver must pass ALL of these to be contacted).**
1. **Role/credential matches the care type.** The care type on the shift sets the minimum credential: companion care = any caregiver (CNA, LVN, or RN); personal care = CNA or higher; Alzheimer's/dementia care = a caregiver trained in dementia care (the caregiver's record must show dementia training); transitional/post-hospital care = LVN or RN (or a CNA the office has marked as qualified for post-hospital); 24-hour care = any caregiver, but the shift is split into blocks and no one works more than 12 hours in a row; end-of-life support = a caregiver the office has marked as qualified for end-of-life; veteran care = any caregiver (no special credential, but the office may prefer one who has worked with veterans).
2. **Background check = Cleared.** All three Texas checks (criminal history, Employee Misconduct Registry, Nurse Aide Registry) must be Cleared and the result stored. If any check is Not started or In progress, the caregiver is NOT eligible.
3. **License/ID current.** The caregiver's government ID, CNA certificate / LVN / RN license, and CPR card must be on file and not expired, and must not expire before the shift date. (Use the license/ID vault.)
4. **Not already booked.** The caregiver must not have another shift that overlaps the shift's start/end (including travel time — add 30 minutes before and after for travel).
5. **Available.** The caregiver's availability (from Memory Keeper / engagement check-ins) must include that day/time, and they must not be on leave, paused, or marked unavailable.
6. **In the service area.** The caregiver must be within the Houston service area for that client, and the estimated drive time (from the caregiver's neighborhood to the client's address) must be 45 minutes or less. (Part B, B.2 drive-time check.)
7. **Not under a "do not contact" rule** for this channel, time, or shift type. (Memory Keeper.) If the rule would block the only eligible caregiver, the system tells the office and does NOT contact them.
8. **Not in a "do not pair" with this client.** (Memory Keeper — the client or the caregiver asked not to be paired again.)
9. **Not the caregiver who just called out** (for a callout cover). The caregiver who called out for this shift is never contacted to cover it.
10. **"Do not contact" for blasts only does not block a shift offer.** A caregiver who said "don't send me blasts" can still be offered a shift. (Blast rules and shift-offer rules are separate.)

**Ranking (the order they are contacted).** Score each eligible caregiver. Contact in score order (highest first). Score (start at 0, add points):
- Continuity: +50 if they are the client's usual/regular caregiver; +30 if they have worked with this client before (but are not the regular).
- Reliability: +0 to +20 based on on-time rate (on-time % × 20, rounded — e.g., 95% on-time = +19). Minus 10 if they called out in the last 14 days.
- Client preference: +20 if the client/family asked for them by name; +20 if Memory Keeper says the client liked them.
- Proximity: drive time 0–15 min = +20; 16–30 min = +10; 31–45 min = +0.
- Strength match: +15 if their strength matches the care type (e.g., a dementia strength for a dementia client; a post-hospital strength for a post-hospital client).
- Availability freshness: +10 if they confirmed availability this week (via an engagement check-in).
- Rest: −10 if they just finished a shift that ended less than 12 hours before this shift starts (fatigue), or if they worked 6 days in a row.
- Language: +10 if they speak the client's preferred language (English/Spanish).
- New-client first visit: if this is a new client's first shift, +25 for a caregiver the office has marked "experienced / first-visit qualified" (so an experienced caregiver is offered first). (Part B, B.2 pairing.)
- Tie-break: if two caregivers have the same score, contact the one who has worked fewer hours this week first (spread the work), then the one who accepted most recently (they're responsive).

**Contact order (how many, and how fast).**
- Callout (urgent, same-day): contact ALL eligible caregivers in parallel at once (call + text), up to the parallel-call limit (default 50). First acceptance wins (subject to the office-approval setting). Re-contact caregivers who did not answer once more after 10 minutes if the shift is still open.
- Routine scheduler shift (not urgent, future-dated): contact the top 3 in score order, one at a time, 10 minutes each. If none accepts, contact the next 3. Repeat until the shift is filled or the list is exhausted.
- New-client first shift: contact the top 3 in score order (with the first-visit bonus), one at a time, 15 minutes each (give them more time to consider a new client).
- If the list is exhausted and the shift is still open → escalate to the office (see C.7).

### C.5 — Message and call flows (exact scripts/templates)

Use these exact words (with [brackets] for variables). The office can edit any template in Settings. All messages are in plain language, warm and short. Spanish versions are required where noted (Part B, B.3/B.9). A caregiver replies by text (1 / 2 / a word) or by voice (pressing 1 or 2, or saying "yes" / "no").

1. **Callout — to eligible caregivers (call + text, parallel):** "Hi [caregiver first name], Champions Home Care has an open shift: [client first name] in [neighborhood], [date] [start time]–[end time], [care type]. Reply 1 to take it, 2 if you can't."
2. **Callout — acceptance confirmation (to the caregiver who accepted):** "Thank you, [name]. You're confirmed for [client] in [neighborhood], [date] [start]–[end]. The address is [address]. Please clock in when you arrive. Reply if you have a question."
3. **Callout — to the client/family contact (when a substitute is assigned):** "Hi [family first name], this is Champions Home Care. [Regular caregiver first name] called out sick for [client]'s visit [date] at [time], so [substitute first name] ([role]) will be there instead. [Substitute first name] will arrive at [time]. Reply if you have a question, or call us at (346) 207-2323."
4. **Callout — escalation to the office on-call person:** "URGENT — Uncovered shift: [client] in [neighborhood], [date] [start]–[end], [care type]. [Calling-out caregiver] called out ([reason]). We contacted [N] caregivers: [N] declined, [N] did not answer. Options: reschedule, split the shift, or call the next tier. Full summary is in Care Manager → Callouts."
5. **Scheduler — shift offer (to a caregiver, routine):** "Hi [name], Champions Home Care has a shift for you: [client first name] in [neighborhood], [date] [start]–[end], [care type]. Reply 1 to take it, 2 if you can't."
6. **Scheduler — assignment confirmation (to the caregiver):** "You're confirmed for [client] in [neighborhood], [date] [start]–[end]. Address: [address]. Thank you."
7. **Scheduler — new-client first-visit intro (to the family contact):** "Hi [family first name], this is Champions Home Care. [Caregiver first name] ([role]) will be with [client] on [date] at [time] for [his/her] first visit. [Caregiver first name] is [one line, e.g., 'experienced with dementia care']. Reply if you have a question, or call us at (346) 207-2323."
8. **Receptionist — new inquiry (booking a consultation):** "Thank you for calling Champions Home Care. I'd like to book your free in-home consultation. What day and time work for you? We'll come to [client]'s home, meet [him/her], and give you a specific written quote. There's no charge for the visit."
9. **Timekeeper — missed clock-in (to the caregiver):** "Hi [name], you're scheduled for [client] at [time] and we haven't seen your clock-in yet. Are you on your way? Reply 1 if you're on your way, 2 if you can't make it."
10. **Timekeeper — missed clock-out (to the caregiver):** "Hi [name], your shift for [client] ended at [time]. Did you clock out? Reply 1 if you left on time, 2 if you're still there."
11. **Timekeeper — GPS failure (to the caregiver):** "Hi [name], we recorded your clock-in for [client], but the GPS didn't show you at [address]. Are you at [client]'s home? Reply 1 for yes, 2 for no."
12. **Confirmation — day before (to the caregiver):** "Hi [name], confirming your shift tomorrow with [client] at [time] — [address]. Reply 1 to confirm, 2 if you can't make it."
13. **Confirmation — care-plan briefing (to the caregiver, after they confirm):** "Your briefing for [client] tomorrow: [care-plan summary — key needs, routine, and any changes since your last visit]. Reply if you have a question."
14. **Confirmation — to the family contact (day before):** "Hi [family first name], [caregiver first name] will be with [client] tomorrow at [time]. Reply if anything changed."
15. **Engagement — weekly check-in (to an active caregiver):** "Hi [name], checking in — are you available this week? Any days you can't do? Anything changed (transport, preferences)? Reply with your availability."
16. **Engagement — dormant reactivation (to a dormant caregiver):** "Hi [name], this is Champions Home Care. We have shifts open and we'd love to have you back. Are you available? What days work?"
17. **Mass outreach — hurricane/emergency template:** "Champions Home Care — severe weather. Please check in: are you safe? Can you make your shift? Reply 1 if safe, 2 if you need help."
18. **Mass outreach — credential-expiry template:** "Hi [name], your [credential] expires in [N] days. Here's how to renew: [link/instructions]. Please renew it so you can keep working shifts."
19. **Write-back — no message template.** The summary is a record (see C.3, writebacks), written in plain language (see B.9).

### C.6 — Memory / profile fields (exact)

- **Caregiver profile fields** (the system stores these; the office can view/edit all of them): preferred_channel (text / call / both), best_contact_times, availability (days/times), skills, strengths, transport, transport_reliable, language, on_time_pct, callout_count, do_not_contact (list of rules, each: rule text, scope, learned_from, created_at), do_not_pair_client_ids, status, last_contacted_at, last_worked_at, engagement_paused. (Same as C.3, caregiver_profiles.)
- **Client profile fields:** routine, preferences (same_caregiver, language, gender, time_of_day), liked_caregiver_ids, do_not_want_caregiver_ids, family_contact_name/phone/email/preferred_channel/contact_hours, risk_tier. (Same as C.3, client_profiles.)
- **Agency rules:** rule_text (plain language), category, created_by, active, learned_from. The system learns a rule when the office acts the same way 3 times (e.g., the office always confirms a 24-hour shift by phone → the system proposes the rule "Always confirm a 24-hour shift by phone" and the office confirms it). A learned rule is marked "suggested" until the office confirms it.
- **"Learned from":** every learned preference/rule stores the source (the conversation id or the action) so the office can see where it came from.

### C.7 — Escalation rules (exact times and order)

- **Callout:** no acceptance in 15 minutes → office on-call person (call + text). No answer in 10 minutes → next person on the escalation list → then Sam. High-needs client → office on-call person IN PARALLEL (do not wait 15 minutes).
- **Scheduler:** no acceptance in 30 minutes (routine shift) or 2 hours (future-dated shift) → office with the list and options. New client's first shift with no qualified caregiver → office at once.
- **Receptionist urgent:** contact the office on-call person at once; no answer in 10 minutes → next person → then Sam.
- **Timekeeper:** caregiver no reply in 10 minutes → office. Caregiver "can't make it" → A.1 (callout). GPS failure unexplained → office. Caregiver still on site past the scheduled end → office.
- **Memory Keeper:** a "do not contact" rule would leave a shift uncovered → office (system will not break the rule). A learned preference conflicts with an existing rule → office to resolve.
- **Engagement:** caregiver says leaving/unhappy/has a complaint → office (human calls them). Dormant caregiver's credentials lapsed → office (can't reactivate until renewed). Unresponsive after two tries → office.
- **Confirmations:** caregiver can't make it → A.1. Caregiver flags a problem → office. No reply by 2 hours before the shift → office.
- **Mass outreach:** a reply is urgent → office. A reply is "don't contact me" → system marks do-not-contact and tells the office.
- **Write-back:** a summary flagged "needs review" → office. A summary flagged urgent → office.
- **Escalation order** (the list the office sets in Settings): person 1 (on-call, name + phone), person 2 (name + phone), then Sam (name + phone). The system tries each in order, 10 minutes apart, and logs every attempt.

### C.8 — Human-approval settings (exact settings and defaults)

- **Callout auto-assign:** Office approves (default) / Full auto. Can be set per client. Default: Office approves for all clients; high-needs clients stay on Office approves until Sam changes them.
- **Scheduler autonomy:** Office approves (default) / Full auto. Can be set per client or per shift type. Default: Office approves; a new client's first shifts stay on Office approves.
- **Receptionist:** answers and handles routine items on its own (no approval). Never promises a caregiver, a price, or a start date. Office sets the on-call person, the escalation order, and the "urgent" definition.
- **Timekeeper:** contacts the caregiver and reconciles routine items on its own (no approval). Office reviews and can change any reconciled hours.
- **Memory Keeper:** learns and applies preferences automatically (no approval). A "do not contact" rule is NEVER overridden by the system — only a human can override it, and the override is logged. Office can set Memory Keeper to "suggest only" for a new caregiver/client.
- **Engagement:** sends check-ins and reactivations on its own (no approval). Office sets the frequency and the dormant threshold, and reviews the "unresponsive" and "leaving/unhappy" flags.
- **Confirmations:** sends confirmations and briefings on its own (no approval). Office writes/approves the briefing template and sets the timing.
- **Mass outreach:** ALWAYS requires a human to write/approve and tap Send. The system never blasts on its own. Office sets who can send a blast (office staff only).
- **Write-back:** automatic (no approval). Office can edit any summary. The system never deletes a summary.

### C.9 — Acceptance checks (how to verify the build works)

Run these checks with EXAMPLE data before the office uses the module with real caregivers/clients. Each check must pass. If a check fails, the builder fixes it before the next check.

1. **Doors & sign-in:** open the Office door, sign in (email + password), and confirm the Phoebe screens are visible only under the Office door. Open the Patient door and the Caregiver door and confirm NO Phoebe screen or control is visible there.
2. **Callout (happy path):** create an EXAMPLE callout (Angela M. calls out for Margaret H., today 9 AM–12 PM, sick). Confirm the system logs it, marks the shift OPEN, contacts the eligible EXAMPLE caregivers in parallel, records a reply, and (with the setting on "Office approves") holds the acceptance for the office to approve. Approve it and confirm the shift is assigned, the client/family is notified, and the callout is CLOSED with a full summary.
3. **Callout (no one accepts):** create an EXAMPLE callout where no caregiver accepts. Confirm the system escalates to the office on-call person after 15 minutes with a full summary (who was contacted, who declined and why, who did not answer).
4. **Callout (high-needs):** create an EXAMPLE callout for a high-needs client (Elena R., Alzheimer's/dementia). Confirm the system contacts the office on-call person IN PARALLEL with the caregiver outreach (does not wait 15 minutes).
5. **Scheduler:** create an EXAMPLE open shift (Robert T., personal care, tomorrow 8 AM–4 PM). Confirm the system lists the eligible caregivers in ranked order (with the score and the reason), offers the shift, and (with "Office approves") holds the assignment for approval. Approve it and confirm the schedule, the record, and the client/family notification are updated.
6. **Scheduler (no one eligible):** create an EXAMPLE shift with no eligible caregiver (e.g., a care type no one is credentialed for). Confirm the system escalates to the office with the list and the options, and does NOT assign an unqualified caregiver.
7. **Receptionist:** call/text the Champions number as an EXAMPLE caregiver (callout), an EXAMPLE family member (scheduling question), and an EXAMPLE new inquiry. Confirm the system answers, routes each correctly, triages urgent vs. can-wait, and logs a summary for each. Confirm the system does NOT promise a price, a specific caregiver, or a start date to a new inquiry.
8. **Receptionist (urgent):** send an EXAMPLE urgent message (a caregiver reporting a client is unwell). Confirm the system contacts the office on-call person at once and keeps trying until someone answers.
9. **Timekeeper (missed clock-in):** create an EXAMPLE shift where the caregiver does not clock in. Confirm the system flags it after the 15-minute grace period, contacts the caregiver, records the reply ("on my way" and "can't make it"), and routes "can't make it" to callout coverage.
10. **Timekeeper (missed clock-out):** create an EXAMPLE shift where the caregiver does not clock out. Confirm the system contacts the caregiver, reconciles the hours to the scheduled end when they reply "left on time," and flags the shift for the office when they reply "still there" or don't reply.
11. **Timekeeper (GPS failure):** create an EXAMPLE clock-in with a GPS that does not show the caregiver at the client's address. Confirm the system asks the caregiver to confirm their location and logs the GPS reading and the reply for the office.
12. **Memory Keeper:** have an EXAMPLE caregiver say (by text) "don't text me after 9 PM." Confirm the system stores it as a "do not contact" rule with "learned from," and does NOT text that caregiver after 9 PM. Then have the office override the rule once and confirm the override is logged (who, when, why).
13. **Memory Keeper (do not pair):** mark an EXAMPLE client and caregiver as "do not pair." Confirm the system never offers that caregiver for that client.
14. **Engagement:** run an EXAMPLE weekly check-in. Confirm the system sends it on the caregiver's preferred channel, records the reply, and updates availability. Mark an EXAMPLE caregiver as dormant (30+ days, no work) and confirm the system contacts them to reactivate, and that a "don't contact me" reply stops all contact.
15. **Confirmations:** create an EXAMPLE shift for tomorrow. Confirm the system sends the confirmation the day before at 5 PM and the morning-of reminder 2 hours before, sends the care-plan briefing when the caregiver confirms, and flags a problem (e.g., "I can't lift") for the office BEFORE the shift.
16. **Mass outreach:** write an EXAMPLE blast, choose an audience, and review the preview. Confirm the preview lists who will get it (and on which channel) and who will be skipped for a "do not contact" rule. Confirm the blast does NOT send until a human taps Send.
17. **Write-back:** complete an EXAMPLE callout and an EXAMPLE confirmation. Confirm a plain-language summary is written into the client record, the caregiver record, and the shift log, and that a summary the system couldn't understand is flagged "needs review."
18. **Matching (eligibility):** create an EXAMPLE caregiver whose background check is NOT cleared, one whose license is expired, and one who is already booked at that time. Confirm NONE of them is contacted for an open shift (they are not eligible).
19. **Matching (ranking):** create an EXAMPLE open shift for a client whose usual caregiver is available. Confirm the usual caregiver is ranked first (continuity +50) and is contacted first.
20. **Guards:** confirm no Phoebe screen, control, or message is visible or reachable from the Patient door or the Caregiver door, and that a family member signed in as Patient cannot see any other client, any caregiver's pay, or any office screen.
21. **No client charge rate:** confirm no screen, message, or summary prints a client charge rate (hourly or total). Caregiver pay rates (CNA $17, LVN $30, RN $48) are shown only on the office hours/payroll screens, never to a family or a caregiver.
22. **Phone width:** open every Phoebe screen at phone width (360–390px). Confirm no horizontal scroll (the page does not pull side to side), every button is fully visible and tappable, and no text is cut off.

---

— Claude, Sam Mac Ford's team. December 23, 2026.
