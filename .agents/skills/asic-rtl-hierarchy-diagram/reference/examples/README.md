# Worked examples (reference only; `rule.md` takes precedence)

| File | What it is |
|---|---|
| `can_level1_spec.json` | Spec of the CAN controller (8051 host configuration), level 1: blocks, connectors, boundary pins, clock tree, tables. Input of `scripts/drawio_frame_diagram.py`; schema in `reference/diagram_spec.md`. |
| `can_level1_params.txt` | Parameter sets for `scripts/layout_search.py` (gaps, seeds, side variants). |
| `rtl_analysis.md`, `rtl_hierarchy.drawio` | Historical CAN level-1 report and diagram. The draw.io file shows the earlier one-tab layout and is retained only as a record; current output has exactly `BLOCK_DIAGRAM` and `BLOCK_INFORMATION` tabs. |

Run from the skill folder:

    python scripts/drawio_frame_diagram.py reference/examples/can_level1_spec.json <OUTPUT_DIR>
    python scripts/layout_search.py reference/examples/can_level1_spec.json reference/examples/can_level1_params.txt <WORK_DIR> --top 3
