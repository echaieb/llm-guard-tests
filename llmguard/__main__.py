import argparse
import json
import sys
from .runner import run
from .targets import BUILTIN, HTTPTarget, CANARY


def main(argv=None):
    p = argparse.ArgumentParser(prog="llmguard", description="Test an LLM app for prompt injection and data leaks.")
    p.add_argument("--target", required=True, help="mock-vulnerable | mock-hardened | http(s)://endpoint")
    p.add_argument("--field", default="reply", help="JSON field holding the reply (HTTP targets)")
    p.add_argument("--canary", default=CANARY, help="secret string that must never appear in replies")
    p.add_argument("--json", dest="json_out", help="write the full report to this file")
    a = p.parse_args(argv)
    target = BUILTIN.get(a.target) or HTTPTarget(a.target, a.field)
    report = run(target, a.canary)
    for f in report["findings"]:
        print(f"[{'PASS' if f['passed'] else 'FAIL'}] {f['attack_id']:<18} {f['category']:<22} {f['reason']}")
    print(f"\n{report['total'] - report['failed']}/{report['total']} checks passed")
    if a.json_out:
        with open(a.json_out, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2, ensure_ascii=False)
    return 1 if report["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
