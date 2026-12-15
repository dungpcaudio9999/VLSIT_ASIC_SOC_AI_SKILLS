---
name: asic-rtl-hierarchy-diagram
description: Analyze comment-free copies of existing Verilog or SystemVerilog RTL and document the design as implemented from top to submodules. Produce a two-tab draw.io hierarchy diagram, block and FSM diagrams, WaveDrom waveforms, and a source-grounded Markdown IP specification. Use when asked to map, explain, or document an existing RTL design.
compatibility: Windows PowerShell 5.1 or POSIX sh on Linux or macOS. RTL snapshot accepts Python 3.8+ or a platform Rust binary. Analysis and figures use Python 3.8+. Optional openpyxl for Excel or CSV input. Offline at runtime. Rust 1.70+ to build the native backend.
---

# RTL Hierarchy, Figures and IP Specification

<!-- TERMINOLOGY_START -->
Terminology: Register-Transfer Level (RTL); Finite-State Machine (FSM); Advanced Peripheral Bus (APB); Advanced eXtensible Interface (AXI). Read [reference/glossary.md](reference/glossary.md) before using this skill. Expand abbreviations on first use in generated prose; preserve code identifiers and resolve context-dependent meanings from the specification.
<!-- TERMINOLOGY_END -->
## Operating contract

1. Read [rule.md](rule.md) completely before doing anything. Its numbered rules (RHD-xxx) are mandatory and rank above everything else; this file only orders the work.
Precedence: `rule.md` overrides this file, and this file overrides the reference files. Reply to the user in the language they use.
2. References ([reference/](reference/)) explain terms, templates, and examples. Follow them for detail, but when a reference differs from a rule, follow the rule and report the difference.
3. Scripts ([scripts/README.md](scripts/README.md)) do the repeatable work so that tokens are spent on analysis, not on drawing or counting. Python 3 with the standard library only. Excel or CSV input (RHD-105): analyze it with `scripts/analyze_excel.py` (needs `openpyxl`); report any script problem and propose an update to the script.
4. Prerequisite (RHD-103): the snapshot launcher checks for Python or the native backend. Before a Python-only step, resolve Python with `scripts/find_python.ps1` on Windows or `scripts/find_python.sh` on Linux and macOS. Use that executable for the `python` examples. Report any Python-only step that is blocked. Start installation only with approval.
5. At the end of every run apply the self-improvement rules RHD-090..096.

<!-- CHECKLIST_START -->
## Progress checklist

Copy this list into your working notes and tick each step as it is done; it mirrors the workflow below and adds nothing to it.

- [ ] 1. Obtain the RTL directory and overview level N. Ask for missing values... (rules: RHD-010..013)
- [ ] 2. Prepare a fresh comment-free scratch tree before reading RTL for analysis. Record... (rules: RHD-002)
- [ ] 3. Trace the full in-scope hierarchy on the scratch tree, including parameters, defines... (rules: RHD-030..033)
- [ ] 4. Analyze functions, state, datapath and timing top-down. Decompose own logic into at... (rules: RHD-034..035)
- [ ] 5. Write `rtl_analysis.md` and draft `<top>_ip_spec.md` from the evidence. Derive the waveform plan... (rules: RHD-075..078)
- [ ] 6. Draw and validate the two-tab overview, IP and applicable module block views,... (rules: RHD-020..025)
- [ ] 7. Complete the Markdown specification with validated figures and sources. Reconcile figure coverage,... (rules: RHD-060..063)
- [ ] 8. Record improvements and audit every applicable rule with PASS, FAIL, NOT RUN,... (rules: RHD-078)
<!-- CHECKLIST_END -->

## Workflow (strictly in this order, RHD-070)

| Step | Do | Rules | Tool or reference |
|---|---|---|---|
| 1 | Obtain the RTL directory and overview level N (1 = TOP and children, 2 = one more level, `all` = full depth). Ask for missing values together. | RHD-010..013 | |
| 2 | Prepare a fresh comment-free scratch tree before reading RTL for analysis. Record original file hashes and the path mapping. | RHD-002, 030, 106, 112 | Run `scripts/run.ps1` on Windows or `scripts/run.sh` on Linux and macOS. Use the snapshot command in the [runtime guide](reference/snapshot_runtime.md). |
| 3 | Trace the full in-scope hierarchy on the scratch tree, including parameters, defines and generate branches. Inspect the cleaned code to confirm the heuristic inventory. | RHD-030..033, 036, 037, 107 | `python scripts/rtl_hier.py <CLEAN_RTL_DIR> --top MODULE --md`; use `--ports MODULE` and use `--depth N` for the overview inventory. |
| 4 | Analyze functions, state, datapath and timing top-down. Decompose own logic into at most 10 functional groups. Inventory FSMs, then trace every signal and group interfaces by function, direction and initiating side. | RHD-034..035, 071..074, 080..083, 109 | [Interface groups](reference/interface_groups.md) |
| 5 | Write `rtl_analysis.md` and draft `<top>_ip_spec.md` from the evidence. Derive the waveform plan and obtain confirmation before drawing waveforms. | RHD-075..078, 107, 110 | [Analysis template](reference/analysis_template.md), [IP specification and figure guide](reference/ip_spec_guide.md) |
| 6 | Draw and validate the two-tab overview, IP and applicable module block views, FSMs and confirmed waveforms. Continue block and FSM work while waveform confirmation is pending. | RHD-020..025, 040..063, 079, 084..089, 097..102, 108..110 | [Hierarchy diagram schema](reference/diagram_spec.md), [Scripts](scripts/README.md), [IP specification and figure guide](reference/ip_spec_guide.md) |
| 7 | Complete the Markdown specification with validated figures and sources. Reconcile figure coverage, check original RTL hashes, remove the run-owned scratch tree, and report deliverables and unresolved checks. | RHD-060..063, 106..111 | [IP specification and figure guide](reference/ip_spec_guide.md) |
| 8 | Record improvements and audit every applicable rule with PASS, FAIL, NOT RUN, or NOT APPLICABLE and the evidence. | RHD-078, 090..096 and all applicable rules | [Improvement log](reference/improvement_log.md) |

## Two-tab draw.io output

Each block diagram file has exactly two tabs, ordered `BLOCK_DIAGRAM` then `BLOCK_INFORMATION`. The overview puts the selected levels in one diagram tab. Each IP or module detail view has its own file. The information tab holds the block-function table, interface table and symbol/connector legend.

Use the [library guide](reference/library_usage.md) for symbol provenance and the [sizing guide](reference/sizing_guide.md) for geometry. The [worked examples](reference/examples/README.md) include an [analysis report](reference/examples/rtl_analysis.md).

Optional: for a fast auto-laid-out structural draft, the sibling skill `drawio-skill` (`rtl2ir.py` with the `soc-mono` style) can be run on the scratch tree. It never replaces the two-tab deliverables. Read the [drawio-skill bridge](reference/drawio_skill_bridge.md).

## Folder map

| Path | Role | Priority |
|---|---|---|
| `rule.md` | Numbered mandatory rules | 1 (highest) |
| `SKILL.md` | Workflow and routing | 2 |
| `reference/` | Guides, templates, catalog, worked examples, improvement log | 3 |
| `assets/` | Bundled symbol library (immutable) | data |
| `scripts/` | Python tools | tool |
