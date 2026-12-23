// Champions Home Care — lead intake endpoint (champions-lead)
// Pattern follows the Sam Mac Cruises CRM bridge (Dec 21, 2026):
// public POST endpoint (verify_jwt = false) -> validated insert into
// public.leads with the service role key -> confirmation ref returned.
// Email alerts to Sam are sent by the VM-side relay (relay.py), which
// watches for rows with alerted_at null; this function only stores.

import { createClient } from "https://esm.sh/@supabase/supabase-js@2";

const ALLOWED_ORIGINS = [
  "https://sammacford.github.io",
  "https://championshomecaretx.com",
  "https://www.championshomecaretx.com",
];
const FALLBACK_ORIGIN = "https://sammacford.github.io";
const MAX_BODY_BYTES = 16 * 1024;

function corsHeaders(req: Request): Record<string, string> {
  const origin = req.headers.get("origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ALLOWED_ORIGINS.includes(origin)
      ? origin
      : FALLBACK_ORIGIN,
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}

function json(
  req: Request,
  status: number,
  body: Record<string, unknown>,
): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...corsHeaders(req) },
  });
}

function clean(value: unknown, cap: number): string | null {
  if (typeof value !== "string") return null;
  const trimmed = value.trim();
  if (!trimmed) return null;
  return trimmed.slice(0, cap);
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") {
    return new Response(null, { status: 204, headers: corsHeaders(req) });
  }
  if (req.method !== "POST") {
    return json(req, 405, { ok: false, error: "method_not_allowed" });
  }

  const raw = await req.text();
  if (new TextEncoder().encode(raw).length > MAX_BODY_BYTES) {
    return json(req, 413, { ok: false, error: "payload_too_large" });
  }

  let data: Record<string, unknown>;
  try {
    data = JSON.parse(raw);
  } catch {
    return json(req, 400, { ok: false, error: "malformed_json" });
  }
  if (typeof data !== "object" || data === null || Array.isArray(data)) {
    return json(req, 400, { ok: false, error: "malformed_json" });
  }

  // Honeypot: a filled "website" field means a bot. Pretend success,
  // store nothing (same behavior as the Cruises bridge).
  if (typeof data.website === "string" && data.website.trim() !== "") {
    return json(req, 200, { ok: true });
  }

  const kind = clean(data.kind, 20);
  if (kind !== "consultation" && kind !== "application") {
    return json(req, 400, { ok: false, error: "kind_required" });
  }

  const name = clean(data.name, 200);
  if (!name) {
    return json(req, 400, { ok: false, error: "name_required" });
  }

  const phone = clean(data.phone, 60);
  if (!phone || (phone.replace(/\D/g, "").length < 7)) {
    return json(req, 400, { ok: false, error: "phone_required" });
  }

  const email = clean(data.email, 200);
  if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return json(req, 400, { ok: false, error: "email_invalid" });
  }

  const row: Record<string, unknown> = {
    kind,
    name,
    phone,
    email,
    status: "new",
    source: "champions-site",
  };

  if (kind === "consultation") {
    row.who_needs_care = clean(data.who, 100);
    row.help_type = clean(data.help, 200);
    row.best_time = clean(data.time, 100);
    row.notes = clean(data.notes ?? data.message, 2000);
  } else {
    row.area = clean(data.area, 200);
    row.experience = clean(data.experience ?? data.message, 2000);
    row.notes = clean(data.notes, 2000);
  }

  const supabase = createClient(
    Deno.env.get("SUPABASE_URL") ?? "",
    Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "",
  );

  const { data: inserted, error } = await supabase
    .from("leads")
    .insert(row)
    .select("id")
    .single();

  if (error || !inserted) {
    console.error("insert failed", error?.message ?? "no row returned");
    return json(req, 500, { ok: false, error: "store_failed" });
  }

  return json(req, 200, { ok: true, ref: `CHC-${inserted.id}` });
});
