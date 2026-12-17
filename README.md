**English** | [简体中文](README_zh.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# Semiconductor Physics Lab

[Lab report (Word, Chinese)](06_LabReport/半导体物理实验报告.docx) · [Figures and data](04_ExperimentalResults/) · [Textbook](05_References/)

This project uses Materials Studio 8.0 and CASTEP to compare crystal structures, electronic bands and carrier transport in silicon, germanium and gallium arsenide. Germanium and gallium arsenide have nearly identical lattice constants, yet their conduction band minima lie at different points, L and Γ respectively.

## 01–03 Simulation projects and main results

| Project | Crystal structure | Gap type | Static HSE06 gap | Report section |
| --- | --- | --- | ---: | --- |
| [Silicon (Si)](01_Si/README.md) | Diamond cubic | Indirect | 1.1329 eV | 3.1 |
| [Germanium (Ge)](02_Ge/README.md) | Diamond cubic | Indirect | 0.8169 eV | 3.2 |
| [Gallium arsenide (GaAs)](03_GaAs/README.md) | Zinc blende | Direct | 1.5206 eV | 3.3 |

The **0.6479 eV** estimate for germanium at 300 K comes from a [separate calculation with a denser grid and band-edge corrections](02_Ge/Ge_Files/Documents/02_Band_DOS_PBE/HSE06/Gap_Convergence/锗_禁带宽度_300K复核.md). Section 3.4 compares lattice constants, band gaps and low-field mobilities across all three materials.

## Repository structure

```text
semiconductor-physics-experiment/
├── 01_Si/                    # Silicon
├── 02_Ge/                    # Germanium
├── 03_GaAs/                  # Gallium arsenide
├── 04_ExperimentalResults/   # Figures and tables for all three materials
│   ├── 01_晶体建模/
│   ├── 02_晶格常数优化/
│   ├── 03_能带结构与态密度/
│   └── 04_有效质量与迁移率/
├── 05_References/            # Reference textbook
└── 06_LabReport/             # Lab report
```

## 04 Experimental results (12 images and 2 spreadsheets)

| Directory | Contents | Report figures and tables |
| --- | --- | --- |
| [01_晶体建模](04_ExperimentalResults/01_晶体建模/) | 3 optimized unit cell images | Figs. 1, 4, 7 |
| [02_晶格常数优化](04_ExperimentalResults/02_晶格常数优化/) | [Initial, optimized and textbook lattice constants](04_ExperimentalResults/02_晶格常数优化/三种材料_晶格常数对比.xlsx) | Table 6 |
| [03_能带结构与态密度](04_ExperimentalResults/03_能带结构与态密度/) | 3 plots per material covering the HSE06 bands, the textbook comparison and the PBE total density of states | Figs. 2–3, 5–6, 8–9 and Table 7 |
| [04_有效质量与迁移率](04_ExperimentalResults/04_有效质量与迁移率/) | [17 effective mass and mobility estimates for electrons and holes](04_ExperimentalResults/04_有效质量与迁移率/三种材料_有效质量与迁移率对比.xlsx) | Tables 3–5, 8 |

## 05–06 Textbook and report

[05_References](05_References/) contains the textbook. [06_LabReport](06_LabReport/) contains the report in Chinese. Table 1 lists the calculation settings and Table 2 summarizes the transport models.

## Textbook Reference

Liu Enke, Zhu Bingsheng, Luo Jinsheng, et al. *半导体物理学* (*Semiconductor Physics*), 8th ed. Beijing, Publishing House of Electronics Industry, 2023. In Chinese.

See pp. 2–3 for crystal structures, pp. 23 and 25 for band diagrams, and p. 58 for the density of states. Reference values come from Table 4-1 on p. 107 for mobility and Tables B-1 and B-2 on pp. 378 and 380 for lattice constants, band gaps and effective masses.

The project's MIT license does not cover the textbook.

## License

This project is licensed under the **MIT License**. Copyright (c) 2026 JesMicro. See the [LICENSE](LICENSE) file in the repository root for the full license text.
