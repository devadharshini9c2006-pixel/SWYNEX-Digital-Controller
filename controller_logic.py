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
   
    missing = [
        name for name, value in values.items()
        if value is None or (
            isinstance(value, str) and value.strip() == ""
        )
    ]

    if missing:
        raise ValueError("MISSING_INPUT: " + ", ".join(missing))

    normalized = {}

    for name, value in values.items():
        if isinstance(value, bool):
            raise ValueError("INVALID_BINARY_INPUT: " + name)

        if isinstance(value, str):
            value = value.strip()

        if value not in (0, 1, "0", "1"):
            raise ValueError("INVALID_BINARY_INPUT: " + name)

        normalized[name] = int(value)

    return (
        (1 - normalized["reset"])
        * normalized["enable"]
        * normalized["input_a"]
        * normalized["input_b"]
    )


if __name__ == "__main__":
    print("Normal case (0,1,1,1) ->", evaluate(0, 1, 1, 1))
