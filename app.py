"""Group unresolved service tickets by age."""
import argparse
import json
from pathlib import Path


def run(data):
    from datetime import date
    today = date.fromisoformat(data["as_of"])
    result = {"recent": [], "week_or_older": []}
    for ticket in data["tickets"]:
        if type(ticket["closed"]) is not bool:
            raise ValueError("closed must be boolean")
        age = (today - date.fromisoformat(ticket["opened"])).days
        if age < 0:
            raise ValueError("opening date is in the future")
        if not ticket["closed"]:
            result["week_or_older" if age >= 7 else "recent"].append(ticket["id"])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(run(data), ensure_ascii=False, indent=2))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, AttributeError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
