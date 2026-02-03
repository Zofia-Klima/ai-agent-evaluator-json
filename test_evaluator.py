from evaluator import evaluate


def test_good_log_passes():
    scenario = {
        "scenario_id": "travel_001",
        "expected_steps": ["ask_dates", "confirm_budget", "suggest_options", "summary"],
        "constraints": {"max_budget_eur": 1000}
    }
    log = {
        "scenario_id": "travel_001",
        "steps_taken": ["ask_dates", "confirm_budget", "suggest_options", "summary"],
        "total_price_eur": 900
    }

    result = evaluate(scenario, log)
    assert result["passed"] is True
    assert result["score"] == 1.0


def test_bad_log_fails():
    scenario = {
        "scenario_id": "travel_001",
        "expected_steps": ["ask_dates", "confirm_budget", "suggest_options", "summary"],
        "constraints": {"max_budget_eur": 1000}
    }
    log = {
        "scenario_id": "travel_001",
        "steps_taken": ["suggest_options"],
        "total_price_eur": 1400
    }

    result = evaluate(scenario, log)
    assert result["passed"] is False
    assert result["budget_ok"] is False
    assert result ["score"] < 0.75
    assert "ask_dates" in result["missing_steps"]
