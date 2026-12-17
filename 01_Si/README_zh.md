**简体中文** | [English](README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)

# 硅（Si）晶体仿真工程

本工程用 Materials Studio 8.0 和 CASTEP 模拟金刚石结构的硅晶体，完成晶格常数优化、能带与总态密度计算，并估算电子和空穴的有效质量与迁移率。工程保留了 PBE 和 HSE06 两组能带结果，以及导带谷底附近的高密度采样数据。

## 工程结构

[Si.stp](Si.stp) 是项目入口，与 `Si_Files` 配套使用。模型、计算输入和结果保存在 [Si_Files/Documents](Si_Files/Documents/) 下。

| 文件或目录 | 内容 |
| --- | --- |
| [Si_bulk_initial.xsd](Si_Files/Documents/Si_bulk_initial.xsd)、[Si_bulk_optimized.xsd](Si_Files/Documents/Si_bulk_optimized.xsd) | 优化前后的晶体模型 |
| [01_Geometry_Optimization](Si_Files/Documents/01_Geometry_Optimization/) | 晶胞优化参数、迭代记录和结构变化轨迹 |
| [02_Band_DOS_PBE](Si_Files/Documents/02_Band_DOS_PBE/) | PBE 能带和总态密度数据，另含 HSE06 能带计算与对照记录 |
| [03_Effective_Mass](Si_Files/Documents/03_Effective_Mass/) | 带边采样数据、电子与空穴质量计算记录、迁移率估算结果 |

## 主要结果

| 项目 | 结果 |
| --- | --- |
| 常规立方晶格常数 | 优化前 5.43070 Å，优化后 5.49117 Å |
| 间接带隙（HSE06，静态晶格） | 1.13285 eV，价带顶在 Γ 点，导带底位于 Γ–X 方向 |
| 电子有效质量（纵向、横向） | 0.95651、0.19621 m₀ |
| 空穴态密度有效质量（重、轻） | 0.49698、0.14442 m₀ |
| 迁移率估算（电子、空穴，293 K） | 1777.4、635.8 cm²/(V·s) |

这里的 m₀ 为自由电子质量。电子质量来自 PBE 能带曲率拟合，空穴质量由 [k·p 模型](Si_Files/Documents/03_Effective_Mass/Si_Hole_DOS_Mass.txt)计算。[迁移率估算](Si_Files/Documents/03_Effective_Mass/Si_Transport_Results.txt)采用 Drude 模型，弛豫时间和空穴电导质量取自文献。

[晶胞图](../04_ExperimentalResults/01_晶体建模/硅_优化后晶胞.png) · [能带对照图](../04_ExperimentalResults/03_能带结构与态密度/硅_计算与教材能带对比.png) · [总态密度图](../04_ExperimentalResults/03_能带结构与态密度/硅_总态密度.png) · [仓库总览](../README_zh.md)

## 许可证

本项目采用 **MIT License** 开源许可证。Copyright (c) 2026 JesMicro。完整条款请参阅根目录的 [LICENSE](../LICENSE) 文件。第三方组件遵循各自的许可证。
