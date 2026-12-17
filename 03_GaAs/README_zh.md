**简体中文** | [English](README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)

# 砷化镓（GaAs）晶体仿真工程

本工程用 Materials Studio 8.0 和 CASTEP 模拟闪锌矿结构的砷化镓晶体。工程包含晶胞优化、Γ 点直接带隙计算、总态密度计算和载流子输运分析，并保留了三个晶向的带边拟合数据。

## 工程结构

[GaAs.stp](GaAs.stp) 是项目入口，与 `GaAs_Files` 配套使用。模型、计算输入和结果保存在 [GaAs_Files/Documents](GaAs_Files/Documents/) 下。

| 文件或目录 | 内容 |
| --- | --- |
| [GaAs_bulk_initial.xsd](GaAs_Files/Documents/GaAs_bulk_initial.xsd)、[GaAs_bulk_optimized.xsd](GaAs_Files/Documents/GaAs_bulk_optimized.xsd) | 优化前后的晶体模型 |
| [01_Geometry_Optimization](GaAs_Files/Documents/01_Geometry_Optimization/) | 550 eV 截断能下的晶胞优化结果，以及 450 eV 下的对照计算 |
| [02_Band_DOS_PBE](GaAs_Files/Documents/02_Band_DOS_PBE/) | PBE 总态密度、HSE06 分段能带、赝势文件和 CSV 数据 |
| [03_Effective_Mass](GaAs_Files/Documents/03_Effective_Mass/) | Γ 点附近的 PBE 能带、有效质量与迁移率计算脚本及结果文件 |

## 主要结果

| 项目 | 结果 |
| --- | --- |
| 常规立方晶格常数 | 优化前 5.65315 Å，优化后 5.73259 Å |
| 直接带隙（HSE06，静态晶格） | 1.52063 eV，价带顶和导带底均在 Γ 点 |
| Γ 谷电子有效质量 | 0.05569 m₀ |
| 空穴态密度有效质量（重、轻） | 0.53319、0.07027 m₀ |
| 迁移率估算（电子、空穴，300 K） | 8786.5、366.2 cm²/(V·s) |

[能带与态密度计算记录](GaAs_Files/Documents/02_Band_DOS_PBE/GaAs_Band_DOS_Results.txt)区分了两套晶胞。能带和有效质量采用教材参考晶胞（5.65325 Å），总态密度采用优化晶胞（5.73259 Å）。

m₀ 为自由电子质量。[输运脚本](GaAs_Files/Documents/03_Effective_Mass/transport_fit.py)用 Python 3 和 NumPy 拟合 [100]、[110] 和 [111] 三个方向的带边曲率，结合纵光学声子散射估算迁移率。[result.json](GaAs_Files/Documents/03_Effective_Mass/result.json) 保存了拟合结果和弛豫时间。重新运行 CASTEP 续算任务前需先生成相应的自洽检查点文件。

[晶胞图](../04_ExperimentalResults/01_晶体建模/砷化镓_优化后晶胞.png) · [能带对照图](../04_ExperimentalResults/03_能带结构与态密度/砷化镓_计算与教材能带对比.png) · [总态密度图](../04_ExperimentalResults/03_能带结构与态密度/砷化镓_总态密度.png) · [仓库总览](../README_zh.md)

## 许可证

本项目采用 **MIT License** 开源许可证。Copyright (c) 2026 JesMicro。完整条款请参阅根目录的 [LICENSE](../LICENSE) 文件。第三方组件遵循各自的许可证。
