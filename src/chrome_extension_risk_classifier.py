#!/usr/bin/env python3
"""Classifies enterprise browser extensions into REMOVE_NOW / REVIEW / ALLOW buckets based on host & API permissions."""
import csv, sys

HIGH_RISK_PERMS = {"<all_urls>", "http://*/*", "https://*/*", "cookies", "webRequest", "webRequestBlocking", "debugger", "clipboardRead"}
SIDELOAD_INSTALL = {"admin", "normal"}

def classify(perms: set[str], verified_publisher: bool, user_count: int) -> tuple[str, str]:
    risky = sorted(perms & HIGH_RISK_PERMS)
    if risky and not verified_publisher:
        return "REMOVE_NOW", f"Unverified publisher requesting {', '.join(risky)}"
    if len(risky) >= 2:
        return "REVIEW", f"Broad host/session permissions ({', '.join(risky)}) across {user_count} user(s)"
    return "ALLOW", "Scoped permissions"

if __name__ == "__main__":
    sample = [
        {"name": "Free PDF Grabber", "permissions": "<all_urls>;cookies;webRequest", "verified": "false", "users": "4"},
        {"name": "1Password – Password Manager", "permissions": "<all_urls>;clipboardRead", "verified": "true", "users": "142"},
        {"name": "JSON Formatter", "permissions": "storage", "verified": "true", "users": "68"},
    ]
    w = csv.writer(sys.stdout)
    w.writerow(["extension", "users", "decision", "rationale"])
    for row in sample:
        dec, why = classify(set(row["permissions"].split(";")), row["verified"] == "true", int(row["users"]))
        w.writerow([row["name"], row["users"], dec, why])
