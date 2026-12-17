**English** | [简体中文](README_zh.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)

# Gallium Arsenide (GaAs) Crystal Simulation

This Materials Studio 8.0 and CASTEP project models gallium arsenide in the zinc blende structure. It covers lattice optimization, the direct gap at Γ, total density of states and carrier transport. The project includes band-edge data for fits along three crystal directions.

## Project structure

[GaAs.stp](GaAs.stp) is the project file. Its companion folder, `GaAs_Files`, contains the models, calculation inputs and results under [GaAs_Files/Documents](GaAs_Files/Documents/).

| File or directory | Contents |
| --- | --- |
| [GaAs_bulk_initial.xsd](GaAs_Files/Documents/GaAs_bulk_initial.xsd), [GaAs_bulk_optimized.xsd](GaAs_Files/Documents/GaAs_bulk_optimized.xsd) | Initial and optimized crystal models |
| [01_Geometry_Optimization](GaAs_Files/Documents/01_Geometry_Optimization/) | Cell optimization at a 550 eV cutoff and a comparison run at 450 eV |
| [02_Band_DOS_PBE](GaAs_Files/Documents/02_Band_DOS_PBE/) | PBE total density of states, HSE06 band segments, pseudopotentials and CSV exports |
| [03_Effective_Mass](GaAs_Files/Documents/03_Effective_Mass/) | PBE bands near Γ, the transport script and its output |

## Main results

| Quantity | Result |
| --- | --- |
| Conventional cubic lattice constant | 5.65315 Å before optimization, 5.73259 Å after |
| Direct gap (HSE06, static lattice) | 1.52063 eV, both band edges at Γ |
| Γ-valley electron effective mass | 0.05569 m₀ |
| Hole density-of-states masses (heavy, light) | 0.53319, 0.07027 m₀ |
| Estimated mobilities (electrons, holes at 300 K) | 8786.5, 366.2 cm²/(V·s) |

The [calculation notes](GaAs_Files/Documents/02_Band_DOS_PBE/GaAs_Band_DOS_Results.txt) document two cells. The band structure and effective masses use the textbook reference cell (5.65325 Å). The total density of states uses the optimized cell (5.73259 Å).

The symbol m₀ denotes the free electron mass. The [transport script](GaAs_Files/Documents/03_Effective_Mass/transport_fit.py) uses Python 3 and NumPy to fit band curvatures along [100], [110] and [111]. It estimates mobilities using a longitudinal optical phonon scattering model. The [result.json](GaAs_Files/Documents/03_Effective_Mass/result.json) file contains the fits and relaxation times. Restarting a CASTEP calculation requires regenerating the corresponding self-consistent field checkpoint first.

[Unit cell](../04_ExperimentalResults/01_晶体建模/砷化镓_优化后晶胞.png) · [Band comparison](../04_ExperimentalResults/03_能带结构与态密度/砷化镓_计算与教材能带对比.png) · [Total density of states](../04_ExperimentalResults/03_能带结构与态密度/砷化镓_总态密度.png) · [Repository overview](../README.md)

## License

This project is licensed under the **MIT License**. Copyright (c) 2026 JesMicro. See the [LICENSE](../LICENSE) file in the repository root for the full license text.
