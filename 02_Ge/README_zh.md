**简体中文** | [English](README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)

# 锗（Ge）晶体仿真工程

本工程用 Materials Studio 8.0 和 CASTEP 模拟金刚石结构的锗晶体。除晶胞优化、能带和总态密度计算外，工程还包含两项复算工作，分别考察采样网格对间接带隙的影响，以及散射参数对载流子迁移率的影响。

## 工程结构

[Ge.stp](Ge.stp) 是项目入口，与 `Ge_Files` 配套使用。模型、计算输入和结果保存在 [Ge_Files/Documents](Ge_Files/Documents/) 下。

| 文件或目录 | 内容 |
| --- | --- |
| [Ge_bulk_initial.xsd](Ge_Files/Documents/Ge_bulk_initial.xsd)、[Ge_bulk_optimized.xsd](Ge_Files/Documents/Ge_bulk_optimized.xsd) | 优化前后的晶体模型 |
| [01_Geometry_Optimization](Ge_Files/Documents/01_Geometry_Optimization/) | 晶格优化的 CASTEP 输入、收敛记录和最终结构参数 |
| [02_Band_DOS_PBE](Ge_Files/Documents/02_Band_DOS_PBE/) | PBE 能带、总态密度及 CSV 数据，另含 HSE06 分段能带和带隙复算记录 |
| [03_Effective_Mass](Ge_Files/Documents/03_Effective_Mass/) | L 谷纵向和横向带边数据、质量拟合脚本与迁移率复算脚本 |

## 主要结果

| 项目 | 结果 |
| --- | --- |
| 常规立方晶格常数 | 优化前 5.65750 Å，优化后 5.73803 Å |
| Γ–L 间接带隙 | HSE06 静态能带为 0.8169 eV，300 K 复算估计为 0.6479 eV |
| 电子有效质量（纵向、横向） | 1.55141、0.08983 m₀ |
| 空穴态密度有效质量（重、轻） | 0.30795、0.04304 m₀ |
| 迁移率估算（电子、空穴，300 K） | 3766.7、1453.1 cm²/(V·s) |

[静态能带](Ge_Files/Documents/02_Band_DOS_PBE/HSE06/Ge_HSE06_band_LGX.csv)采用 4×4×4 网格。[室温复算](Ge_Files/Documents/02_Band_DOS_PBE/HSE06/Gap_Convergence/锗_禁带宽度_300K复核.md)采用 6×6×6 Γ 中心网格，得到静态带隙 0.8262 eV。加入自旋轨道、零点和温度修正后，300 K 带隙为 0.6479 eV。

m₀ 为自由电子质量。电子质量来自本工程的 HSE06 能带，空穴质量由文献中的方向曲率推算。[输运复算脚本](Ge_Files/Documents/03_Effective_Mass/Transport_Recheck/transport_recheck.py)调用 [transport_fit.py](Ge_Files/Documents/03_Effective_Mass/transport_fit.py) 读取能带并拟合电子质量，使用 Python 3 和 NumPy 即可复算。重新运行 CASTEP 续算任务前需先生成相应的自洽检查点文件。

[晶胞图](../04_ExperimentalResults/01_晶体建模/锗_优化后晶胞.png) · [能带对照图](../04_ExperimentalResults/03_能带结构与态密度/锗_计算与教材能带对比.png) · [总态密度图](../04_ExperimentalResults/03_能带结构与态密度/锗_总态密度.png) · [仓库总览](../README_zh.md)

## 许可证

本项目采用 **MIT License** 开源许可证。Copyright (c) 2026 JesMicro。完整条款请参阅根目录的 [LICENSE](../LICENSE) 文件。第三方组件遵循各自的许可证。
