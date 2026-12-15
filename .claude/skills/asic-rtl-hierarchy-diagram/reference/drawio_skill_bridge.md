# Quick structural view with the sibling skill drawio-skill

The sibling skill `drawio-skill` (third-party, MIT, vendored from
`vendor/drawio-skill/` by `scripts/sync_drawio.py` at the repository root)
bundles `rtl2ir.py`, a regex-based Verilog/SystemVerilog importer, and the
monochrome `soc-mono` block-diagram style. Use it for a fast first look at the
structure, or when the user asks for a plain auto-laid-out block diagram.

It does **not** replace the deliverables of this skill: the two-tab
`BLOCK_DIAGRAM` / `BLOCK_INFORMATION` files drawn with the bundled library
(RHD-020..025, RHD-040..063) are still mandatory. A drawio-skill view is a
draft or an extra figure, and it is labelled as such in the report.

## Where it is

`../drawio-skill/scripts/` relative to this skill folder. When it is missing,
say so and continue without it; it is optional.

## Commands

Run them on the comment-free scratch tree of step 2, never on the originals.
Do not pass `-I` to Python: the scripts import their own modules.

```sh
D=<skill folder>/../drawio-skill/scripts
python3 "$D/rtl2ir.py" <CLEAN_RTL_DIR> --top <TOP> --depth <N> -o <out>/<top>.ir.json
python3 "$D/diagramctl.py" build <out>/<top>.ir.json --from ir --direction LR -o <out>/<top>_quick.drawio
python3 "$D/validate.py" <out>/<top>_quick.drawio
```

- `--depth N` matches the overview level of step 1; `--dim 'u_a|u_b'` greys out
  instances that are out of scope.
- `--style-map FILE` overrides the `soc-mono` look.
- `validate.py` must report `0 error(s)`. Edge-crossing warnings are acceptable
  in a draft; report them.

## Limits

`rtl2ir.py` does not elaborate generate blocks, interfaces/modports, macros or
`include files. Cross-check its node and edge list against the hierarchy of
step 3 (`rtl_hier.py`) and state every difference; the `rtl_hier.py` result wins.
