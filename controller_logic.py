"""SWYNEX Task 1: simulated digital controller logic.

Boolean decision: Y = NOT(reset) AND enable AND input_a AND input_b.
Inputs must be present and binary (0 or 1). No missing values are defaulted.
"""

REQUIRED_INPUTS = ("reset", "enable", "input_a", "input_b")


def evaluate(reset, enable, input_a, input_b):
    values = {
        "reset": reset,
        "enable": enable,
        "input_a": input_a,
        "input_b": input_b,
    }
    missing = [name for name, value in values.items() if value is None or value == ""]
    if missing:
        raise ValueError("MISSING_INPUT: " + ", ".join(missing))

    invalid = []
    normalized = {}
    for name, value in values.items():
        try:
            number = int(value)
        except (TypeError, ValueError):
            invalid.append(name)
            continue
        if str(value).strip() not in ("0", "1") and not isinstance(value, int):
            invalid.append(name)
        elif number not in (0, 1):
            invalid.append(name)
        else:
            normalized[name] = number
    if invalid:
        raise ValueError("INVALID_BINARY_INPUT: " + ", ".join(invalid))

    return (1 - normalized["reset"]) * normalized["enable"] * normalized["input_a"] * normalized["input_b"]


if __name__ == "__main__":
    print("Normal case (0,1,1,1) ->", evaluate(0, 1, 1, 1))
