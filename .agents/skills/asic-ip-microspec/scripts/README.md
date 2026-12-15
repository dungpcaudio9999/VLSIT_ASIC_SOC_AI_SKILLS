# Scripts

All scripts in this directory support the workflows in `../SKILL.md`. Run Python scripts with the executable returned by `find_python.ps1` (Windows) or `find_python.sh` (Linux/macOS). The `spec_tool.py` and figure generators are Python 3 standard-library tools; `csr_tool.py` uses `openpyxl`; PDF conversion/rendering uses PyMuPDF; Pandoc and optional PDF engines are external programs. Install nothing without user approval.

| Script | Function |
|---|---|
| `spec_tool.py` | Initialize, check and query the specification; verify sections, ports, waveform plan, diagram sources, and FSM figures. |
| `spec_diagram.py` | Build and insert library block diagrams and their JSON specification. |
| `fsm_diagram.py` | Check, lay out, build and insert library FSM diagrams and their JSON specification. |
| `waveform_svg.py` | Check WaveJSON label fit (`check`, honours `config.hscale` and `--cell`) and render waveforms to SVG. |
| `csr_tool.py` | Validate CSR JSON, fill/dump workbook sheets and list generated ports. |
| `library_symbols.py` | Catalog, clone and validate shapes against the bundled draw.io library. |
| `drawio_frame_diagram.py` | Render a JSON block-diagram layout to draw.io. |
| `drawio_geometry_check.py` | Check diagram geometry, routing and text fit. |
| `drawio_to_svg.py` | Render draw.io diagrams to SVG, optionally PNG (blocks, ellipses, connectors with line jumps, transition labels, native tables). |
| `layout_search.py` | Compare candidate block-diagram layouts. |
| `protocol_docs.py` | Inspect and, after approval, retrieve protocol documents. |
| `doc_to_md.py`, `pdf_to_md.py` | Convert standards and documents to Markdown for analysis. |
| `pdf_render.py` | Render selected PDF pages of a standard for reading (not a figure source, R-085). |
| `ip_search.py` | Research public reference-IP evidence. |
| `spec_export.py` | Export the Markdown specification to selected DOCX/PDF formats. |
| `flow_diagram.py` | draw.io flowchart (11.2 and any other flow) with geometry check and Markdown insert. |
| `sequence_diagram.py` | draw.io sequence diagram with layout report and Markdown insert. |

The `tests/` directory contains existing script checks. This consolidation did not run them.
