# From Silicon Controls to Compute Policing: Trilateral Strategic Narrative Dataset & Replication Package (2026)

[![Publisher](https://img.shields.io/badge/Publisher-Pathsnote%20Consultancy%20Limited-8B0000)](https://pathsnote.com)
[![Data License: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE)

Public replication package, structured corpus (`N = 34` verified primary & secondary texts, `67.6%` primary E1), 10-firm corporate compliance narrative benchmark (`2026 Q4`), ASEAN/Federal Register monitoring feeds, and Python verification pipeline for the Pathsnote flagship study:

- **Permanent Public Report (Full Chinese Monograph + Watermarked 14-Page PDF)**: https://pathsnote.com/research/reports/cmx60ronp002dowte4m3oliw9
- **English Flagship Brief (Substack)**: https://pathsnote.substack.com/p/from-silicon-controls-to-compute
- **Institutional Profile**: Published by **Pathsnote Consultancy Limited** (headquartered in Hong Kong with research operations across Shanghai and Guangzhou).

---

## Core Empirical Findings (As of December 2, 2026)

1. **Regulatory Inflection (E1)**: U.S. BIS Interim Final Rule `FR Doc. 2026-23529` (`RIN 0694-AK50`, effective November 19, 2026; Footnote 1 citing Executive Order `14434`) replaces *"Artificial Intelligence (AI)"* with *"Super Intelligence (SI)"*, extends export licensing to remote compute clusters exceeding `12,000,000` aggregate TPP (~760 H100 equivalents) with a 90-day transition ending mid-February 2027, and operates alongside U.S. Treasury COINS Act NPRM (`31 CFR Part 851`, comments due December 7, 2026).
2. **Trilateral Securitization Gap (E1/E2)**: Across `34` coded October–November 2026 texts (`23` primary E1, `11` secondary E2), mean securitization intensity (0–3 scale) diverges sharply:
   - U.S. official & mainstream discourse: **`2.60`** (`90.0%` high-securitization)
   - China state & policy discourse: **`1.40`**
   - Benchmarked enterprises (`10` firms): **`1.40`**
   - ASEAN-4 hubs (Singapore, Malaysia, Thailand, Indonesia): **`1.14`** (`14.3%` high-securitization)
3. **Narrative Backfire vs. Trust Gain (E3 Analytical Rubric Anchored in E1)**: High-arousal domestic claims (e.g., touting Southeast Asian hubs as circumvention channels or nationalist single-chip triumphalism) average **`-62.0` points** lower credibility in ASEAN hubs relative to China's domestic arena, whereas transparent governance ring-fencing and candid training-vs-inference disclosures gain **`+15` to `+46` points**.
4. **Structural Power & Domestic Baseline (E1)**: Our World in Data (`2024`) electricity generation shows China at **`10,086.88 TWh`** (`12.17×` ASEAN-4 combined `828.79 TWh`), with China renewables alone (`3,398.83 TWh`) at `4.10×` ASEAN-4 total generation. OpenSanctions BIS Entity List slices count `19` unique Singapore entities vs. `3` in Malaysia.

---

## Repository Structure

```text
.
├── data/
│   ├── 01_trilateral_corpus_n34.csv               # 34 coded US / China / ASEAN / Enterprise texts (E1/E2)
│   ├── 02_benchmark_firms_2026q4.csv              # 10 benchmarked enterprises' 2026Q4 compute compliance moves
│   ├── 03_asean_federal_register_feeds.csv        # 12 primary ASEAN ministry & US Federal Register monitoring feeds
│   ├── 04_cn_domestic_agenda_annual_panel.csv     # 2020–2026 domestic public agenda annual summary panel
│   ├── 05_electricity_2024_us_cn_asean4_owid.csv  # OWID 2024 electricity generation baseline
│   ├── 06_chinese_models_epochai_slice.csv        # EpochAI notable models benchmark slice
│   ├── 07_opensanctions_bis_el_singapore.csv      # OpenSanctions BIS Entity List slice (Singapore)
│   └── 08_opensanctions_bis_el_malaysia.csv       # OpenSanctions BIS Entity List slice (Malaysia)
├── scripts/
│   └── reproduce_analysis.py                      # End-to-end verification & table generation script
├── outputs/
│   ├── 01_camp_framing_securitization_matrix.csv
│   ├── 02_trilateral_expression_mismatch_matrix.csv
│   ├── 03_abp_assumptions_90day_tripwires.csv
│   └── summary_metrics.json
├── figures/
│   ├── fig03_Trilateral_Narrative_Gap_EN.png
│   └── CH4_EN_X_90Day_Watchlist_Card.png
└── report/
    └── Pathsnote_English_Flagship_Brief_2026.md
```

---

## Reproducing All Tables & Summary Metrics

```bash
python3 -m pip install pandas
python3 scripts/reproduce_analysis.py
```

The script enforces mechanical null checks, evidence-grade assertions (`E1`/`E2`/`E3`), and exact arithmetic gap verification before writing `outputs/`.

---

## Citation (APA)

> Pathsnote Consultancy Limited. (2026, December 2). *From Silicon Controls to Compute Policing: Strategic Communication & Narrative Reconstruction Under U.S. Remote Compute Controls in Southeast Asia* [Research report & dataset]. Pathsnote. https://pathsnote.com/research/reports/cmx60ronp002dowte4m3oliw9

## Disclaimer

This dataset and accompanying analysis are published for independent strategic communication and geopolitical risk research. Nothing in this repository constitutes legal compliance advice or investment recommendations.
