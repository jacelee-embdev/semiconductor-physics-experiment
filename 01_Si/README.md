**English** | [简体中文](README_zh.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)

# Silicon (Si) Crystal Simulation

This Materials Studio 8.0 and CASTEP project models diamond cubic silicon. It covers lattice optimization, band structure, total density of states, carrier effective masses and mobility estimates. The project includes both PBE and HSE06 band calculations and a dense set of samples near the conduction band minimum.

## Project structure

[Si.stp](Si.stp) is the project file. Its companion folder, `Si_Files`, contains the models, calculation inputs and results under [Si_Files/Documents](Si_Files/Documents/).

| File or directory | Contents |
| --- | --- |
| [Si_bulk_initial.xsd](Si_Files/Documents/Si_bulk_initial.xsd), [Si_bulk_optimized.xsd](Si_Files/Documents/Si_bulk_optimized.xsd) | Initial and optimized crystal models |
| [01_Geometry_Optimization](Si_Files/Documents/01_Geometry_Optimization/) | Cell optimization settings, iteration history and structural trajectory |
| [02_Band_DOS_PBE](Si_Files/Documents/02_Band_DOS_PBE/) | PBE bands and total density of states, plus HSE06 calculations and comparisons |
| [03_Effective_Mass](Si_Files/Documents/03_Effective_Mass/) | Band-edge samples, electron and hole mass calculations, and mobility estimates |

## Main results

| Quantity | Result |
| --- | --- |
| Conventional cubic lattice constant | 5.43070 Å before optimization, 5.49117 Å after |
| Indirect gap (HSE06, static lattice) | 1.13285 eV, valence maximum at Γ and conduction minimum along Γ–X |
| Electron effective masses (longitudinal, transverse) | 0.95651, 0.19621 m₀ |
| Hole density-of-states masses (heavy, light) | 0.49698, 0.14442 m₀ |
| Estimated mobilities (electrons, holes at 293 K) | 1777.4, 635.8 cm²/(V·s) |

The symbol m₀ denotes the free electron mass. The electron masses come from PBE band curvatures and the hole masses from a [k·p model](Si_Files/Documents/03_Effective_Mass/Si_Hole_DOS_Mass.txt). The [Drude mobility estimates](Si_Files/Documents/03_Effective_Mass/Si_Transport_Results.txt) use published relaxation times and a published hole conductivity mass.

[Unit cell](../04_ExperimentalResults/01_晶体建模/硅_优化后晶胞.png) · [Band comparison](../04_ExperimentalResults/03_能带结构与态密度/硅_计算与教材能带对比.png) · [Total density of states](../04_ExperimentalResults/03_能带结构与态密度/硅_总态密度.png) · [Repository overview](../README.md)

## License

This project is licensed under the **MIT License**. Copyright (c) 2026 JesMicro. See the [LICENSE](../LICENSE) file in the repository root for the full license text.
