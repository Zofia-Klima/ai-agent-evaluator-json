# Ai Agent Evaluator (JSON)

A simple project showcasing:
- creating structured test cases (scenarios) in JSON
- simulating agent runs as JSON logs
- evaluating logs against expected steps and constraints (budget)
- automated tests with pytest

## Project idea

It is defined what an AI agent *should do* in a scenario file:
- expected workflow steps (expected_steps)
- constraints like maximum budget

Then log files have been created that simulate what the agent *actually did*:
- steps_taken
- total_price_eur

The evaluator compares both and outputs:
- score (shows how many steps have been completed)
- missing steps
- whether the budget rule was respected
- pass/fail

## Structure
```
scenarios/ -> scenario JSON files (test cases),
logs/ -> agent execution JSON logs,
evaluator.py,
run.py,
test_evaluator.py
```

## How to run

Install:
```bash
pip install -r requirements.txt
```
Run evaluation:
```bash
python run.py
```
Run tests:
```bash
pytest -q
```

## JSON formats
### Scenario (test case)

scenario_id: identifies the scenario

expected_steps: list of steps the agent should perform

constraints.max_budget_eur: optional budget constraint

### Log (agent run)

scenario_id: must match the scenario

steps_taken: steps the agent performed

total_price_eur: simulated total cost


## Project mapping

This project demonstrates:

Python usage

test case design

evaluation/scoring logic

working with structured JSON

automated testing in pytest