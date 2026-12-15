# asic-soc-architecture

**EN:** Read the [local glossary](reference/glossary.md) for expansions and context. Common terms used here are defined below.

**VI:** Xem [bảng thuật ngữ của skill](reference/glossary.md) để hiểu đầy đủ và tránh nhầm ngữ cảnh. Các từ chính được giải thích dưới đây.

| Abbreviation | English full term | Nghĩa trong ngữ cảnh |
|---|---|---|
| SoC | System-on-Chip | Chip gồm nhiều physical block ghép ở TOP. |
| CRM | Clock and Reset Manager | Khối tạo clock và reset của một physical block; cả chip là một cây CRM từ root. |
| CSR | Control and Status Registers | Khối thanh ghi của block, chứa bộ gộp ngắt (IRQ combiner). |
| DC | Design Compiler | Công cụ tổng hợp; `report_area` cho diện tích std-cell (um2). |
| PLL | Phase-Locked Loop | Bộ nhân tần số; mọi tỉ lệ phải nằm trong dải datasheet. |

## Overview

**EN** — Builds a first SoC architecture from a basic input (a specification, an intention, an existing specification or a reference specification). It researches at least 10 commercial SoCs of the same application and at least 10 innovation samples (test chips, papers), writes a research report and a pre-analysis report (open items first), keeps the architecture in one JSON file, draws the Draft Floorplan as a physical picture (die, IO ring with pad groups, rectilinear blocks, macros, memory banks and cores to scale, bus spines, async bridges, assumption and area tables), and generates one draw.io file with the tabs Draft Floorplan, TOP, one tab per physical block, Booting Flow and Clock Reset Network (TOP and block pages through `asic-physical-block-diagram`; the floorplan, the boot flow with its time columns, actor lanes and tables, and the CRM tree placed on the floorplan are drawn by this skill), plus four workbooks: memory map (through `asic-soc-address-map`), gate size collection (DC area in um2), interrupt map per interrupt controller, and clock and reset information (through `asic-soc-clock-reset-info`). Every workbook starts with a Summary sheet: input conditions, assumptions, information requested. The skill is generic, stops at three approval gates, and the user's own design rules override its defaults.

**VI** — Xây dựng kiến trúc SoC ban đầu từ input cơ bản (spec, ý tưởng, spec có sẵn hoặc spec tham khảo). Skill research ít nhất 10 SoC thương mại cùng ứng dụng và ít nhất 10 mẫu đổi mới (test chip, bài báo), viết báo cáo research và báo cáo pre-analysis (bảng vấn đề cần quyết định đặt đầu tiên), lưu kiến trúc trong một file JSON, vẽ Draft Floorplan như một hình bố trí vật lý (die, vòng IO với các nhóm pad, block chữ nhật hoặc đa giác vuông, macro, bank SRAM và CPU core đúng tỉ lệ, trục bus, cầu async, bảng giả định và bảng diện tích), rồi sinh một file draw.io gồm các tab Draft Floorplan, TOP, mỗi physical block một tab, Booting Flow và Clock Reset Network (trang TOP và trang block qua `asic-physical-block-diagram`; floorplan, Booting Flow theo cột thời gian và làn tác nhân kèm bảng, và cây CRM đặt trên floorplan do skill này vẽ), cùng bốn workbook: memory map (qua `asic-soc-address-map`), gate size (diện tích DC, um2), interrupt map theo từng bộ điều khiển ngắt, và clock reset information (qua `asic-soc-clock-reset-info`). Mỗi workbook mở đầu bằng sheet Summary: điều kiện input, giả định, thông tin cần cung cấp thêm. Skill dùng tổng quát, dừng ở ba điểm duyệt, và design rule của người dùng được ưu tiên hơn mặc định.

## Requirement

**EN** — Python 3.8 or later, standard library only; openpyxl optional. Network access for the research step. draw.io desktop to render pages. The sibling skills `asic-physical-block-diagram`, `asic-soc-address-map` and `asic-soc-clock-reset-info` (checked by `ready`). Launchers `run.ps1` (Windows) and `run.sh` (Linux, macOS).

**VI** — Python 3.8 trở lên, chỉ dùng thư viện chuẩn; openpyxl tùy chọn. Cần mạng cho bước research. Cần draw.io desktop để render trang. Cần các skill `asic-physical-block-diagram`, `asic-soc-address-map` và `asic-soc-clock-reset-info` (lệnh `ready` kiểm tra). Launcher `run.ps1` (Windows) và `run.sh` (Linux, macOS).

## Input Skill

**EN** — A specification, an intention, an existing or a reference specification, any design rules of your own, and your decisions at the three approval gates.

**VI** — Spec, ý tưởng, spec có sẵn hoặc spec tham khảo, các design rule riêng của bạn, và quyết định của bạn ở ba điểm duyệt.

## Output Skill

**EN** — `research/<SOC>_research_report.md`; `spec/<SOC>_pre_analysis_report.md`; `spec/<SOC>_Architecture.drawio`; `spec/<SOC>_Address_Map.xlsx`, `spec/<SOC>_Gate_Size_Collection.xlsx`, `spec/<SOC>_Interrupt_Map.xlsx`, `spec/<SOC>_Clock_Reset_Info.xlsx`; the architecture JSON and page specs in `spec/src/`. All files pass `check` and `consistency`.

**VI** — `research/<SOC>_research_report.md`; `spec/<SOC>_pre_analysis_report.md`; `spec/<SOC>_Architecture.drawio`; `spec/<SOC>_Address_Map.xlsx`, `spec/<SOC>_Gate_Size_Collection.xlsx`, `spec/<SOC>_Interrupt_Map.xlsx`, `spec/<SOC>_Clock_Reset_Info.xlsx`; file JSON kiến trúc và spec từng trang trong `spec/src/`. Mọi file đều qua `check` và `consistency`.

## How to use

**EN** — Ask in plain words, for example "propose the architecture of an edge vision SoC from this intention" or "pre-analyse a new SoC from this reference spec"; the assistant picks the skill from its description. You can also invoke it by name with your tool's skill command. The generic worked example is [reference/example_arch.json](reference/example_arch.json).

**VI** — Yêu cầu bằng lời thường, ví dụ "đề xuất kiến trúc SoC xử lý ảnh biên từ ý tưởng này" hoặc "pre-analysis SoC mới từ spec tham khảo này"; trợ lý tự chọn skill theo mô tả. Cũng có thể gọi theo tên bằng lệnh skill của công cụ. Ví dụ tổng quát ở [reference/example_arch.json](reference/example_arch.json).
