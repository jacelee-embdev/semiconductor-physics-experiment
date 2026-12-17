**English** | [简体中文](README_zh.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)

# Germanium (Ge) Crystal Simulation

This Materials Studio 8.0 and CASTEP project models diamond cubic germanium. It covers lattice optimization, band structure and total density of states. Two additional calculations examine how the sampling grid affects the indirect gap and how scattering parameters affect carrier mobility.

## Project structure

[Ge.stp](Ge.stp) is the project file. Its companion folder, `Ge_Files`, contains the models, calculation inputs and results under [Ge_Files/Documents](Ge_Files/Documents/).

| File or directory | Contents |
| --- | --- |
| [Ge_bulk_initial.xsd](Ge_Files/Documents/Ge_bulk_initial.xsd), [Ge_bulk_optimized.xsd](Ge_Files/Documents/Ge_bulk_optimized.xsd) | Initial and optimized crystal models |
| [01_Geometry_Optimization](Ge_Files/Documents/01_Geometry_Optimization/) | CASTEP inputs, convergence history and final lattice parameters |
| [02_Band_DOS_PBE](Ge_Files/Documents/02_Band_DOS_PBE/) | PBE bands, total density of states and CSV exports, plus HSE06 band segments and gap checks |
| [03_Effective_Mass](Ge_Files/Documents/03_Effective_Mass/) | Longitudinal and transverse L-valley data, mass fitting and mobility scripts |

## Main results

| Quantity | Result |
| --- | --- |
| Conventional cubic lattice constant | 5.65750 Å before optimization, 5.73803 Å after |
| Indirect Γ–L gap | 0.8169 eV from the static HSE06 bands, 0.6479 eV from a separate estimate at 300 K |
| Electron effective masses (longitudinal, transverse) | 1.55141, 0.08983 m₀ |
| Hole density-of-states masses (heavy, light) | 0.30795, 0.04304 m₀ |
| Estimated mobilities (electrons, holes at 300 K) | 3766.7, 1453.1 cm²/(V·s) |

The [static bands](Ge_Files/Documents/02_Band_DOS_PBE/HSE06/Ge_HSE06_band_LGX.csv) use a 4×4×4 grid. The [room-temperature calculation](Ge_Files/Documents/02_Band_DOS_PBE/HSE06/Gap_Convergence/锗_禁带宽度_300K复核.md) uses a Γ-centered 6×6×6 grid, giving a static gap of 0.8262 eV. Spin–orbit, zero-point and temperature corrections bring the estimate to 0.6479 eV at 300 K.

The symbol m₀ denotes the free electron mass. The electron masses come from the HSE06 bands in this project. The hole masses use published directional curvatures. The [transport script](Ge_Files/Documents/03_Effective_Mass/Transport_Recheck/transport_recheck.py) calls [transport_fit.py](Ge_Files/Documents/03_Effective_Mass/transport_fit.py) to read the bands and fit the electron masses. These scripts require Python 3 and NumPy. Restarting a CASTEP calculation requires regenerating the corresponding self-consistent field checkpoint first.

[Unit cell](../04_ExperimentalResults/01_晶体建模/锗_优化后晶胞.png) · [Band comparison](../04_ExperimentalResults/03_能带结构与态密度/锗_计算与教材能带对比.png) · [Total density of states](../04_ExperimentalResults/03_能带结构与态密度/锗_总态密度.png) · [Repository overview](../README.md)

## License

This project is licensed under the **MIT License**. Copyright (c) 2026 JesMicro. See the [LICENSE](../LICENSE) file in the repository root for the full license text.
