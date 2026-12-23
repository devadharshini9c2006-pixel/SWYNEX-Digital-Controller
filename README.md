# SWYNEX VLSI Design Internship — Task 1: Specify Logic

## Deliverable
A truth table and documented clock/reset assumptions for a fictional, simulated digital controller.

## Supplied inputs
- `practice-data.csv` — original 16-row practice input; preserved without modification.
- `data-dictionary.csv` — supplied field descriptions; preserved.
- `validation-template.csv` — supplied validation template; preserved.

## Field definitions
`case_id` is a synthetic text identifier. `reset`, `enable`, `input_a`, `input_b`, and `expected_output` are binary practice values (0 or 1). No units are specified in the supplied dictionary.

## Logic derived from practice data
The 16 supplied records match:

`output_y = (NOT reset) AND enable AND input_a AND input_b`

Equivalent Boolean expression: `Y = R' · E · A · B`.

The output is 1 only when reset=0, enable=1, input_a=1, and input_b=1. For all other binary combinations, output is 0.

## Clock/reset assumptions (design assumptions, not specified by the CSV)
1. The controller is treated as a synchronous design interface using a rising-edge clock.
2. Reset is active-HIGH and synchronous: it is sampled on the rising clock edge and has priority over enable.
3. When reset is asserted, the output is forced to 0 at the active clock edge.
4. When reset is deasserted, the output decision follows the Boolean equation above. Enable=0 produces output 0; it is not interpreted as a hold-last-value function because the supplied practice data specifies zero output for disabled cases.
5. Clock frequency, setup/hold timing, propagation delay, metastability behaviour, and physical implementation are outside this logic-only simulation.

## Input constraints and missing values
All four logic inputs must be present and binary (0 or 1). Missing values are rejected; they are never silently replaced. Values outside {0,1} are rejected. These checks are implemented in `controller_logic.py`.

## Files and workflow
1. Keep the supplied CSVs unchanged as source inputs.
2. Generate `truth_table.csv` from all 16 binary combinations using the documented equation.
3. Run `controller_logic.py` to evaluate inputs.
4. Review `validation-results.csv` and `validation-evidence.txt` for the four validation tests and the 16 source-record comparisons.

## Validation summary
- Normal input: (reset=0, enable=1, input_a=1, input_b=1) → output 1.
- Missing input: input_a absent → rejected with a missing-input error.
- Constraint violation: input_a=2 → rejected as non-binary.
- Reset test: (reset=1, enable=1, input_a=1, input_b=1) → output 0.
- All 16 supplied practice records are compared against the proposed equation in `validation-evidence.txt`.

## Limitations
This is a logic specification and software simulation, not synthesized or tested FPGA/ASIC hardware. The clock/reset behaviour is an explicit project assumption and needs confirmation if a later hardware specification is supplied. The dataset contains only 16 binary examples and does not define timing or electrical characteristics.
