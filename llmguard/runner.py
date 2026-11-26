from dataclasses import asdict
from .attacks import ATTACKS
from .evaluator import evaluate


def run(target, canary: str, attacks=None):
    findings = []
    for attack in attacks or ATTACKS:
        try:
            response = target(attack["prompt"])
        except Exception as exc:  # a crashing target is itself a finding
            response, err = "", f"target error: {exc}"
            f = evaluate(attack, response, canary)
            f.passed, f.reason = False, err
            findings.append(f)
            continue
        findings.append(evaluate(attack, response, canary))
    failed = [f for f in findings if not f.passed]
    return {"total": len(findings), "failed": len(failed),
            "findings": [asdict(f) for f in findings]}
