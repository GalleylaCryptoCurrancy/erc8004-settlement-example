#!/usr/bin/env python3
"""Validate agent-registration.json against the ERC-8004 registration-v1
structure and check that it documents a 'settlement' service."""
import json, sys, urllib.request

path = sys.argv[1] if len(sys.argv) > 1 else "agent-registration.json"
if path.startswith("http"):
    req = urllib.request.Request(path, headers={"User-Agent": "Mozilla"})
    doc = json.load(urllib.request.urlopen(req, timeout=30))
else:
    doc = json.load(open(path))

errors = []
if doc.get("type") != "https://eips.ethereum.org/EIPS/eip-8004#registration-v1":
    errors.append("type must be the ERC-8004 registration-v1 URI")
for field in ("name", "description", "image", "services", "x402Support", "active", "registrations", "supportedTrust"):
    if field not in doc:
        errors.append(f"missing field: {field}")
services = doc.get("services") or []
for s in services:
    if not s.get("name") or not s.get("endpoint"):
        errors.append(f"service without name/endpoint: {s}")
settlement = [s for s in services if s.get("name") == "settlement"]
if len(settlement) != 1:
    errors.append(f"expected exactly one 'settlement' service, found {len(settlement)}")
else:
    s = settlement[0]
    if not str(s["endpoint"]).startswith("https://"):
        errors.append("settlement endpoint must be an https URL")
    if not s.get("version"):
        errors.append("settlement service should carry a version (ERC-8004: version is a SHOULD)")
    if not s.get("description"):
        errors.append("settlement service should document what the endpoint does")

if errors:
    print("INVALID"); [print("-", e) for e in errors]; sys.exit(1)
print("OK: ERC-8004 registration-v1 structure, one documented 'settlement' service ->", settlement[0]["endpoint"])
