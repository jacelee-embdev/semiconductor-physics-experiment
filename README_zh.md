**简体中文** | [English](README.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

# 半导体物理实验

[实验报告（Word）](06_LabReport/半导体物理实验报告.docx) · [实验图表](04_ExperimentalResults/) · [参考教材](05_References/)

本实验用 Materials Studio 8.0 和 CASTEP 比较硅、锗和砷化镓的晶体结构、能带和载流子输运。锗与砷化镓的晶格常数相近，导带底却分别在 L 点和 Γ 点。

## 01–03　仿真工程与主要结果

| 子工程 | 晶体结构 | 带隙类型 | HSE06 静态带隙 | 报告章节 |
| --- | --- | --- | ---: | --- |
| [硅（Si）](01_Si/README_zh.md) | 金刚石型 | 间接 | 1.1329 eV | 3.1 |
| [锗（Ge）](02_Ge/README_zh.md) | 金刚石型 | 间接 | 0.8169 eV | 3.2 |
| [砷化镓（GaAs）](03_GaAs/README_zh.md) | 闪锌矿型 | 直接 | 1.5206 eV | 3.3 |

锗的 300 K 带隙估算值为 **0.6479 eV**，来自[带边复算与修正](02_Ge/Ge_Files/Documents/02_Band_DOS_PBE/HSE06/Gap_Convergence/锗_禁带宽度_300K复核.md)。报告第 3.4 节比较三种材料的晶格常数、带隙和低场迁移率。

## 仓库结构

```text
semiconductor-physics-experiment/
├── 01_Si/                    # 硅
├── 02_Ge/                    # 锗
├── 03_GaAs/                  # 砷化镓
├── 04_ExperimentalResults/   # 三种材料的图表
│   ├── 01_晶体建模/
│   ├── 02_晶格常数优化/
│   ├── 03_能带结构与态密度/
│   └── 04_有效质量与迁移率/
├── 05_References/            # 参考教材
└── 06_LabReport/             # 实验报告
```

## 04　实验结果（12 张图、2 份表格）

| 目录 | 文件内容 | 报告图表 |
| --- | --- | --- |
| [01_晶体建模](04_ExperimentalResults/01_晶体建模/) | 3 张优化后的晶胞图 | 图 1、4、7 |
| [02_晶格常数优化](04_ExperimentalResults/02_晶格常数优化/) | [优化前后晶格常数与教材值对比](04_ExperimentalResults/02_晶格常数优化/三种材料_晶格常数对比.xlsx) | 表 6 |
| [03_能带结构与态密度](04_ExperimentalResults/03_能带结构与态密度/) | HSE06 能带原图、教材对照图和 PBE 总态密度图各 3 张 | 图 2–3、5–6、8–9，表 7 |
| [04_有效质量与迁移率](04_ExperimentalResults/04_有效质量与迁移率/) | [电子和空穴的 17 项计算结果](04_ExperimentalResults/04_有效质量与迁移率/三种材料_有效质量与迁移率对比.xlsx) | 表 3–5、8 |

## 05–06　教材与报告

[05_References](05_References/) 存放教材。[06_LabReport](06_LabReport/) 存放中文报告，计算参数见表 1，输运模型见表 2。

## 参考教材

刘恩科、朱秉升、罗晋生等编著．《半导体物理学》第 8 版．北京：电子工业出版社，2023 年。

晶体结构见第 2–3 页，能带图见第 23、25 页，态密度示意见第 58 页。迁移率取自第 107 页表 4-1，晶格常数、禁带宽度与有效质量取自第 378、380 页表 B-1 和表 B-2。

教材不适用本项目的 MIT 许可证。

## 许可证

本项目采用 **MIT License** 开源许可证。Copyright (c) 2026 JesMicro。完整条款请参阅根目录的 [LICENSE](LICENSE) 文件。第三方组件遵循各自的许可证。
