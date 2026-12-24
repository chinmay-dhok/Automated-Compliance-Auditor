#!/usr/bin/env python3
"""Audits Markdown security policies against a canonical control-values-register.json to catch conflicting SLAs/thresholds."""
import json, os, re, sys

CONTRADICTIONS = [
    ("password_min_length", re.compile(r"minimum\s+(?:password\s+)?length\s+of\s+(\d+)", re.I), int),
    ("audit_log_retention_days", re.compile(r"retain(?:ed)?\s+for\s+(?:at\s+least\s+)?(\d+)\s+days", re.I), int),
    ("dr_test_cadence", re.compile(r"(bi-annual|semi-annual|quarterly|annual)\s+(?:disaster\s+recovery|DR|BCP)", re.I), str),
]

def audit_policies(policy_dir: str, register_path: str) -> int:
    canonical = json.loads(open(register_path, "r", encoding="utf-8").read())
    drift = 0
    for root, _, files in os.walk(policy_dir):
        for fn in sorted(files):
            if not fn.endswith(".md"):
                continue
            p = os.path.join(root, fn)
            txt = open(p, "r", encoding="utf-8", errors="ignore").read()
            for key, rx, cast in CONTRADICTIONS:
                for m in rx.finditer(txt):
                    found = cast(m.group(1))
                    expected = canonical[key]
                    if str(found).lower() != str(expected).lower():
                        print(f"[DRIFT] {fn}: {key}='{found}' contradicts canonical '{expected}'")
                        drift += 1
    print(f"Audit complete: {drift} policy value drift issue(s) detected.")
    return drift

if __name__ == "__main__":
    p_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    reg = sys.argv[2] if len(sys.argv) > 2 else "templates/control-values-register.json"
    sys.exit(1 if audit_policies(p_dir, reg) else 0)
