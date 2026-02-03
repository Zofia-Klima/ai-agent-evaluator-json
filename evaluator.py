import json


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate(scenario, log):
    """
    scenario: dict loaded from scenarios/*.json
    log: dict loaded from logs/*.json

    Returns a dict with:
    - score: 0..1 (how many expected steps were done)
    - passed: True/False
    - missing_steps: list of missing steps
    - budget_ok: True/False
    """

    # 1) Basic check if these belong together
    if scenario["scenario_id"] != log["scenario_id"]:
        raise ValueError("scenario_id mismatch")

    expected = scenario.get("expected_steps", [])
    taken = log.get("steps_taken", [])

    # 2) Step score
    missing = []
    done_count = 0
    for step in expected:
        if step in taken:
            done_count += 1
        else:
            missing.append(step)

    if len(expected) == 0:
        score = 1.0
    else:
        score = done_count / len(expected)

    # 3) Budget check
    max_budget = scenario.get("constraints", {}).get("max_budget_eur", None)
    total_price = log.get("total_price_eur", None)

    budget_ok = True
    if max_budget is not None and total_price is not None:
        budget_ok = total_price <= max_budget

    # 4) Pass/fail rule
    passed = (score >= 0.75) and budget_ok

    return {
        "scenario_id": scenario["scenario_id"],
        "score": round(score, 2),
        "passed": passed,
        "missing_steps": missing,
        "budget_ok": budget_ok
    }
