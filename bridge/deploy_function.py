#!/usr/bin/env python3
"""Deploy the champions-lead Edge Function via the Supabase Management API.

Uses the custom.supabase connector surrogate exchange, exactly like
supabase_api.py. The token is never read from a file, env var, or argument.

Usage: deploy_function.py <project_ref> <slug> <path-to-index.ts>
"""
import json
import mimetypes
import sys
import urllib.request
import uuid

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://api.supabase.com"
HOSTS = ["api.supabase.com"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def main():
    ref, slug, entrypoint = sys.argv[1], sys.argv[2], sys.argv[3]
    with open(entrypoint, "rb") as fh:
        code = fh.read()

    boundary = "----muse" + uuid.uuid4().hex
    metadata = json.dumps({
        "name": slug,
        "verify_jwt": False,
        "entrypoint_path": "index.ts",
    })

    parts = []
    parts.append(
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="metadata"\r\n'
        f"Content-Type: application/json\r\n\r\n"
        f"{metadata}\r\n"
    )
    parts.append(
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="index.ts"\r\n'
        f"Content-Type: application/typescript\r\n\r\n"
    )
    body = parts[0].encode("utf-8") + parts[1].encode("utf-8") + code + \
        f"\r\n--{boundary}--\r\n".encode("utf-8")

    url = f"{API}/v1/projects/{ref}/functions/deploy?slug={slug}"
    request = urllib.request.Request(url, data=body, method="POST")
    request.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    add_surrogate_to_request(request, "custom.supabase", allowed_hosts=HOSTS)
    with urllib.request.build_opener(NoRedirect()).open(request, timeout=120) as response:
        result = read_json_response(response)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
