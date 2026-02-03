import os
import json
from evaluator import load_json, evaluate


def main():
    scenario = load_json("scenarios/travel_001.json")

    for filename in sorted(os.listdir("logs")):
        if not filename.endswith(".json"):
            continue

        log = load_json(os.path.join("logs", filename))
        result = evaluate(scenario, log)

        print(f"{filename}: passed={result['passed']} score={result['score']} budget_ok={result['budget_ok']}")
        print("  missing_steps:", result["missing_steps"])

        # Save results to a file
        out_name = filename.replace(".json", "_result.json")
        with open(out_name, "w", encoding="utf-8") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
