# GATE 9 User Guide / GATE 9 用户指南

本文件为中英双语版：英文原文在前，中文译文紧随其后。代码块、命令、API 名称、链接和图片路径保持原样，便于复制与核对。

## 术语说明 / Terminology Notes

- Actor：GATE 中用于记录、统计、筛选或处理模拟信息的组件，保留英文术语。
- Source：粒子或放射性源组件，保留英文术语。
- Volume：几何体或体积组件，保留英文术语。
- Filter：用于筛选粒子、步进或事件的组件，保留英文术语。
- Geant4、OpenGATE、GATE、Python、ROOT、DICOM、PET、SPECT 等专有名词保持英文。

## 目录 / Table of Contents

- [GATE 9 User Guide / GATE9 用户指南](#gate-9-user-guide-gate9-用户指南)
- [Welcome to GATE's documentation! / 欢迎来到GATE的文档！](#welcome-to-gate-s-documentation-欢迎来到gate的文档)
- [Indices and tables / 索引和表格](#indices-and-tables-索引和表格)
- [Introduction / 介绍](#introduction-介绍)
  - [Authors / 作者](#authors-作者)
  - [Forewords / 前言](#forewords-前言)
  - [Overview / 概述](#overview-概述)
  - [The GATE mailing list / GATE 邮件列表](#the-gate-mailing-list-gate-邮件列表)
  - [The GATE project on GitHub / GitHub上的GATE项目](#the-gate-project-on-github-github上的gate项目)
  - [GateRT / GateRT](#gatert-gatert)
- [Getting started / 入门](#getting-started-入门)
- [Installation Guide V9.4.2 / 安装指南V9.4.2](#installation-guide-v9-4-2-安装指南v9-4-2)
  - [How to retrieve GATE / 如何检索GATE](#how-to-retrieve-gate-如何检索gate)
  - [Without compilation / 无需编译](#without-compilation-无需编译)
    - [Installing with MacPorts (macOS users only) / 使用 MacPorts 安装（仅限 macOS 用户）](#installing-with-macports-macos-users-only-使用-macports-安装-仅限-macos-用户)
    - [With Docker / 使用 Docker](#with-docker-使用-docker)
    - [Via virtual machine / 通过虚拟机](#via-virtual-machine-通过虚拟机)
  - [Compiling GATE (macOS, unix and linux users) / 编译GATE（macOS、unix 和 linux 用户）](#compiling-gate-macos-unix-and-linux-users-编译gate-macos-unix-和-linux-用户)
  - [Validating Installation / 验证安装](#validating-installation-验证安装)
  - [Other Web Sites / 其他网站](#other-web-sites-其他网站)
- [Compiling GATE V9.4.2 / 编译GATEV9.4.2](#compiling-gate-v9-4-2-编译gatev9-4-2)
  - [Direct dependencies of GATE / GATE的直接依赖](#direct-dependencies-of-gate-gate的直接依赖)
  - [Packages required in order to compile dependencies and GATE / 编译依赖项所需的包和GATE](#packages-required-in-order-to-compile-dependencies-and-gate-编译依赖项所需的包和gate)
  - [CLHEP / CLHEP](#clhep-clhep)
  - [Geant4 / Geant4](#geant4-geant4)
  - [ROOT / ROOT](#root-root)
  - [GATE V9.4.2 / GATEV9.4.2](#gate-v9-4-2-gatev9-4-2)
  - [Environment configuration and starting GATE / 环境配置及启动GATE](#environment-configuration-and-starting-gate-环境配置及启动gate)
  - [ITK / ITK](#itk-itk)
  - [ECAT7 / ECAT7](#ecat7-ecat7)
  - [LMF 3 / LMF3](#lmf-3-lmf3)
  - [Installation of cluster tools / 集群工具安装](#installation-of-cluster-tools-集群工具安装)
    - [jobsplitter / 工作分配者](#jobsplitter-工作分配者)
    - [filemerger / 文件合并](#filemerger-文件合并)
- [Validating Installation / 验证安装](#validating-installation-验证安装-2)
  - [Benchmarks tests / 基准测试](#benchmarks-tests-基准测试)
    - [Radiation therapy applications benchmark tests / 放射治疗应用基准测试](#radiation-therapy-applications-benchmark-tests-放射治疗应用基准测试)
    - [Imaging applications benchmark tests / 成像应用基准测试](#imaging-applications-benchmark-tests-成像应用基准测试)
    - [How to run tests / 如何运行测试](#how-to-run-tests-如何运行测试)
- [Enabling LUT Davis Model / 启用LUT戴维斯模型](#enabling-lut-davis-model-启用lut戴维斯模型)
  - [Manually Modifying Geant4 / 手动修改Geant4](#manually-modifying-geant4-手动修改geant4)
- [Tutoriels / 教程](#tutoriels-教程)
- [General concept / 一般概念](#general-concept-一般概念)
- [Getting Started / 入门](#getting-started-入门-2)
  - [Simulation architecture for imaging applications / Simulation 成像应用架构](#simulation-architecture-for-imaging-applications-simulation-成像应用架构)
  - [Simulation architecture for dosimetry and radiotherapy applications / Simulation 剂量测定和放射治疗应用架构](#simulation-architecture-for-dosimetry-and-radiotherapy-applications-simulation-剂量测定和放射治疗应用架构)
  - [The user interface: a macro language / 用户界面：宏语言](#the-user-interface-a-macro-language-用户界面-宏语言)
  - [Step 1: Defining a scanner geometry / 步骤 1：定义扫描仪几何形状](#step-1-defining-a-scanner-geometry-步骤-1-定义扫描仪几何形状)
  - [Second step: Defining a phantom geometry / 第二步：定义幻影几何体](#second-step-defining-a-phantom-geometry-第二步-定义幻影几何体)
  - [Third step: Setting-up the physics processes / 第三步：设置物理过程](#third-step-setting-up-the-physics-processes-第三步-设置物理过程)
  - [Fourth step: Initialization / 第四步：初始化](#fourth-step-initialization-第四步-初始化)
  - [Fifth step: Setting-up the digitizer / 第五步：设置数字化仪](#fifth-step-setting-up-the-digitizer-第五步-设置数字化仪)
  - [Sixth step: Setting-up the source / 第六步：设置source](#sixth-step-setting-up-the-source-第六步-设置source)
  - [Seventh step: Defining data output / 第七步：定义数据输出](#seventh-step-defining-data-output-第七步-定义数据输出)
  - [Eighth step: Starting an acquisition / 第八步：开始收购](#eighth-step-starting-an-acquisition-第八步-开始收购)
    - [Regular time slice approach / 常规时间片方法](#regular-time-slice-approach-常规时间片方法)
    - [Slices with variable time / 具有可变时间的切片](#slices-with-variable-time-具有可变时间的切片)
  - [Verbosity / 冗长](#verbosity-冗长)
- [Defining a geometry / 定义几何图形](#defining-a-geometry-定义几何图形)
  - [The world / 世界](#the-world-世界)
    - [Definition / 定义](#definition-定义)
    - [Use / 使用](#use-使用)
    - [Description and modification / 说明及修改](#description-and-modification-说明及修改)
  - [Creating a volume / 创建volume](#creating-a-volume-创建volume)
    - [Generality - Tree creation / 通用性 - 树的创建](#generality-tree-creation-通用性-树的创建)
    - [Units / 单位](#units-单位)
    - [Axes / 轴](#axes-轴)
    - [Building a volume / 建立volume](#building-a-volume-建立volume)
      - [Examples / 示例](#examples-示例)
  - [Repeating a volume / 重复volume](#repeating-a-volume-重复volume)
    - [Linear repeater / 线性中继器](#linear-repeater-线性中继器)
    - [Ring repeater / 环形中继器](#ring-repeater-环形中继器)
    - [Cubic array repeater / 立方阵列中继器](#cubic-array-repeater-立方阵列中继器)
    - [Quadrant repeater / 象限中继器](#quadrant-repeater-象限中继器)
    - [Sphere repeater / 球体中继器](#sphere-repeater-球体中继器)
    - [Generic repeater / 通用中继器](#generic-repeater-通用中继器)
  - [Placing a volume / 放置 volume](#placing-a-volume-放置-volume)
    - [Translation / 翻译](#translation-翻译)
    - [Rotation / 旋转](#rotation-旋转)
    - [Alignment / 结盟](#alignment-结盟)
    - [Special example: Wedge volume and OPET scanner / 特殊示例：Wedge volume 和 OPET 扫描仪](#special-example-wedge-volume-and-opet-scanner-特殊示例-wedge-volume-和-opet-扫描仪)
  - [Moving a volume / 移动volume](#moving-a-volume-移动volume)
    - [Translation / 翻译](#translation-翻译-2)
    - [Rotation / 旋转](#rotation-旋转-2)
    - [Orbiting / 轨道运行](#orbiting-轨道运行)
    - [Wobbling / 摇晃](#wobbling-摇晃)
    - [Eccentric rotation / 偏心旋转](#eccentric-rotation-偏心旋转)
    - [Generic move / 通用动作](#generic-move-通用动作)
    - [Generic repeater move / 通用中继器移动](#generic-repeater-move-通用中继器移动)
  - [Updating the geometry / 更新几何图形](#updating-the-geometry-更新几何图形)
- [Materials / 材料](#materials-材料)
  - [The Gate material database / Gate材料数据库](#the-gate-material-database-gate材料数据库)
    - [Elements / 元素](#elements-元素)
    - [Materials / 材料](#materials-材料-2)
  - [Modifying the Gate material database / 修改Gate材料数据库](#modifying-the-gate-material-database-修改gate材料数据库)
    - [New element / 新元素](#new-element-新元素)
    - [New material / 新材料](#new-material-新材料)
      - [Elements as materials / 元素作为材料](#elements-as-materials-元素作为材料)
      - [Compounds as materials / 化合物作为材料](#compounds-as-materials-化合物作为材料)
      - [Mixtures as materials / 混合物作为材料](#mixtures-as-materials-混合物作为材料)
      - [Mixtures of materials as materials / 材料混合物作为材料](#mixtures-of-materials-as-materials-材料混合物作为材料)
  - [Ionization potential / 电离势](#ionization-potential-电离势)
- [Setting up the physics / 设置物理](#setting-up-the-physics-设置物理)
  - [New physics list mechanism / 新的物理列表机制](#new-physics-list-mechanism-新的物理列表机制)
  - [Physics list selection / 物理列表选择](#physics-list-selection-物理列表选择)
    - [Particles / 颗粒](#particles-颗粒)
    - [Adding a process / 添加进程](#adding-a-process-添加进程)
    - [Removing a process / 删除进程](#removing-a-process-删除进程)
    - [Models and Data sets / 模型和数据集](#models-and-data-sets-模型和数据集)
  - [Physics processes / 物理过程](#physics-processes-物理过程)
    - [Electromagnetic processes / 电磁过程](#electromagnetic-processes-电磁过程)
      - [Photoelectric effect / 光电效应](#photoelectric-effect-光电效应)
      - [Compton scattering / 康普顿散射](#compton-scattering-康普顿散射)
      - [Rayleigh scattering / 瑞利散射](#rayleigh-scattering-瑞利散射)
      - [Pair production / 配对生产](#pair-production-配对生产)
      - [Ionization / 电离](#ionization-电离)
      - [Bremsstrahlung / 轫致辐射](#bremsstrahlung-轫致辐射)
      - [Positron and electron annihilation / 正电子和电子湮灭](#positron-and-electron-annihilation-正电子和电子湮灭)
      - [Single and multiple Scattering / 单次和多次散射](#single-and-multiple-scattering-单次和多次散射)
      - [Muon electromagnetic processes / μ介子电磁过程](#muon-electromagnetic-processes-介子电磁过程)
      - [Electromagnetic options / 电磁选项](#electromagnetic-options-电磁选项)
    - [Hadronic processes / 强子过程](#hadronic-processes-强子过程)
      - [Main Geant4 models / 主要Geant4型号](#main-geant4-models-主要geant4型号)
      - [Elastic scattering / 弹性散射](#elastic-scattering-弹性散射)
      - [Inelastic process for proton / 质子的非弹性过程](#inelastic-process-for-proton-质子的非弹性过程)
      - [Inelastic process for ion / 离子的非弹性过程](#inelastic-process-for-ion-离子的非弹性过程)
      - [Pions / 介子](#pions-介子)
      - [Neutrons / 中子](#neutrons-中子)
      - [Particle decay / 粒子衰变](#particle-decay-粒子衰变)
      - [Radioactive decay / 放射性衰变](#radioactive-decay-放射性衰变)
    - [Optical physics processes / 光学物理过程](#optical-physics-processes-光学物理过程)
      - [Bulk Absorption / 大量吸收](#bulk-absorption-大量吸收)
      - [Rayleigh Scattering / 瑞利散射](#rayleigh-scattering-瑞利散射-2)
      - [Mie Scattering / 米氏散射](#mie-scattering-米氏散射)
      - [Processes at Boundaries / 边界处的流程](#processes-at-boundaries-边界处的流程)
      - [Wavelength Shifting or Fluorescence / 波长移动或荧光](#wavelength-shifting-or-fluorescence-波长移动或荧光)
    - [DNA physics processes / DNA物理过程](#dna-physics-processes-dna物理过程)
    - [X-ray at boundary / 边界处的 X 射线](#x-ray-at-boundary-边界处的-x-射线)
  - [Magnetic field / 磁场](#magnetic-field-磁场)
  - [Electromagnetic field / 电磁场](#electromagnetic-field-电磁场)
- [Cut and Variance Reduction Technics / 削减和方差减少技术](#cut-and-variance-reduction-technics-削减和方差减少技术)
  - [Production threshold, step limiter and special cuts / 生产阈值、步数限制器和特殊切割](#production-threshold-step-limiter-and-special-cuts-生产阈值-步数限制器和特殊切割)
    - [Production threshold / 生产门槛](#production-threshold-生产门槛)
    - [X-Ray cuts and auger electrons in photo-electric process / 光电过程中的 X 射线切割和螺旋电子](#x-ray-cuts-and-auger-electrons-in-photo-electric-process-光电过程中的-x-射线切割和螺旋电子)
    - [Step limiter / 步数限制器](#step-limiter-步数限制器)
    - [Special cuts / 特别剪裁](#special-cuts-特别剪裁)
  - [Variance reduction / 方差减少](#variance-reduction-方差减少)
    - [Splitting and russian roulette / 分裂和俄罗斯轮盘赌](#splitting-and-russian-roulette-分裂和俄罗斯轮盘赌)
      - [Splitting / 分裂](#splitting-分裂)
      - [Russian roulette / 俄罗斯轮盘赌](#russian-roulette-俄罗斯轮盘赌)
    - [Selective splitting and russian roulette / 选择性分裂和俄罗斯轮盘赌](#selective-splitting-and-russian-roulette-选择性分裂和俄罗斯轮盘赌)
    - [TLE and seTLE (Track Length Estimator) / TLE 和 setTLE（轨道长度估计器）](#tle-and-setle-track-length-estimator-tle-和-settle-轨道长度估计器)
- [Source / Source](#source-source)
  - [Creating a source / 创建source](#creating-a-source-创建source)
    - [Adding a source / 添加source](#adding-a-source-添加source)
    - [Defining the type of source / 定义 source 的类型](#defining-the-type-of-source-定义-source-的类型)
    - [Defining the energy / 定义能量](#defining-the-energy-定义能量)
    - [Defining the angular distribution of the emission / 定义发射的角分布](#defining-the-angular-distribution-of-the-emission-定义发射的角分布)
    - [Defining the shape of the source / 定义 source 的形状](#defining-the-shape-of-the-source-定义-source-的形状)
    - [Define the placement of the source / 定义 source 的位置](#define-the-placement-of-the-source-定义-source-的位置)
    - [Movement of a source / source的移动](#movement-of-a-source-source的移动)
      - [Attach to a volume / 附加到volume](#attach-to-a-volume-附加到volume)
      - [Confining a source / 限制source](#confining-a-source-限制source)
      - [Example: two gammas / 示例：两个伽玛](#example-two-gammas-示例-两个伽玛)
    - [Defining a cold source / 定义感冒source](#defining-a-cold-source-定义感冒source)
    - [Visualizing a source / 可视化source](#visualizing-a-source-可视化source)
    - [Intensity / 强度](#intensity-强度)
  - [Pencil Beam source / 笔形光束source](#pencil-beam-source-笔形光束source)
  - [TPS Pencil Beam source / TPS笔形光束source](#tps-pencil-beam-source-tps笔形光束source)
  - [The fastY90 source / 快速Y90source](#the-fasty90-source-快速y90source)
  - [ExtendedVSource / ExtendedVSource](#extendedvsource-extendedvsource)
    - [Creating a source / 创建source](#creating-a-source-创建source-2)
    - [Other commands / 其他命令](#other-commands-其他命令)
    - [Dedicated branches / 专设分支机构](#dedicated-branches-专设分支机构)
- [Voxelized source and phantom / Voxelizedsource和幻影](#voxelized-source-and-phantom-voxelizedsource和幻影)
  - [Introduction / 介绍](#introduction-介绍-2)
  - [Voxelized phantoms / Voxelized幻影](#voxelized-phantoms-voxelized幻影)
    - [Description of voxelized geometry / 体素化几何描述](#description-of-voxelized-geometry-体素化几何描述)
      - [Regular parameterization method / 常规参数化方法](#regular-parameterization-method-常规参数化方法)
      - [Nested parameterization method / 嵌套参数化方法](#nested-parameterization-method-嵌套参数化方法)
      - [Regionalized parameterization method / 区域化参数化方法](#regionalized-parameterization-method-区域化参数化方法)
      - [Fictitious interaction / 虚拟互动](#fictitious-interaction-虚拟互动)
    - [Description of voxelized phantoms / 体素化模型的描述](#description-of-voxelized-phantoms-体素化模型的描述)
      - [Conversion into material definitions / 转换为材料定义](#conversion-into-material-definitions-转换为材料定义)
      - [Example of voxelized phantom description macro / 体素化模型描述宏示例](#example-of-voxelized-phantom-description-macro-体素化模型描述宏示例)
      - [For RT applications only: Automated HU stoichiometric calibration / 仅适用于RT应用：自动HU化学计量校准](#for-rt-applications-only-automated-hu-stoichiometric-calibration-仅适用于rt应用-自动hu化学计量校准)
  - [Voxelized sources / Voxelizedsources](#voxelized-sources-voxelizedsources)
    - [Conversion into activity values / 转换为活动值](#conversion-into-activity-values-转换为活动值)
    - [Position / 位置](#position-位置)
    - [Example of voxelized source description macro / 体素化source描述宏示例](#example-of-voxelized-source-description-macro-体素化source描述宏示例)
  - [Dose collection / 剂量收集](#dose-collection-剂量收集)
  - [Real-time motion management for voxellized source and phantom / 体素source和体模的实时运动管理](#real-time-motion-management-for-voxellized-source-and-phantom-体素source和体模的实时运动管理)
  - [Examples / 示例](#examples-示例-2)
- [Tools to Interact with the Simulation : Actors / 与Simulation交互的工具：Actors](#tools-to-interact-with-the-simulation-actors-与simulation交互的工具-actors)
  - [General Purpose / 通用型](#general-purpose-通用型)
    - [Add an actor / 添加actor](#add-an-actor-添加actor)
    - [Attach to a volume / 附加到volume](#attach-to-a-volume-附加到volume-2)
    - [Save output / 保存输出](#save-output-保存输出)
    - [3D matrix actor (Image actor) / 3D 矩阵actor（图像actor）](#3d-matrix-actor-image-actor-3d-矩阵actor-图像actor)
  - [List of available Actors / 可用Actors列表](#list-of-available-actors-可用actors列表)
    - [Simulation statistic / Simulation统计](#simulation-statistic-simulation统计)
    - [Electromagnetic (EM) properties / 电磁 (EM) 特性](#electromagnetic-em-properties-电磁-em-特性)
    - [Dose measurement (DoseActor) / 剂量测量 (DoseActor)](#dose-measurement-doseactor-剂量测量-doseactor)
      - [Dose by regions / 各地区剂量](#dose-by-regions-各地区剂量)
      - [Dose calculation algorithms / 剂量计算算法](#dose-calculation-algorithms-剂量计算算法)
    - [Tet-Mesh Dose Actor / Tet-Mesh 剂量Actor](#tet-mesh-dose-actor-tet-mesh-剂量actor)
    - [Biological dose measurement (BioDoseActor) / 生物剂量测量 (BioDoseActor)](#biological-dose-measurement-biodoseactor-生物剂量测量-biodoseactor)
    - [Kill track / 杀戮轨迹](#kill-track-杀戮轨迹)
    - [Stop on script / 停止在脚本上](#stop-on-script-停止在脚本上)
    - [Track length / 轨道长度](#track-length-轨道长度)
    - [Energy spectrum / 能谱](#energy-spectrum-能谱)
    - [Production and stopping particle position / 生产及停止颗粒位置](#production-and-stopping-particle-position-生产及停止颗粒位置)
    - [Secondary production / 二次生产](#secondary-production-二次生产)
    - [Delta kinetic energy / 动能增量](#delta-kinetic-energy-动能增量)
    - [Number of particles entering volume / 进入volume的粒子数](#number-of-particles-entering-volume-进入volume的粒子数)
    - [Q-value / Q值](#q-value-q值)
    - [CrossSectionProductionActor / CrossSectionProductionActor](#crosssectionproductionactor-crosssectionproductionactor)
    - [WashOutActor / WashOutActor](#washoutactor-washoutactor)
    - [Fluence Actor (particle counting) / Fluence Actor（粒子计数）](#fluence-actor-particle-counting-fluence-actor-粒子计数)
    - [TLE and seTLE (Track Length Estimator) / TLE 和 setTLE（轨道长度估计器）](#tle-and-setle-track-length-estimator-tle-和-settle-轨道长度估计器-2)
    - [Fixed Forced Detection CT / 固定强制检测CT](#fixed-forced-detection-ct-固定强制检测ct)
    - [Fixed Forced Detection CT with Fresnel phase contrast / 固定强制检测CT与菲涅耳相衬](#fixed-forced-detection-ct-with-fresnel-phase-contrast-固定强制检测ct与菲涅耳相衬)
    - [Fixed Forced Detection SPECT / 固定强制检测SPECT](#fixed-forced-detection-spect-固定强制检测spect)
    - [PromptGammaTLEActor / PromptGammaTLEActor](#promptgammatleactor-promptgammatleactor)
    - [LET Actor / LETActor](#let-actor-letactor)
    - [Tissue Equivalent Proportional Counter Actor / 组织当量正比计数器Actor](#tissue-equivalent-proportional-counter-actor-组织当量正比计数器actor)
    - [Phase Space Actor / 相空间Actor](#phase-space-actor-相空间actor)
    - [Thermal Actor / 热Actor](#thermal-actor-热actor)
    - [Merged Volume Actor / 合并VolumeActor](#merged-volume-actor-合并volumeactor)
    - [Proton Nuclear Information Actor / 质子核信息Actor](#proton-nuclear-information-actor-质子核信息actor)
    - [MuMapActor / MuMapActor](#mumapactor-mumapactor)
  - [Filters / Filters](#filters-filters)
    - [Filter on particle type / Filter 关于粒子类型](#filter-on-particle-type-filter-关于粒子类型)
    - [Filter on particle ID / 粒子 Filter ID](#filter-on-particle-id-粒子-filter-id)
    - [Filter on volume / Filter 于 volume](#filter-on-volume-filter-于-volume)
    - [Filter on energy / Filter 关于能源](#filter-on-energy-filter-关于能源)
    - [Filter on direction / Filter 方向](#filter-on-direction-filter-方向)
    - [Filter on material type / Filter 关于材料类型](#filter-on-material-type-filter-关于材料类型)
- [How to run Gate / 如何运行门](#how-to-run-gate-如何运行门)
  - [Interactive mode / 交互模式](#interactive-mode-交互模式)
  - [Running GATE in Qt mode / 在 Qt 模式下运行GATE](#running-gate-in-qt-mode-在-qt-模式下运行gate)
  - [Running parameterized macros / 运行参数化宏](#running-parameterized-macros-运行参数化宏)
  - [How to launch *DigiGate* / 如何启动 *DigiGate*](#how-to-launch-digigate-如何启动-digigate)
  - [How to separate the phantom and detector tracking - Phase space approach / 如何分离体模和探测器跟踪 - 相空间方法](#how-to-separate-the-phantom-and-detector-tracking-phase-space-approach-如何分离体模和探测器跟踪-相空间方法)
    - [Using Gate in the tracker mode: phantom tracking / 在跟踪器模式下使用 Gate：幻象跟踪](#using-gate-in-the-tracker-mode-phantom-tracking-在跟踪器模式下使用-gate-幻象跟踪)
    - [Using Gate in the detector mode: detector tracking / 在探测器模式下使用 Gate：探测器跟踪](#using-gate-in-the-detector-mode-detector-tracking-在探测器模式下使用-gate-探测器跟踪)
    - [New commands in detector mode / 探测器模式下的新命令](#new-commands-in-detector-mode-探测器模式下的新命令)
  - [Batch mode / 批处理模式](#batch-mode-批处理模式)
- [Visualization / 可视化](#visualization-可视化)
  - [Introduction / 介绍](#introduction-介绍-3)
  - [Important Hints / 重要提示](#important-hints-重要提示)
  - [Command Lines / 命令行](#command-lines-命令行)
    - [Visualization with OpenGL / OpenGL 可视化](#visualization-with-opengl-opengl-可视化)
  - [Visualization of Images / 图像可视化](#visualization-of-images-图像可视化)
  - [Immediate mode / 立即模式](#immediate-mode-立即模式)
  - [Stored mode / 存储模式](#stored-mode-存储模式)
    - [Visualization with DAWN / DAWN 可视化](#visualization-with-dawn-dawn-可视化)
    - [Visualization with VRML / VRML 可视化](#visualization-with-vrml-vrml-可视化)
    - [Axes / 轴](#axes-轴-2)
- [Imaging application / 影像应用](#imaging-application-影像应用)
- [Defining a system / 定义一个系统](#defining-a-system-定义一个系统)
  - [Definition / 定义](#definition-定义-2)
  - [Choice of the system / 系统的选择](#choice-of-the-system-系统的选择)
    - [Geometry constraints / 几何约束](#geometry-constraints-几何约束)
    - [Constraints related to the simulation of the DAQ electronics / 与 DAQ 电子器件的 simulation 相关的限制](#constraints-related-to-the-simulation-of-the-daq-electronics-与-daq-电子器件的-simulation-相关的限制)
  - [How to connect the geometry to a system / 如何将几何图形连接到系统](#how-to-connect-the-geometry-to-a-system-如何将几何图形连接到系统)
  - [Different types of systems / 不同类型的系统](#different-types-of-systems-不同类型的系统)
    - [Scanner / 扫描器](#scanner-扫描器)
      - [Description / 描述](#description-描述)
      - [Use / 使用](#use-使用-2)
    - [CTscanner / CTscanner](#ctscanner-ctscanner)
      - [Use / 使用](#use-使用-3)
    - [CylindricalPET / CylindricalPET](#cylindricalpet-cylindricalpet)
      - [Description / 描述](#description-描述-2)
      - [Use / 使用](#use-使用-4)
    - [CPET / CPET](#cpet-cpet)
      - [Description / 描述](#description-描述-3)
      - [Use / 使用](#use-使用-5)
    - [Ecat / 埃卡特](#ecat-埃卡特)
      - [Description / 描述](#description-描述-4)
      - [Use / 使用](#use-使用-6)
    - [ecatAccel / ecat加速器](#ecataccel-ecat加速器)
      - [Description / 描述](#description-描述-5)
      - [Use / 使用](#use-使用-7)
    - [OPET / OPET](#opet-opet)
      - [Description / 描述](#description-描述-6)
      - [Use / 使用](#use-使用-8)
    - [SPECTHead / SPECTHead](#specthead-specthead)
      - [Description / 描述](#description-描述-7)
      - [Use / 使用](#use-使用-9)
      - [Modelling the collimator / 准直器建模](#modelling-the-collimator-准直器建模)
      - [Modelling a parametrized pinhole collimator / 参数化针孔准直器建模](#modelling-a-parametrized-pinhole-collimator-参数化针孔准直器建模)
      - [Septal Penetration / 隔膜穿透](#septal-penetration-隔膜穿透)
    - [OpticalSystem / OpticalSystem](#opticalsystem-opticalsystem)
      - [Description / 描述](#description-描述-8)
      - [Use / 使用](#use-使用-10)
  - [How to define a multi-system detector / 如何定义多系统探测器](#how-to-define-a-multi-system-detector-如何定义多系统探测器)
    - [Defining the systems / 定义系统](#defining-the-systems-定义系统)
    - [How to connect the geometry to the systems / 如何将几何图形连接到系统](#how-to-connect-the-geometry-to-the-systems-如何将几何图形连接到系统)
    - [Example of multi-system / 多系统示例](#example-of-multi-system-多系统示例)
    - [Notes / 笔记](#notes-笔记)
- [Attaching the sensitive detectors / 连接敏感探测器](#attaching-the-sensitive-detectors-连接敏感探测器)
  - [General purpose / 通用](#general-purpose-通用)
    - [The crystalSD / 水晶SD](#the-crystalsd-水晶sd)
    - [The phantomSD / 幻影SD](#the-phantomsd-幻影sd)
- [Digitizer and readout parameters / 数字化仪和读出参数](#digitizer-and-readout-parameters-数字化仪和读出参数)
  - [General Purpose / 通用型](#general-purpose-通用型-2)
    - [From particle detection to coincidences in GATE / 从粒子检测到GATE中的巧合](#from-particle-detection-to-coincidences-in-gate-从粒子检测到gate中的巧合)
      - [Definition of a hit in Geant4 / Geant4 中的命中定义](#definition-of-a-hit-in-geant4-geant4-中的命中定义)
    - [Commands for Gate New Digitizer (since Gate 9.3) / Gate New 数字化仪的命令（自 Gate 9.3 起）](#commands-for-gate-new-digitizer-since-gate-9-3-gate-new-数字化仪的命令-自-gate-9-3-起)
    - [Disabling the digitizer / 禁用数字化仪](#disabling-the-digitizer-禁用数字化仪)
  - [Tools / 工具](#tools-工具)
    - [Distributions / 发行版](#distributions-发行版)
  - [Singles Digitizers / 单打数字转换器](#singles-digitizers-单打数字转换器)
    - [Digitizer modules / 数字化仪模块](#digitizer-modules-数字化仪模块)
      - [Adder / 加法器](#adder-加法器)
      - [Adder Compton / 阿德·康普顿](#adder-compton-阿德-康普顿)
      - [Readout / 读出](#readout-读出)
      - [Energy resolution / 能量分辨率](#energy-resolution-能量分辨率)
      - [Time resolution / 时间分辨率](#time-resolution-时间分辨率)
      - [Spatial resolution / 空间分辨率](#spatial-resolution-空间分辨率)
      - [Energy Framing / 能量框架](#energy-framing-能量框架)
      - [Clustering / 聚类](#clustering-聚类)
      - [Efficiency / 效率](#efficiency-效率)
      - [Pile-up / 堆积](#pile-up-堆积)
      - [Dead time / 死区时间](#dead-time-死区时间)
      - [Noise / 噪音](#noise-噪音)
      - [Intrinsic resolution / 固有分辨率](#intrinsic-resolution-固有分辨率)
      - [Crosstalk / 相声](#crosstalk-相声)
      - [Memory buffers and bandwidth / 内存缓冲区和带宽](#memory-buffers-and-bandwidth-内存缓冲区和带宽)
      - [Grid discretization module / 网格离散化模块](#grid-discretization-module-网格离散化模块)
      - [Ideal adder module / 理想加法器模块](#ideal-adder-module-理想加法器模块)
      - [DoI modeling / DoI建模](#doi-modeling-doi建模)
      - [Time delay / 延时](#time-delay-延时)
      - [Multiple rejection module / 多重剔除模块](#multiple-rejection-module-多重剔除模块)
      - [Virtual segmentation / 虚拟分割](#virtual-segmentation-虚拟分割)
    - [Examples of multiple Single Digitizers / 多个单一数字化仪的示例](#examples-of-multiple-single-digitizers-多个单一数字化仪的示例)
  - [Coincidence sorter / 巧合排序器](#coincidence-sorter-巧合排序器)
    - [Delayed coincidences / 延迟的巧合](#delayed-coincidences-延迟的巧合)
    - [Multiple coincidences / 多重巧合](#multiple-coincidences-多重巧合)
    - [Command line / 命令行](#command-line-命令行)
  - [Coincidence processing and filtering / 重合处理和过滤](#coincidence-processing-and-filtering-重合处理和过滤)
    - [Coincidence dead time / 重合死区时间](#coincidence-dead-time-重合死区时间)
    - [Coincidence buffers / 重合缓冲区](#coincidence-buffers-重合缓冲区)
    - [Multiple coincidence removal / 多重重合去除](#multiple-coincidence-removal-多重重合去除)
  - [Example of a digitizer setting / 数字化仪设置示例](#example-of-a-digitizer-setting-数字化仪设置示例)
  - [Angular Response Functions to speed-up planar or SPECT simulations / 角度响应函数可加速平面或SPECT模拟](#angular-response-functions-to-speed-up-planar-or-spect-simulations-角度响应函数可加速平面或spect模拟)
    - [Calculation of the data needed to derive the ARF tables / 计算导出 ARF 表所需的数据](#calculation-of-the-data-needed-to-derive-the-arf-tables-计算导出-arf-表所需的数据)
    - [Computation of the ARF tables from the simulated data / 根据模拟数据计算ARF表](#computation-of-the-arf-tables-from-the-simulated-data-根据模拟数据计算arf表)
    - [Use of the ARF tables / ARF 表的使用](#use-of-the-arf-tables-arf-表的使用)
  - [Multi-system approaches: how to use more than one system in one simuation set-up ? / 多系统方法：如何在一个模拟设置中使用多个系统？](#multi-system-approaches-how-to-use-more-than-one-system-in-one-simuation-set-up-多系统方法-如何在一个模拟设置中使用多个系统)
    - [How to manage the coincidence sorter with more than one system: the Tri Coincidence Sorter approach / 如何使用多个系统管理符合排序机：三重符合排序机方法](#how-to-manage-the-coincidence-sorter-with-more-than-one-system-the-tri-coincidence-sorter-approach-如何使用多个系统管理符合排序机-三重符合排序机方法)
- [Data output / 数据输出](#data-output-数据输出)
  - [ASCII and **binary** outputs / ASCII 和 **二进制** 输出](#ascii-and-binary-outputs-ascii-和-二进制-输出)
    - [Description of the ASCII(**binary**) file content / ASCII(**二进制**)文件内容的描述](#description-of-the-ascii-binary-file-content-ascii-二进制-文件内容的描述)
      - [Hits file : gateHits.dat(**.bin**) / 点击文件：gateHits.dat(**.bin**)](#hits-file-gatehits-dat-bin-点击文件-gatehits-dat-bin)
      - [Singles files : gateSingles.dat(**.bin**) / 单打文件：gateSingles.dat(**.bin**)](#singles-files-gatesingles-dat-bin-单打文件-gatesingles-dat-bin)
      - [Coincidences files : gateCoincidences.dat(**.bin**) / 巧合文件：gateCoincidences.dat(**.bin**)](#coincidences-files-gatecoincidences-dat-bin-巧合文件-gatecoincidences-dat-bin)
    - [Selection of the variables in Singles/Coincidences ASCII and binary outputs / 选择 Singles/Coincidences ASCII 中的变量和二进制输出](#selection-of-the-variables-in-singles-coincidences-ascii-and-binary-outputs-选择-singles-coincidences-ascii-中的变量和二进制输出)
    - [Large files: automatic file swap / 大文件：自动文件交换](#large-files-automatic-file-swap-大文件-自动文件交换)
    - [What is the file gateRun.dat(**.bin**)? / 文件gateRun.dat(**.bin**)是什么？](#what-is-the-file-gaterun-dat-bin-文件gaterun-dat-bin-是什么)
  - [Root output / 根输出](#root-output-根输出)
    - [Using TBrowser To Browse ROOT Objects / 使用TBrowser浏览ROOT对象](#using-tbrowser-to-browse-root-objects-使用tbrowser浏览root对象)
    - [How to merge Root files? / 如何合并根文件？](#how-to-merge-root-files-如何合并根文件)
    - [How to analyze the Root output / 如何分析 Root 输出](#how-to-analyze-the-root-output-如何分析-root-输出)
    - [Writing a counter in ROOT / 在ROOT中写入一个计数器](#writing-a-counter-in-root-在root中写入一个计数器)
    - [Draw all ROOT tree branches in a postscript file / 在 postscript 文件中绘制所有 ROOT 树枝](#draw-all-root-tree-branches-in-a-postscript-file-在-postscript-文件中绘制所有-root-树枝)
    - [Convert a ROOT file to a text file / 将 ROOT 文件转换为文本文件](#convert-a-root-file-to-a-text-file-将-root-文件转换为文本文件)
    - [The ROOT online plotter / ROOT在线绘图仪](#the-root-online-plotter-root在线绘图仪)
  - [Interfile output of projection set / 投影集的文件间输出](#interfile-output-of-projection-set-投影集的文件间输出)
    - [Reading an interfile image with ImageJ / 使用 ImageJ 读取文件间图像](#reading-an-interfile-image-with-imagej-使用-imagej-读取文件间图像)
    - [Reading an interfile image with IDL / 使用 IDL 读取文件间图像](#reading-an-interfile-image-with-idl-使用-idl-读取文件间图像)
  - [Sinogram output / 正弦图输出](#sinogram-output-正弦图输出)
  - [Ecat7 output / Ecat7输出](#ecat7-output-ecat7输出)
    - [Installation / 安装](#installation-安装)
    - [Data reduction / 数据缩减](#data-reduction-数据缩减)
    - [Sinogram file / 正弦图文件](#sinogram-file-正弦图文件)
  - [LMF output / LMF输出](#lmf-output-lmf输出)
    - [Limitations / 局限性](#limitations-局限性)
  - [Image CT output / 图像CT输出](#image-ct-output-图像ct输出)
  - [New unified Tree output (ROOT, numpy and more) / 新的统一树输出（ROOT、numpy 等）](#new-unified-tree-output-root-numpy-and-more-新的统一树输出-root-numpy-等)
    - [Introduction / 介绍](#introduction-介绍-4)
    - [Implemented output format / 实现的输出格式](#implemented-output-format-实现的输出格式)
    - [Choice of Collection output format / 选择集合输出格式](#choice-of-collection-output-format-选择集合输出格式)
    - [Selection of the variables to save / 选择要保存的变量](#selection-of-the-variables-to-save-选择要保存的变量)
    - [Multiple processor chains / 多个处理器链](#multiple-processor-chains-多个处理器链)
    - [Multi-system detectors / 多系统探测器](#multi-system-detectors-多系统探测器)
    - [Additional output summary / 附加输出摘要](#additional-output-summary-附加输出摘要)
- [Generating and tracking optical photons / 生成和跟踪光学光子](#generating-and-tracking-optical-photons-生成和跟踪光学光子)
  - [Important note for Geant4 10.7 and newer / Geant4 10.7 及更新版本的重要说明](#important-note-for-geant4-10-7-and-newer-geant4-10-7-及更新版本的重要说明)
  - [Introduction / 介绍](#introduction-介绍-5)
  - [Enabling optical processes in GATE / 在GATE中启用光学过程](#enabling-optical-processes-in-gate-在gate中启用光学过程)
    - [Adding manually each processes / 手动添加每个进程](#adding-manually-each-processes-手动添加每个进程)
    - [The `G4OpticalPhysics` physics list from geant4: / 来自geant4的`G4OpticalPhysics`物理列表：](#the-g4opticalphysics-physics-list-from-geant4-来自geant4的g4opticalphysics物理列表)
  - [Optical Photon Generation / 光学光子产生](#optical-photon-generation-光学光子产生)
  - [Optical System / 光学系统](#optical-system-光学系统)
  - [Defining material properties / 定义材料属性](#defining-material-properties-定义材料属性)
    - [Scintillation / 闪烁](#scintillation-闪烁)
    - [Absorption / 吸收](#absorption-吸收)
    - [Mie/Rayleigh Scattering / 米氏/瑞利散射](#mie-rayleigh-scattering-米氏-瑞利散射)
    - [Fluorescence / 荧光](#fluorescence-荧光)
    - [Boundary Processes / 边界过程](#boundary-processes-边界过程)
  - [Defining surfaces / 定义表面](#defining-surfaces-定义表面)
    - [LUT Davis Model / LUT戴维斯模型](#lut-davis-model-lut戴维斯模型)
    - [UNIFIED Model / UNIFIED型号](#unified-model-unified型号)
  - [Digitizer / 数字化仪](#digitizer-数字化仪)
  - [Optical Imaging Simulation Outputs / 光学成像Simulation输出](#optical-imaging-simulation-outputs-光学成像simulation输出)
    - [Root output / 根输出](#root-output-根输出-2)
    - [New unified Tree output (ROOT, numpy and more) / 新的统一树输出（ROOT、numpy 等）](#new-unified-tree-output-root-numpy-and-more-新的统一树输出-root-numpy-等-2)
    - [Binary output of projection set / 投影集的二进制输出](#binary-output-of-projection-set-投影集的二进制输出)
  - [Example of an Optical Imaging Simulation / 光学成像示例Simulation](#example-of-an-optical-imaging-simulation-光学成像示例simulation)
  - [Bibliography / 参考书目](#bibliography-参考书目)
- [Introduction / 介绍](#introduction-介绍-6)
- [Defining the system / 定义系统](#defining-the-system-定义系统)
- [Sorter / 分拣机](#sorter-分拣机)
- [Coincidence processing / 重合处理](#coincidence-processing-重合处理)
- [Data output / 数据输出](#data-output-数据输出-2)
  - [Optional additional source information / 可选的附加source信息](#optional-additional-source-information-可选的附加source信息)
- [Offline processing / 离线处理](#offline-processing-离线处理)
- [Third-party reconstruction software / 第三方重建软件](#third-party-reconstruction-software-第三方重建软件)
- [Radiotherapy and dosimetry applications / 放射治疗和剂量测定应用](#radiotherapy-and-dosimetry-applications-放射治疗和剂量测定应用)
- [Radiotherapy General Concept / 放射治疗一般概念](#radiotherapy-general-concept-放射治疗一般概念)
  - [General concept / 一般概念](#general-concept-一般概念-2)
  - [Insert a CT image in the therapy simulation / 在治疗simulation中插入CT图像](#insert-a-ct-image-in-the-therapy-simulation-在治疗simulation中插入ct图像)
    - [Step1: convert Dicom image to Analyze image file format / 步骤1：将Dicom图像转换为Analyze图像文件格式](#step1-convert-dicom-image-to-analyze-image-file-format-步骤1-将dicom图像转换为analyze图像文件格式)
    - [Step2: define HU to materials conversion / 步骤2：定义HU到材料转换](#step2-define-hu-to-materials-conversion-步骤2-定义hu到材料转换)
    - [Step3: insert image as a volume / 步骤3：插入图像作为volume](#step3-insert-image-as-a-volume-步骤3-插入图像作为volume)
  - [Dose distribution (Dosimetry) / 剂量分布（剂量测定）](#dose-distribution-dosimetry-剂量分布-剂量测定)
- [Beam modelling / 梁建模](#beam-modelling-梁建模)
  - [Photon beam : LINAC / 光子束：LINAC](#photon-beam-linac-光子束-linac)
  - [Hadron therapy application / 强子治疗应用](#hadron-therapy-application-强子治疗应用)
  - [In-beam PET modelling / 光束内PET建模](#in-beam-pet-modelling-光束内pet建模)
- [Thermal therapy application / 热疗应用](#thermal-therapy-application-热疗应用)
- [Nanoparticle mediated hyperthermia / 纳米粒子介导的热疗](#nanoparticle-mediated-hyperthermia-纳米粒子介导的热疗)
  - [Pre-requisite / 先决条件](#pre-requisite-先决条件)
  - [Theory / 理论](#theory-理论)
    - [Optical photon deposited energy map / 光学光子沉积能量图](#optical-photon-deposited-energy-map-光学光子沉积能量图)
    - [Pennes bioheat model and the analytical solution / Pennes生物热模型及解析解](#pennes-bioheat-model-and-the-analytical-solution-pennes生物热模型及解析解)
    - [Hybrid Monte-Carlo and analytical simulation: a dynamic process / 混合蒙特卡罗和分析simulation：动态过程](#hybrid-monte-carlo-and-analytical-simulation-a-dynamic-process-混合蒙特卡罗和分析simulation-动态过程)
  - [Illustration of the heat diffusion 3D map obtained by the ThermalActor / ThermalActor 获得的热扩散 3D 图的图示](#illustration-of-the-heat-diffusion-3d-map-obtained-by-the-thermalactor-thermalactor-获得的热扩散-3d-图的图示)
  - [Command lines / 命令行](#command-lines-命令行-2)
- [Parallel computing / 并行计算](#parallel-computing-并行计算)
- [How to use Gate on a Cluster / 如何在集群上使用 Gate](#how-to-use-gate-on-a-cluster-如何在集群上使用-gate)
  - [Installation of the job splitter (gjs) / 安装作业分配器 (gjs)](#installation-of-the-job-splitter-gjs-安装作业分配器-gjs)
  - [Installation of the file merger (gjm) / 安装文件合并（gjm）](#installation-of-the-file-merger-gjm-安装文件合并-gjm)
  - [Preparing your macro / 准备你的宏](#preparing-your-macro-准备你的宏)
  - [Using the job splitter / 使用作业分配器](#using-the-job-splitter-使用作业分配器)
  - [Using the file merger / 使用文件合并](#using-the-file-merger-使用文件合并)
  - [Alternative to the file merger / 文件合并的替代方案](#alternative-to-the-file-merger-文件合并的替代方案)
  - [What about errors? / 错误怎么办？](#what-about-errors-错误怎么办)
- [How to use Gate on a GPU / 如何在 GPU 上使用 Gate](#how-to-use-gate-on-a-gpu-如何在-gpu-上使用-gate)
- [GateTools / GateTools](#gatetools-gatetools)
- [vGate (virtual Gate) / vGate（虚拟门）](#vgate-virtual-gate-vgate-虚拟门)
  - [Generalities / 一般性](#generalities-一般性)
    - [What is vGate? / 什么是vGate？](#what-is-vgate-什么是vgate)
    - [How to get vGATE now? / 现在如何获得vGATE？](#how-to-get-vgate-now-现在如何获得vgate)
    - [How to use vGATE now? / 现在如何使用vGATE？](#how-to-use-vgate-now-现在如何使用vgate)
    - [How can I find and launch GATE in vGate? / 如何在 vGate 中找到并启动 GATE？](#how-can-i-find-and-launch-gate-in-vgate-如何在-vgate-中找到并启动-gate)
  - [Miscellaneous / 各种各样的](#miscellaneous-各种各样的)
    - [How to share a folder? / 如何共享文件夹？](#how-to-share-a-folder-如何共享文件夹)
    - [How to get my keyboard properly working? / 如何让我的键盘正常工作？](#how-to-get-my-keyboard-properly-working-如何让我的键盘正常工作)
    - [How to get the network working in my virtual machine? / 如何让网络在我的虚拟机中正常工作？](#how-to-get-the-network-working-in-my-virtual-machine-如何让网络在我的虚拟机中正常工作)
    - [How to transfer files from the virtual machine to my actual machine? / 如何将文件从虚拟机传输到我的实际机器？](#how-to-transfer-files-from-the-virtual-machine-to-my-actual-machine-如何将文件从虚拟机传输到我的实际机器)
    - [How to minimize the size of the VDI (Virtual Disk Image)? / 如何最小化VDI（虚拟磁盘映像）的大小？](#how-to-minimize-the-size-of-the-vdi-virtual-disk-image-如何最小化vdi-虚拟磁盘映像-的大小)
    - [How to update the maximum allowed size of my VDI to a bigger one? / 如何将我的 VDI 的最大允许大小更新为更大的大小？](#how-to-update-the-maximum-allowed-size-of-my-vdi-to-a-bigger-one-如何将我的-vdi-的最大允许大小更新为更大的大小)
- [GATE using Docker / GATE 使用 Docker](#gate-using-docker-gate-使用-docker)
  - [GATE 9.2 on docker / GATE 9.2 在 docker 上](#gate-9-2-on-docker-gate-9-2-在-docker-上)
- [Installation of required dependendencies on some specific platforms / 在某些特定平台上安装所需的依赖项](#installation-of-required-dependendencies-on-some-specific-platforms-在某些特定平台上安装所需的依赖项)
  - [Ubuntu 18.04.2 LTS (for GATE v8.2 w/ Geant4 10.5 p01) / Ubuntu 18.04.2 LTS（适用于 GATE v8.2 和 Geant4 10.5 p01）](#ubuntu-18-04-2-lts-for-gate-v8-2-w-geant4-10-5-p01-ubuntu-18-04-2-lts-适用于-gate-v8-2-和-geant4-10-5-p01)
  - [Ubuntu 16.04.2 LTS (for GATE v8.0 w/ Geant4 10.3 p01) and Ubuntu 16.04 LTS (for GATE v7.2 w/ Geant4 10.2 p01) / Ubuntu 16.04.2 LTS（适用于 GATE v8.0 和 Geant4 10.3 p01）和 Ubuntu 16.04 LTS（适用于 GATE v7.2 和 Geant4 10.2 p01）](#ubuntu-16-04-2-lts-for-gate-v8-0-w-geant4-10-3-p01-and-ubuntu-16-04-lts-for-gate-v7-2-w-geant4-10-2-p01-ubuntu-16-04-2-lts-适用于-gate-v8-0-和-geant4-10-3-p01-和-ubuntu-16-04-lts-适用于-gate-v7-2-和-geant4-10-2-p01)
  - [Ubuntu 14.04.3 LTS (for GATE v7.1 w/ Geant4 10.1 p02) and Ubuntu 12.04.5 LTS (for GATE v7.0 w/ Geant4 9.6 p04) / Ubuntu 14.04.3 LTS（适用于 GATE v7.1 和 Geant4 10.1 p02）和 Ubuntu 12.04.5 LTS（适用于 GATE v7.0 和 Geant4 9.6 p04）](#ubuntu-14-04-3-lts-for-gate-v7-1-w-geant4-10-1-p02-and-ubuntu-12-04-5-lts-for-gate-v7-0-w-geant4-9-6-p04-ubuntu-14-04-3-lts-适用于-gate-v7-1-和-geant4-10-1-p02-和-ubuntu-12-04-5-lts-适用于-gate-v7-0-和-geant4-9-6-p04)
  - [Fedora / 软呢帽](#fedora-软呢帽)
  - [Scientific Linux 6 / 科学Linux 6](#scientific-linux-6-科学linux-6)

<a id="gate-9-user-guide-gate9-用户指南"></a>
# GATE 9 User Guide

**中文：GATE9 用户指南**

Online source: https://opengate.readthedocs.io/en/latest/visualization.html
Source repository: https://github.com/OpenGATE/Gate/tree/develop/docs
Source commit: `0435c61ac2637dde949f29b4370baada4ae28c30`

> 中文：在线source：https://opengate.readthedocs.io/en/latest/visualization.htmlSource存储库：https://github.com/OpenGATE/Gate/tree/develop/docsSource提交：`0435c61ac2637dde949f29b4370baada4ae28c30`

Merge order: recursive expansion of `index.rst` toctree entries.

> 中文：合并顺序：`index.rst`目录树条目的递归扩展。

<!-- Source: index.rst -->

<a id="welcome-to-gate-s-documentation-欢迎来到gate的文档"></a>
# Welcome to GATE's documentation!

**中文：欢迎来到GATE的文档！**

<a id="indices-and-tables-索引和表格"></a>
# Indices and tables

**中文：索引和表格**

- `genindex`
- `modindex`
- `search`

中文：
- `genindex`
- `modindex`
- `search`

<!-- Source: introduction.rst -->

<a id="introduction-介绍"></a>
# Introduction

**中文：介绍**

![Figure 1: GoldGate](../figures/gate_logo.png)

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

GATE a Monte-Carlo simulation toolkit for medical physics applications

> 中文：GATE 用于医学物理应用的 Monte-Carlo simulation 工具包

<a id="authors-作者"></a>
## Authors

**中文：作者**

- OpenGATE collaboration : <http://www.opengatecollaboration.org>
- OpenGATE spokesperson: L. Maigne (LPC UMR 6533 CNRS/IN2P3, Clermont-Ferrand, France)
- OpenGATE technical coordinator: D. Sarrut (CREATIS UMR CNRS 5220, Lyon, France)
- Gate authors: [authors](https://github.com/OpenGATE/Gate/blob/develop/AUTHORS)
- Members of the OpenGATE Collaboration: [members](http://www.opengatecollaboration.org/Members)
- Special Thanks: [Geant4 Collaboration](https://geant4.web.cern.ch/) and LOW energy WG

中文：
- OpenGATE 协作：<http://www.opengatecollaboration.org>
- OpenGATE 发言人：L. Maigne（LPC UMR 6533 CNRS/IN2P3，法国克莱蒙费朗）
- OpenGATE技术协调员：D. Sarrut（CREATISUMRCNRS5220，里昂，法国）
- 门作者：[作者](https://github.com/OpenGATE/Gate/blob/develop/AUTHORS)
- OpenGATE 协作成员：[成员](http://www.opengatecollaboration.org/Members)
- 特别感谢：[Geant4 合作](https://geant4.web.cern.ch/) 和 LOW 能量 WG

<a id="forewords-前言"></a>
## Forewords

**中文：前言**

Monte Carlo simulation is an essential tool in emission tomography to assist in the design of new medical imaging devices, assess new implementations of image reconstruction algorithms and/or scatter correction techniques, and optimise scan protocols. Although dedicated Monte Carlo codes have been developed for Positron Emission Tomography (PET) and for Single Photon Emission Computerized Tomography (SPECT), these tools suffer from a variety of drawbacks and limitations in terms of validation, accuracy, and/or support (Buvat). On the other hand, accurate and versatile simulation codes such as GEANT3 (G3), EGS4, MCNP, and GEANT4 have been written for high energy physics. They all include well-validated physics models, geometry modeling tools, and efficient visualization utilities. However these packages are quite complex and necessitate a steep learning curve.

> 中文：Monte Carlo simulation 是发射断层扫描中的重要工具，可帮助设计新的医学成像设备、评估图像重建算法和/或散射校正技术的新实现以及优化扫描协议。尽管已经为正电子发射断层扫描 (PET) 和单光子发射计算机断层扫描 (SPECT) 开发了专用蒙特卡罗代码，但这些工具在验证、准确性和/或支持 (Buvat) 方面存在各种缺点和限制。另一方面，精确且通用的simulation代码，例如GEANT3(G3)、EGS4、MCNP和GEANT4是为高能物理编写的。它们都包括经过充分验证的物理模型、几何建模工具和高效的可视化实用程序。然而，这些包非常复杂，需要一个陡峭的学习曲线。

GATE, the *GEANT4 Application for Tomographic Emission* (MIC02, Siena02, ITBS02, GATE, encapsulates the GEANT4 libraries in order to achieve a modular, versatile, scripted simulation toolkit adapted to the field of nuclear medicine. In particular, GATE provides the capability for modeling time-dependent phenomena such as detector movements or source decay kinetics, thus allowing the simulation of time curves under realistic acquisition conditions.

> 中文：GATE、*GEANT4断层扫描发射应用*（MIC02、Siena02、ITBS02、GATE）封装了GEANT4库，以实现适用于核医学领域的模块化、多功能、脚本化simulation工具包。特别是，GATE提供了对时间相关现象（例如探测器移动或source衰减动力学，从而允许在实际采集条件下的simulation时间曲线。

GATE was developed within the OpenGATE Collaboration with the objective to provide the academic community with a free software, general-purpose, GEANT4-based simulation platform for emission tomography. The collaboration currently includes 21 laboratories fully dedicated to the task of improving, documenting, and testing GATE thoroughly against most of the imaging systems commercially available in PET and SPECT (Staelens, Lazaro).

> 中文：GATE是在OpenGATE合作中开发的，目的是为学术界提供一个免费软件、通用的、基于GEANT4的simulation发射断层扫描平台。该合作目前包括 21 个实验室，完全致力于针对 PET 和 SPECT（Staelens、Lazaro）中的大多数商用成像系统彻底改进、记录和测试 GATE。

Particular attention was paid to provide meaningful documentation with the simulation software package, including installation and user's guides, and a list of FAQs. This will hopefully make possible the long term support and continuity of GATE, which we intend to propose as a new standard for Monte Carlo simulation in nuclear medicine.

> 中文：特别注意为simulation软件包提供有意义的文档，包括安装和用户指南以及FAQs列表。这有望使GATE的长期支持和连续性成为可能，我们打算将其提议为核医学领域蒙特卡罗simulation的新标准。

In name of the OpenGATE Collaboration

> 中文：以 OpenGATE 合作的名义

Christian MOREL CPPM CNRS/IN2P3, Marseille, 2004

> 中文：克里斯蒂安MORELCPPMCNRS/IN2P3，马赛，2004年

<a id="overview-概述"></a>
## Overview

**中文：概述**

GATE combines the advantages of the GEANT4 simulation toolkit well-validated physics models, sophisticated geometry description, and powerful visualization and 3D rendering tools with original features specific to emission tomography. It consists of several hundred C++ classes. Mechanisms used to manage time, geometry, and radioactive sources form a core layer of C++ classes close to the GEANT4 kernel `GATE_layers`. An application layer allows for the implementation of user classes derived from the core layer classes, e.g. building specific geometrical volume shapes and/or specifying operations on these volumes like rotations or translations. Since the application layer implements all appropriate features, the use of GATE does not require C++ programming: a dedicated scripting mechanism - hereafter referred to as the macro language - that extends the native command interpreter of GEANT4 makes it possible to perform and to control Monte Carlo simulations of realistic setups.

> 中文：GATE 结合了GEANT4 simulation 工具包的优点：经过充分验证的物理模型、复杂的几何描述、强大的可视化和 3D 渲染工具以及发射断层扫描的原始功能。它由数百个 C++ 类组成。用于管理时间、几何和放射性sources的机制形成了靠近GEANT4内核`GATE_layers`的C++类核心层。应用层允许实现从核心层类e.g派生的用户类。构建特定的几何volume形状和/或指定这些volumes上的操作，例如旋转或平移。由于应用层实现了所有适当的功能，因此使用GATE不需要C++编程：专用脚本机制（以下称为宏语言）扩展了GEANT4的本机命令解释器，使得执行和控制实际设置的蒙特卡洛模拟成为可能。

![Figure 2: GATE_layers](../figures/GATE_layers.jpg)

*Structure of GATE*

> 中文：*GATE*的结构

One of the most innovative features of GATE is its capability to synchronize all time-dependent components in order to allow a coherent description of the acquisition process. As for the geometry definition, the elements of the geometry can be set into movement via scripting. All movements of the geometrical elements are kept synchronized with the evolution of the source activities. For this purpose, the acquisition is subdivided into a number of time-steps during which the elements of the geometry are considered to be at rest. Decay times are generated within these time-steps so that the number of events decreases exponentially from time-step to time-step, and decreases also inside each time-step according to the decay kinetics of each radioisotope. This allows for the modeling of time-dependent processes such as count rates, random coincidences, or detector dead-time on an event-by-event basis. Moreover, the GEANT4 interaction histories can be used to mimic realistic detector output. In GATE, detector electronic response is modeled as a linear processing chain designed by the user to reproduce e.g. the detector cross-talk, its energy resolution, or its trigger efficiency.

> 中文：GATE 最具创新性的功能之一是它能够同步所有与时间相关的组件，以便对采集过程进行连贯的描述。至于几何定义，可以通过脚本将几何元素设置为运动。几何元素的所有运动都与source活动的演变保持同步。为此，采集被细分为多个时间步长，在此期间几何元素被认为是静止的。衰变时间是在这些时间步长内生成的，因此事件数量从一个时间步长到另一个时间步长呈指数减少，并且根据每种放射性同位素的衰变动力学，在每个时间步长内也减少。这允许对依赖于时间的过程进行建模，例如逐个事件的计数率、随机巧合或检测器死区时间。此外，GEANT4交互历史可用于模拟真实的探测器输出。在GATE中，探测器电子响应被建模为用户设计的线性处理链，以重现e.g。探测器串扰、其能量分辨率或其触发效率。

The first users guide was organized as follow: chapter 1 of this document guides you to get started with GATE. The macro language is detailed in Chapter 2. Visualisation tools are described in Chapter 3. Then, Chapter 4 illustrates how to define a geometry by using the macro language, Chapter 5 how to define a system, Chapter 6 how to attach sensitive detectors, and Chapter 7 how to set up the physics used for the simulation. Chapter 8 discusses the different radioactive source definitions. Chapter 9 introduces the digitizer which allows you to tune your simulation to the very experimental parameters of your setup. Chapter 10 draws the architecture of a simulation. Data output are described in Chapter 11. Finally, Chapter 12 gives the principal material definitions available in GATE. Chapter 13 illustrates the interactive, bathc, or cluster modes of running GATE.

> 中文：第一份用户指南的组织方式如下：本文档的第 1 章指导您开始使用 GATE。宏语言在第 2 章中详细介绍。可视化工具在第 3 章中描述。然后，第 4 章说明如何使用宏语言定义几何体，第 5 章如何定义系统，第 6 章如何连接敏感探测器，第 7 章如何设置用于 simulation 的物理场。第 8 章讨论了不同的放射性 source 定义。第 9 章介绍了数字化仪，它允许您将 simulation 调整到设置的实验参数。第 10 章绘制了 simulation 的架构。数据输出在第 11 章中描述。最后，第 12 章给出了GATE中可用的主要材料定义。第 13 章说明了运行 GATE 的交互、bathc 或集群模式。

<a id="the-gate-mailing-list-gate-邮件列表"></a>
## The GATE mailing list

**中文：GATE 邮件列表**

You are encouraged to participate in the dialog and post your suggestion or even implementation on the Gate-users mailing list, the GATE mailing list for users. You can subscribe to the Gate-users mailing list, by [signing up to the gate-users mailing list](https://listserv.in2p3.fr/cgi-bin/wa?A0=OPENGATE-L).

> 中文：我们鼓励您参与对话并在 Gate-users 邮件列表（用户的 GATE 邮件列表）上发布您的建议甚至实施。您可以通过[注册 Gate-users 邮件列表](https://listserv.in2p3.fr/cgi-bin/wa?A0=OPENGATE-L) 订阅 Gate-users 邮件列表。

If you have a question, it is possible that it has been asked and answered before, and stored in the [archives](https://listserv.in2p3.fr/cgi-bin/wa?A0=OPENGATE-L) or [old archives](https://lists.opengatecollaboration.org/pipermail/gate-users/). These archives are public and are indexed by the usual search engines. By starting your Google search string with *site:lists.opengatecollaboration.org* you'll get list of all matches of your search on the gate-users mailing list, e.g. [site:lists.opengatecollaboration.org pencilbeam](https://www.google.com/search?q=site%3Alists.opengatecollaboration.org+pencilbeam).

> 中文：如果您有疑问，可能以前已被问过并回答过，并存储在[档案](https://listserv.in2p3.fr/cgi-bin/wa?A0=OPENGATE-L)或[旧档案](https://lists.opengatecollaboration.org/pipermail/gate-users/)中。这些档案是公开的，并由常用搜索引擎编制索引。通过以 *site:lists.opengatecollaboration.org* 开头您的 Google 搜索字符串，您将获得门用户邮件列表 e.g 上所有搜索匹配项的列表。 [站点：lists.opengatecollaboration.org铅笔束](https://www.google.com/search?q=site%3Alists.opengatecollaboration.org+pencilbeam)。

<a id="the-gate-project-on-github-github上的gate项目"></a>
## The GATE project on GitHub

**中文：GitHub上的GATE项目**

GATE project is now publicly available on [GitHub](https://github.com/OpenGATE/Gate). You can use this to:

> 中文：GATE 项目现已在 [GitHub](https://github.com/OpenGATE/Gate) 上公开发布。您可以使用它来：

- Check out the bleeding edge development version
- Report bugs by creating a new [issue](https://github.com/OpenGATE/Gate/issues). (If you are not entirely sure that what you are reporting is indeed a bug in Gate, then please first check the [gate-users mailing list](http://lists.opengatecollaboration.org/mailman/listinfo/gate-users).)
- Contribute to Gate by changing the source code to fix bugs or implement new features:
  - Get a (free) account on GitHub, if you do not have one already.
  - [Install Git](https://git-scm.com/download/linux) on the computer where you do your development, if it has not yet been installed already. And make sure to configure git [with your name](https://help.github.com/articles/setting-your-username-in-git/) and [with your email address](https://help.github.com/articles/setting-your-commit-email-address-in-git/).
  - Start by [making a fork](https://help.github.com/articles/fork-a-repo/) of the GATE public repository (click the "Fork" button in the upper right corner on the [Gate main page](https://github.com/OpenGATE/Gate/) on GitHub.
  - Note that we use the *develop* branch to collect all the bleeding edge developments and the *master* to track the releases. In the future we may merge these two, and use only *master*, like it's done in most other projects on GitHub. Releases are defined using "tags".
  - Then clone your own fork: *git clone https://github.com/YOUR_USERNAME/Gate.git* to get the code on the computer that you will use to develop and compile Gate.
  - Make a new branch, dedicated to the bugfix or new feature that want to implement in Gate. You can either create the branch first on GitHub and then *git pull* it to your clone, or create it directly in your clone and *git push* it later. Make sure that your branch is based on the *develop* branch. Note that after creating your branch you also need to check it out.
  - With *git branch -l* you can check which branches are available in your clone and which one is currently checked out. With *git checkout \<branchname\>* you can change between branches. Be careful not to do this when you still have uncommitted changes (unless you deliberately want to undo those changes).
  - Now: implement your bugfix or your new feature and *commit* your changes to your new branch. It's usually better to make many small commits than a single big one (though it is of course also desirable that every commit leaves the code in a compilable state). Please provide [concise but informative commit messages](https://gist.github.com/robertpainsi/b632364184e70900af4ab688decf6f53) ! Use *git push* to upload your commits to (your fork on) GitHub. This facilitates developing on multiple machines and also avoids loss of time and effort in the unfortunate event of a hardware failure.
  - If you are working for a longer time on your fix or new feature, like a few days, weeks or even months, then it is important to make sure to [keep your fork in sync with the upstream repository](https://help.github.com/articles/syncing-a-fork/).
  - Once you are convinced that your code is OK, make sure it's all pushed to your fork on GitHub. Then:

中文：
- 查看前沿开发版本
- 通过创建新的[问题](https://github.com/OpenGATE/Gate/issues)来报告错误。 （如果您不完全确定您所报告的内容确实是 Gate 中的错误，那么请首先检查 [gate-users 邮件列表](http://lists.opengatecollaboration.org/mailman/listinfo/gate-users)。）
- 通过更改 source 代码来修复错误或实现新功能，为 Gate 做出贡献：
  - 如果您还没有 GitHub 帐户，请获取一个（免费）帐户。
  - 在您进行开发的计算机上[安装 Git](https://git-scm.com/download/linux)（如果尚未安装）。并确保配置 git [使用您的姓名](https://help.github.com/articles/setting-your-username-in-git/) 和 [使用您的电子邮件地址](https://help.github.com/articles/setting-your-commit-email-address-in-git/)。
  - 首先对GATE公共存储库进行[分叉](https://help.github.com/articles/fork-a-repo/)（点击GitHub上[Gate主页](https://github.com/OpenGATE/Gate/)右上角的“分叉”按钮。
  - 请注意，我们使用 *develop* 分支来收集所有前沿开发，并使用 *master* 来跟踪发布。将来我们可能会合并这两个，并仅使用 *master*，就像在 GitHub 上的大多数其他项目中所做的那样。版本是使用“标签”定义的。
  - 然后克隆您自己的 fork：*git clone https://github.com/YOUR_USERNAME/Gate.git* 以获取计算机上用于开发和编译 Gate 的代码。
  - 创建一个新分支，专门用于要在 Gate 中实现的错误修复或新功能。您可以先在 GitHub 上创建分支，然后将其 *git pull* 到您的克隆，或者直接在您的克隆中创建它，然后 *git push* 它。确保您的分支基于 *develop* 分支。请注意，创建分支后，您还需要对其进行检查。
  - 使用 *git Branch -l* 您可以检查克隆中哪些分支可用以及当前已签出哪些分支。使用 *git checkout \<branchname\>* 您可以在分支之间进行更改。当您仍有未提交的更改时，请小心不要执行此操作（除非您故意想要撤消这些更改）。
  - 现在：实施您的错误修复或新功能，并将您的更改*提交*到您的新分支。通常，进行许多小提交比单个大提交更好（当然，每次提交都使代码处于可编译状态也是可取的）。请提供[简洁但内容丰富的提交消息](https://gist.github.com/robertpainsi/b632364184e70900af4ab688decf6f53)！使用 *git Push* 将您的提交上传到（您的分叉）GitHub。这有利于在多台机器上进行开发，还可以避免不幸发生硬件故障时造成的时间和精力损失。
  - 如果您在修复或新功能上工作的时间较长，例如几天、几周甚至几个月，那么请务必确保[使您的分支与上游存储库保持同步](https://help.github.com/articles/syncing-a-fork/)。
  - 一旦您确信您的代码是OK，请确保将其全部推送到您的分叉上GitHub。然后：
    1)  Create a [pull-request](https://help.github.com/articles/using-pull-requests/) from the branch on your Gate repository to the official Gate repository
    2)  Provide an example that tests your new feature
    3)  If you implemented a new feature, have the associated documentation ready
    4)  Inform these three people from the collaboration (Sebastien Jan, David Sarrut and David Boersma) who will then get in touch with you to integrate your changes in the official repository.
  - For your next bugfix or new feature you do not need to make a new fork, you can use the existing one. But before doing any new work you should make sure to [synchronize](https://help.github.com/articles/syncing-a-fork/) the *develop* branch in your fork with the "upstream" (main) *develop* branch:

中文：
  - 对于下一个错误修复或新功能，您不需要创建新的分叉，您可以使用现有的分叉。但在进行任何新工作之前，您应该确保将分叉中的 *develop* 分支与“上游”（主）*develop* 分支[同步](https://help.github.com/articles/syncing-a-fork/)：
    1)  Check your "remote repositories" with *git remote -v*
    2)  The "origin" repository should be your own fork on GitHub, *https://github.com/YOUR_USERNAME/Gate*.
    3)  The "upstream" repository should be the main Gate one, that is *https://github.com/OpenGATE/Gate*.
    4)  If your clone does not yet have an "upstream", then add it with *git remote add upstream https://github.com/OpenGATE/Gate*.
    5)  Run *git status* to make sure that you checked out the *develop* branch, and *git pull* to make sure that it is in sync with your fork on GitHub and that there no uncommitted edits.
    6)  Then run *git fetch upstream*, followed by *git merge upstream/develop*.
    7)  Now you are ready to create new branches for new bugfixes and features.
- For more detailed references, recipes, and tutorials on git: please check the web. When copypasting commands, remember that in Gate the "develop" branch currently plays the role of the "master" branch. Our "master" branch is used to track the releases. You will not find the latest bleeding edge code on it. We may change this policy in the near future, to be more conforming to the predominant conventions.

中文：
- 有关 git 的更详细的参考、食谱和教程：请查看网络。复制粘贴命令时，请记住，在 Gate 中，“develop”分支当前扮演“master”分支的角色。我们的“master”分支用于跟踪版本。您不会在上面找到最新的前沿代码。我们可能会在不久的将来更改此政策，以更加符合主要惯例。

\<!-- Source include: gatert.rst --\>

> 中文：\<!-- Source 包括：gatert.rst --\>

<a id="gatert-gatert"></a>
## GateRT

**中文：GateRT**

Some examples could be found here : <https://davidsarrut.pages.in2p3.fr/gate-exercices-site/>

> 中文：一些示例可以在这里找到：<https://davidsarrut.pages.in2p3.fr/gate-exercices-site/>

**Disclaimer**: *the tools dedicated to radiation therapy simulations provided in this GATE release are provided "as is" and on an "as available" basis without any representation or endorsement made and without warranty of any kind.*

> 中文：**免责声明**：*本GATE版本中提供的专用于放射治疗模拟的工具是“按原样”并在“可用”的基础上提供的，没有任何陈述或认可，也没有任何形式的保证。*

**Location**: The examples are located in the source code into to the folder : *Gate/examples/example_Radiotherapy/*.

> 中文：**位置**：示例位于文件夹中的source代码中：*Gate/examples/example_Radiotherapy/*。

**Proton therapy examples**:

> 中文：**质子治疗示例**：

- Example 4 : Beam optics simulation in vacuum for a pencil beam + depth-dose profile in water. A root macro is provided to analysis the produced phase space files (PhS-Analysis.C).
- Example 5 : Treatment plan simulation of proton active scanning beam delivery (TPSPencilBeam source). A root macro is provided to analysis the produced phase space files (PhS-Analysis.C).
- Example 6 : Example of proton pencil beam in heterogeneous phantom (water, bones, Lung) with Pencil Beam Scanning source: comparison between dose to water and dose to dose to medium.

中文：
- 示例 4：真空中的光束光学器件simulation，用于笔形光束 + 水中的深度剂量分布。提供根宏来分析生成的相空间文件（PhS-Analysis.C）。
- 示例 5：质子主动扫描束传输的治疗计划simulation（TPSPencilBeamsource）。提供根宏来分析生成的相空间文件（PhS-Analysis.C）。
- 示例 6：使用笔形束扫描source在异质体模（水、骨头、肺）中质子笔形束的示例：水剂量与介质剂量之间的比较。

**Carbon ion therapy examples**:

> 中文：**碳离子疗法示例**：

- Example 1 : Example of Carbon beam in water tank or in patient CT image. Output is a 3D dose distribution map (with associated statistical uncertainty) and map of produced C11.

中文：
- 示例 1：水箱或患者 CT 图像中的碳束示例。输出是 3D 剂量分布图（具有相关的统计不确定性）和生成的 C11 的图。

**Photon/electron therapy examples**:

> 中文：**光子/电子疗法示例**：

- Example 2 : Example of photon beam in patient CT image. Output is a 3D dose distribution map (with associated uncertainty). Two different navigators are tested NestedParameterized and Regionalized, with two number of materials). (This example is similar to the example1 presented on the wiki web site of Gate V6.1)
- Example 3 : Example of photon beam in patient CT image with IMRT irradiation. 100 slices with different MLC positions. (This example is similar to the example2 presented on the wiki web site of Gate V6.1)
- Example 7 : Example to use repeater/mover and both at the same time. (This example is similar to the example5 presented on the wiki web site of Gate V6.1)
- Example 8 : Photon beam from a Linac into a box with water/alu/lung. See Figure4 from \[Jan et al PMB 2011\].
- Example 9 : Electron beam from a Linac into a box with water/alu/lung. See Figure5 from \[Jan et al PMB 2011\].

中文：
- 示例 2：患者 CT 图像中的光子束示例。输出是 3D 剂量分布图（具有相关的不确定性）。两个不同的导航器经过NestedParameterized和区域化测试，使用两种材料）。 （此示例与 Gate V6.1 wiki 网站上提供的 example1 类似）
- 示例 3：使用 IMRT 照射的患者 CT 图像中的光子束示例。 100 个具有不同 MLC 位置的切片。 （此示例与 Gate V6.1 wiki 网站上提供的 example2 类似）
- 示例 7：同时使用中继器/移动器和两者的示例。 （此示例与 Gate V6.1 wiki 网站上提供的 example5 类似）
- 示例 8：光子束从直线加速器射入装有水/铝/肺的盒子。请参见“[Jan et al PMB 2011\]”中的图 4。
- 示例 9：电子束从直线加速器射入装有水/铝/肺的盒子中。请参见“[Jan et al PMB 2011\]”中的图 5。

**Radiography examples**:

> 中文：**射线照相示例**：

- Example 10 : Radiography of a thorax phantom. Outputs are 3D dose distribution maps computed with the classical method and the accelerated (TLE) method.

中文：
- 示例10：胸部模型的射线照相。输出是使用经典方法和加速 (TLE) 方法计算的 3D 剂量分布图。

<!-- Source: general.rst -->

<a id="getting-started-入门"></a>
# Getting started

**中文：入门**

<!-- Source: installation.rst -->

<a id="installation-guide-v9-4-2-安装指南v9-4-2"></a>
# Installation Guide V9.4.2

**中文：安装指南V9.4.2**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="how-to-retrieve-gate-如何检索gate"></a>
## How to retrieve GATE

**中文：如何检索GATE**

There are several ways to get a working GATE installation on your computer depending on your system and your needs.

> 中文：有多种方法可以根据您的系统和需求在您的计算机上安装有效的GATE。

For macOS users, you can install pre-compiled version of GATE (via MacPorts) or you can compile it (`compilation_instructions-label`).

> 中文：对于 macOS 用户，您可以安装预编译版本的GATE（通过MacPorts），也可以编译它（`compilation_instructions-label`）。

For linux users, you can use docker version (no compilation), singularity (from docker, no compilation) or you can compile it.

> 中文：对于linux用户，可以使用docker版本（无需编译）、singularity（来自docker，无需编译）或者可以编译。

For windows, we provide vGATE, an complete virtual machine which runs ubuntu with GATE already installed.

> 中文：对于 Windows，我们提供 vGATE，这是一个完整的虚拟机，可运行已安装 GATE 的 ubuntu。

<a id="without-compilation-无需编译"></a>
## Without compilation

**中文：无需编译**

<a id="installing-with-macports-macos-users-only-使用-macports-安装-仅限-macos-用户"></a>
### Installing with MacPorts (macOS users only)

**中文：使用 MacPorts 安装（仅限 macOS 用户）**

GATE can be installed on Mac OS X by following the previous installation instruction on Linux. An alternative way is to install Gate via MacPorts (<http://www.macports.org/>) with:

> 中文：GATE 可以按照之前在 Linux 上的安装说明安装在 Mac OS X 上。另一种方法是通过 MacPorts (<http://www.macports.org/>) 安装 Gate：

    sudo port install gate

Apart from the <span class="title-ref">Gate</span> command this also installs a standalone app:

> 中文：除了 <span class="title-ref">Gate</span> 命令之外，它还会安装一个独立的应用程序：

    /Applications/MacPorts/Gate.app

(Thanks Mojca Miklavec for this contribution).

> 中文：（感谢 Mojca Miklavec 的贡献）。

<a id="with-docker-使用-docker"></a>
### With Docker

**中文：使用 Docker**

See `docker_gate-label`

> 中文：参见`docker_gate-label`

<a id="via-virtual-machine-通过虚拟机"></a>
### Via virtual machine

**中文：通过虚拟机**

See `vgate-label`

> 中文：参见`vgate-label`

<a id="compiling-gate-macos-unix-and-linux-users-编译gate-macos-unix-和-linux-用户"></a>
## Compiling GATE (macOS, unix and linux users)

**中文：编译GATE（macOS、unix 和 linux 用户）**

See dedicated page : `compilation_instructions-label`

> 中文：请参阅专用页面：`compilation_instructions-label`

<a id="validating-installation-验证安装"></a>
## Validating Installation

**中文：验证安装**

If you are able to run Gate after installation by typing:

> 中文：如果您能够在安装后运行 Gate，请键入：

    Gate

it is an indication that your installation was successful.

> 中文：这表明您的安装成功。

**However, before you do any research, it is highly recommended that you validate your installation.**

> 中文：**但是，在进行任何研究之前，强烈建议您验证安装。**

See `validating_installation-label` for benchmarks and further information.

> 中文：有关基准和更多信息，请参阅`validating_installation-label`。

<a id="other-web-sites-其他网站"></a>
## Other Web Sites

**中文：其他网站**

- G4 Agostinelli S et al 2003 GEANT4 - a simulation toolkit Institute Nucl. Instr. Meth. A506 250-303 GEANT4 website: <http://geant4.web.cern.ch/geant4/>
- CLHEP - A Class Library for High Energy Physics: <http://proj-clhep.web.cern.ch>
- OGL OpenGL Homepage: <http://www.opengl.org>
- DAWN release: <http://geant4.kek.jp/>
- ROOT Brun R, Rademakers F 1997 ROOT - An object oriented data analysis framework Institute Nucl. Instr. Meth. A389 81-86 ROOT website: <http://root.cern.ch>
- libxml website: <http://www.libxml.org>

中文：
- G4 Agostinelli S 等人 2003 GEANT4 - simulation 工具包 Institute Nucl。仪器。方法。 A506 250-303 GEANT4 网站：<http://geant4.web.cern.ch/geant4/>
- CLHEP - 高能物理类库：<http://proj-clhep.web.cern.ch>
- OGLOpenGL主页：<http://www.opengl.org>
- DAWN 发布：<http://geant4.kek.jp/>
- ROOT Brun R, Rademakers F 1997 ROOT - 面向对象的数据分析框架 Institute Nucl。仪器。方法。 A389 81-86 ROOT 网站：<http://root.cern.ch>
- libxml 网站：<http://www.libxml.org>

<!-- Source: compilation_instructions.rst -->

<a id="compiling-gate-v9-4-2-编译gatev9-4-2"></a>
# Compiling GATE V9.4.2

**中文：编译GATEV9.4.2**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

This section describes the installation procedure of GATE. This includes three steps:

> 中文：本节介绍GATE的安装过程。这包括三个步骤：

- Install Geant4
- Install ROOT
- Install GATE

中文：
- 安装Geant4
- 安装ROOT
- 安装GATE

This section starts with a brief overview of the recommended configurations, followed by a short introduction to the installation of Geant4, and then explains the installation of GATE itself on Linux.

> 中文：本节首先简要概述推荐的配置，然后简要介绍Geant4的安装，然后解释GATE本身在Linux上的安装。

It should be highlighted that features depending on external components (libraries or packages) may only be activated if the corresponding component is installed. It is the user's responsibility to check that these components are installed before activating a feature. Except for Geant4, which is closely related to GATE, the user should refer to the Installation Guide of the external components.

> 中文：应该强调的是，依赖于外部组件（库或包）的功能只有在安装了相应的组件后才可能被激活。用户有责任在激活功能之前检查这些组件是否已安装。除与GATE密切相关的Geant4外，用户应参考外部组件的安装指南。

In addition, you should also install any Geant4 helper you wish to use, especially *OpenGL* if required, before installing Geant4 itself. You can either download the source codes and compile the libraries or download precompiled packages which are available for a number of platform-compiler. If you choose to or have to compile the packages, you will need:

> 中文：此外，您还应该在安装Geant4本身之前安装您想要使用的任何Geant4帮助程序，特别是*OpenGL*（如果需要）。您可以下载source代码并编译库，也可以下载可用于许多平台编译器的预编译包。如果您选择或必须编译软件包，您将需要：

- a C++ compiler (new enough to compile code with the C++11 standard)
- the GNU version of *make*
- [CMAKE](https://www.cmake.org) tool (3.3 or newer)

中文：
- C++ 编译器（足够新，可以使用 C++11 标准编译代码）
- *make* 的 GNU 版本
- [CMAKE](https://www.cmake.org) 工具（3.3 或更高版本）

The ROOT data analysis package may also be needed for post-processing or for using the GATE online plotter (enabling the visualization of various simulation parameters and results in real time). ROOT is available for many platforms and a variety of precompiled packages can be found on the [ROOT homepage](http://root.cern.ch/). If your gcc compiler is version 6 or newer, then you should use a recent ROOT 6 release.

> 中文：后处理或使用GATE在线绘图仪（实现各种simulation参数和结果的实时可视化）可能还需要ROOT数据分析包。 ROOT 适用于许多平台，并且可以在 [ROOT 主页](http://root.cern.ch/) 上找到各种预编译包。如果您的 gcc 编译器是版本 6 或更高版本，那么您应该使用最新的 ROOT 6 版本。

The [LMF](http://opengatecollaboration.org/sites/default/files/lmf_v3_0.tar.gz) and [ecat7](http://www.opengatecollaboration.org/ECAT) packages are also provided on the [GATE](http://www.opengatecollaboration.org) website. They offer the possibility to have different output formats for your simulations. Note that this code is very old and not supported by the Gate collaboration, only provided "as is". With newer compilers you may have to do some minor hacking (for ECAT you may need to add compiler flags to select the C90 standard, for instance).

> 中文：[LMF](http://opengatecollaboration.org/sites/default/files/lmf_v3_0.tar.gz) 和 [ecat7](http://www.opengatecollaboration.org/ECAT) 软件包也在 [GATE](http://www.opengatecollaboration.org) 网站上提供。它们为您的模拟提供了不同输出格式的可能性。请注意，此代码非常旧，并且不受 Gate 协作支持，仅“按原样”提供。对于较新的编译器，您可能需要进行一些小的修改（例如，对于ECAT，您可能需要添加编译器标志来选择 C90 标准）。

<a id="direct-dependencies-of-gate-gate的直接依赖"></a>
## Direct dependencies of GATE

**中文：GATE的直接依赖**

For compiling GATE V9.4.2, the required dependencies are

> 中文：为了编译GATEV9.4.2，所需的依赖项是

- Geant4 11.4.0 (available in <http://geant4.web.cern.ch/geant4/support/download.shtml>).
- ROOT (ROOT 6.xx) \# still required

中文：
- Geant4 11.4.0（在 <http://geant4.web.cern.ch/geant4/support/download.shtml> 中提供）。
- ROOT (ROOT 6.xx) \# 仍需

Geant4 needs to be compiled. ROOT is avalaible as binary on some platform (or has to be compiled)

> 中文：Geant4需要编译。 ROOT 在某些平台上可以作为二进制文件使用（或者必须编译）

Optional packages :

> 中文：可选套餐：

    CLHEP 2.3.4.3  # by default the one provided in Geant4 is used
    ITK (version 5.xx or later)
    ECAT
    LMF
    libTorch # see section below

<a id="packages-required-in-order-to-compile-dependencies-and-gate-编译依赖项所需的包和gate"></a>
## Packages required in order to compile dependencies and GATE

**中文：编译依赖项所需的包和GATE**

Compiling software usually requires certain system libraries and compilation tools. Furthermore, GATE and Geant4 have various package requirements which have to be met BEFORE installing or compiling.

> 中文：编译软件通常需要一定的系统库和编译工具。此外，GATE和Geant4有各种软件包要求，安装或编译时必须满足BEFORE。

Please find instructions here : `package_requirements-label`. Adapt instructions to your platform.

> 中文：请在此处查找说明：`package_requirements-label`。根据您的平台调整说明。

<a id="clhep-clhep"></a>
## CLHEP

**中文：CLHEP**

Since the GATE V7.0 release, users can use the CLHEP embedded within each Geant4 distribution. This case, the CMAKE flag GEANT4_USE_SYSTEM_CLHEP, which is OFF by default, must stay OFF.

> 中文：自GATE V7.0 版本以来，用户可以使用每个Geant4 发行版中嵌入的CLHEP。在这种情况下，CMAKE标志GEANT4_USE_SYSTEM_CLHEP（默认为OFF）必须保留OFF。

However, users can use an external CLHEP version (2.3.4.3) by turning flag GEANT4_USE_SYSTEM_CLHEP ON and following the CLHEP installation procedures: <http://proj-clhep.web.cern.ch/proj-clhep>

> 中文：但是，用户可以通过将标志 GEANT4_USE_SYSTEM_CLHEP ON 并遵循CLHEP 安装过程来使用外部CLHEP 版本 (2.3.4.3)： <http://proj-clhep.web.cern.ch/proj-clhep>

<a id="geant4-geant4"></a>
## Geant4

**中文：Geant4**

First, download the Geant sources at this address: <http://geant4.web.cern.ch/>

> 中文：首先，在以下地址下载 Geant sources：<http://geant4.web.cern.ch/>

During the cmake: QT and OPENGL are optional. We recommand to set GEANT4_INSTALL_DATA.

> 中文：在 cmake 期间：QT 和 OPENGL 是可选的。我们建议设置 GEANT4_INSTALL_DATA。

Finally, update your environment variables file with the following command lines:

> 中文：最后，使用以下命令行更新环境变量文件：

- bash or zsh:

中文：
- bash 或 zsh：

  > source /PATH_TO/geant4.11-install/bin/geant4.sh

> 中文：> source /PATH_TO/geant4.11-install/bin/geant4.sh

- \[t\]csh:

中文：
- \[t\]csh:

  > source /PATH_TO/geant4.11-install/bin/geant4.csh

> 中文：> source /PATH_TO/geant4.11-install/bin/geant4.csh

For details, read the official GEANT4 installation procedure.

> 中文：有关详细信息，请阅读官方GEANT4安装过程。

<a id="root-root"></a>
## ROOT

**中文：ROOT**

You can download ROOT at the following address: <https://root.cern.ch/downloading-root>

> 中文：您可以在以下地址下载ROOT：<https://root.cern.ch/downloading-root>

It is recommended to install directly the ROOT binaries. Users have to compile the ROOT sources only if necessary.

> 中文：建议直接安装ROOT二进制文件。仅在必要时用户才必须编译ROOTsources。

Depending on your environment, you need to source ROOT as follow (this final step is summarized in the item 5 of this documentation):

> 中文：根据您的环境，您需要如下sourceROOT（本文档第 5 项中总结了最后一步）：

- bash or zsh:

中文：
- bash 或 zsh：

      source /PATH_TO/root_v6.xx/bin/thisroot.sh

- \[t\]csh:

中文：
- \[t\]csh:

      source /PATH_TO/root_v6.xx/bin/thisroot.csh

<div id="geant4-label">

> 中文：<div id="geant4-label">

<div id="gate-label">

> 中文：<div id="门标签">

libtorch (optional) ---------

> 中文：libtorch（可选）---------

</div>

> 中文：</div>

</div>

> 中文：</div>

The goal is here to make Gate use the torch library, an open source machine learning framework : <https://pytorch.org>

> 中文：我们的目标是让 Gate 使用 torch 库，这是一个开放的 source 机器学习框架：<https://pytorch.org>

Pytorch is usually used via a Python module, but here we need an additional library named 'libtorch' that will be used by Gate during compilation.

> 中文：Pytorch 通常通过 Python 模块使用，但这里我们需要一个名为“libtorch”的附加库，Gate 在编译期间将使用它。

To download 'libtorch', go to <https://pytorch.org> at the section QUICK START LOCALLY, and select PyTorch Build stable, Your OS, Package libtorch, Language C++, your CUDA version if you have CUDA installed on your computer or None if you want to use only your CPU (Note: GATE is currently using only CPU with libtorch). Then download the zip archive. For Linux platform you can choose between Pre-cxx11 ABI or cxx11 ABI versions according to your gcc version. If you cannot compile (or link) Gate with the former version, try the latter version. Finally unziped somewhere on your disk. No compilation required here.

> 中文：要下载“libtorch”，请转至 QUICK START LOCALLY 部分的 <https://pytorch.org>，然后选择 PyTorch 构建稳定版、您的 OS、libtorch 软件包、C++ 语言、您的 CUDA 版本（如果您的计算机上安装了 CUDA）或“无”（如果您只想使用您的 CPU）（注意： GATE 目前仅将 CPU 与 libtorch 一起使用）。然后下载 zip 存档。对于 Linux 平台，您可以根据您的 gcc 版本选择 Pre-cxx11 ABI 或 cxx11 ABI 版本。如果您无法使用前一个版本编译（或链接）Gate，请尝试后一个版本。最后解压缩到磁盘上的某个位置。这里不需要编译。

Then, during the installation of Gate (next section) use the following option to set the path to libtorch :

> 中文：然后，在安装 Gate（下一节）期间，使用以下选项设置 libtorch 的路径：

    GATE_USE_TORCH     ON
    Torch_DIR          /home/YOURNAME/libtorch-1.10.1/share/cmake/Torch

In some configuration, the following path should also be set :

> 中文：在某些配置中，还应该设置以下路径：

    CUDNN_INCLUDE_DIR  /home/YOURNAME/cuda/include
    CUDNN_LIBRARY      /home/YOURNAME/cuda/lib64/libcudnn.so          

We recommend you to use libtorch version 1.10.1 but other version may works. You can download libtorch from (pytorch)\[<https://pytorch.org/get-started/locally>\], select "LibTorch" in the matrix.

> 中文：我们建议您使用 libtorch 版本 1.10.1，但其他版本也可能有效。您可以从 (pytorch)\[<https://pytorch.org/get-started/locally>\] 下载 libtorch，在矩阵中选择“LibTorch”。

<a id="gate-v9-4-2-gatev9-4-2"></a>
## GATE V9.4.2

**中文：GATEV9.4.2**

First, download the GATE sources at this address: <https://github.com/OpenGATE/Gate/archive/v9.4.2.zip> Unzip the downloaded file:

> 中文：首先，在以下地址下载GATEsources：<https://github.com/OpenGATE/Gate/archive/v9.4.2.zip>解压下载的文件：

    unzip Gate-9.4.2.zip

Alternatively, if you are familiar with git, then instead of downloading and extracting the tar file, you can also clone the sources from github and check out the *v9.4.2* release tag.

> 中文：或者，如果您熟悉 git，那么您也可以从 github 克隆 sources 并查看 *v9.4.2* 发布标签，而不是下载并解压 tar 文件。

> git clone <https://github.com/OpenGATE/Gate.git> Gate cd Gate git checkout v9.4.2

> git clone <https://github.com/OpenGATE/Gate.git> Gate cd Gate git checkout v9.4.2

Create two directories to build and install GATE:

> 中文：创建两个目录来构建和安装GATE：

    mkdir gate-build
    mkdir gate-install

Move into the GATE build directory:

> 中文：进入GATE构建目录：

    cd gate-build

Run ccmake as follows:

> 中文：运行 ccmake 如下：

    ccmake ../Gate-9.4.2

You need to change the *CMAKE_INSTALL_PREFIX*, it should be set to the install directory (defined above). The default given by CMake is */usr/local*; if you have root/sudo permissions on your machine then it's possible to install Gate there, but it's not recommended, especially if you need to work with more than one version of Gate (for instance, if you want to do development on Gate, or if you want to verify that a new release is compatible with the old release that you have been using). You should get something like this (the screen shot is taken from the 8.0 release, the only difference is the version number):

> 中文：您需要更改*CMAKE_INSTALL_PREFIX*，它应该设置为安装目录（上面定义）。 CMake给出的默认值是*/usr/local*；如果您的计算机上有 root/sudo 权限，则可以在那里安装 Gate，但不建议这样做，特别是如果您需要使用多个版本的 Gate（例如，如果您想在 Gate 上进行开发，或者如果您想验证新版本是否与您一直使用的旧版本兼容）。你应该得到这样的结果（屏幕截图取自 8.0 版本，唯一的区别是版本号）：

![Figure 2: CMakeGATE8.0](../figures/CMakeGATE8.0.png)

Warning Information about following environment variables:

> 中文：有关以下环境变量的警告信息：

    BUILD_TESTING                      OFF: by default, set to ON if you want to perform build testing
    GATE_USE_ECAT7                     OFF: by default, set to ON if you want to use this library
    GATE_USE_ITK                       OFF: by default, set to ON if you want to access DICOM reader and thermal therapy capabilities
    GATE_USE_LMF                       OFF: by default, set to ON if you want to use this library
    GATE_USE_OPTICAL                   OFF: by default, set to ON if you want to perform simulation for optical imaging applications
    GATE_USE_RTK                       OFF: by default, set to ON if you want to use this toolkit
    GATE_USE_DAVIS                     OFF: by default, set to ON if you want to use the Davis LUT model
    GEANT4_USE_SYSTEM_CLHEP            OFF: by default, set to ON if you want to use an external CLHEP version

As it was the case for Geant4, press 'c' to configure (you may need to do this multiple times) and then 'g' to generate the compilation environment.

> 中文：与Geant4的情况一样，按“c”进行配置（您可能需要多次执行此操作），然后按“g”生成编译环境。

Finally:

> 中文：最后：

    make -jN (N is the number of processor(s) in your PC)
    make install

Finally, update your environment variables file with the following command lines: (this part is summarized in the item 5 of this document)

> 中文：最后，使用以下命令行更新您的环境变量文件：（这部分内容在本文档的第 5 项中进行了总结）

- bash or zsh:

中文：
- bash 或 zsh：

  > export PATH=/PATH_TO/gate-install/bin:\$PATH

> 中文：> 导出PATH=/PATH_TO/gate-install/bin:\$PATH

- \[t\]csh

中文：
- \[t\]csh

  > setenv PATH /PATH_TO/gate-install/bin:\${PATH}

> 中文：> setenv PATH /PATH_TO/gate-install/bin:\${PATH}

<a id="environment-configuration-and-starting-gate-环境配置及启动gate"></a>
## Environment configuration and starting GATE

**中文：环境配置及启动GATE**

We highly recommended to create a *gate_env.sh* (or *gate_env.csh* if you are a \[t\]csh user) file to set up all environment variables which are mandatory to perform a full GATE simulation, and save this file in the bin directory of your Gate installation. (In future releases of Gate we hope to provide such an environment setup file automatically.)

> 中文：我们强烈建议创建 *gate_env.sh*（或 *gate_env.csh*，如果您是 \[t\]csh 用户）文件来设置执行完整GATEsimulation所必需的所有环境变量，并将该文件保存在 Gate 安装的 bin 目录中。 （在 Gate 的未来版本中，我们希望自动提供这样的环境设置文件。）

This file should be defined as follows:

> 中文：该文件应定义如下：

- bash or zsh:

中文：
- bash 或 zsh：

      source /PATH_TO/root_v6.XX/bin/thisroot.sh
      source /PATH_TO/geant4.11-install/bin/geant4.sh
      export PATH=$PATH:/PATH_TO/gate-install/bin
      # the following lines only if you are using an external CLHEP library (and similar for ITK, if you enabled it):
      export PATH=$PATH:/PATH_TO/2.3.4.3/CLHEP/bin
      export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/PATH_TO/2.3.4.3/CLHEP/lib

- csh or tcsh:

中文：
- csh 或 tcsh：

      source /PATH_TO/root_v6.XX/bin/thisroot.csh
      source /PATH_TO/geant4.11-install/bin/geant4.csh
      setenv PATH ${PATH}:$/PATH_TO/gate-install/bin
      # the following lines only if you are using an external CLHEP library (and similar for ITK, if you enabled it):
      setenv PATH ${PATH}:/PATH_TO/2.3.4.3/CLHEP/bin
      setenv LD_LIBRARY_PATH ${LD_LIBRARY_PATH}:/PATH_TO/2.3.4.3/CLHEP/lib

Save this file in */PATH_TO/gate_v9.4.2-install/bin*. Finally, before to start a GATE session:

> 中文：将此文件保存在 */PATH_TO/gate_v9.4.2-install/bin* 中。最后，在开始 GATE 会话之前：

    source /PATH_TO/gate-install/bin/gate_env.sh

In order to save typing, you may want to define an alias for that: include the following line in your *\$HOME/.bashrc* or *\$HOME/.bash_aliases* file:

> 中文：为了节省输入，您可能需要为其定义一个别名：在 *\$HOME/.bashrc* 或 *\$HOME/.bash_aliases* 文件中包含以下行：

    alias gate92='source /PATH_TO/gate-install/bin/gate_env.sh'

(For csh and tcsh the syntax is different but the idea is the same.)

> 中文：（对于 csh 和 tcsh，语法不同，但思想是相同的。）

With your shell environment properly set up, you should be able to run Gate. To try it out, just start it without any arguments:

> 中文：正确设置 shell 环境后，您应该能够运行 Gate。要尝试一下，只需启动它而不带任何参数：

    Gate

**!** If you are using the Qt interface on non-English locales then you must force Qt to use a locale with a dot for the decimal separator:

> 中文：**!** 如果您在非英语语言环境中使用 Qt 界面，则必须强制 Qt 使用带有点作为小数分隔符的语言环境：

    LC_NUMERIC=C Gate --qt

<a id="itk-itk"></a>
## ITK

**中文：ITK**

See: <https://itk.org> and follow the instructions.

> 中文：请参阅：<https://itk.org> 并按照说明进行操作。

Here are some additional cmake options:

> 中文：以下是一些额外的 cmake 选项：

    ccmake -DITK_USE_REVIEW=ON ..

You will obtain the following screen and you need to configure the different options as follows:

> 中文：您将看到以下屏幕，您需要配置不同的选项，如下所示：

    BUILD_EXAMPLES                   OFF
    BUILD_TESTING                    OFF
    ITKV3_COMPATIBILITY              OFF
    ITK_BUILD_DEFAULT_MODULES        ON
    ITK_WRAP_PYTHON                  OFF

<a id="ecat7-ecat7"></a>
## ECAT7

**中文：ECAT7**

First, create and enter an ecat7 sub-directory:

> 中文：首先，创建并进入ecat7子目录：

    mkdir /PATH_TO/ecat7
    cd /PATH_TO/ecat7

Download the ECAT library sources at this address:

> 中文：在此地址下载ECAT库sources：

<http://www.opengatecollaboration.org/ECAT>

> 中文：<http://www.opengatecollaboration.org/ECAT>

Unzip and untar the downloaded file:

> 中文：解压缩并解压下载的文件：

    tar -xzf ecat.tar.gz

**WARNING:** if you want to use ECAT7 output module, don't forget to set CMake option GATE_USE_ECAT7 to ON and to provide the path to ECAT7 source directory (i.e /PATH_TO/ecat7)

> 中文：**WARNING:** 如果您想使用ECAT7输出模块，请不要忘记将CMake选项GATE_USE_ECAT7设置为ON并提供ECAT7source目录的路径(i.e/PATH_TO/ecat7)

Copy the right Makefile.\<os\> to Makefile. If Makefile exists this step is not necessary:

> 中文：将正确的 Makefile.\<os\> 复制到 Makefile。如果 Makefile 存在，则不需要此步骤：

    cp Makefile.unix Makefile

Compile:

> 中文：编译：

    make

This will build the library

> 中文：这将构建库

Go to the utils directory Copy the right Makefile.\<os\> to Makefile if Makefile exists this step is not necessary:

> 中文：转到 utils 目录 将正确的 Makefile.\<os\> 复制到 Makefile 如果 Makefile 存在则不需要此步骤：

    cp Makefile.unix Makefile

Compile (do not use make -j4 !!!):

> 中文：编译（不要使用 make -j4！！！）：

    make

This will create some utility programs

> 中文：这将创建一些实用程序

After compilation, create the following folder: include/:

> 中文：编译完成后，创建以下文件夹：include/：

    mkdir /PATH_TO/ecat7/include

In this folder copy all \*.h files:

> 中文：在此文件夹中复制所有 \*.h 文件：

    cp *.h /PATH_TO/ecat7/include

Check that the file libecat.a is in lib/. If it isn't copy it there:

> 中文：检查文件libecat.a是否位于lib/中。如果没有将其复制到那里：

    mkdir lib
    cp libecat.a lib/

<a id="lmf-3-lmf3"></a>
## LMF 3

**中文：LMF3**

(Disclaimer: the LMF code and build instructions are provided "as is", we do not give an warranty of it's correctness or usefulness for any purpose, and do not officially support LMF.)

> 中文：（免责声明：LMF代码和构建指令“按原样”提供，我们不保证其正确性或用于任何目的的有用性，并且不正式支持LMF。）

Enter the source directory:

> 中文：进入source目录：

    /PATH_TO/lmf_3_0

Configure lmf

> 中文：配置LMF

> ./configure

> ./配置

Make sure that you have ROOT in your environment. If this is not the case yet, then run *source /PATH/TO/ROOT/bin/thisroot.sh* (change the "path to root" according to your local ROOT installation). Then edit the *makefile* to inform the modern compiler on your machine that the code is antique:

> 中文：确保您的环境中有ROOT。如果还不是这种情况，请运行 *source /PATH/TO/ROOT/bin/thisroot.sh* （根据本地ROOT安装更改“根目录路径”）。然后编辑 *makefile* 以通知您机器上的现代编译器该代码是古董：

    obj/%.o : src/%.c
            gcc $(CFLAGS) -std=c99 -c -o $@ $<

    obj/outputRootMgr.o : src/outputRootMgr.cc
            gcc $(CFLAGS) $(ROOTCFLAGS) -std=c++98 -c -o $@ $<

    obj/%.o : src/%.cc
            gcc $(CFLAGS) -std=c++98 -c -o $@ $<

(And be careful, it's important that the whitespace in front of each *gcc* is a TAB; if you use normal spaces then it won't work!)

> 中文：（并且要小心，重要的是每个 *gcc* 前面的空格是 TAB；如果您使用普通空格，那么它将不起作用！）

Compile (do not use make -j4 !!!):

> 中文：编译（不要使用 make -j4！！！）：

    make clean
    make

If it does not exist, after compilation create the following folder: includes:

> 中文：如果不存在，编译后创建以下文件夹：includes：

    mkdir /PATH_TO/lmf_3_0/includes

In this folder copy all \*.h files, if they aren't in there already:

> 中文：在此文件夹中复制所有 \*.h 文件（如果它们尚不存在）：

    cp *.h /PATH_TO/lmf_3_0/includes

Check that the file libLMF.a is in lib/ If it isn't copy it there

> 中文：检查文件libLMF.a是否在lib/中，如果没有则将其复制到那里

<a id="installation-of-cluster-tools-集群工具安装"></a>
## Installation of cluster tools

**中文：集群工具安装**

<a id="jobsplitter-工作分配者"></a>
### jobsplitter

**中文：工作分配者**

Go to /PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter:

> 中文：转到/PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter：

    cd /PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter

Make sure ROOT and Geant4 environment variables are set:

> 中文：确保设置了ROOT和Geant4环境变量：

    source /PATH_TO/root_v6.XX/bin/thisroot.sh
    source /PATH_TO/geant4.11-install/bin/geant4.sh

Compile:

> 中文：编译：

    make

Copy the gjs executable file to the correct place:

> 中文：将gjs可执行文件复制到正确的位置：

    cp /PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter/gjs /PATH_TO/gate_v9.4.2-install/bin

<a id="filemerger-文件合并"></a>
### filemerger

**中文：文件合并**

Go to /PATH_TO/gate_v9.4.2/cluster_tools/filemerger Make sure ROOT and Geant4 environment variables are set:

> 中文：转到 /PATH_TO/gate_v9.4.2/cluster_tools/filemerger 确保设置了ROOT和Geant4环境变量：

    source /PATH_TO/root_v6.XX/bin/thisroot.sh
    source /PATH_TO/geant4.11-install/bin/geant4.sh

Compile:

> 中文：编译：

    make

Copy the gjs executable file to the correct place:

> 中文：将gjs可执行文件复制到正确的位置：

    cp /PATH_TO/gate_v9.4.2/cluster_tools/filemerger/gjm /PATH_TO/gate_v9.4.2-install/bin

<!-- Source: validating_installation.rst -->

<a id="validating-installation-验证安装-2"></a>
# Validating Installation

**中文：验证安装**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="benchmarks-tests-基准测试"></a>
## Benchmarks tests

**中文：基准测试**

**Warning: benchmark tests are only provided for Gate compiled with Geant 10.3 distribution**

> 中文：**警告：仅针对使用 Geant 10.3 发行版编译的 Gate 提供基准测试**

In order to ensure regular updates of the revised Gate software modules to be developed and ensure a faster public release, we have included in Gate V8.0 a new benchmarking system. It provides 3 benchmark tests dedicated to radiation therapy applications and 4 to imaging applications.

> 中文：为了确保要开发的修订版 Gate 软件模块的定期更新并确保更快的公开发布，我们在 Gate V8.0 中包含了一个新的基准测试系统。它提供 3 个专门针对放射治疗应用的基准测试和 4 个专门针对成像应用的基准测试。

<a id="radiation-therapy-applications-benchmark-tests-放射治疗应用基准测试"></a>
### Radiation therapy applications benchmark tests

**中文：放射治疗应用基准测试**

All these tests are located in benchmarks/benchRT folder.

> 中文：所有这些测试都位于 benchmarks/benchRT 文件夹中。

They all consists of a water box through which a gamma (*gamma.mac*), a proton (*proton.mac*), and a carbon (*carbon.mac*) beam is launched.

> 中文：它们均由一个水箱组成，通过该水箱发射伽马 (*gamma.mac*)、质子 (*proton.mac*) 和碳 (*carbon.mac*) 束。

They all have a less than 10-seconde duration.

> 中文：它们的持续时间都不到 10 秒。

![Figure 1: BenchRT6](../figures/BenchRT6.png)

<a id="imaging-applications-benchmark-tests-成像应用基准测试"></a>
### Imaging applications benchmark tests

**中文：成像应用基准测试**

All these tests are located in benchmarks/benchImaging folder.

> 中文：所有这些测试都位于 benchmarks/benchImaging 文件夹中。

The **optical** test mimics a bioluminescence experiment using optical photon as source distribution (*optical.mac*)

> 中文：**光学**测试使用光学光子作为source分布（*optical.mac*）模拟生物发光实验

![Figure 2: BenchImaging9](../figures/BenchImaging9.png)

The **CT** test consists of a CTScanner system together with an X-ray source distribution defined using a histogram (*ct.mac*)

> 中文：**CT** 测试由 CTScanner 系统和使用直方图定义的 X 射线source 分布组成 (*ct.mac*)

![Figure 3: BenchImaging10](../figures/BenchImaging10.png)

The **SPECT** test consists of a SPECTHead system in orbiting movement together with a 140 keV-gamma ray source distribution (*spect.mac*)

> 中文：**SPECT**测试由轨道运动的SPECTHead系统和140 keV伽马射线source分布组成（*spect.mac*）

![Figure 4: BenchImaging11](../figures/BenchImaging11.png)

The **PET** test consists of a ECAT system together with a voxelized phantom of human brain and a source distribution of 18-F (*pet.mac*)

> 中文：**PET** 测试由 ECAT 系统以及人脑体素化模型和 source 18-F 分布 (*pet.mac*) 组成

![Figure 5: BenchImaging12](../figures/BenchImaging12.png)

They all have a less than 1-minute duration.

> 中文：它们的持续时间都不到 1 分钟。

<a id="how-to-run-tests-如何运行测试"></a>
### How to run tests

**中文：如何运行测试**

All benchmark tests can be run with 3 different methods:

> 中文：所有基准测试都可以使用 3 种不同的方法运行：

1\) **Automatically**, every night in the dashboard See: <http://my.cdash.org/index.php?project=GATE>

> 中文：1\) **自动**，每天晚上在仪表板中查看：<http://my.cdash.org/index.php?project=GATE>

2)  **Manually**, by executing *make test* after completing the build process

> 中文：2) **手动**，完成构建过程后执行*make test*

Be careful, it requires some prior adjustments in CMake configuration

> 中文：请小心，它需要事先对 CMake 配置进行一些调整

![Figure 6: RunBenchmarks](../figures/RunBenchmarks.png)

After *make* and *make install*, you just have to type *make test* to automatically run all the tests

> 中文：在 *make* 和 *make install* 之后，您只需键入 *make test* 即可自动运行所有测试

At the end of make test process, you should see:

> 中文：在 make test 过程结束时，您应该看到：

    Running tests...
    Test project /PATH_TO/gate_v8.0-build
        Start 1: benchRT_gamma
    1/7 Test #1: benchRT_gamma ....................   Passed   15.04 sec
        Start 2: benchRT_proton
    2/7 Test #2: benchRT_proton ...................   Passed    1.55 sec
        Start 3: benchRT_carbon
    3/7 Test #3: benchRT_carbon ...................   Passed    6.11 sec
        Start 4: benchImaging_ct
    4/7 Test #4: benchImaging_ct ..................   Passed   37.71 sec
        Start 5: benchImaging_optical
    5/7 Test #5: benchImaging_optical .............   Passed    4.09 sec
        Start 6: benchImaging_spect
    6/7 Test #6: benchImaging_spect ...............   Passed   27.70 sec
        Start 7: benchImaging_pet
    7/7 Test #7: benchImaging_pet .................   Passed   14.18 sec
    100% tests passed, 0 tests failed out of 7
    Total Test time (real) = 106.38 sec

3\) **Manually**, by running the same shell script for each test In /PATH_TO/benchmarks folder, type:

> 中文：3\) **手动**，通过为每个测试运行相同的 shell 脚本在 /PATH_TO/benchmarks 文件夹中，键入：

    ./gate_run_test.sh <folder>  <testname>

For instance:

> 中文：例如：

    ./gate_run_test.sh benchRT gamma

This script will do the following:

> 中文：该脚本将执行以下操作：

- Sanity checks
- Execute Gate, generate a log
- Get reference results (downloaded by CMake)
- Perform some diff commands
- Return result (success/failure)

中文：
- 健全性检查
- 执行Gate，生成日志
- 获取参考结果（由CMake下载）
- 执行一些 diff 命令
- 返回结果（成功/失败）

This script needs data and macro files (in /data and /mac folders, respectively) + parameters : *testname.txt*

> 中文：该脚本需要数据和宏文件（分别位于 /data 和 /mac 文件夹中）+参数：*testname.txt*

- Contains the list of files to be compared
- Tools to perfom the comparisons: *diff*, *diff_stat*, *diff_dose* ...

中文：
- 包含要比较的文件列表
- 执行比较的工具：*diff*、*diff_stat*、*diff_dose* ...

If everything went well, you should see at the end of each test:

> 中文：如果一切顺利，您应该在每次测试结束时看到：

    -----------------------
    exit_status_final is:
    0
    -----------------------
    (Gate output in gate_simulation_log.txt)

<!-- Source: enabling_lut_davis_model.rst -->

<a id="enabling-lut-davis-model-启用lut戴维斯模型"></a>
# Enabling LUT Davis Model

**中文：启用LUT戴维斯模型**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="manually-modifying-geant4-手动修改geant4"></a>
## Manually Modifying Geant4

**中文：手动修改Geant4**

(Necessary before Geant4 release Summer 2017)

> 中文：（在 2017 年夏季 Geant4 发布之前必需）

In order to use the Davis LUT model Geant4 has to be extended. This documentation provides detailed step-by-step compiling instructions.

> 中文：为了使用 Davis LUT 模型，Geant4 必须被扩展。本文档提供了详细的分步编译说明。

1)  Follow compiling instructions here: `geant4-label` stop before running ccmake, proceed with step 2.

> 中文：1) 按照此处的编译说明进行操作：`geant4-label` 在运行 ccmake 之前停止，继续执行步骤 2。

2)  Get the modified code and Look-up-Tables: 5 [Geant4 classes](https://github.com/OpenGATE/GateContrib/tree/master/misc/ModifiedG4Classes) to be replaced in Geant4 10.2 or 10.3, respectively and 18 [LUTs](https://midas3.kitware.com/midas/download/item/321835/Davis_LUTs.tar.gz) provided as a tar.gz archive

> 中文：2) 获取修改后的代码和查找表：分别在 Geant4 10.2 或 10.3 中替换的 5 个 [Geant4 类](https://github.com/OpenGATE/GateContrib/tree/master/misc/ModifiedG4Classes) 和作为 tar.gz 存档提供的 18 [LUTs](https://midas3.kitware.com/midas/download/item/321835/Davis_LUTs.tar.gz)

3)  Replace header files in your local Geant4 directory  

> 中文：3) 替换本地Geant4目录中的头文件
    - Go to /PATH_TO_yourGEANT4Directory/source/materials/include  
      - Replace the "G4SurfaceProperty.hh" file with the provided file
      - Replace the "G4OpticalSurface.hh" file with the provided file

    - Go to /PATH_TO_yourGEANT4Directory/source/materials/src  
      - Replace the "G4OpticalSurface.cc" file with the provided file

    - Go to /PATH_TO_yourGEANT4Directory/source/processes/optical/include  
      - Replace the "G4OpBoundaryProcess.hh" file with the provided file

    - Go to /PATH_TO_yourGEANT4Directory/source/processes/optical/src  
      - Replace the "G4OpBoundaryProcess.cc" file with the provided file

4)  Open "G4OpticalSurface.hh" in /PATH_TO_yourGEANT4Directory/source/materials/include  

> 中文：4) 打开 /PATH_TO_yourGEANT4Directory/source/materials/include 中的“G4OpticalSurface.hh”
    - In line 270 set the path of the Davis_LUTs-folder that was downloaded in step 2
    - *G4String PathToLUT="/home/…/Davis_LUTs";*

5)  Go on with ccmake process in of step 1. and finish as documented.

> 中文：5) 继续步骤 1 中的 ccmake 过程并按照记录完成。

6)  To enable modifications of Geant4 in GATE: Follow compiling instructions: `gate-label`

> 中文：6) 要启用GATE中的Geant4的修改：遵循编译指令：`gate-label`

7)  In the ccmake process set CMake options GATE_USE_OPTICAL and GATE_USE_DAVIS to ON. (Run provided example to validate installation for LUT Davis model and compare to provided output file.)

> 中文：7) 在 ccmake 进程中，将CMake选项GATE_USE_OPTICAL和GATE_USE_DAVIS设置为ON。 （运行提供的示例来验证 LUT Davis 模型的安装，并与提供的输出文件进行比较。）

<!-- Source: tutoriels.rst -->

<a id="tutoriels-教程"></a>
# Tutoriels

**中文：教程**

The tutorials have been developed and administrated by Dr Benjamin Auer, Clinical Nuclear Medicine Physicist at the Brigham and Women's Hospital (Contact: \<bauer@bwh.harvard.edu\>). Dr. Sophia Pells, Post-Doctoral Associate at the University of Massachusetts Chan Medical School, and Dr. Emilie Roncali, Associate Professor at the University of California Davis, are associate editors of the tutorials.

> 中文：这些教程由布莱根妇女医院临床核医学物理学家 Benjamin Auer 博士开发和管理（联系人：\<bauer@bwh.harvard.edu\>）。马萨诸塞大学陈医学院博士后研究员 Sophia Pells 博士和加州大学戴维斯分校副教授 Emilie Roncali 博士是本教程的副主编。

Several tutorials were created for \[GATE\](<http://www.opengatecollaboration.org>) (SPECT/PET Imaging and Internal Dosimetry) and \[CASToR\](<https://castor-project.org>) (SPECT Reconstruction) and are available on GitHub.

> 中文：为 \[GATE\](<http://www.opengatecollaboration.org>) (SPECT/PET 成像和内部剂量测定) 和 \[CASToR\](<https://castor-project.org>) (SPECT 重建) 创建了多个教程，可在 GitHub 上获取。

GATE and CASToR macros and step-by-step guidance can be accessed via the links below. We also offer a digital phantom library for quality control and realistic clinical studies. The digital phantoms described and distributed free-of-charge can be incorporated in GATE for emulating nuclear medicine acquisition. We provide Defrise, Derenzo, and Jaszczak phantoms used in quality control procedures. Additionally, we provide digital phantoms emulating clinical \<sup\>177\</sup\>Lu-DOTATATE, brain perfusion, dopamine transporter, and glioblastoma radiotracer distribution.

> 中文：GATE 和 CASToR 宏和分步指南可通过以下链接访问。我们还提供用于质量控制和现实临床研究的数字模型库。所描述和免费分发的数字模型可以合并到GATE中以模拟核医学采集。我们提供用于质量控制程序的 Defrise、Derenzo 和 Jaszczak 体模。此外，我们还提供模拟临床 \<sup\>177\</sup\>Lu-DOTATATE、脑灌注、多巴胺转运蛋白和胶质母细胞瘤放射性示踪剂分布的数字模型。

The open-source mesh50_XCAT phantom based on the 4D extended cardiac-torso digital anthropomorphic (\[XCAT\](<https://otc.duke.edu/industry-investors/available-technologies/xcat/>)) human phantom can be downloaded \[here\](<https://github.com/BenAuer2021/Mesh-based-Human-Phantom-for-Simulation/edit/main/README.md>). We provide digital activity phantoms emulating clinical skeletal, thyroid, brain DaT, and brain perfusion radiotracer distribution. Additionally, we provide a tutorial on GATE data analysis via ROOT and Python, along with sample codes.

> 中文：基于 4D 扩展心脏躯干数字拟人 (\[XCAT\](<https://otc.duke.edu/industry-investors/available-technologies/xcat/>)) 人体模型的开放式source mesh50_XCAT 模型可在\[此处\](<https://github.com/BenAuer2021/Mesh-based-Human-Phantom-for-Simulation/edit/main/README.md>)下载。我们提供模拟临床骨骼、甲状腺、大脑DaT和脑灌注放射性示踪剂分布的数字活动模型。此外，我们还提供了通过 ROOT 和 Python 进行 GATE 数据分析的教程以及示例代码。

Tutorials cover the following aspects, - Build and run realistic simulations using open-source phantoms and software (GATE). - Analyze the simulated data with open-source software (ROOT and Python). - Reconstruct the simulated data with open-source software (CASToR). - Download and Use the benchmark examples emulating clinical acquisition.

> 中文：教程涵盖以下方面， - 使用开放source模型和软件（GATE）构建和运行真实模拟。 - 使用开放source软件（ROOT和Python）分析模拟数据。 - 使用开放source软件（CASToR）重建模拟数据。 - 下载并使用模拟临床采集的基准示例。

Links to the Tutorials, - Presentation of the tutorial content à <https://github.com/BenAuer2021/SNMMI_2023_Session>

> 中文：教程链接，- 教程内容的演示 à <https://github.com/BenAuer2021/SNMMI_2023_Session>

- Digital Phantom Library à <https://github.com/BenAuer2021/Phantoms-For-Nuclear-Medicine-Imaging-Simulation>
- Realistic mesh-based version of the XCAT phantom à <https://github.com/BenAuer2021/Mesh-based-Human-Phantom-for-Simulation>
- GATE Simulation Examples for SPECT Imaging à <https://github.com/BenAuer2021/Simulation-Of-Nuclear-Medicine-Imaging-Systems-Scintigraphy-SPECT>
- GATE Simulation Example for Internal Dosimetry à <https://github.com/BenAuer2021/Simulation-Of-Nuclear-Medicine-Imaging-Systems-For-Internal-Dosimetry>
- GATE Simulation Example for PET Imaging à <https://github.com/BenAuer2021/Simulation-And-Reconstruction-Of-Nuclear-Medicine-Imaging-Systems-PET>
- CASToR Reconstruction Examples of GATE SPECT Simulation à <https://github.com/BenAuer2021/Reconstruction-Of-Simulated-Nuclear-Medicine-Acquisition-Scintigraphy-SPECT>
- Tools and Codes to Analyze GATE Simulation à <https://github.com/BenAuer2021/Tools-To-Analyze-Simulation-Output>

中文：
- 数字模型库 à <https://github.com/BenAuer2021/Phantoms-For-Nuclear-Medicine-Imaging-Simulation>
- XCAT 模型的基于网格的真实版本 à <https://github.com/BenAuer2021/Mesh-based-Human-Phantom-for-Simulation>
- GATE Simulation SPECT 成像示例 à <https://github.com/BenAuer2021/Simulation-Of-Nuclear-Medicine-Imaging-Systems-Scintigraphy-SPECT>
- GATE Simulation 内部剂量测定示例 à <https://github.com/BenAuer2021/Simulation-Of-Nuclear-Medicine-Imaging-Systems-For-Internal-Dosimetry>
- GATE Simulation PET 成像示例 à <https://github.com/BenAuer2021/Simulation-And-Reconstruction-Of-Nuclear-Medicine-Imaging-Systems-PET>
- CASToR GATE SPECT Simulation à <https://github.com/BenAuer2021/Reconstruction-Of-Simulated-Nuclear-Medicine-Acquisition-Scintigraphy-SPECT> 的重构示例
- 分析工具和代码 GATE Simulation à <https://github.com/BenAuer2021/Tools-To-Analyze-Simulation-Output>

Courtesy of Auer Benjamin and Pells Sophia.

> 中文：由奥尔·本杰明和佩尔斯·索菲亚提供。

<!-- Source: general_concept.rst -->

<a id="general-concept-一般概念"></a>
# General concept

**中文：一般概念**

<!-- Source: getting_started.rst -->

<a id="getting-started-入门-2"></a>
# Getting Started

**中文：入门**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

This section is an overview of the main steps one must go through to perform a simulation using Gate. It is presented in the form of a simple example that the user is encouraged to try out, while reading this section. A more detailed description of the different steps is given in the following sections of this user's guide. The use of Gate does not require any C++ programming, thanks to a dedicated scripting mechanism that extends the native command interpreter of Geant4. This interface allows the user to run Gate programs using command scripts only. The goal of this first section is to give a brief description of the user interface and to provide understanding of the basic principles of Gate by going through the different steps of a simulation.

> 中文：本节概述了使用 Gate 执行 simulation 时必须执行的主要步骤。它以简单示例的形式呈现，鼓励用户在阅读本节时尝试一下。本用户指南的以下部分给出了不同步骤的更详细说明。 Gate 的使用不需要任何 C++ 编程，这要归功于扩展Geant4本机命令解释器的专用脚本机制。该接口允许用户仅使用命令脚本来运行 Gate 程序。第一部分的目标是简要描述用户界面，并通过完成 simulation 的不同步骤来理解 Gate 的基本原理。

<a id="simulation-architecture-for-imaging-applications-simulation-成像应用架构"></a>
## Simulation architecture for imaging applications

**中文：Simulation 成像应用架构**

In each simulation, the user has to:

> 中文：在每个simulation中，用户必须：

1.  define the scanner geometry

2.  define the phantom geometry

3.  set up the physics processes

4.  initialize the simulation:

中文：
1. 定义扫描仪几何形状

2. 定义幻影几何体

3. 设置物理过程

4. 初始化simulation：

        /gate/run/initialize

5.  set up the detector model

6.  define the source(s)

7.  specify the data output format

8.  start the acquisition

中文：
5. 设置探测器模型

6. 定义 source(s)

7. 指定数据输出格式

8. 开始收购

Steps 1) to 4) concern the initialization of the simulation. Following the initialization, the geometry can no longer be changed.

> 中文：步骤 1) 到 4) 涉及simulation的初始化。初始化后，几何形状将无法再更改。

<a id="simulation-architecture-for-dosimetry-and-radiotherapy-applications-simulation-剂量测定和放射治疗应用架构"></a>
## Simulation architecture for dosimetry and radiotherapy applications

**中文：Simulation 剂量测定和放射治疗应用架构**

In each simulation, the user has to:

> 中文：在每个simulation中，用户必须：

1.  define the beam geometry

2.  define the phantom geometry

3.  specify the output (actor concept for dose map etc...)

4.  set up the physics processes

5.  initialize the simulation:

中文：
1. 定义梁几何形状

2. 定义幻影几何体

3. 指定输出（actor剂量图等概念...）

4. 设置物理过程

5. 初始化simulation：

        /gate/run/initialize

6.  define the source(s)

7.  start the simulation with the following command lines:

中文：
6. 定义 source(s)

7. 使用以下命令行启动simulation：

        /gate/application/setTotalNumberOfPrimaries [particle_number]
        /gate/application/start

<a id="the-user-interface-a-macro-language-用户界面-宏语言"></a>
## The user interface: a macro language

**中文：用户界面：宏语言**

Gate, just as GEANT4, is a program in which the user interface is based on scripts. To perform actions, the user must either enter commands in interactive mode, or build up macro files containing an ordered collection of commands.

> 中文：Gate，就像GEANT4一样，是一个用户界面基于脚本的程序。要执行操作，用户必须在交互模式下输入命令，或者构建包含有序命令集合的宏文件。

Each command performs a particular function, and may require one or more parameters. The Gate commands are organized following a tree structure, with respect to the function they represent. For example, all geometry-control commands start with *geometry*, and they will all be found under the *geometry* branch of the tree structure.

> 中文：每个命令执行特定的功能，并且可能需要一个或多个参数。门命令按照其代表的功能按照树结构进行组织。例如，所有几何控制命令都以*geometry* 开头，并且它们都可以在树结构的*geometry* 分支下找到。

When Gate is run, the **Idle\>** prompt appears. At this stage the command interpreter is active; i.e. all the Gate commands entered will be interpreted and processed on-line. All functions in Gate can be accessed to using command lines. The geometry of the system, the description of the radioactive source(s), the physical interactions considered, etc., can be parameterized using command lines, which are translated to the Gate kernel by the command interpreter. In this way, the simulation is defined one step at a time, and the actual construction of the geometry and definition of the simulation can be seen on-line. If the effect is not as expected, the user can decide to re-adjust the desired parameter by re-entering the appropriate command on-line. Although entering commands step by step can be useful when the user is experimenting with the software or when he/she is not sure how to construct the geometry, there remains a need for storing the set of commands that led to a successful simulation.

> 中文：Gate 运行时，出现 **Idle\>** 提示符。在此阶段，命令解释器处于活动状态； i.e。所有输入的门命令都将被在线解释和处理。 Gate 中的所有功能都可以使用命令行访问。系统的几何形状、放射性source(s)的描述、考虑的物理相互作用等，可以使用命令行进行参数化，由命令解释器将其转换为 Gate 内核。通过这种方式，simulation一次一步地被定义，并且可以在线看到simulation的实际几何结构和定义。如果效果不符合预期，用户可以通过重新在线输入适当的命令来决定重新调整所需的参数。尽管当用户试验软件或不确定如何构建几何图形时逐步输入命令可能很有用，但仍然需要存储导致成功simulation的命令集。

Macros are ASCII files (with '.mac' extension) in which each line contains a command or a comment. Commands are GEANT4 or Gate scripted commands; comments start with the character '#'. Macros can be executed from within the command interpreter in Gate, or by passing it as a command-line parameter to Gate, or by calling it from another macro. A macro or set of macros must include all commands describing the different components of a simulation in the right order. Usually these components are visualization, definitions of volumes (geometry), systems, digitizer, physics, initialization, source, output and start. These steps are described in the next sections. A single simulation may be split into several macros, for instance one for the geometry, one for the physics, etc. Usually, there is a master macro which calls the more specific macros. Splitting macros allows the user to re-use one or more of these macros in several other simulations, and/or to organize the set of all commands. Examples of complete macros can be found on the web site referenced above. To execute a macro (mymacro.mac in this example) from the Linux prompt, just type:

> 中文：宏是ASCII文件（带有“.mac”扩展名），其中每一行都包含一个命令或注释。命令是 GEANT4 或 Gate 脚本命令；注释以字符“#”开头。可以从 Gate 中的命令解释器内部执行宏，或者将其作为命令行参数传递给 Gate，或者从另一个宏调用它。一个宏或一组宏必须包括以正确顺序描述simulation的不同组件的所有命令。通常这些组件是可视化、volumes（几何）的定义、系统、数字化仪、物理、初始化、source、输出和启动。这些步骤将在下一节中描述。单个simulation可以分成多个宏，例如一个用于几何，一个用于物理，等等。通常，有一个主宏调用更具体的宏。拆分宏允许用户在几个其他模拟中重复使用这些宏中的一个或多个，和/或组织一组所有命令。完整宏的示例可以在上面引用的网站上找到。要从 Linux 提示符执行宏（本例中为mymacro.mac），只需键入：

    Gate mymacro.mac

To execute a macro from inside the Gate environment, type after the "Idle\>" prompt:

> 中文：要从 Gate 环境内部执行宏，请在“Idle\>”提示符后键入：

    Idle>/control/execute mymacro.mac

And finally, to execute a macro from inside another macro, simply write in the master macro:

> 中文：最后，要从另一个宏内部执行宏，只需在主宏中写入：

    /control/execute mymacro.mac

In the following sections, the main steps to perform a simulation for imaging applications using Gate are presented in details. To try out this example, the user can run Gate and execute all the proposed commands, line by line.

> 中文：在以下部分中，详细介绍了使用 Gate 对成像应用执行 simulation 的主要步骤。要尝试此示例，用户可以运行 Gate 并逐行执行所有建议的命令。

<a id="step-1-defining-a-scanner-geometry-步骤-1-定义扫描仪几何形状"></a>
## Step 1: Defining a scanner geometry

**中文：步骤 1：定义扫描仪几何形状**

![Figure 1: chap2-f1](../figures/chap2-f1.jpg)

*World volume.*

> 中文：*世界volume.*

The user needs to define the geometry of the simulation based on volumes. All volumes are linked together following a tree structure where each branch represents a volume. Each volume is characterized by shape, size, position, and material composition. The default material assigned to a new volume is Air. The list of available materials is defined in the GateMaterials.db file. (See `materials-label`). The location of the material database needs to be specified with the following command:

> 中文：用户需要根据volumes定义simulation的几何形状。所有volumes按照树形结构链接在一起，其中每个分支代表一个volume。每个volume都有形状、尺寸、位置和材料成分的特征。分配给新volume的默认材料是空气。可用材料列表在GateMaterials.db文件中定义。 （参见`materials-label`）。需要使用以下命令指定材料数据库的位置：

    /gate/geometry/setMaterialDatabase MyMaterialDatabase.db

The base of the tree is represented by the world volume (`chap2-f1`) which sets the experimental framework of the simulation. All Gate commands related to the construction of the geometry are described in detail in `defining_a_geometry-label`. The world volume is a box centered at the origin. It can be of any size and has to be large enough to include the entire simulation geometry. The tracking of any particle stops when it escapes from the world volume. The example given here simulates a system that fits into a box of 40 x 40 x 40 cm3. Thus, the world volume may be defined as follows:

> 中文：树的基础由世界volume（`chap2-f1`）代表，它设定了simulation的实验框架。与几何构造相关的所有门命令在`defining_a_geometry-label`中详细描述。世界volume是一个以原点为中心的盒子。它可以是任何尺寸，并且必须足够大以包含整个simulation几何形状。任何粒子在逃离世界volume时都会停止追踪。此处给出的示例模拟了一个可装入 40 x 40 x 40 cm3 盒子的系统。因此，世界volume可以定义如下：

    # W O R L D
    /gate/world/geometry/setXLength 40. cm
    /gate/world/geometry/setYLength 40. cm
    /gate/world/geometry/setZLength 40. cm

The world contains one or more sub volumes referred to as daughter volumes:

> 中文：世界包含一个或多个子volumes，称为子volumes：

    /gate/world/daughters/name vol_name

The name vol_name of the first daughter of the world has a specific meaning and name. It specifies the type of scanner to be simulated. `defining_a_system-label` gives the specifics of each type of scanner, also called system. In the current example, the system is a CylindricalPET system. This system assumes that the scanner is based on a cylindrical configuration (`chap2-f2`) of blocks, each block containing a set of crystals:

> 中文：世界第一女儿vol_name这个名字有着特定的含义和名字。它指定要模拟的扫描仪的类型。 `defining_a_system-label` 给出了每种类型扫描仪（也称为系统）的详细信息。在当前示例中，系统是CylindricalPET系统。该系统假设扫描仪基于块的圆柱形配置（`chap2-f2`），每个块包含一组晶体：

    #  S Y S T E M
    /gate/world/daughters/name cylindricalPET
    /gate/world/daughters/insert cylinder
    /gate/cylindricalPET/setMaterial Water
    /gate/cylindricalPET/geometry/setRmax 100 mm
    /gate/cylindricalPET/geometry/setRmin 86 mm
    /gate/cylindricalPET/geometry/setHeight 18 mm
    /gate/cylindricalPET/vis/forceWireframe
    /vis/viewer/zoom 3

![Figure 2: chap2-f2](../figures/chap2-f2.jpg)

*Cylindrical scanner*

> 中文：*圆柱形扫描仪*

These seven command lines describe the global geometry of the scanner. The shape of the scanner is a cylinder filled with water with an external radius of 100 mm and an internal radius of 86 mm. The length of the cylinder is 18 mm. The last command line sets the visualization as wireframe.

> 中文：这七个命令行描述了扫描仪的全局几何结构。扫描仪的形状是一个充满水的圆柱体，外半径为100毫米，内半径为86毫米。圆柱体的长度为18毫米。最后一个命令行将可视化设置为线框。

You may see the following message when creating the geometry:

> 中文：创建几何体时您可能会看到以下消息：

    G4PhysicalVolumeModel::Validate() called.
    Volume of the same name and copy number ("world_phys", copy 0) still exists and is being used.
    WARNING: This does not necessarily guarantee it's the same
    volume you originally specified in /vis/scene/add/.

This message is normal and you can safely ignore it.

> 中文：此消息是正常的，您可以放心地忽略它。

At any time, the user can list all the possible commands. For example, the command line for listing the visualization commands is:

> 中文：用户可以随时列出所有可能的命令。例如，列出可视化命令的命令行是：

    Idle> ls /gate/cylindricalPET/vis/

Let's assume that the scanner is made of 30 blocks (box1), each block containing 8 times 8 LSO crystals (box2).

> 中文：我们假设扫描仪由 30 个块 (box1) 组成，每个块包含 8 个 8 LSO 晶体 (box2)。

The following command lines describe this scanner (see `defining_a_geometry-label` to find a detailed explanation of these commands). First, the geometry of each block needs to be defined as the daughter of the system (here cylindricalPET system):

> 中文：以下命令行描述了此扫描仪（请参阅`defining_a_geometry-label`以查找这些命令的详细说明）。首先，每个块的几何形状需要定义为系统的子系统（这里是圆柱形PET系统）：

    # FIRST LEVEL OF THE SYSTEM
    /gate/cylindricalPET/daughters/name box1
    /gate/cylindricalPET/daughters/insert box
    /gate/box1/placement/setTranslation 91. 0 0 mm
    /gate/box1/geometry/setXLength 10. mm
    /gate/box1/geometry/setYLength 17.75 mm
    /gate/box1/geometry/setZLength 17.75 mm
    /gate/box1/setMaterial Water
    /gate/box1/vis/setColor yellow
    /gate/box1/vis/forceWireframe

![Figure 3: chap2-f3](../figures/chap2-f3.jpg)

*First level of the scanner*

> 中文：*扫描仪的第一级*

Once the block is created (`chap2-f3`), the crystal can be defined as a daughter of the block (`chap2-f4`)

> 中文：一旦创建了块（`chap2-f3`），晶体就可以被定义为块（`chap2-f4`）的子体

The zoom command line in the script allows the user to zoom the geometry and the panTo command translates the viewer window in 60 mm in horizontal and 40 mm in vertical directions (the default is the origin of the world (0,0,0)).

> 中文：脚本中的缩放命令行允许用户缩放几何体，并且 panTo 命令将查看器窗口水平平移 60 毫米，垂直方向平移 40 毫米（默认为世界原点 (0,0,0)）。

To obtain the complete matrix of crystals, the volume box2 needs to be repeated in the Y and Z directions (`chap2-f5`). To obtain the complete ring detector, the original block is repeated 30 times (`chap2-f6`):

> 中文：为了获得完整的晶体矩阵，需要在 Y 和 Z 方向上重复volume box2 (`chap2-f5`)。为了获得完整的环形检测器，原始块重复 30 次 (`chap2-f6`)：

    # C R Y S T A L
    /gate/box1/daughters/name box2
    /gate/box1/daughters/insert box
    /gate/box2/geometry/setXLength 10. mm
    /gate/box2/geometry/setYLength 2. mm
    /gate/box2/geometry/setZLength 2. mm
    /gate/box2/setMaterial LSO
    /gate/box2/vis/setColor red
    /gate/box2/vis/forceWireframe

    # Z O O M
    /vis/viewer/zoom 4
    /vis/viewer/panTo 60 -40 mm

    # R E P E A T    C R Y S T A L
    /gate/box2/repeaters/insert cubicArray
    /gate/box2/cubicArray/setRepeatNumberX 1
    /gate/box2/cubicArray/setRepeatNumberY 8
    /gate/box2/cubicArray/setRepeatNumberZ 8
    /gate/box2/cubicArray/setRepeatVector 0. 2.25 2.25 mm

![Figure 4: chap2-f4](../figures/chap2-f4.jpg)

*Crystal, daughter of the block*

> 中文：*水晶，街区的女儿*

![Figure 5: chap2-f5](../figures/chap2-f5.jpg)

*Matrix of crystals*

> 中文：*晶体基质*

The geometry of this simple PET scanner has now been specified. The next step is to connect this geometry to the system in order to store data from particle interactions (called hits) within the volumes which represent detectors (sensitive detector or physical volume). Gate only stores hits for those volumes attached to a sensitive detector. Hits regarding interactions occurring in non-sensitive volumes are lost. A volume must belong to a system before it can be attached to a sensitive detector. Hits, occurring in a volume, cannot be scored in an output file if this volume is not connected to a system because this volume can not be attached to a sensitive detector. The concepts of system and sensitive detector are discussed in more detail in `defining_a_system-label` and `attaching_the_sensitive_detectors-label` respectively.

> 中文：这个简单的PET扫描仪的几何形状现已确定。下一步是将这个几何体连接到系统，以便存储代表探测器（敏感探测器或物理volume）的volumes内的粒子相互作用（称为命中）的数据。 Gate 仅存储连接到敏感探测器的volumes的点击。有关非敏感 volumes 中发生的交互的命中将丢失。 volume 必须属于某个系统才能连接到敏感探测器。如果volume未连接到系统，则无法在输出文件中对volume中发生的命中进行评分，因为该volume无法连接到敏感检测器。系统和敏感探测器的概念分别在`defining_a_system-label`和`attaching_the_sensitive_detectors-label`中更详细地讨论。

The following commands are used to connect the volumes to the system:

> 中文：以下命令用于将 volumes 连接到系统：

    # R E P E A T    R S E C T O R 
    /gate/box1/repeaters/insert ring
    /gate/box1/ring/setRepeatNumber 30
    # Z O O M
    /vis/viewer/zoom 0.25
    /vis/viewer/panTo 0 0 mm
    # A T T A C H   V O L U M E S   T O   A   S Y S T E M 
    /gate/systems/cylindricalPET/rsector/attach box1 
    /gate/systems/cylindricalPET/module/attach box2

![Figure 6: chap2-f6](../figures/chap2-f6.jpg)

*Complete ring of 30 block detectors*

> 中文：*完整的 30 个块探测器环*

The names rsector and module are dedicated names and correspond to the first and the second levels of the CylindricalPET system (see `defining_a_system-label`).

> 中文：名称 rsector 和 module 是专用名称，对应于CylindricalPET系统的第一级和第二级（参见`defining_a_system-label`）。

In order to save the hits (see `digitizer_and_readout_parameters-label`) in the volumes corresponding to the crystals the appropriate command, in this example, is:

> 中文：为了将命中（参见`digitizer_and_readout_parameters-label`）保存在与晶体相对应的volumes中，在本例中，适当的命令是：

    # D E F I N E   A   S E N S I T I V E   D E T E C T O R
    /gate/box2/attachCrystalSD

Sinse Gate9.3 it is possible to attach a Sensitive Detector without system defined:

> 中文：Sinse Gate9.3 可以在没有系统定义的情况下连接敏感探测器：

    # D E F I N E   A   S E N S I T I V E   D E T E C T O R   W I T H O U T   A   S Y S T E M   D E F I N E D
    /gate/box2/attachCrystalSDnoSystem

At this level of the macro file, the user can implement detector movement. One of the most distinctive features of Gate is the management of time-dependent phenomena, such as detector movements and source decay leading to a coherent description of the acquisition process. For simplicity, the simulation described in this tutorial does not take into account the motion of the detector or the phantom. `defining_a_geometry-label` describes the movement of volumes in detail.

> 中文：在宏文件的这一层，用户可以实现探测器移动。 Gate 最显着的功能之一是对与时间相关的现象的管理，例如探测器移动和source衰减，从而对采集过程进行连贯的描述。为简单起见，本教程中描述的simulation没有考虑探测器或体模的运动。 `defining_a_geometry-label`详细描述了volumes的运动。

<a id="second-step-defining-a-phantom-geometry-第二步-定义幻影几何体"></a>
## Second step: Defining a phantom geometry

**中文：第二步：定义幻影几何体**

The volume to be scanned is built according to the same principle used to build the scanner. The external envelope of the phantom is a daughter of the *world*. The following command lines describe a cylinder with a radius of 10 mm and a length of 30 mm. The cylinder is filled with water and will be displayed in gray. This object represents the attenuation medium of the phantom:

> 中文：要扫描的volume是根据与构建扫描仪相同的原理构建的。幻影的外部外壳是*世界*的女儿。以下命令行描述了半径为 10 毫米、长度为 30 毫米的圆柱体。圆柱体充满水并显示为灰色。该对象代表体模的衰减介质：

    # P H A N T O M
    /gate/world/daughters/name my_phantom
    /gate/world/daughters/insert cylinder
    /gate/my_phantom/setMaterial Water
    /gate/my_phantom/vis/setColor grey
    /gate/my_phantom/geometry/setRmax   10. mm
    /gate/my_phantom/geometry/setHeight 30. mm

![Figure 7: chap2-f7](../figures/chap2-f7.jpg)

*Cylindrical phantom*

> 中文：*圆柱形模型*

To retrieve information about the Compton and the Rayleigh interactions within the phantom, a sensitive detector (*phantomSD*) is associated with the volume using the following command line:

> 中文：为了检索有关体模内康普顿和瑞利相互作用的信息，使用以下命令行将敏感探测器 (*phantomSD*) 与 volume 关联：

    # P H A N T O M   D E F I N E D   A S   S E N S I T I V E
    /gate/my_phantom/attachPhantomSD

Two types of information will now be recorded for each hit in the hit collection:

> 中文：现在将为命中集合中的每个命中记录两种类型的信息：

- The number of scattering interactions generated in all physical volumes attached to the *phantomSD*.
- The name of the physical volume attached to the *phantomSD* in which the last interaction occurred.

中文：
- 在附加到 *phantomSD* 的所有物理 volumes 中生成的散射相互作用的数量。
- 附加到最后一次交互发生的 *phantomSD* 的物理 volume 的名称。

These concepts are further discussed in `attaching_the_sensitive_detectors-label`.

> 中文：这些概念将在`attaching_the_sensitive_detectors-label`中进一步讨论。

<a id="third-step-setting-up-the-physics-processes-第三步-设置物理过程"></a>
## Third step: Setting-up the physics processes

**中文：第三步：设置物理过程**

Once the volumes and corresponding sensitive detectors are described, the interaction processes of interest in the simulation have to be specified. Gate uses the GEANT4 models for physical processes. The user has to choose among these processes for each particle. Then, user can customize the simulation by setting the production thresholds, the cuts, the electromagnetic options...

> 中文：一旦描述了volumes和相应的敏感探测器，就必须指定simulation中感兴趣的相互作用过程。 Gate 使用 GEANT4 模型进行物理过程。用户必须为每个粒子在这些过程中进行选择。然后，用户可以通过设置生产阈值、切割、电磁选项来自定义simulation...

Some typical physics lists are available in the directory *examples/PhysicsLists*:

> 中文：一些典型的物理列表可在目录 *examples/PhysicsLists* 中找到：

- egammaStandardPhys.mac (physics list for photons, e- and e+ with standard processes and recommended Geant4 "option3")
- egammaLowEPhys.mac (physics list for photons, e- and e+ with low energy processes)
- egammaStandardPhysWithSplitting.mac (alternative egammaStandardPhys.mac with selective bremsstrahlung splitting)
- hadrontherapyStandardPhys.mac (physics list for hadrontherapy with standard processes and recommended Geant4 "option3")
- hadrontherapyLowEPhys.mac (physics list for hadrontherapy with low energy processes)

中文：
- egammaStandardPhys.mac（光子、e-和e+的物理列表，采用标准流程和推荐的Geant4“选项3”）
- egammaLowEPhys.mac（低能量过程的光子、e-和e+物理列表）
- egammaStandardPhysWithSplitting.mac（具有选择性轫致辐射分裂的替代方案egammaStandardPhys.mac）
- hadrontherapyStandardPhys.mac（采用标准流程的强子治疗物理列表和推荐的Geant4“选项3”）
- hadrontherapyLowEPhys.mac（低能量过程强子治疗的物理列表）

The details of the interactions processes, cuts and options available in Gate are described in `setting_up_the physics-label`.

> 中文：Gate 中可用的交互过程、剪切和选项的详细信息在`setting_up_the physics-label`中描述。

<a id="fourth-step-initialization-第四步-初始化"></a>
## Fourth step: Initialization

**中文：第四步：初始化**

When the 3 steps described before are completed, corresponding to the pre-initialization mode of GEANT4, the simulation should be initialized using:

> 中文：当前面描述的 3 个步骤完成后，对应于GEANT4的预初始化模式，simulation应使用以下命令进行初始化：

    # I N I T I A L I Z E
    /gate/run/initialize

This initialization actually triggers the calculation of the cross section tables. After this step, the physics list cannot be modified any more and new volumes cannot be inserted into the geometry.

> 中文：这个初始化实际上触发了横截面表的计算。此步骤之后，物理列表无法再修改，并且新的volumes无法插入到几何中。

<a id="fifth-step-setting-up-the-digitizer-第五步-设置数字化仪"></a>
## Fifth step: Setting-up the digitizer

**中文：第五步：设置数字化仪**

The basic output of Gate is a *hit* collection in which data such as the position, the time and the energy of each hit are stored. The history of a particle is thus registered through all the *hits* generated along its track. The goal of the *digitizer* is to build physical observables from the *hits* and to model readout schemes and trigger logics. Several functions are grouped under the Gate *digitizer* object, which is composed of different modules that may be inserted into a linear signal processing sequence. As an example, the following command line inserts an *adder* to sum the hits generated per elementary volume (a single crystal defined as box2 in our example):

> 中文：Gate 的基本输出是一个“命中”集合，其中存储了每次命中的位置、时间和能量等数据。因此，粒子的历史记录是通过沿其轨道生成的所有“命中”来记录的。 *数字化仪*的目标是从*命中*构建物理可观测值，并对读出方案和触发逻辑进行建模。多个功能分组在 Gate *digitizer* 对象下，该对象由可以插入线性信号处理序列的不同模块组成。作为示例，以下命令行插入一个*加法器*来对每个基本volume（在我们的示例中定义为 box2 的单晶）生成的命中求和：

    /gate/digitizer/Singles/insert adder

Another module can describe the readout scheme of the simulation. Except when one crystal is read out by one photo-detector, the readout segmentation can be different from the elementary geometrical structure of the detector. The readout geometry is an artificial geometry which is usually associated with a group of sensitive detectors. In this example, this group is box1:

> 中文：另一个模块可以描述simulation的读出方案。除了当一个晶体由一个光电探测器读出时之外，读出分段可以与探测器的基本几何结构不同。读出几何结构是一种人工几何结构，通常与一组敏感探测器相关联。在此示例中，该组是 box1：

    /gate/digitizer/Singles/insert readout
    /gate/digitizer/Singles/readout/setDepth 1

In this example, the readout module sums the energy deposited in all crystals within the block and determines the position of the crystal with the highest energy deposited ("winner takes all"). The setDepth command specifies at which geometry level (called "depth") the readout function is performed. In the current example:

> 中文：在此示例中，读出模块将块内所有晶体中沉积的能量相加，并确定沉积能量最高的晶体的位置（“赢者通吃”）。 setDepth 命令指定在哪个几何级别（称为“深度”）执行读出功能。在当前示例中：

- base level (CylindricalPET) = depth 0
- 1srt daughter (box1) of the system = depth 1
- next daughter (box2) of the system = depth 2
- and so on ....

中文：
- 基准面 (CylindricalPET) = 深度 0
- 系统的 1srt 子系统 (box1) = 深度 1
- 系统的下一个子系统 (box2) = 深度 2
- 等等 ....

In order to take into account the energy resolution of the detector and to collect singles within a pre-defined energy window only, other modules can be used:

> 中文：为了考虑探测器的能量分辨率并仅在预定义的能量窗口内收集单个信号，可以使用其他模块：

    # E N E R G Y   B L U R R I N G
    /gate/digitizer/Singles/insert blurring
    /gate/digitizer/Singles/blurring/setResolution 0.19
    /gate/digitizer/Singles/blurring/setEnergyOfReference 511. keV 
    # E N E R G Y   W I N D O W
    /gate/digitizer/Singles/insert thresholder
    /gate/digitizer/Singles/thresholder/setThreshold 350. keV
    /gate/digitizer/Singles/insert upholder
    /gate/digitizer/Singles/upholder/setUphold 650. keV 

Here, an energy resolution of 19% at 551 KeV is considered.

> 中文：此处，考虑 551 KeV 处的能量分辨率为 19%。

Furthermore, the energy window is set from 350 keV to 600 keV.

> 中文：此外，能量窗口设置为350 keV至600 keV。

For PET simulations, the coincidence sorter is also implemented at the *digitizer* level:

> 中文：对于PET模拟，重合分类器也在*数字化仪*级别实现：

    # C O I N C I D E N C E   S O R T E R
    /gate/digitizer/Coincidences/setWindow 10. ns

Other *digitizer* modules are available in Gate and are described in `digitizer_and_readout_parameters-label`.

> 中文：Gate 中提供了其他*数字化仪*模块，并在`digitizer_and_readout_parameters-label`中进行了描述。

<a id="sixth-step-setting-up-the-source-第六步-设置source"></a>
## Sixth step: Setting-up the source

**中文：第六步：设置source**

In Gate, a source is represented by a volume in which the particles (positron, gamma, ion, proton, ...) are emitted. The user can define the geometry of the source and its characteristics such as the direction of emission, the energy distribution, and the activity. The lifetime of unstable sources (radioactive ions) is usually obtained from the GEANT4 database, but it can also be set by the user.

> 中文：在 Gate 中，source 由 volume 表示，其中发射粒子（正电子、伽玛、离子、质子……）。用户可以定义source的几何形状及其特征，例如发射方向、能量分布和活动。不稳定的sources（放射性离子）的寿命通常从GEANT4数据库中获得，但也可以由用户设置。

A voxelized phantom or a patient dataset can also be used to define the source, in order to simulate realistic acquisitions. For a complete description of all functions to define the sources, see `voxelized_source_and_phantom-label`.

> 中文：体素化模型或患者数据集也可用于定义source，以模拟真实的采集。有关定义 sources 的所有函数的完整说明，请参阅`voxelized_source_and_phantom-label`。

In the current example, the source is a 1 MBq line source. The line source is defined as a cylinder with a radius of 0.5 mm and a length of 50 mm. The source generates pairs of 511 keV gamma particles emitted 'back-to-back' (for a more realistic source model, the range of the positron and the non collinearity of the two gammas can also be taken into account):

> 中文：在当前示例中，source 是 1 MBq 行source。线source被定义为半径为0.5毫米、长度为50毫米的圆柱体。 source 生成“背对背”发射的 511 keV 伽玛粒子对（对于更真实的source模型，还可以考虑正电子的范围和两个伽玛的非共线性）：

    # S O U R C E
    /gate/source/addSource twogamma
    /gate/source/twogamma/setActivity 100000. becquerel
    /gate/source/twogamma/setType backtoback
    # POSITION
    /gate/source/twogamma/gps/centre 0. 0. 0. cm 
    # PARTICLE
    /gate/source/twogamma/gps/particle gamma
    /gate/source/twogamma/gps/energytype Mono
    /gate/source/twogamma/gps/monoenergy 0.511 MeV
    # TYPE = Volume or Surface
    /gate/source/twogamma/gps/type Volume
    # SHAPE = Sphere or Cylinder
    /gate/source/twogamma/gps/shape Cylinder
    /gate/source/twogamma/gps/radius 0.5 mm
    /gate/source/twogamma/gps/halfz 25 mm

    # SET THE ANGULAR DISTRIBUTION OF EMISSION
    /gate/source/twogamma/gps/angtype iso
    # SET MIN AND MAX EMISSION ANGLES
    /gate/source/twogamma/gps/mintheta 0. deg
    /gate/source/twogamma/gps/maxtheta 180. deg
    /gate/source/twogamma/gps/minphi    0. deg
    /gate/source/twogamma/gps/maxphi 360. deg
    /gate/source/list

<a id="seventh-step-defining-data-output-第七步-定义数据输出"></a>
## Seventh step: Defining data output

**中文：第七步：定义数据输出**

By default, the data output formats for all systems used by Gate are ASCII and ROOT as described in the following command lines:

> 中文：默认情况下，Gate 使用的所有系统的数据输出格式为 ASCII 和 ROOT，如以下命令行中所述：

    # ASCII OUTPUT FORMAT
    /gate/output/ascii/enable
    /gate/output/ascii/setFileName test
    /gate/output/ascii/setOutFileHitsFlag 0
    /gate/output/ascii/setOutFileSinglesFlag 1
    /gate/output/ascii/setOutFileCoincidencesFlag 1
    # ROOT OUTPUT FORMAT
    /gate/output/root/enable
    /gate/output/root/setFileName test
    /gate/output/root/setRootSinglesFlag 1
    /gate/output/root/setRootCoincidencesFlag 1

Given this script, several ASCII files (.dat extension) and A ROOT file (test.root) will be created. `data_output-label` explains how to read the resulting files.

> 中文：根据此脚本，将创建几个ASCII文件（.dat扩展名）和一个ROOT文件（test.root）。 `data_output-label` 解释了如何读取结果文件。

For some scanner configurations, the events may be stored in a sinogram format or in List Mode Format (LMF). The sinogram output module stores the coincident events from a cylindrical scanner system in a set of 2D sinograms according to the parameters set by the user (number of radial bins and angular positions). One 2D sinogram is created for each pair of crystal-rings. The sinograms are stored either in raw format or ecat7 format. The List Mode Format is the format developed by the Crystal Clear Collaboration (LGPL licence). A library has been incorporated in Gate to read, write, and analyze the LMF format. A complete description of all available outputs is given in `data_output-label` .

> 中文：对于某些扫描仪配置，事件可能以正弦图格式或列表模式格式 (LMF) 存储。正弦图输出模块根据用户设置的参数（径向箱数和角位置）将来自圆柱形扫描仪系统的重合事件存储在一组二维正弦图中。为每对晶体环创建一个二维正弦图。正弦图以原始格式或 ecat7 格式存储。列表模式格式是由 Crystal Clear Collaboration（LGPL 许可证）开发的格式。 Gate 中已集成一个库来读取、写入和分析LMF 格式。 `data_output-label` 中给出了所有可用输出的完整描述。

<a id="eighth-step-starting-an-acquisition-第八步-开始收购"></a>
## Eighth step: Starting an acquisition

**中文：第八步：开始收购**

In the next and final step the acquisition is defined. The beginning and the end of the acquisition are defined as in a real life experiment. In addition, Gate needs a time slice parameter which defines time period during which the simulated system is assumed to be static. At the beginning of each time-slice, the geometry is updated according to the requested movements. During each time-slice, the geometry is kept static and the simulation of particle transport and data acquisition proceeds. Each slice corresponds to a Geant4 run.

> 中文：在下一步也是最后一步中，定义了收购。采集的开始和结束的定义与现实生活中的实验相同。此外，Gate 还需要一个时间片参数，该参数定义了假设模拟系统处于静态的时间段。在每个时间片的开始，几何形状根据请求的运动进行更新。在每个时间片期间，几何形状保持静态，并且粒子传输和数据采集的simulation继续进行。每个切片对应于Geant4运行。

If the sources involved in the simulation are not radioactive or if activity is not defined, user can fix the total number of events. In this case, the number of particles is splitted between slices in function of the time of each slice:

> 中文：如果simulation中涉及的sources不具有放射性或者未定义活动，则用户可以确定事件总数。在这种情况下，粒子数量根据每个切片时间的函数在切片之间划分：

    /gate/application/setTotalNumberOfPrimaries [N]

User can also fix the same number of events per slice. In this case, each event is weighted by the ratio between the time slice and the total simulation time:

> 中文：用户还可以修复每个切片相同数量的事件。在这种情况下，每个事件按时间片与总 simulation 时间之间的比率进行加权：

    /gate/application/setNumberOfPrimariesPerRun [N]

It also can be useful to set a different number of primaries for each run. This can be done using a file containing the number of primaries and with the command:

> 中文：为每次运行设置不同数量的初选也很有用。这可以使用包含初选数量的文件并使用以下命令来完成：

    /gate/application/readNumberOfPrimariesInAFile [path/to/filename]

An [example of use](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/Radiotherapy/example11) can be found in GateContrib

> 中文：[使用示例](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/Radiotherapy/example11) 可以在GateContrib中找到

<a id="regular-time-slice-approach-常规时间片方法"></a>
### Regular time slice approach

**中文：常规时间片方法**

This is the standard Gate approach for imaging applications (PET, SPECT and CT). User has to define the beginning and the end of the acquisition using the commands setTimeStart and setTimeStop. Each slice has the same duration. User has to define the slice duration (setTimeSlice):

> 中文：这是成像应用的标准门方法（PET、SPECT和CT）。用户必须使用命令 setTimeStart 和 setTimeStop 定义采集的开始和结束。每个切片具有相同的持续时间。用户必须定义​​切片持续时间（setTimeSlice）：

    /gate/application/setTimeSlice     1.  s
    /gate/application/setTimeStart     0.  s
    /gate/application/setTimeStop      1.  s

The choice of the generator seed is also extremely important. There are 3 ways to make that choice:

> 中文：生成器种子的选择也极其重要。有 3 种方法可以做出选择：

- The ’default’ option. In this case the default CLHEP internal seed is taken. This seed is always the same.
- The ’auto’ option. In this case, a new seed is automatically generated each time GATE is run.

中文：
- “默认”选项。在这种情况下，采用默认的CLHEP内部种子。这个种子总是一样的。
- “自动”选项。在这种情况下，每次运行GATE时都会自动生成一个新种子。

To randomly generate the seed, the time in millisecond since January 1, 1970 and the process ID of the GATE instance (i.e. the system ID of the running GATE process) are used. So each time GATE is run, a new seed is used.

> 中文：为了随机生成种子，使用自 1970 年 1 月 1 日以来的毫秒时间和GATE实例的进程ID（i.e.正在运行的GATE进程的系统ID）。因此，每次运行 GATE 时，都会使用一个新种子。

- The ’manual’ option. In this case, the user can manually set the seed. The seed is an unsigned integer value and it is recommended to be included in the interval \[0,900000000\].

中文：
- “手动”选项。在这种情况下，用户可以手动设置种子。种子是一个无符号整数值，建议包含在区间\[0,900000000\]中。

The commands associated to the choice of the seed with the 3 different options are the following:

> 中文：与具有 3 个不同选项的种子选择相关的命令如下：

    /gate/random/setEngineSeed default
    /gate/random/setEngineSeed auto
    /gate/random/setEngineSeed 123456789

It is also possible to control directly the initialization of the engine by selecting the file containing the seeds with the command:

> 中文：还可以通过使用以下命令选择包含种子的文件来直接控制引擎的初始化：

    /gate/random/resetEngineFrom fileName

    # S T A R T  the A C Q U I S I T I O N
    /gate/application/startDAQ

The number of projections or runs of the simulation is thus defined by:

> 中文：因此，simulation 的投影或游程的数量由下式定义：

$`N run = \frac {setTimeStop-setTimeStart} {setTimeSlice}`$

> 中文：$`N run = \frac {setTimeStop-setTimeStart} {setTimeSlice}`$

![Figure 8: chap2-f8](../figures/chap2-f8.jpg)

*Simulation is started*

> 中文：*Simulation已开始*

In the current example, there is no motion, the acquisition time equals 1 second and the number of projections equals one.

> 中文：在当前示例中，没有运动，采集时间等于 1 秒，投影数量等于 1。

If you want to exit from the Gate program when the simulation time exceed the time duration, the last line of your program has to be **exit**.

> 中文：如果您想在simulation时间超过持续时间时退出Gate程序，则程序的最后一行必须是**exit**。

As a Monte Carlo tool, GATE needs a random generator. The CLHEP libraries provide various ones. Four different random engines are currently available in GATE, Ranlux64, James Random, MixMaxRng (default random engine in Geant4), and Mersenne Twister. The default random engine in GATE is James Random, but this can be changed easily using:

> 中文：作为蒙特卡罗工具，GATE 需要一个随机生成器。 CLHEP 库提供了各种库。目前，GATE、Ranlux64、James Random、MixMaxRng（Geant4中的默认随机引擎）和 Mersenne Twister 提供四种不同的随机引擎。 GATE 中的默认随机引擎是 James Random，但可以使用以下命令轻松更改：

    /gate/random/setEngineName aName    (where aName can be: Ranlux64, JamesRandom, MixMaxRng, or MersenneTwister)

**NB** Several users have reported artifacts in PET data when using the Ranlux64 generator. These users have said that the artifacts are not present in data generated with the Mersenne Twister generator.

> 中文：**NB** 一些用户在使用 Ranlux64 生成器时报告了 PET 数据中的伪影。这些用户表示，使用 Mersenne Twister 生成器生成的数据中不存在这些伪影。

<a id="slices-with-variable-time-具有可变时间的切片"></a>
### Slices with variable time

**中文：具有可变时间的切片**

In this approach, each slice has a specific duration. User has to define the time of each slice. The first method is to use a file of time slices:

> 中文：在这种方法中，每个切片都有特定的持续时间。用户必须定义​​每个切片的时间。第一种方法是使用时间片文件：

    /gate/application/readTimeSlicesIn [File Name]

the second method is to add each slice with the command:

> 中文：第二种方法是使用以下命令添加每个切片：

    /gate/application/addSlice [value] [unit]

User has to define the beginning of the acquisition using the command setTimeStart. The end of acquisition is calculated by summing each time slice. The simulation is started with the commands:

> 中文：用户必须使用命令 setTimeStart 定义采集的开始。采集结束是通过对每个时间片求和来计算的。 simulation 由以下命令开始：

    /gate/application/start

or:

> 中文：或者：

    /gate/application/startDAQ

<a id="verbosity-冗长"></a>
## Verbosity

**中文：冗长**

The level of verbosity of the random engine can be chosen. It consists into printing the random engine status, depending on the type of generator used. The command associated to the verbosity is:

> 中文：可以选择随机引擎的详细程度。它包括根据所使用的发电机类型打印随机引擎状态。与详细程度相关的命令是：

    /gate/random/verbose 1

Values from 0 to 2 are allowed, higher values will be interpreted as 2. A value of 0 means no printing at all, a value of 1 results in one printing at the beginning of the acquisition, and a value of 2 results in one printing at each beginning of run.

> 中文：允许使用 0 到 2 之间的值，较高的值将被解释为 2。值 0 表示根本不打印，值 1 表示在采集开始时打印一次，值 2 表示在每次运行开始时打印一次。

![Figure 9: Simtree](../figures/Simtree.jpg)

*GATE simulation architecture*

> 中文：*GATEsimulation架构*

<!-- Source: defining_a_geometry.rst -->

<a id="defining-a-geometry-定义几何图形"></a>
# Defining a geometry

**中文：定义几何图形**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

The definition of a geometry is a key step in designing a simulation because it is through the geometry definition that the imaging device and object to be scanned are described. Particles are then tracked through the components of the geometry. This section explains how to define the different components of the geometry.

> 中文：几何形状的定义是设计simulation的关键步骤，因为通过几何形状定义来描述成像设备和要扫描的物体。然后通过几何体的组件跟踪粒子。本节介绍如何定义几何体的不同组成部分。

<a id="the-world-世界"></a>
## The world

**中文：世界**

<a id="definition-定义"></a>
### Definition

**中文：定义**

The *world* is the only volume already defined in GATE when starting a macro. All volumes are defined as daughters or grand-daughters of the *world*. The *world* volume is a typical example of a GATE volume and has predefined properties. The *world* volume is a box centered at the origin. For any particle, tracking stops when it escapes from the *world* volume. The *world* volume can be of any size and has to be large enough to include all volumes involved in the simulation.

> 中文：*world* 是启动宏时已在 GATE 中定义的唯一volume。所有volumes都被定义为*世界*的女儿或孙女。 *世界* volume 是GATE volume 的典型示例，并且具有预定义的属性。 *世界* volume 是一个以原点为中心的盒子。对于任何粒子，当它逃离*世界*volume时，跟踪就会停止。 *世界*volume可以是任何大小，并且必须足够大以包含simulation中涉及的所有volumes。

<a id="use-使用"></a>
### Use

**中文：使用**

The first volume that can be created must be the daughter of the *world* volume. Any volume must be included in the *world* volume. The geometry is built from the *world* volume.

> 中文：第一个可以创建的volume必须是*世界*volume的女儿。任何volume必须包含在*世界*volume中。几何体是根据*世界*volume构建的。

<a id="description-and-modification-说明及修改"></a>
### Description and modification

**中文：说明及修改**

The *world* volume has default parameters: shape, dimensions, material, visibility attributes and number of children. These parameters can be edited using the following GATE command:

> 中文：*世界*volume具有默认参数：形状、尺寸、材质、可见性属性和子级数量。可以使用以下GATE命令编辑这些参数：

    /gate/world/describe

The output of this command is shown in `World-updated`. The parameters associated with the *world* volume can be modified to be adapted to a specific simulation configuration. Only the shape of the *world* volume, which is a box, cannot be changed. For instance, the X length can be changed from 50 cm to 2 m using:

> 中文：该命令的输出显示在`World-updated`中。与*世界*volume相关的参数可以修改以适应特定的simulation配置。只有*世界*volume（一个盒子）的形状无法更改。例如，可以使用以下命令将 X 长度从 50 cm 更改为 2 m：

    /gate/world/geometry/setXLength 2. m

![Figure 1: World-updated](../figures/World-updated.jpg)

*Description of the default parameters associated with the world*

> 中文：*与世界相关的默认参数的描述*

The other commands needed to modify the *world* volume attributes will be given in the next sections.

> 中文：修改 *world* volume 属性所需的其他命令将在下一节中给出。

<a id="creating-a-volume-创建volume"></a>
## Creating a volume

**中文：创建volume**

<a id="generality-tree-creation-通用性-树的创建"></a>
### Generality - Tree creation

**中文：通用性 - 树的创建**

When a volume is created with GATE, it automatically appears in the GATE tree. All commands applicable to the new volume are then available from this GATE tree. For instance, if the name of the created volume is *Volume_Name*, all commands applicable to this volume start with:

> 中文：当使用 GATE 创建volume 时，它会自动出现在 GATE 树中。所有适用于新volume的命令都可以从此GATE树中获得。例如，如果创建的volume的名称是*Volume_Name*，则所有适用于该volume的命令都以：

    /gate/Volume_Name/

The tree includes the following commands:

> 中文：该树包含以下命令：

- setMaterial: To assign a material to the volume
- attachCrystalSD: To attach a crystal-SensitiveDetector to the volume
- attachPhantomSD: To attach a phantom-SensitiveDetector to the volume
- enable: To enable the volume
- disable: To disable the volume
- describe: To describe the volume

中文：
- setMaterial：将材质分配给volume
- AttachCrystalSD：将晶体SensitiveDetector附加到volume
- AttachPhantomSD：将模型-SensitiveDetector附加到volume
- 启用：启用volume
- 禁用：禁用volume
- 描述：描述volume

The tree includes sub-trees that relate to different attributes of the volume *Volume_Name*. The available sub-trees are:

> 中文：该树包括与volume*Volume_Name*的不同属性相关的子树。可用的子树是：

- daughters: To insert a new 'daughter' in the volume
- geometry: To control the geometry of the volume
- vis: To control the display attributes of the volume
- repeaters: To apply a new 'repeater' to the volume
- moves: To 'move' the volume
- placement: To control the placement of the volume

中文：
- 女儿：在volume中插入一个新的“女儿”
- 几何形状：控制volume的几何形状
- vis：控制volume的显示属性
- 中继器：将新的“中继器”应用于volume
- 移动：“移动”volume
- 放置：控制volume的放置

The commands available in each sub-tree will be described in `building_a_volume-label`, `repeating_a_volume-label`, `placing_a_volume-label`, `moving_a_volume-label`.

> 中文：每个子树中可用的命令将在`building_a_volume-label`、`repeating_a_volume-label`、`placing_a_volume-label`、`moving_a_volume-label`中描述。

<a id="units-单位"></a>
### Units

**中文：单位**

Different units are predefined in GATE (see `units_tab`) and shall be referred to using the corresponding abbreviation. Inside the GATE environment, the list of units available in GATE can be edited using:

> 中文：GATE 中预定义了不同的单位（参见`units_tab`），并应使用相应的缩写来引用。在GATE环境中，GATE中可用的单位列表可以使用以下命令进行编辑：

    /units/list

<a id="axes-轴"></a>
### Axes

**中文：轴**

Any position in the *world* is defined with respect to a three-axis system: X, Y and Z. These three axes can be seen in the display window using:

> 中文：*世界*中的任何位置都是相对于三轴系统定义的：X、Y 和 Z。可以使用以下命令在显示窗口中看到这三个轴：

    /vis/scene/add/axes

![Figure 2: axis_figure](../figures/axis_figure.jpg)

*Three-axis system defined in GATE. The red, green and blue axes are the X, Y and Z axes respectively*

> 中文：*GATE中定义的三轴系统。红、绿、蓝轴分别是 X、Y 和 Z 轴*

| LENGTH | SURFACE | VOLUME | ANGLE |
|----|----|----|----|
| parsec pc |  |  | radian rad |
| kilometer km | kilometer2 km2 | kilometer3 km3 | milliradian mrad |
| meter m | meter2 m2 | meter33 m3 | steradian sr |
| centimeter cm | centimeter2 cm2 | centimeter3 cm3 | degre deg |
| micrometer mum | millimeter2 mm2 | millimeter3 mm3 |  |
| nanometer nm |  |  |  |
| angstrom Ang |  |  |  |
| **TIME** | **SPEED** | **ANGULAR SPEED** | **ENERGY** |
| second s | meter/s m/s | radian/s rad/s | electronvolt eV |
| millisecond ms | centimeter/s cm/s | degree/s deg/s | kiloelectronvolt KeV |
| microsecond mus | millimeter/s mm/s | rotation/s rot/s | megaelectronvolt MeV |
| nanosecond ns | meter/min m/min | radian/min rad/min | gigaelectronvolt GeV |
| picosecond ps | centimeter/min cm/min | degree/min deg/min | teraelectronvolt TeV |
|  | millimeter/min m/min | rotation/min rot/min | petaelectronvolt PeV |
|  | meter/h m/h | radian/h rad/h | joule j |
|  | centimer/h cm/h | degree/h deg/h |  |
|  | millimeter/h mm/h | rotation/h rot/h |  |
| **ACTIVITY DOSE** | **AMOUNT OF SUBSTANCE** | **MASS** | **VOLUMIC MASS** |
| becquerel Bq | mole mol | milligram mg | g/cm3 g/cm3 |
| curie Ci |  |  | mg/cm3 mg/cm3 |
| gray Gy |  | kilogram kg | kg/m3 kg/m3 |
| **ELECTRIC CHARGE** | **ELECTRIC CURRENT** | **ELECTRIC POTENTIAL** | **MAGNETIC FLUX - MAGNETIC FLUX DENSITY** |
| eplus e+ | ampere A | volt V | weber Wb |
| coulomb C | milliamper mA | kilovolt kV | tesla T |
| microampere muA |  | megavolt MV | gauss G |
| nanoampere nA |  | kilogauss kG |  |
| **TEMPERATURE** | **FORCE - PRESSURE** | **POWER** | **FREQUENCY** |
| kelvin K | newton N | watt W | hertz Hz |
|  | pascal Pa |  | kilohertz kHz |
|  | bar bar |  | megaherz MHz |
|  | atmosphere atm |  |  |

中文：
| LENGTH | SURFACE | VOLUME | ANGLE |
|----|----|----|----|
| 秒差距 |  |  | 弧度 rad |
| 公里 公里 | 公里2 平方公里 | 公里3 km3 | 毫弧度姆拉德 |
| 米米 | 米2 平方米 | 米33立方米 | 高级球面度 |
| 厘米 厘米 | 厘米2 厘米2 | 厘米3 cm3 | 度数 |
| 千分尺妈妈 | 毫米2 毫米2 | 毫米3 mm3 |  |
| 纳米纳米 |  |  |  |
| 埃昂 |  |  |  |
| **TIME** | **SPEED** | **ANGULARSPEED** | **ENERGY** |
| 秒 | 米/秒 米/秒 | 弧度/秒 弧度/秒 | 电子伏特 eV |
| 毫秒 ms | 厘米/秒 厘米/秒 | 度/秒 度/秒 | 千电子伏KeV |
| 微秒穆斯 | 毫米/秒 毫米/秒 | 旋转/秒 旋转/秒 | 兆电子伏MeV |
| 纳秒纳秒 | 米/分钟 米/分钟 | 弧度/分钟 弧度/分钟 | 千兆电子伏GeV |
| 皮秒皮秒 | 厘米/分钟 厘米/分钟 | 度/分钟 度/分钟 | 太电子伏TeV |
|  | 毫米/分钟 米/分钟 | 旋转/分钟 旋转/分钟 | 千万亿电子伏特PeV |
|  | 米/小时 米/小时 | 弧度/小时 弧度/小时 | 焦耳j |
|  | 厘米/小时 厘米/小时 | 度/小时 度/小时 |  |
|  | 毫米/小时 毫米/小时 | 旋转/小时 旋转/小时 |  |
| **ACTIVITYDOSE** | **AMOUNTOFSUBSTANCE** | **MASS** | **VOLUMICMASS** |
| 贝克勒尔·Bq | 摩尔摩尔 | 毫克 mg | 克/立方厘米 克/立方厘米 |
| 居里茨 |  |  | 毫克/立方厘米 毫克/立方厘米 |
| 灰色戈伊 |  | 公斤 公斤 | 千克/立方米 千克/立方米 |
| **ELECTRICCHARGE** | **ELECTRICCURRENT** | **ELECTRICPOTENTIAL** | **MAGNETICFLUX-MAGNETICFLUXDENSITY** |
| 埃普拉斯e+ | 安培A | 伏特V | 韦伯Wb |
| 库仑C | 毫安mA | 千伏kV | 特斯拉T |
| 微安 muA |  | 兆伏MV | 高斯G |
| 纳安 nA |  | 千高斯 kG |  |
| **TEMPERATURE** | **FORCE - PRESSURE** | **POWER** | **FREQUENCY** |
| 凯尔文·K | 牛顿N | 瓦特W | 赫兹 Hz |
|  | 帕斯卡·帕 |  | 千赫兹 kHz |
|  | 酒吧酒吧 |  | 兆赫MHz |
|  | 大气atm |  |  |

List of units available in GATE and corresponding abbreviations

> 中文：GATE 中可用的单位列表和相应的缩写

<a id="building-a-volume-建立volume"></a>
### Building a volume

**中文：建立volume**

Any new volume must be created as the daughter of another volume (i.e., *World* volume or another volume previously created).

> 中文：任何新的volume必须被创建为另一个volume（i.e.、*世界*volume或之前创建的另一个volume）的子代。

Three rules must be respected when creating a new volume:

> 中文：创建新的 volume 时必须遵守三项规则：

- A volume which is located inside another must be its daughter
- A daughter must be fully included in its mother
- Volumes must not overlap

中文：
- 位于另一个内部的 volume 必须是其女儿
- 女儿必须完全融入母亲的怀抱
- Volumes 不得重叠

Errors in building the geometry yield wrong particle transportation, hence misleading results!

> 中文：构建几何结构时的错误会产生错误的粒子传输，从而产生误导性的结果！

**Creating a new volume**

> 中文：**创建新的volume**

To create a new volume, the first step is to give it a name and a mother using:

> 中文：要创建新的volume，第一步是使用以下命令为其命名和母亲：

    /gate/mother_Volume_Name/daughters/name Volume_Name

This command prepares the creation of a new volume named *Volume_Name* which is the daughter of *mother_Volume_Name.*

> 中文：此命令准备创建一个名为 *Volume_Name* 的新volume，它是 *mother_Volume_Name.* 的女儿。

Some names should not be used as they have precise meanings in gate. These names are the names of the GATE systems (see `defining_a_system-label`) currently defined in GATE: *scanner*, *PETscanner*, *cylindricalPET*, *SPECTHead*, *ecat*, *CPET*, *OPET* and *OpticalSystem*.

> 中文：有些名称不应使用，因为它们在门中具有精确的含义。这些名称是当前在 GATE 中定义的 GATE 系统（参见 `defining_a_system-label`）的名称：*scanner*、*PETscanner*、*cylindricalPET*、*SPECTHead*、*ecat*、*CPET*、*OPET* 和 *OpticalSystem*。

The creation of a new volume is completed only when assigning a shape to the new volume. The tree :

> 中文：仅当为新volume分配形状时，新volume的创建才完成。树：

    /gate/Volume_Name/

is then generated and all commands in the tree and the sub-trees are available for the new volume.

> 中文：然后生成，并且树和子树中的所有命令都可用于新的volume。

Different volume shapes are available, namely: **box, sphere, cylinder, cone, hexagon, general or extruded trapezoid, wedge, elliptical tube, tessellated and TetMeshBox.**

> 中文：提供不同的volume形状，即：**盒子、球体、圆柱体、圆锥体、六边形、普通或挤压梯形、楔形、椭圆管、棋盘形和TetMeshBox.**

The command line for listing the available shapes is:

> 中文：列出可用形状的命令行是：

    /gate/world/daughters/info

The command line for assigning a shape to a volume is:

> 中文：将形状分配给volume的命令行是：

    /gate/mother_Volume_Name/daughters/insert Volume_shape

where *Volume_shape* is the shape of the new volume.

> 中文：其中*Volume_shape*是新volume的形状。

*Volume_shape* must necessarily be one of the available names:

> 中文：*Volume_shape* 必须是可用名称之一：

**box** for a box - **sphere** for a sphere - **cylinder** for a cylinder - **ellipsoid** for an ellipsoid - **cone** for a cone - **eltub** for a tube with an elliptical base - **hexagone** for an hexagon - **polycone** for a polygon - **trap** for a general trapezoid - **trpd** for an extruded trapezoid - **wedge** for a wedge - **tessellated** for a tessellated volume and **TetMeshBox** for a box which contains a tetrahedral mesh.

> 中文：**box** 表示盒子 - **sphere** 表示球体 - **cylindrical** 表示圆柱体 - **ellipsoid** 表示椭球体 - **cone** 表示圆锥体 - **eltub** 表示带椭圆底座的管 - **hexagone** 表示六边形 - **polycone** 表示多边形 - **trap** 表示一般梯形 - **trpd** 表示挤压梯形 - **wedge** 表示楔形 - **棋盘格化**对于包含四面体网格的盒子，细分为 volume 和 **TetMeshBox**。

The command line assigns the shape to the last volume that has been named.

> 中文：命令行将形状分配给已命名的最后一个volume。

The following command lists the daughters of a volume:

> 中文：以下命令列出了 volume 的子代：

    /gate/Volume_Name/daughters/list

- Example:

中文：
- 例子：

      /gate/world/daughters/name Phantom
      /gate/world/daughters/insert box

The new volume *Phantom* with a box shape is inserted in the *World* volume.

> 中文：具有盒子形状的新volume *幻影* 被插入到 *世界* volume 中。

**Defining a size**

> 中文：**定义尺寸**

After creating a volume with a shape, its dimensions are the default dimensions associated with that shape. These default dimensions can be modified using the sub-tree /geometry/

> 中文：使用形状创建 volume 后，其尺寸是与该形状关联的默认尺寸。可以使用子树 /geometry/ 修改这些默认尺寸

The commands available in the sub-tree depend on the shape. The different commands for each type of shape are listed in `shape_tab`

> 中文：子树中可用的命令取决于形状。 `shape_tab` 中列出了每种形状的不同命令

These commands can be found in the directory:

> 中文：这些命令可以在目录中找到：

    /gate/Volume_Name/geometry   (Some volumes visualisation are available here: http://gphysics.net/geant4/geant4-gdml-format.html )

| BOX | TRPD |
|----|----|
| setXLength: Set the length of the box along the X axis | setX1Length: Set half length along X of the plane at -dz position |
| setYLength: Set the length of the box along the Y axis | setY1Length: Set half length along Y of the plane at -dz position |
| setZLength: Set the length of the box along the Z axis | setX2Length: Set half length along X of the plane at +dz position |
| **SPHERE** | setY2Length: Set half length along Y of the plane at +dz position |
| setRmin: Set the internal radius of the sphere (0 for full sphere) | setZLength: Set half length along Z of the trapezoid |
| setRmax: Set the external radius of the sphere | setXBoxLength: Set half length along X of the extruded box |
| setPhiStart: Set the start phi angle | setYBoxLength: Set half length along Y of the extruded box |
| setDeltaPhi: Set the phi angular span (2PI for full sphere) | setZBoxLength: Set half length along Z of the extruded box |
| setThetaStart: Set the start theta angle | setXBoxPos: Set center position X of the box |
| setDeltaTheta: Set the theta angular span (2PI for full sphere) | setYBoxPos: Set center position Y of the box |
| **CYLINDER** | setZBoxPos: Set center position Z of the box |
| setRmin: Set the internal radius of the cylinder (0 for full cylinder) | **PARALLELEPIPED (... not yet implemented...)** |
| setRmax: Set the external radius of the cylinder | setDx: Set Dx dimension of the parallelepiped |
| setHeight: Set the height of the cylinder | setDy: Set Dy dimension of the parallelepiped |
| setPhiStart: Set the start phi angle | setDz: Set Dz dimension of the parallelepiped |
| setDeltaPhi: Set the phi angular span (2PI for full cylinder) | setAlpha: Set Alpha angle |
| **CONE** | setTheta: Set Theta angle |
| setRmin1: Set the internal radius of one side of the cone (0 for full cone) | setPhi: Set Phi angle |
| setRmax1: Set the external radius of one side of the cone | **POLYCONE (... not yet implemented...)** |
| setRmin2: Set the internal radius of one side of the cone (0 for full cone) | setProfile: Set vectors of z, rInner, rOuter positions |
| setRmax2: Set the external radius of one side of the cone | setPhiStart: Set the start phi angle |
| setHeight: Set the height of the cone | setDeltaPhi: Set the phi angular span (2PI for full cone) |
| setPhiStart: Set the start phi angle | **HEXAGONE** |
| setDeltaPhi: Set the phi angular span (2PI for full cone) | setRadius: Set the radius of the hexagon |
| **ELLIPSOID** | setHeight: Set the height of the hexagon |
| setXLength: Set the half axis length in the X direction | **WEDGE** |
| setYLength: Set the half axis length in the Y direction | setNarrowerXLength: Set the length of the shorter side of the wedge in the X direction |
| setZLength: Set the half axis length in the Z direction | setXLength: Set the length of the wedge in the X direction |
| setZBottomCut: To cut the ellipsoide along the Z axis | setYLength: Set the length of the wedge in the Y direction |
| setZTopCut: To cut the ellipsoide along the Z axis | setZLength: Set the length of the wedge in the Z direction |
| **ELLIPTICAL TUBE** | **TET-MESH BOX** |
| setLong: Set the length of the semimajor axis | reader/setPathToELEFile: Set path to '.ele' input file, which describes a tetrahedral mesh |
| setShort: Set the length of the semiminor axis | reader/setUnitOfLength: Set unit of length for the values in the '.ele' input file |
| setHeight: Set the height of the tube | setPathToAttributeMap: Set path to txt-file which defines material and colour of the tetrahedra |
| **TESSELLATED** |  |
| setPathToVerticesFile: Set the path to vertices text file |  |

中文：
| BOX | TRPD |
|----|----|
| setXLength：设置盒子沿X轴的长度 | setX1Length：设置-dz位置沿平面X的一半长度 |
| setYLength：设置盒子沿Y轴的长度 | setY1Length：设置-dz位置沿平面Y的一半长度 |
| setZLength：设置盒子沿Z轴的长度 | setX2Length：设置 +dz 位置沿平面 X 的一半长度 |
| **SPHERE** | setY2Length：设置 +dz 位置沿平面 Y 的一半长度 |
| setRmin：设置球体的内半径（0表示整个球体） | setZLength：设置梯形沿Z轴的一半长度 |
| setRmax：设置球体的外半径 | setXBoxLength：设置拉伸框沿X方向的一半长度 |
| setPhiStart：设置起始phi角度 | setYBoxLength：设置挤压框沿Y方向的一半长度 |
| setDeltaPhi：设置 phi 角度跨度（全球体为 2PI） | setZBoxLength：设置拉伸框沿 Z 轴的一半长度 |
| setThetaStart：设置起始theta角 | setXBoxPos：设置盒子的中心位置X |
| setDeltaTheta：设置 theta 角跨度（全球体为 2PI） | setYBoxPos：设置盒子的中心位置Y |
| **CYLINDER** | setZBoxPos：设置盒子的中心位置Z |
| setRmin：设置圆柱体的内半径（0为全圆柱体） | **PARALLELEPIPED（...尚未实施...）** |
| setRmax：设置圆柱体的外半径 | setDx：设置平行六面体的Dx尺寸 |
| setHeight：设置圆柱体的高度 | setDy：设置平行六面体的 Dy 尺寸 |
| setPhiStart：设置起始phi角度 | setDz：设置平行六面体的Dz尺寸 |
| setDeltaPhi：设置phi角跨度（全圆柱为2PI） | setAlpha：设置Alpha角度 |
| **CONE** | setTheta：设置 Theta 角度 |
| setRmin1：设置圆锥体一侧的内半径（0为全圆锥体） | setPhi：设置Phi角度 |
| setRmax1：设置圆锥体一侧的外半径 | **POLYCONE（...尚未实施...）** |
| setRmin2：设置圆锥体一侧的内半径（0为全圆锥体） | setProfile：设置 z、rInner、rOuter 位置的向量 |
| setRmax2：设置圆锥体一侧的外半径 | setPhiStart：设置起始phi角度 |
| setHeight：设置圆锥体的高度 | setDeltaPhi：设置 phi 角跨度（实心锥体为 2PI） |
| setPhiStart：设置起始phi角度 | **HEXAGONE** |
| setDeltaPhi：设置 phi 角跨度（实心锥体为 2PI） | setRadius：设置六边形的半径 |
| **ELLIPSOID** | setHeight：设置六边形的高度 |
| setXLength：设置X方向半轴长度 | **WEDGE** |
| setYLength：设置Y方向半轴长度 | setNarrowerXLength：设置X方向楔形短边的长度 |
| setZLength：设置Z方向半轴长度 | setXLength：设置楔形在X方向的长度 |
| setZBottomCut：沿Z轴切割椭圆体 | setYLength：设置楔形在Y方向的长度 |
| setZTopCut：沿Z轴切割椭圆体 | setZLength：设置楔块在Z方向的长度 |
| **ELLIPTICALTUBE** | **TET-MESHBOX** |
| setLong：设置长半轴的长度 | reader/setPathToELEFile：设置“.ele”输入文件的路径，该文件描述了四面体网格 |
| setShort：设置短半轴的长度 | reader/setUnitOfLength：设置“.ele”输入文件中值的长度单位 |
| setHeight：设置管子的高度 | setPathToAttributeMap：设置定义四面体材质和颜色的txt文件的路径 |
| **TESSELLATED** |  |
| setPathToVerticesFile：设置顶点文本文件的路径 |  |

Commands of the sub-tree geometry for different shapes

> 中文：不同形状的子树几何命令

For a box volume called *Phantom* , the X, Y and Z dimensions can be defined by:

> 中文：对于名为 *Phantom* 的框 volume，X、Y 和 Z 尺寸可以通过以下方式定义：

    /gate/Phantom/geometry/setXLength 20. cm
    /gate/Phantom/geometry/setYLength 10. cm
    /gate/Phantom/geometry/setZLength 5. cm

The dimensions of the *Phantom* volume are then 20 cm, 10 cm and 5 cm along the X, Y and Z axes respectively.

> 中文：*Phantom* volume 沿 X、Y 和 Z 轴的尺寸分别为 20 厘米、10 厘米和 5 厘米。

**Defining a material**

> 中文：**定义材料**

A material must be associated with each volume. The default material assigned to a new volume is Vacuum. The list of available materials is defined in the GateMaterials.db file. (see `materials-label`).

> 中文：材料必须与每个volume相关联。分配给新volume的默认材质是真空。可用材料列表在GateMaterials.db文件中定义。 （参见`materials-label`）。

The following command fills the volume *Volume_Name* with a material called *Material*:

> 中文：以下命令使用名为 *Material* 的材质填充 volume *Volume_Name*：

    /gate/Volume_Name/setMaterial Material

- Example:

中文：
- 例子：

      /gate/Phantom/setMaterial Water

The *Phantom* volume is filled with Water.

> 中文：*幻影* volume 充满了水。

**Defining a color or an appearance**

> 中文：**定义颜色或外观**

To make the geometry easy to visualize, some display options can be set using the sub-tree /vis/

> 中文：为了使几何图形易于可视化，可以使用子树 /vis/ 设置一些显示选项

The commands available in this sub-tree are: setColor, setVisible, setDaughtersInvisible, setLineStyle, setLineWidth, forceSolid and forceWireframe (see `geometry_tab`)

> 中文：该子树中可用的命令有：setColor、setVisible、setDaughtersInvisible、setLineStyle、setLineWidth、forceSolid 和forceWireframe（参见`geometry_tab`）

| Command | Action | Argument |
|----|----|----|
| setColor | Selects the color for the current volume | white, gray, black, red, green, blue, cyan, magenta and yellow |
| setVisible | Shows or hides the current volume |  |
| setDaughtersInvisible | Shows or hides the current volume daughters |  |
| setLineStyle | Sets the current volume line-style | dashed, dotted and unbroken |
| setLineWidth | Sets the current volume line-width |  |
| forceSolid | Forces solid display for the current volume |  |
| forceWireframe | Forces wireframe display for the current volume |  |

中文：
| 命令 | 行动 | 争论 |
|----|----|----|
| 设置颜色 | 选择当前volume的颜色 | 白色、灰色、黑色、红色、绿色、蓝色、青色、品红色和黄色 |
| 设置可见 | 显示或隐藏当前volume |  |
| 设置DaughtersInvisible | 显示或隐藏当前的volume女儿 |  |
| 设置线条样式 | 设置当前volume线型 | 虚线、点线和连续线 |
| 设置线宽 | 设置当前volume线宽 |  |
| 力固体 | 强制实心显示当前volume |  |
| 力线框 | 强制显示当前volume的线框 |  |

List of commands of the GATE sub-tree geometry

> 中文：GATE子树几何体的命令列表

These commands can be found in the tree /gate/Volume_Name/vis.

> 中文：这些命令可以在树 /gate/Volume_Name/vis 中找到。

- Example:

中文：
- 例子：

      /gate/Phantom/vis/setColor blue
      /gate/Phantom/vis/forceWireframe

The *Phantom* volume will be displayed in blue and will be transparent.

> 中文：*Phantom* volume 将显示为蓝色且透明。

**Enabling or disabling a volume**

> 中文：**启用或禁用 volume**

A volume cannot be destroyed. The only possible action is to disable it: this makes the volume disappear from the display window but not from the geometry.

> 中文：volume 无法被销毁。唯一可能的操作是禁用它：这会使 volume 从显示窗口中消失，但不会从几何图形中消失。

Only the *world* volume cannot be disabled.

> 中文：只有 *world* volume 无法禁用。

To disable a volume *Volume_Name*, the command is:

> 中文：要禁用 volume *Volume_Name*，命令为：

    /gate/Volume_Name/disable

The volume *Volume_Name* can be enabled again using:

> 中文：volume *Volume_Name* 可以使用以下命令再次启用：

    /gate/Volume_Name/enable

- Example:

中文：
- 例子：

      /gate/Phantom/disable

The *Phantom* volume is disabled.

> 中文：*Phantom* volume 被禁用。

**Describing a volume**

> 中文：**描述 volume**

The parameters associated with a volume *Volume_name* can be listed using:

> 中文：与 volume *Volume_name* 相关的参数可以使用以下方式列出：

    /gate/Volume_Name/describe

- Example:

中文：
- 例子：

      /gate/Phantom/describe

The parameters associated with the *Phantom* volume are listed.

> 中文：列出了与 *Phantom* volume 相关的参数。

<a id="examples-示例"></a>
#### Examples

**中文：示例**

<a id="how-to-build-a-nai-crystal-如何制作nai晶体"></a>
##### How to build a NaI crystal

**中文：如何制作NaI晶体**

A volume named crystal is created as the daughter of a volume whose shape is defined as a box:

> 中文：命名为 volume 的晶体被创建为 volume 的子代，其形状定义为盒子：

    /gate/mother_Volume_Name/daughters/name     crystal 
    /gate/mother_Volume_Name/daughters/insert   box 

The X, Y and Z dimensions of the volume crystal are set to 1 cm, 40 cm, and 54 cm respectively:

> 中文：volume晶体的X、Y和Z尺寸分别设置为1厘米、40厘米和54厘米：

    /gate/crystal/geometry/setXLength           1. cm 
    /gate/crystal/geometry/setYLength           40. cm
    /gate/crystal/geometry/setZLength           54. cm

The new volume crystal is filled with NaI:

> 中文：新的volume晶体充满了NaI：

    /gate/crystal/setMaterial                   NaI

The new volume crystal is colored in yellow:

> 中文：新的volume晶体呈黄色：

    /gate/crystal/vis/setColor                  yellow

The next command lists the parameters associated with the crystal volume:

> 中文：下一个命令列出与晶体volume相关的参数：

    /gate/crystal/describe

The crystal volume is disabled:

> 中文：晶体volume被禁用：

    /gate/crystal/disable

<a id="how-to-build-a-trpd-volume-如何构建-trpd-volume"></a>
##### How to build a "trpd" volume

**中文：如何构建“trpd”volume**

An alternative way of describing complicated geometries is to use a so-called "boolean" volume in order to describe one piece using a single volume instead of using a mother-children couple. This can make the description easier and more synthetic. The example below describes how the shape shown in `trapeze_name` can be defined using a trpd shape, based on a "boolean" volume consisting of a trapezoid "minus" a box:

> 中文：描述复杂几何形状的另一种方法是使用所谓的“布尔”volume，以便使用单个volume而不是使用母子对来描述一件作品。这可以使描述更容易、更综合。下面的示例描述了如何使用 trpd 形状来定义 `trapeze_name` 中所示的形状，该形状基于由梯形“减去”方框组成的“布尔”volume：

    # V I S U A L I S A T I O N
    /vis/open OGLSX /vis/viewer/reset
    /vis/viewer/viewpointThetaPhi 60 60
    /vis/viewer/zoom 1
    /vis/viewer/set/style surface
    /vis/drawVolume /tracking/storeTrajectory 1
    /vis/scene/endOfEventAction accumulate
    /vis/viewer/update
    /vis/verbose 2
    /gate/geometry/enableAutoUpdate
    /gate/world/daughters/name                Volume_Name
    /gate/world/daughters/insert              box
    /gate/Volume_Name/geometry/setXLength     40 cm
    /gate/Volume_Name/geometry/setYLength     40 cm
    /gate/Volume_Name/geometry/setZLength     40 cm
    /gate/Volume_Name/vis/forceWireframe
    /gate/Volume_Name/daughters/name          trapeze_name
    /gate/Volume_Name/daughters/insert        trpd
    /gate/trapeze_name/geometry/setX1Length   23.3 mm
    /gate/trapeze_name/geometry/setY1Length   21.4 mm
    /gate/trapeze_name/geometry/setX2Length   23.3 mm
    /gate/trapeze_name/geometry/setY2Length   23.3 mm
    /gate/trapeze_name/geometry/setZLength    6. mm
    /gate/trapeze_name/geometry/setXBoxPos    0. mm
    /gate/trapeze_name/geometry/setYBoxPos    0. m
    /gate/trapeze_name/geometry/setZBoxPos    0.7501 mm
    /gate/trapeze_name/geometry/setXBoxLength 20.3 mm
    /gate/trapeze_name/geometry/setYBoxLength 20.3 mm
    /gate/trapeze_name/geometry/setZBoxLength 4.501 mm

![Figure 3: trapeze_name](../figures/trapeze_name.jpg)

*Side view of an extruded trapezoid based on a boolean solid. The contours in blue and dashed red represent the contours of the trapezoid and the box respectively*

> 中文：*基于布尔实体的挤压梯形的侧视图。蓝色和红色虚线的轮廓分别代表梯形和盒子的轮廓*

The new volume called *trapeze_name*, which is the daughter of the *Volume_Name* volume, is described with 5+6 parameters. The first 5 parameters relate to the trapezoid, whereas the last 6 parameters describe the extruded volume using a box shape.

> 中文：新的volume称为*trapeze_name*，它是*Volume_Name*volume的子代，用5+6个参数描述。前 5 个参数与梯形相关，而后 6 个参数描述使用盒子形状的挤压volume。

<a id="how-to-build-a-wedge-volume-如何建立-楔子-volume"></a>
##### How to build a "wedge" volume

**中文：如何建立“楔子”volume**

Gate provides the class **GateTrapCreator** to create and insert trapezoidal volumes into the geometry. To create a trapezoid, the user needs to specify eleven parameters (besides its name and material), which does not make it easy to use.

> 中文：Gate 提供了类**GateTrapCreator**来创建梯形volumes并将其插入到几何图形中。要创建梯形，用户需要指定十一个参数（除了名称和材质之外），这并不容易使用。

To model "slanted" crystals, a new class called **GateWedgeCreator** (derived from **G4Trap**) builds right angular wedges. As shown in `wedge2`, a wedge is defined by only three parameters that are easily understood:

> 中文：为了模拟“倾斜”晶体，一个名为 **GateWedgeCreator**（派生自 **G4Trap**）的新类构建了直角楔形。如`wedge2`所示，楔形仅由三个易于理解的参数定义：

1.  XLength: is the length of the wedge in the X direction.
2.  NarrowerXLength: is the length of the shorter side of the wedge in the X direction.
3.  YLength: is the length in the Y direction.
4.  ZLength: is the length in the Z direction.

中文：
1. XLength：是 X 方向上楔块的长度。
2. NarrowerXLength：是 X 方向上楔块短边的长度。
3. YLength：是Y方向的长度。
4. ZLength：是Z方向的长度。

![Figure 4: wedge2](../figures/wedge2.jpg)

*When a wedge is inserted, it is oriented as shown in this figure*

> 中文：*插入楔子后，其方向如图所示*

For instance, the following macro lines insert a wedge crystal as a daughter of a module:

> 中文：例如，以下宏行插入楔形晶体作为模块的子模块：

    /gate/module/daughters/name                wedge0 
    /gate/module/daughters/insert              wedge 
    /gate/wedge0/geometry/setXLength           10 mm 
    /gate/wedge0/geometry/setNarrowerXLength   8.921 mm 
    /gate/wedge0/geometry/setYLength           2.1620 mm 
    /gate/wedge0/geometry/setZLength           2.1620 mm 
    /gate/wedge0/setMaterial                   LSO 
    /gate/wedge0/vis/setColor                  yellow

<a id="how-to-build-a-tessellated-volume-如何构建-镶嵌-volume"></a>
##### How to build a "tessellated" volume

**中文：如何构建“镶嵌”volume**

In GATE, you have the possibility to create a tessellated volume from an STL file. STL is a common file format that uses triangular facets to define the surface of a three-dimensional object. This allows to simulate a complex geometry imported from a CAD software. The surface described in the STL file is used to create a volume in GATE using the Geant4 G4TessellatedSolid class. It's important to note that only one material is associated to a tessellated volume. You can use either ASCII or binary STL files.

> 中文：在GATE中，您可以从STL文件创建细分的volume。 STL 是一种常见的文件格式，它使用三角形面来定义三维对象的表面。这允许模拟从CAD软件导入的复杂几何形状。 STL 文件中描述的曲面用于使用 Geant4 G4TessellatedSolid 类在 GATE 中创建 volume。值得注意的是，只有一种材质与镶嵌的 volume 相关联。您可以使用ASCII或二进制STL文件。

/!\\ STL files are imported in GATE with a unit defined as mm.

> 中文：/!\\ STL 文件导入到GATE 中，单位定义为 mm。

Here is an example to create a tessellated volume from an STL file in a GATE macro:

> 中文：以下是从 GATE 宏中的 STL 文件创建细分的 volume 的示例：

    /gate/world/daughters/name                                        kidneyLeft
    /gate/world/daughters/insert                                      tessellated
    /gate/kidneyLeft/placement/setTranslation                         -265.3625 -121.5875 -842.16 mm
    /gate/kidneyLeft/geometry/setPathToSTLFile                        data/Label89.stl
    /gate/kidneyLeft/setMaterial                                      Kidney

Label89.stl being the STL file containing the triangular facets.

> 中文：Label89.stl 是包含三角形面的STL 文件。

Declaring other tessellated volumes (including daughters), one can create a complex geometry (for example kidneys) for accurate dosimetry:

> 中文：声明其他细分的volumes（包括子代），可以创建复杂的几何形状（例如肾脏）以进行精确的剂量测定：

![Figure 5: kidneys_STL](../figures/kidneys_STL.png)

The complete code used to generate this figure can be found in the GateContrib GitHub repository under [misc/geometry_STL/kidneys](https://github.com/OpenGATE/GateContrib/tree/master/misc/geometry_STL/kidneys).

> 中文：用于生成该图的完整代码可以在[misc/geometry_STL/kidneys](https://github.com/OpenGATE/GateContrib/tree/master/misc/geometry_STL/kidneys)下的GateContribGitHub存储库中找到。

<a id="how-to-build-a-tetmeshbox-volume-如何构建-tetmeshbox-volume"></a>
##### How to build a "TetMeshBox" volume

**中文：如何构建“TetMeshBox”volume**

The **TetMeshBox** volume is a box volume which contains a tetrahedral mesh. The tetrahedral mesh can be loaded from an '.ele/.node' file pair, which can be generated by [TetGen](http://www.tetgen.org), an open-source tetrahedral mesh generator. Please refer to the [TetGen manual](http://wias-berlin.de/software/tetgen/1.5/doc/manual/manual006.html) for a comprehensive explanation of the structure of '.ele' and '.node' files. An example usage of the TetMeshBox would look like this:

> 中文：**TetMeshBox** volume 是一个包含四面体网格的框 volume。四面体网格可以从“.ele/.node”文件对加载，该文件对可以由 [TetGen](http://www.tetgen.org)（一个开放式source四面体网格生成器）生成。请参阅[TetGen手册](http://wias-berlin.de/software/tetgen/1.5/doc/manual/manual006.html)以获取“.ele”和“.node”文件结构的全面说明。 TetMeshBox 的用法示例如下：

    /gate/world/daughters/name                    meshPhantom
    /gate/world/daughters/insert                  TetMeshBox
    /gate/meshPhantom/setMaterial                 Air
    /gate/meshPhantom/reader/setPathToELEFile     data/BodyHasHeart.ele
    /gate/meshPhantom/reader/setUnitOfLength      1.0 mm
    /gate/meshPhantom/setPathToAttributeMap       data/RegionAttributeTable.dat

Here, GATE would implicitly assume that two files exist, namely 'data/BodyHasHeart.node' and 'data/BodyHasHeart.ele'. The numerical values defined in those files are interpreted according to the 'setUnitOfLength' command. GATE assumes that the '.ele' input file defines a region attribute for each tetrahedron -- an integer attribute, which logically groups tetrahedra that form a sub-structure of the mesh. The user has to provide an 'attribute map', which defines material and colour for each region within the tetrahedral mesh. An attribute map is a txt-file and looks as follows:

> 中文：此处，GATE 将隐式假设存在两个文件，即“data/BodyHasHeart.node”和“data/BodyHasHeart.ele”。这些文件中定义的数值根据“setUnitOfLength”命令进行解释。 GATE 假设“.ele”输入文件为每个四面体定义了一个区域属性——一个整数属性，它在逻辑上对形成网格子结构的四面体进行分组。用户必须提供“属性图”，它定义四面体网格内每个区域的材质和颜色。属性映射是一个 txt 文件，如下所示：

    # [first region,    last region]    material    visible   r       g       b      alpha
    # ------------------------------------------------------------------------------------
    1                   1               Heart       true      1.00    0.0     0.0    1.0
    2                   3               Adipose     true      1.00    0.89    0.77   1.0

The first two columns refer to the region attributes defined in the '.ele' file.

> 中文：前两列引用“.ele”文件中定义的区域属性。

The size of the bounding box will adapt to the extent of the tetrahedral mesh and the material of the bounding box can be set via the 'setMaterial'. Here, a visual example of the TetMeshBox volume:

> 中文：边界框的大小将适应四面体网格的范围，并且边界框的材料可以通过“setMaterial”设置。这里是 TetMeshBox volume 的直观示例：

![Figure 6: tet_mesh_box](../figures/tet_mesh_box.png)

*tet_mesh_box.png*

> 中文：*tet_mesh_box.png*

The complete code used to generate this figure can be found in the GateContrib repository on Github under [misc/TetrahedralMeshGeometry](https://github.com/OpenGATE/GateContrib/tree/master/misc/TetrahedralMeshGeometry).

> 中文：用于生成该图的完整代码可以在 Github 上的GateContrib存储库中的[misc/TetrahedralMeshGeometry](https://github.com/OpenGATE/GateContrib/tree/master/misc/TetrahedralMeshGeometry)下找到。

<a id="repeating-a-volume-重复volume"></a>
## Repeating a volume

**中文：重复volume**

To create X identical volumes, there is no need to create X different volumes. Only one volume must be created and then repeated. There are four different ways to repeat a volume: the linear repeater, the ring repeater, the cubic array repeater and the quadrant repeater.

> 中文：要创建 X 个相同的volumes，无需创建 X 个不同的volumes。仅需创建并重复一个volume。有四种不同的方式来重复volume：线性中继器、环形中继器、立方阵列中继器和象限中继器。

To list the repeaters defined for the volume *Name_Volume*, use:

> 中文：要列出为 volume *Name_Volume* 定义的中继器，请使用：

    /gate/Name_Volume/repeaters/info

<a id="linear-repeater-线性中继器"></a>
### Linear repeater

**中文：线性中继器**

The linear repeater is appropriate to repeat a volume along a direction (X, Y or Z axis). To use the linear repeater, first select this type of repeater using:

> 中文：线性中继器适合沿一个方向（X、Y或Z轴）重复volume。要使用线性中继器，首先使用以下方法选择此类中继器：

    /gate/Name_Volume/repeaters/insert linear

Then define the number of times N the volume *Name_Volume* has to be repeated using:

> 中文：然后定义 volume *Name_Volume* 必须重复的次数 N：

    /gate/Name_Volume/linear/setRepeatNumber N

Finally, define the step and direction of the repetition using:

> 中文：最后，使用以下命令定义重复的步骤和方向：

    /gate/Name_Volume/linear/setRepeatVector 0. 0. dZ. mm

A step of dZ mm along the Z direction is defined.

> 中文：沿 Z 方向定义 dZ mm 的步长。

The "autoCenter" command allows the user to set the position of the repeated volumes:

> 中文：“autoCenter”命令允许用户设置重复volumes的位置：

    /gate/Name_Volume/linear/autoCenter true or false

The "true" option centers the group of repeated volumes around the position of the initial volume that has been repeated.

> 中文：“true”选项将重复的volumes组以已重复的初始volume的位置为中心。

The "false" option centers the first copy around the position of the initial volume that has been repeated. The other copies are created by offset. The default option is true.

> 中文：“false”选项将第一个副本以已重复的初始volume的位置为中心。其他副本是通过偏移量创建的。默认选项为 true。

![Figure 7: avant_linear](../figures/avant_linear.jpg)

*Illustration of the application of the linear repeater*

> 中文：*线性直放站应用图解*

![Figure 8: apres_linear](../figures/apres_linear.jpg)

*Illustration of the application of the linear repeater*

> 中文：*线性直放站应用图解*

- Example:

中文：
- 例子：

      /gate/hole/repeaters/insert          linear
      /gate/hole/linear/setRepeatNumber    12
      /gate/hole/linear/setRepeatVector    0. 4. 0. cm

The *hole* volume is repeated 12 times every 4 cm along the Y axis. The application of this linear repeater is illustrated in `avant_linear`.

> 中文：*孔*volume沿 Y 轴每 4 厘米重复 12 次。该线性中继器的应用如`avant_linear`所示。

<a id="ring-repeater-环形中继器"></a>
### Ring repeater

**中文：环形中继器**

The ring repeater makes it possible to repeat a volume along a ring. It is useful to build a ring of detectors in PET.

> 中文：环形中继器可以沿着环形重复volume。在 PET 中构建一个探测器环很有用。

To select the ring repeater, use:

> 中文：要选择响铃中继器，请使用：

    /gate/Name_Volume/repeaters/insert ring

To define the number of times *N* the volume *Name_Volume* has to be repeated, use:

> 中文：要定义 volume *Name_Volume* 必须重复的 *N* 次数，请使用：

    /gate/Name_Volume/ring/setRepeatNumber N

Finally, the axis around which the volume *Name_Volume* will be repeated must be defined by specifying two points using:

> 中文：最后，必须通过使用以下命令指定两个点来定义重复 volume *Name_Volume* 所围绕的轴：

    /gate/Name_Volume/ring/setPoint1 0. 1. 0. mm
    /gate/Name_Volume/ring/setPoint2 0. 0. 0. mm

The default rotation axis is the Z axis. Note that the default ring repetition goes counter clockwise.

> 中文：默认旋转轴为 Z 轴。请注意，默认铃声重复是逆时针方向的。

These three commands are enough to repeat a volume along a ring over 360°. However, the repeat action can be further customized using one or more of the following commands. To set the rotation angle for the first copy, use:

> 中文：这三个命令足以沿 360° 的环重复 volume。但是，可以使用以下一个或多个命令进一步自定义重复操作。要设置第一个副本的旋转角度，请使用：

    /gate/Name_Volume/ring/setFirstAngle x deg

The default angle is 0 deg.

> 中文：默认角度为 0 度。

To set the rotation angle difference between the first and the last copy, use:

> 中文：要设置第一个副本和最后一个副本之间的旋转角度差，请使用：

    /gate/Name_Volume/ring/setAngularSpan x deg

The default angle is 360 deg.

> 中文：默认角度为 360 度。

The AngularSpan, the FirstAngle and the RepeatNumber allow one to define the rotation angle difference between two adjacent copies (AngularPitch).

> 中文：AngularSpan、FirstAngle和RepeatNumber允许定义两个相邻副本（AngularPitch）之间的旋转角度差。

$`\frac{AngularSpan-FirstAngle}{RepeatNumber-1} = AngularPitch`$

> 中文：$`\frac{AngularSpan-FirstAngle}{RepeatNumber-1} = AngularPitch`$

To set the number of objects in the periodic structure, hence the periodicity, use:

> 中文：要设置周期性结构中的对象数量，即周期性，请使用：

    /gate/Name_Volume/ring/setModuloNumber M

When the volume auto-rotation option is enabled, the volume itself is rotated so that its axis remains tangential to the ring (see `autorotenable`). If this option is disabled, all repeated volumes keep the same orientation (see `autorotdisable`). The commands for enabling or disabling the auto-rotation option are:

> 中文：当启用volume自动旋转选项时，volume本身会旋转，使其轴保持与环相切（参见`autorotenable`）。如果禁用此选项，所有重复的volumes将保持相同的方向（参见`autorotdisable`）。启用或禁用自动旋转选项的命令是：

    /gate/Name_Volume/ring/enableAutoRotation
    /gate/Name_Volume/ring/disableAutoRotation

A volume can also be shifted along Z periodically. Each element of a sequence is shifted according to its position *inside* the sequence, defined as "j" below. In a sequence composed of $`M_{ModuloNumber}`$ elements, the shift values are defined as $`Zshift_{i} \quad \equiv \quad Zshift_{j}`$ where :

> 中文：volume也可以沿着Z周期性地移动。序列中的每个元素根据其在序列*内部*的位置进行移位，定义为下面的“j”。在由 $`M_{ModuloNumber}`$ 元素组成的序列中，移位值定义为 $`Zshift_{i} \quad \equiv \quad Zshift_{j}`$，其中：

- i is the position in the full ring
- j =(i % $`M_{ModuloNumber}`$)+1 is the position in a sequence, starting at 1.

中文：
- i 是在全环中的位置
- j =(i % $`M_{ModuloNumber}`$)+1 是序列中的位置，从 1 开始。

To set a shift and the value of this shift, use:

> 中文：要设置班次和该班次的值，请使用：

    /gate/Name_Volume/ring/setModuloNumber 1
    /gate/Name_Volume/ring/setZShift1 Z mm

Up to 8 shifts and different shift values can be defined (setZShift1 to setZShift8).

> 中文：最多可以定义 8 个移位和不同的移位值（setZShift1 到 setZShift8）。

Remark: This geometry description conforms to the document "List Mode Format Implementation: Scanner geometry description Version 4.1 M.Krieguer et al " and is fully described in the LMF output, in particular in the ASCII header file entry:

> 中文：备注：此几何描述符合文档“列表模式格式实现：扫描仪几何描述版本 4.1 M.Krieguer 等”，并在 LMF 输出中完整描述，特别是在 ASCII 头文件条目中：

z shift sector j mod $`M_{ModuloNumber}`$ : Zshift_j units

> 中文：z 平移扇区 j mod $`M_{ModuloNumber}`$ : Zshift_j 单位

Here j (j starting here at 0) stands for the $`n^{th.}`$ object being shifted each $`M_{ModuloNumber}`$ object. Each shift value introduced in the command line below corresponds to a new line in the .cch file.

> 中文：这里 j（j 从 0 开始）代表 $`n^{th.}`$ 对象被移动到每个 $`M_{ModuloNumber}`$ 对象。下面命令行中引入的每个移位值对应于 .cch 文件中的新行。

The LMF version 22.10.03 supports a geometry with a cylindrical symmetry. As an example, a repeater starting at 0 degree and finishing at 90 degree (a quarter of ring) will not be supported by the LMF output.

> 中文：LMF 版本 22.10.03 支持圆柱对称的几何形状。例如，LMF 输出不支持从 0 度开始并以 90 度（四分之一环）结束的中继器。

![Figure 9: autorotenable](../figures/autorotenable.jpg)

*Illustration of the application of the auto-rotation option*

> 中文：*自动旋转选项的应用说明*

![Figure 10: autorotdisable](../figures/autorotdisable.jpg)

*Illustration of the application of the ring-repeater when the auto-rotation option is disabled*

> 中文：*禁用自动旋转选项时环形中继器的应用说明*

- Example 1:

中文：
- 示例1：

      /gate/hole/repeaters/insert          ring
      /gate/hole/ring/setRepeatNumber      10
      /gate/hole/ring/setPoint1            0. 1. 0. mm
      /gate/hole/ring/setPoint2            0. 0. 0. mm

The *hole* volume is repeated 10 times around the Y axis. The application of this ring repeater is illustrated in `avant_ring`.

> 中文：*孔*volume围绕 Y 轴重复 10 次。该环形中继器的应用如`avant_ring`所示。

![Figure 11: avant_ring](../figures/avant_ring.jpg)

*Illustration of the application of the ring repeater*

> 中文：*环形中继器应用图解*

![Figure 12: apres_ring](../figures/apres_ring.jpg)

*Illustration of the application of the ring repeater*

> 中文：*环形中继器应用图解*

- Example 2:

中文：
- 示例2：

      /gate/rsector/repeaters/insert       ring
      /gate/rsector/ring/setRepeatNumber   20
      /gate/rsector/ring/setModuloNumber   2
      /gate/rsector/ring/setZShift1        -3500 mum
      /gate/rsector/ring/setZShift2        +3500 mum
      /gate/rsector/ring/enableAutoRotation

The *rsector* volume is repeated 20 times along a ring. The sequence length is 2, with the first and the second volume shifted by -3500 µ m and 3500 µ m respectively. The *rsector* volume could also include several volumes itself, each of them being duplicated, which is illustrated in `3ringscaps`.

> 中文：*rsector* volume 沿环重复 20 次。序列长度为 2，第一个和第二个 volume 分别移位 -3500 µ m 和 3500 µ m。 *rsector* volume 本身还可以包含多个volumes，每个volumes 都是重复的，如`3ringscaps` 所示。

<a id="cubic-array-repeater-立方阵列中继器"></a>
### Cubic array repeater

**中文：立方阵列中继器**

The cubic array repeater is appropriate to repeat a volume along one, two or three axes. It is useful to build a collimator for SPECT simulations.

> 中文：立方阵列重复器适合沿一个、两个或三个轴重复volume。构建用于 SPECT 模拟的准直器非常有用。

To select the cubic array repeater, use:

> 中文：要选择立方阵列中继器，请使用：

    /gate/Name_Volume/repeaters/insert cubicArray

To define the number of times *Nx, Ny and Nz* the volume *Name_Volume* has to be repeated along the X, Y and Z axes respectively, use:

> 中文：要定义 volume *Name_Volume* 必须分别沿 X、Y 和 Z 轴重复的 *Nx、Ny 和 Nz* 次数，请使用：

    /gate/hole/cubicArray/setRepeatNumberX Nx
    /gate/hole/cubicArray/setRepeatNumberY Ny
    /gate/hole/cubicArray/setRepeatNumberZ Nz

![Figure 13: 3ringscaps](../figures/3ringscaps.jpg)

*Example of a ring repeater with a shift. An array of 3 crystal matrices has been repeated 20 times with a modulo N=2 shift*

> 中文：*带移位的环形中继器示例。 3 个晶体​​矩阵的阵列已重复 20 次，模数 N=2 移位*

To define the step of the repetition *X mm*, *Y mm* and *Z mm* along the X, Y and Z axes respectively, use:

> 中文：要分别定义沿 X、Y 和 Z 轴的重复步骤 *X mm*、*Y mm* 和 *Z mm*，请使用：

    /gate/hole/cubicArray/setRepeatVector X Y Z mm

The autocentering options are available for the cubic array repeater. If a volume is initially at a position P, the set of volumes after the repeater has been applied is centered on P if autoCenter is true (default). If autoCenter is false, the first copy of the group is centered on P.

> 中文：自动居中选项可用于立方阵列中继器。如果 volume 最初位于位置 P，并且 autoCenter 为 true（默认），则应用中继器后的 volumes 集合将以 P 为中心。如果 autoCenter 为 false，则组的第一个副本以 P 为中心。

- Example:

中文：
- 例子：

      /gate/hole/repeaters/insert               cubicArray
      /gate/hole/cubicArray/setRepeatNumberX    1
      /gate/hole/cubicArray/setRepeatNumberY    5
      /gate/hole/cubicArray/setRepeatNumberZ    2
      /gate/hole/cubicArray/setRepeatVector     0. 5. 15. cm

The *hole* volume is repeated 5 times each 5 cm along the Y axis and twice each 15 cm along the Z axis. The application of this cubic array repeater is illustrated in figure `avant_cubic`.

> 中文：*孔*volume沿 Y 轴每 5 厘米重复 5 次，沿 Z 轴每 15 厘米重复两次。该立方阵列中继器的应用如图`avant_cubic`所示。

![Figure 14: avant_cubic](../figures/avant_cubic.jpg)

*Illustration of the application of the cubic array repeater*

> 中文：*立方阵列中继器应用图解*

![Figure 15: apres_cubic](../figures/apres_cubic.jpg)

*Illustration of the application of the cubic array repeater (after)*

> 中文：*立方阵列中继器应用图解（后）*

<a id="quadrant-repeater-象限中继器"></a>
### Quadrant repeater

**中文：象限中继器**

The quadrant repeater is appropriate to repeat a volume in a triangle-like pattern similar to that of a Derenzo resolution phantom.

> 中文：象限重复器适合以类似于 Derenzo 分辨率模型的三角形图案重复 volume。

To select the quadrant repeater, use:

> 中文：要选择象限中继器，请使用：

    /gate/Name_Volume/repeaters/insert quadrant

To define the number of repetition lines, use:

> 中文：要定义重复行数，请使用：

    /gate/hole/quadrant/setLineNumber X

To define the orientation of the quadrant (the direction of line repetition), use:

> 中文：要定义象限的方向（线重复的方向），请使用：

    /gate/hole/quadrant/setOrientation N deg

To define the distance between adjacent copies, use:

> 中文：要定义相邻副本之间的距离，请使用：

    /gate/hole/quadrant/setCopySpacing xx cm

To define the maximum range of the repeater which is the maximum distance between a copy and the original volume, use:

> 中文：要定义中继器的最大范围（即副本与原始 volume 之间的最大距离），请使用：

    /gate/hole/quadrant/setMaxRange xx cm

This command can be used to remove corner-copies that would fall outside your phantom

> 中文：此命令可用于删除位于模型之外的角落副本

- Example:

中文：
- 例子：

      /gate/hole/repeaters/insert           quadrant
      /gate/hole/quadrant/setLineNumber     5
      /gate/hole/quadrant/setOrientation    90 deg
      /gate/hole/quadrant/setCopySpacing    6 cm
      /gate/hole/quadrant/setMaxRange       30 cm

The *hole* volume is repeated in a triangle-like pattern. The application of this quadrant repeater is illustrated in `avant_linear`.

> 中文：*孔*volume以类似三角形的图案重复。该象限中继器的应用如`avant_linear`所示。

![Figure 16: avant_quadrant](../figures/avant_quadrant.jpg)

*Illustration of the application of the cubic array repeater*

> 中文：*立方阵列中继器应用图解*

![Figure 17: apres_quadrant](../figures/apres_quadrant.jpg)

*Illustration of the application of the cubic array repeater (after)*

> 中文：*立方阵列中继器应用图解（后）*

Remark: The repeaters that are applied to the *Name_Volume* volume can be listed using:

> 中文：备注：适用于 *Name_Volume* volume 的中继器可以使用以下方式列出：

    /gate/Name_Volume/repeaters/list

<a id="sphere-repeater-球体中继器"></a>
### Sphere repeater

**中文：球体中继器**

The sphere repeater makes it possible to repeat a volume along a spherical ring. It is useful to build rings of detectors for PET scanners having gantry of spherical shape (e.g. SIEMENS Ecat Accel, Hi-Rez, ....)

> 中文：球体中继器可以沿着球环重复volume。为具有球形龙门架的 PET 扫描仪构建探测器环非常有用（e.g. SIEMENS Ecat Accel、Hi-Rez，...）

To select the sphere repeater, use:

> 中文：要选择球体中继器，请使用：

    /gate/Name_Volume/repeaters/insert sphere

Then, the radius R of the sphere can be set using:

> 中文：然后，可以使用以下命令设置球体的半径 R：

    /gate/Name_Volume /sphere/setRadius X cm

To define the number of times N1 and N2 the volume *Name_Volume* has to repeated in the transaxial plane and the axial plane respectively, use:

> 中文：要定义 volume *Name_Volume* 必须分别在横轴平面和轴向平面中重复的 N1 和 N2 次数，请使用：

    /gate/Name_Volume/sphere/setRepeatNumberWithTheta N1
    /gate/Name_Volume/sphere/setRepeatNumberWithPhi N2

To set the rotation angle difference between two adjacent copies in the transaxial direction, use:

> 中文：要设置两个相邻副本在横轴方向上的旋转角度差，请使用：

    /gate/Name_Volume/sphere/setThetaAngle x deg

To set the rotation angle difference between two adjacent copies in the axial direction, use:

> 中文：要设置轴向方向上两个相邻副本之间的旋转角度差，请使用：

    /gate/Name_Volume/sphere/setPhiAngle y deg

![Figure 18: sphere_lazaro_0](../figures/sphere_lazaro_0.jpg)

*Illustration of the application of the sphere repeater*

> 中文：*球体中继器应用图解*

The replicates of the volume *Name_Volume* will be placed so that its axis remains tangential to the ring.

> 中文：volume *Name_Volume* 的复制品将被放置，使其轴保持与环相切。

Example `sphere_lazaro_0`:

> 中文：示例`sphere_lazaro_0`：

    /gate/block/repeaters/insert                   sphere
    /gate/block/sphere/setRadius                   25. cm
    /gate/block/sphere/setRepeatNumberWithTheta    10
    /gate/block/sphere/setRepeatNumberWithPhi      3
    /gate/block/setThetaAngle                      36 deg
    /gate/block/setThetaAngle                      20 deg

The block volume is repeated 10 times along the transaxial plane, with a rotation angle between two neighbouring blocks of 36 deg, and is repeated 3 times in the axial direction with a rotation angle between two neighbouring blocks of 20 deg. The sphere defined here has a 25 cm radius.

> 中文：块volume沿着横轴平面重复10次，两个相邻块之间的旋转角度为36度，并且沿着轴向方向重复3次，两个相邻块之间的旋转角度为20度。此处定义的球体半径为 25 厘米。

<a id="generic-repeater-通用中继器"></a>
### Generic repeater

**中文：通用中继器**

It is also possible to repeat a volume according to a list of transformations (rotation and translation). The time column is ignored by the generic repeater.

> 中文：还可以根据变换列表（旋转和平移）重复volume。通用中继器会忽略时间列。

The following macros read the transformations into a simple text file:

> 中文：以下宏将转换读取到简单的文本文件中：

    /gate/myvolume/repeaters/insert                       genericRepeater
    /gate/myvolume/genericRepeater/setPlacementsFilename  data/myvolume.placements
    /gate/myvolume/genericRepeater/useRelativeTranslation 1

The text file "myvolume.placements" is composed as follows:

> 中文：文本文件“myvolume.placements”的组成如下：

    ###### List of placement (translation and rotation)
    ###### Column 1      is time in seconds
    ###### Column 2      is rotationAngle in degree
    ###### Columns 3,4,5 are rotation axis 
    ###### Columns 6,7,8 are translation in mm
    Time     s
    Rotation deg
    Translation mm
    0      0       0 1 0       0 0 10
    0      10      0 1 0       0 0 10
    0      15      0 1 0       0 0 20

- line with \# are ignored
- first word must be Time followed with the units
- next words must be Rotation then Translation followed with the units (deg and mm here)
- Rotation are described with 4 columns, the first for the angle, three others for the rotation axis
- Translation are described with X Y Z.
- using "useRelativeTranslation 1" (default) allows to compose the transformation according to the initial volume translation. If set to 0, the transformation is set as is (in the coordinate system of the mother volume).

中文：
- 带有 \# 的行将被忽略
- 第一个单词必须是时间，后跟单位
- 接下来的单词必须是“旋转”，然后是“平移”，后跟单位（此处为度和毫米）
- 旋转用 4 列描述，第一列表示角度，其他三列表示旋转轴
- 翻译用 X Y Z 描述。
- 使用“useRelativeTranslation 1”（默认）允许根据初始volume翻译来组合转换。如果设置为 0，则变换按原样设置（在母体volume的坐标系中）。

See example `gatert-label`

> 中文：参见示例`gatert-label`

<a id="placing-a-volume-放置-volume"></a>
## Placing a volume

**中文：放置 volume**

The position of the volume in the geometry is defined using the sub-tree:

> 中文：几何中volume的位置是使用子树定义的：

    /placement/

Three types of placement are available: translation, rotation and alignment.

> 中文：可以使用三种放置类型：平移、旋转和对齐。

<a id="translation-翻译"></a>
### Translation

**中文：翻译**

To translate the *Name_Volume* volume along the X direction by x cm, the command is:

> 中文：要将 *Name_Volume* volume 沿 X 方向平移 x 厘米，命令为：

    /gate/Name_Volume/placement/setTranslation x. 0. 0. cm

The position is always given with respect to the center of the mother volume.

> 中文：该位置始终相对于母亲volume的中心给出。

To set the Phi angle (in XY plane) of the translation vector, use:

> 中文：要设置平移向量的 Phi 角（在 XY 平面中），请使用：

    /gate/Name_Volume/placement/setPhiOfTranslation N deg

To set the Theta angle (with regard to the Z axis) of the translation vector, use:

> 中文：要设置平移向量的 Theta 角（相对于 Z 轴），请使用：

    /gate/Name_Volume/placement/setThetaOfTranslation N deg

To set the magnitude of the translation vector, use:

> 中文：要设置平移向量的大小，请使用：

    /gate/Name_Volume/placement/setMagOfTranslation xx cm

- Example:

中文：
- 例子：

      /gate/Phantom/placement/setTranslation           1. 0. 0. cm
      /gate/Phantom/placement/setMagOfTranslation      10. cm

The *Phantom* volume is placed at 10 cm, 0 cm and 0 cm from the center of the mother volume (here the *world* volume). The application of this translation placement is illustrated in `avant_place`.

> 中文：*幻影* volume 放置在距母亲volume（此处为*世界*volume）中心 10 厘米、0 厘米和 0 厘米处。 `avant_place` 中说明了此翻译位置的应用。

![Figure 19: avant_place](../figures/avant_place.jpg)

*Illustration of the translation placement*

> 中文：*翻译位置说明*

![Figure 20: place_transl](../figures/place_transl.jpg)

*Illustration of the translation placement*

> 中文：*翻译位置说明*

<a id="rotation-旋转"></a>
### Rotation

**中文：旋转**

To rotate the *Name_Volume* volume by *N* degrees around the *X* axis, the commands are:

> 中文：要将 *Name_Volume* volume 绕 *X* 轴旋转 *N* 度，命令为：

    /gate/Name_Volume/placement/setRotationAxis    X 0 0
    /gate/Name_Volume/placement/setRotationAngle   N deg
    /gate/Name_Volume/placement/setAxis            0 1 0

The default rotation axis is the Z axis.

> 中文：默认旋转轴为 Z 轴。

- Example:

中文：
- 例子：

      /gate/Phantom/placement/setRotationAxis        0 1 0 
      /gate/Phantom/placement/setRotationAngle       90 deg

The *Phantom* volume is rotated by 90 degrees around the Y axis. The application of this rotation placement is illustrated in `Avant_rot`.

> 中文：*Phantom* volume 绕 Y 轴旋转 90 度。 `Avant_rot`中说明了这种旋转放置的应用。

![Figure 21: Avant_rot](../figures/Avant_rot.jpg)

*Illustration of the rotation placement*

> 中文：*旋转放置图示*

![Figure 22: apres_rot](../figures/place_rot.jpg)

*Illustration of the rotation placement*

> 中文：*旋转放置图示*

<a id="alignment-结盟"></a>
### Alignment

**中文：结盟**

Using the alignment command, a volume having an axis of symmetry (cylinder, ellipso, cone and hexagone) can be aligned parallel to one of the three axes of the axis system.

> 中文：使用对齐命令，具有对称轴（圆柱、椭圆、圆锥和六边形）的volume可以平行于轴系的三个轴之一对齐。

To align the *Name_Volume* volume along the X axis, use:

> 中文：要沿 X 轴对齐 *Name_Volume* volume，请使用：

    /gate/Name_Volume/placement/alignToX

The rotation parameters of the *Name_Volume* volume are then set to +90 degree around the Y axis.

> 中文：然后将 *Name_Volume* volume 的旋转参数设置为绕 Y 轴 +90 度。

To align the *Name_Volume* volume along the Y axis, use:

> 中文：要沿 Y 轴对齐 *Name_Volume* volume，请使用：

    /gate/Name_Volume/placement/alignToY

The rotation parameters of the *Name_Volume* volume are then set to -90 degree around the X axis.

> 中文：然后将 *Name_Volume* volume 的旋转参数设置为绕 X 轴 -90 度。

To align the *Name_Volume* volume along the Z axis (default axis of rotation) use:

> 中文：要沿 Z 轴（默认旋转轴）对齐 *Name_Volume* volume，请使用：

    /gate/Name_Volume/placement/alignToZ

The rotation parameters of the *Name_Volume* volume are then set to 0 degree.

> 中文：然后将 *Name_Volume* volume 的旋转参数设置为 0 度。

<a id="special-example-wedge-volume-and-opet-scanner-特殊示例-wedge-volume-和-opet-扫描仪"></a>
### Special example: Wedge volume and OPET scanner

**中文：特殊示例：Wedge volume 和 OPET 扫描仪**

The wedge is always created as shown in `wedge2`, that is with the slanted plane oriented towards the positive X direction. If one needs to have it oriented differently, one could, for instance, rotate it:

> 中文：楔形始终按`wedge2`所示创建，即倾斜平面朝向正 X 方向。例如，如果需要将其定向为不同的方向，则可以旋转它：

    /gate/wedge0/placement/setRotationAxis 0 1 0
    /gate/wedge0/placement/setRotationAngle 180 deg

The center of a wedge in the Y and Z directions are simply

> 中文：楔形在 Y 和 Z 方向上的中心很简单

$`\frac{setYLength}{2}, \frac{setZLength}{2}`$

> 中文：$`\frac{setYLength}{2}, \frac{setZLength}{2}`$

respectively. For the X direction, the center is located such that

> 中文：分别。对于 X 方向，中心的位置使得

$`2 \Delta = \frac{setXLength + setNarrowerXLength}{2}`$

> 中文：$`2 \Delta = \frac{setXLength + setNarrowerXLength}{2}`$

where Delta is the length of the wedge across the middle of the Y direction, as shown in `wedge2d`.

> 中文：其中 Delta 是楔形穿过 Y 方向中部的长度，如`wedge2d`中所示。

![Figure 23: wedge2d](../figures/wedge2d.jpg)

*Center of wedge*

> 中文：*楔形中心*

Wedge crystals are used to build the OPET scanner, in which the scanner ring geometry approximates a true circular ring.

> 中文：楔形晶体用于构建OPET扫描仪，其中扫描仪环的几何形状近似于真正的圆环。

By knowing the radius gantry R and the length of the longest crystal, it is possible to arrange a series of 8 crystals with varying the lengths as shown in `opetblock`.

> 中文：通过了解机架半径 R 和最长晶体的长度，可以排列一系列具有不同长度的 8 个晶体，如`opetblock`所示。

![Figure 24: opetblock](../figures/opetblock.jpg)

*A block approximating a true circular geometry*

> 中文：*近似真实圆形几何形状的块*

It is first necessary to create by-hand the first row of crystals. This is accomplished by first creating a module just big enough to contain one row of wedge crystals:

> 中文：首先需要手工制作第一排晶体。这是通过首先创建一个足够大以包含一排楔形晶体的模块来完成的：

    /gate/rsector/daughters/name        module
    /gate/rsector/daughters/insert      box
    /gate/module/geometry/setXLength    10 mm
    /gate/module/geometry/setYLength    17.765 mm
    /gate/module/geometry/setZLength    2.162 mm
    /gate/module/setMaterial            Air

![Figure 25: OPET2](../figures/OPET2.jpg)

*The OPET scanner*

> 中文：*OPET扫描仪*

Then, a box that will contain the first wedge crystal is located inside the module:

> 中文：然后，包含第一个楔形晶体的盒子位于模块内部：

    /gate/module/daughters/name                  crystal0
    /gate/module/daughters/insert                box
    /gate/crystal0/geometry/setXLength           10 mm
    /gate/crystal0/geometry/setYLength           2.1620 mm
    /gate/crystal0/geometry/setZLength           2.1620 mm
    /gate/crystal0/placement/setTranslation      0. -7.8015 0. mm
    /gate/crystal0/setMaterial                   Air
    /gate/crystal0/vis/setColor                  black
    /gate/crystal0/vis/setVisible                false

Finally, the actual crystal is placed inside its box:

> 中文：最后，将实际的水晶放入盒子内：

    /gate/crystal0/daughters/name                LSO0
    /gate/crystal0/daughters/insert              wedge
    /gate/LSO0/geometry/setXLength               10 mm
    /gate/LSO0/geometry/setNarrowerXLength       8.921 mm
    /gate/LSO0/geometry/setYLength               2.1620 mm
    /gate/LSO0/geometry/setZLength               2.1620 mm
    /gate/LSO0/placement/setRotationAxis         0 1 0
    /gate/LSO0/placement/setRotationAngle        180 deg
    /gate/LSO0/placement/setTranslation          0.2698 0. 0. mm
    /gate/LSO0/setMaterial                       BGO

It is necessary to locate each crystal in separate "layers".

> 中文：有必要将每个晶体放置在单独的“层”中。

The last two steps are repeated for each crystal inside the module. Then the module is repeated along the Z axis and the block is repeated 6 times around the center of the scanner.

> 中文：对模块内的每个晶体重复最后两个步骤。然后模块沿 Z 轴重复，块围绕扫描仪中心重复 6 次。

`OPET2` shows the final OPET scanner.

> 中文：`OPET2` 显示最终的OPET 扫描仪。

<a id="moving-a-volume-移动volume"></a>
## Moving a volume

**中文：移动volume**

The GEANT geometry architecture requires the geometry to be static during a simulation. However, the typical duration of a single event (*e.g.* ps for the particle transport, µs for scintillation, or ms for the response of the electronics) is very short when compared to most of the geometrical changes to be modeled (*e.g.* movements of the phantom or of the detector or bio-kinetics). Therefore, the elements of the geometry are considered to be at rest during each time-step. Between every time-step, the position and the orientation of a subset of daughter volumes can be changed to mimic a movement such as a rotation or a translation. These displacements are parametrized by their velocity. Hence, the amplitude of the volume displacement is deduced from the duration of the time-step multiplied by the velocity of the displacement.

> 中文：GEANT几何架构要求几何在simulation期间保持静态。然而，与要建模的大多数几何变化（*e.g.* 体模或探测器或生物动力学的运动）相比，单个事件的典型持续时间（*e.g.* ps 用于粒子传输，μs 用于闪烁，或 ms 用于电子设备响应）非常短。因此，几何元素在每个时间步长期间被认为是静止的。在每个时间步之间，子volumes的子集的位置和方向可以改变以模仿诸如旋转或平移之类的运动。这些位移由它们的速度参数化。因此，volume位移的幅度是根据时间步长乘以位移速度得出的。

Given the speed of the components of the geometry, it is the responsibility of the user to set the time step duration short enough in order to produce smooth changes.

> 中文：考虑到几何体组件的速度，用户有责任将时间步持续时间设置得足够短，以便产生平滑的变化。

A volume can be moved during a simulation using five types of motion: rotation, translation, orbiting, wobbling and eccentric rotation, as explained below.

> 中文：volume可以在simulation期间使用五种运动类型来移动：旋转、平移、绕轨道运行、摆动和偏心旋转，如下所述。

<a id="translation-翻译-2"></a>
### Translation

**中文：翻译**

To translate a *Name_Volume* volume during the simulation, the commands are:

> 中文：要在 simulation 期间翻译 *Name_Volume* volume，命令为：

    /gate/Name_Volume/moves/insert translation
    /gate/Name_Volume/translation/setSpeed x 0 0 cm/s

where x is the speed of translation and the translation is performed along the X axis. These commands can be useful to simulate table motion during a scan for instance.

> 中文：其中 x 是平移速度，平移沿 X 轴执行。例如，这些命令可用于模拟扫描期间的工作台运动。

- Example:

中文：
- 例子：

      /gate/Table/moves/insert           translation
      /gate/Table/translation/setSpeed   0 0 1 cm/s

The *Table* volume is translated along the Z axis with a speed of 1 cm per second.

> 中文：*表* volume 沿 Z 轴以每秒 1 厘米的速度平移。

<a id="rotation-旋转-2"></a>
### Rotation

**中文：旋转**

To rotate a *Name_Volume* volume around an axis during the simulation, with a speed of N degrees per second, the commands are:

> 中文：要在 simulation 期间以每秒 N 度的速度绕轴旋转 *Name_Volume* volume，命令为：

    /gate/Name_Volume/moves/insert rotation
    /gate/Name_Volume/rotation/setSpeed N deg/s
    /gate/Name_Volume/rotation/setAxis 0 y 0

- Example:

中文：
- 例子：

      /gate/Phantom/moves/insert         rotation
      /gate/Phantom/rotation/setSpeed    1 deg/s
      /gate/Phantom/rotation/setAxis     0 1 0

The *Phantom* volume rotates around the Y axis with a speed of 1 degree per second.

> 中文：*Phantom* volume 绕 Y 轴以每秒 1 度的速度旋转。

<a id="orbiting-轨道运行"></a>
### Orbiting

**中文：轨道运行**

Rotating a volume around any axis during a simulation is possible using the orbiting motion. This motion is needed to model the camera head rotation in SPECT. To rotate the *Name_Volume* volume around the X axis with a speed of N degrees per second, the commands are:

> 中文：在simulation期间可以使用轨道运动使volume围绕任何轴旋转。需要此运动来模拟SPECT中的摄像头旋转。要以每秒 N 度的速度绕 X 轴旋转 *Name_Volume* volume，命令为：

    /gate/SPECThead/moves/insert orbiting
    /gate/SPECThead/orbiting/setSpeed N. deg/s
    /gate/SPECThead/orbiting/setPoint1 0 0 0 cm
    /gate/SPECThead/orbiting/setPoint2 1 0 0 cm

The last two commands define the rotation axis.

> 中文：最后两个命令定义旋转轴。

It is possible to enable or disable the volume auto-rotation option using:

> 中文：可以使用以下命令启用或禁用volume自动旋转选项：

    /gate/Name_Volume/orbiting/enableAutoRotation
    /gate/Name_Volume/orbiting/disableAutoRotation

Example:

> 中文：例子：

    /gate/camera_head/moves/insert            orbiting
    /gate/camera_head/orbiting/setSpeed       1. deg/s
    /gate/camera_head/orbiting/setPoint1      0 0 0 cm
    /gate/camera_head/orbiting/setPoint2      0 0 1 cm

The *camera_head* volume is rotated around the Z axis during the simulation with a speed of 1 degree per second.

> 中文：*camera_head* volume在simulation期间绕Z轴以每秒1度的速度旋转。

<a id="wobbling-摇晃"></a>
### Wobbling

**中文：摇晃**

The wobbling motion enables an oscillating translation movement to the volume.

> 中文：摆动运动可以实现到volume的振荡平移运动。

This motion is needed to mimic the behavior of certain PET scanners that wobble to increase the spatial sampling of the data during the acquisition.

> 中文：需要这种运动来模仿某些 PET 扫描仪的行为，这些扫描仪会摆动以增加采集过程中数据的空间采样。

The movement that is modeled is defined by $`dM(t) = A . sin (2.PI.f.t + phi)`$ where dM(t) is the translation vector at time t, A is the maximum displacement vector, f is the movement frequency, phi is the phase at t=0, and t is the time.

> 中文：建模的运动由 $`dM(t) = A . sin (2.PI.f.t + phi)`$ 定义，其中 dM(t) 是时间 t 时的平移向量，A 是最大位移向量，f 是运动频率，phi 是 t=0 时的相位，t 是时间。

To set the parameters of that equation, use:

> 中文：要设置该方程的参数，请使用：

    /gate/Name_Volume/moves/insert osc-trans

To set the amplitude vector of the oscillating translation:

> 中文：要设置振荡平移的幅度矢量：

    /gate/Name_Volume/osc-trans/setAmplitude x. 0. 0. cm

To set the frequency of the oscillating translation:

> 中文：要设置振荡平移的频率：

    /gate/Name_Volume/osc-trans/setFrequency N Hz

To set the period of the oscillating translation:

> 中文：要设置振荡平移的周期：

    /gate/Name_Volume/osc-trans/setPeriod N s

To set the phase at t=0 of the oscillating translation:

> 中文：要将振荡平移的相位设置为 t=0：

    /gate/Name_Volume/osc-trans/setPhase N deg

- Example:

中文：
- 例子：

      /gate/crystal/moves/insert               osc-trans
      /gate/crystal/osc-trans/setAmplitude     10. 0. 0. cm
      /gate/crystal/osc-trans/setFrequency     50 Hz
      /gate/crystal/osc-trans/setPeriod        1 s
      /gate/crystal/osc-trans/setPhase         90 deg

In this example, the movement that is modeled is defined by $`dM(t) = 10 . sin (100.PI.t + 90)`$

> 中文：在此示例中，建模的运动由 $`dM(t) = 10 . sin (100.PI.t + 90)`$ 定义

<a id="eccentric-rotation-偏心旋转"></a>
### Eccentric rotation

**中文：偏心旋转**

The eccentric rotation motion enables an eccentric rotation movement of the volume. It is a particular case of the orbiting movement. To set the object in eccentric position (X-Y-Z) and rotate it around the OZ lab frame axis, use:

> 中文：偏心旋转运动使得volume能够进行偏心旋转运动。这是轨道运动的一个特例。要将对象设置在偏心位置 (X-Y-Z) 并绕 OZ 实验室框架轴旋转，请使用：

    /gate/Name_Volume/moves/insert eccent-rot

To set the shifts in the X-Y-Z directions:

> 中文：要设置 X-Y-Z 方向的平移：

    /gate/Name_Volume/eccent-rot/setShiftXYZ x y z cm

To set the orbiting angular speed:

> 中文：设置轨道角速度：

    /gate/Name_Volume/eccent-rot/setSpeed N deg/s

Remark: This particular move is closely related to the LMF definition since the move parameters (shifts in all 3 directions and angular speed) are propagated in the .cch header.

> 中文：备注：此特定移动与 LMF 定义密切相关，因为移动参数（所有 3 个方向上的移动和角速度）在 .cch 标头中传播。

- Example:

中文：
- 例子：

      /gate/crystal/moves/insert                 eccent-rot
      /gate/crystal/eccent-rot/setShiftXYZ       5. 0. 0. cm
      /gate/crystal/eccent-rot/setSpeed          10 deg/s

The *crystal* volume is placed at 10 cm, 0 cm and 0 cm from the center of its mother volume and will rotate around the Z axis during the simulation with a speed of 10 degrees per second.

> 中文：*晶体* volume 放置在距其母体volume 中心 10 厘米、0 厘米和 0 厘米处，并在simulation 期间绕 Z 轴以每秒 10 度的速度旋转。

<a id="generic-move-通用动作"></a>
### Generic move

**中文：通用动作**

A volume can be move at given time value thanks to the following macros:

> 中文：由于以下宏，volume 可以在给定时间值移动：

    /gate/myvolume/moves/insert                       genericMove
    /gate/myvolume/genericMove/setPlacementsFilename  data/myvolume.placements

In the same idea than `generic_repeater-label`, the placements file contains the transformations (rotation, translation) and the time value where this transformations is applied:

> 中文：与 `generic_repeater-label` 的想法相同，放置文件包含变换（旋转、平移）以及应用此变换的时间值：

    ###### List of placement (translation and rotation) according to time
    ###### Column 1      is Time in s (second)
    ###### Column 2      is rotationAngle in degree
    ###### Columns 3,4,5 are rotation axis
    ###### Columns 6,7,8 are translation in mm
    Time s
    Rotation deg
    Translation mm
    0           0      0 1 0      0  0 100
    250.7       3      0 1 0      0 10 100
    492.9       4      0 1 0      0 20 100
    742.9       8      0 1 0      30 0 100

*WARNING*. The time values given here do not necessarily correspond to simulation's *run*. The real runs are defined with the time slices (see `eighth_step_starting_an_acquisition-label` for example). At each new run, GATE looks into the time-placements list and chooses the one that corresponds to the starting time of the run. It leads that some placements can be not applied (if one run start before the placement time and the next run start after the next placement time). If run time is after the last placements time in the list, the last placements is applied.

> 中文：*WARNING*。此处给出的时间值不一定对应于simulation的*run*。实际运行是用时间片定义的（例如参见`eighth_step_starting_an_acquisition-label`）。在每次新的运行中，GATE都会查看时间安排列表并选择与运行开始时间相对应的列表。这会导致某些放置无法应用（如果一次运行在放置时间之前开始，而下一次运行在下一个放置时间之后开始）。如果运行时间晚于列表中的最后一个放置时间，则应用最后一个放置。

See example `gatert-label`

> 中文：参见示例`gatert-label`

<a id="generic-repeater-move-通用中继器移动"></a>
### Generic repeater move

**中文：通用中继器移动**

You can combine generic repeater and generic move to allow different repeated configurations according to time. This is for example useful to describe multi-leaf collimator from a single leaf which is repeated at different positions, and which move according to each beam:

> 中文：您可以将通用中继器和通用移动结合起来，以允许根据时间进行不同的重复配置。例如，这对于描述单叶的多叶准直器非常有用，该多叶准直器在不同位置重复，并且根据每个光束移动：

    /gate/myvolume/moves/insert                               genericRepeaterMove
    /gate/myvolume/genericRepeaterMove/setPlacementsFilename  data/myvolume.placements
    /gate/myvolume/genericRepeaterMove/useRelativeTranslation 1

    ###### List of placement (translation and rotation)
    ###### Column 1      is rotationAngle in degree
    ###### Columns 2,3,4 are rotation axis
    ###### Columns 5,6,7 are translation in mm
    Time s
    NumberOfPlacements 3
    Rotation deg
    Translation mm
    #Time  # Placement 1             # Placement 2           # Placement 3
    0      10  0 1 0  20  0  0       10 0 1 0   80  0  0     10 0 1 0    -60  0  0
    1      20  0 1 0  20 10  0       20 0 1 0   80 10  0     20 0 1 0    -60 10  0
    2      30  1 1 0  20  0  0       30 1 1 0   80  0  0     30 1 1 0    -60  0  0
    4      40  0 1 1  20  0 40       40 0 1 1   80  0 40     40 0 1 1    -60  0 40

The 'NumberOfPlacements' is needed to indicate how many different repetition are performed at each motion.

> 中文：需要“NumberOfPlacements”来指示每个动作执行了多少次不同的重复。

<a id="updating-the-geometry-更新几何图形"></a>
## Updating the geometry

**中文：更新几何图形**

Updating the geometry is needed to take into account any change in the geometry. It also refreshes the display window. The geometry can be updated with the following command:

> 中文：需要更新几何图形以考虑几何图形的任何变化。它还会刷新显示窗口。可以使用以下命令更新几何图形：

    /gate/geometry/rebuild

<!-- Source: materials.rst -->

<a id="materials-材料"></a>
# Materials

**中文：材料**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="the-gate-material-database-gate材料数据库"></a>
## The Gate material database

**中文：Gate材料数据库**

The primary method for defining the properties of the materials used in Gate is by a materials database. This file holds all the information required for Gate to assign the nuclear properties from the Geant4 data sets, and is easily modified by the user. The OpenGate collaboration supplies a fairly extensive listing of materials in this file as part of Gate. This chapter describes the details of how to modify this database.

> 中文：定义 Gate 中使用的材料属性的主要方法是通过材料数据库。该文件包含 Gate 从 Geant4 数据集中分配核属性所需的所有信息，并且用户可以轻松修改。 OpenGate 协作在此文件中提供了相当广泛的材料列表，作为 Gate 的一部分。本章详细介绍如何修改此数据库。

As alluded to in the previous paragraph, there exists an alternate method for materials definitions. As discussed in previous chapters, Gate scripts are developed from Geant4 C++ data classes in order to simplify and standardize input for Geant4. As a result, materials definitions can be written and compiled in C++ directly using the Geant4 tools. Specifying materials in this manner is beyond the scope of this document. For those interested in direct access to Geant4's materials should refer to the *Geant4 User's Guide: For Application Developers* and the *Geant4 User's Guide: For Toolkit Developers* for more detailed information.

> 中文：正如上一段提到的，存在另一种材料定义方法。如前几章所述，Gate 脚本是从 Geant4 C++ 数据类开发的，以便简化和标准化 Geant4 的输入。因此，可以使用Geant4工具直接用 C++ 编写和编译材料定义。以这种方式指定材料超出了本文档的范围。对于那些有兴趣直接访问 Geant4 材料的人，请参阅 *Geant4 用户指南：针对应用程序开发人员* 和 *Geant4 用户指南：针对工具包开发人员* 了解更多详细信息。

The material database contains two Geant4 structures called elements and materials that are used to define the physical properties of the atoms, molecules, and compounds. In contrast with Geant4, Gate does not use isotopic abundances. This omission has little bearing on Gate applications because isotopic abundances are unimportant in low to mid energy photon and charged particle interactions. In fact, this distinction is only important for enriched or depleted materials interacting with neutrons or, high energy (\>5 MeV) photons or charged particles.

> 中文：材料数据库包含两个称为元素和材料的Geant4结构，用于定义原子、分子和化合物的物理属性。与Geant4相比，Gate 不使用同位素丰度。这一遗漏对门应用影响不大，因为同位素丰度在中低能量光子和带电粒子相互作用中并不重要。事实上，这种区别仅对于与中子或高能（\>5 MeV）光子或带电粒子相互作用的富集或贫化材料才重要。

It is possible to use several material database. If a material is defined in several database, Gate keeps the material in last database called (with a warning message). To call a database:

> 中文：可以使用多个材料数据库。如果材料在多个数据库中定义，Gate 会将材料保留在最后调用的数据库中（带有警告消息）。调用数据库：

    /gate/geometry/setMaterialDatabase MyMaterialDatabase.db

<a id="elements-元素"></a>
### Elements

**中文：元素**

Elements are the building blocks of all the materials used in Gate simulations. Elements in Gate are defined as in a periodic table. Gate stores the elements name, symbol, atomic number, and molar mass. As stated above, isotopic abundances are not referenced or used. The supplied file *GateMaterials.db* contains the most commonly used elements and their molar masses as they are found in nature.

> 中文：元素是门模拟中使用的所有材料的构建块。 Gate 中的元素定义与元素周期表中相同。 Gate 存储元素名称、符号、原子序数和摩尔质量。如上所述，未引用或使用同位素丰度。提供的文件 *GateMaterials.db* 包含最常用的元素及其在自然界中发现的摩尔质量。

Some elements, particularly those that have an isotope with a large cross section for neutron absorption, have isotopic abundances and thus molar masses that vary depending upon their source. One element that exhibits this behavior is boron. In practice this behavior is not important for Gate applications.

> 中文：一些元素，特别是那些具有用于中子吸收的大截面同位素的元素，具有同位素丰度，因此摩尔质量根据其source而变化。表现出这种行为的元素之一是硼。实际上，这种行为对于 Gate 应用程序并不重要。

<a id="materials-材料-2"></a>
### Materials

**中文：材料**

In Gate, materials are defined as combinations of elements, and are an important parameter that Gate uses for all of the particle interactions that take place during a simulation. These combinations of elements require defining four additional parameters. These are the material's name, density, constituent element(s), and their individual abundances.

> 中文：在 Gate 中，材料被定义为元素的组合，并且是 Gate 用于在 simulation 期间发生的所有粒子相互作用的重要参数。这些元素组合需要定义四个附加参数。这些是材料的名称、密度、组成元素及其各自的丰度。

The composition of elements within a material can be defined in two different ways. If the material is a chemical compound then its relative amounts of elements are specified by the number of atoms in the chemical formula of the compound. For example, methane [CH](){4} would be defined as having one carbon atom and four hydrogen atoms. If the material is better described as a mixture, such as 304-stainless steel, then the relative combinations of the elements are given by mass fraction. In the case of 304-stainless steel, the various mass fractions are given as 0.695 Iron, 0.190 Chromium, 0.095 Nickel, and 0.020 Manganese. Note that the mass fractions from the elements must all sum to one.

> 中文：材料内元素的组成可以用两种不同的方式定义。如果材料是化合物，则其元素的相对量由化合物化学式中的原子数指定。例如，甲烷 [CH](){4} 将被定义为具有 1 个碳原子和 4 个氢原子。如果将材料更好地描述为混合物，例如 304 不锈钢，则元素的相对组合以质量分数给出。对于 304 不锈钢，各种质量分数为 0.695 铁、0.190 铬、0.095 镍和 0.020 锰。请注意，元素的质量分数之和必须全部为 1。

Densities of materials often vary greatly between different sources and must be carefully selected for the specific application in mind. Units of density must also be defined. These are typically given in g/cm3 but can be given in more convenient units for extreme cases. For example, a vacuum's density may be expressed in units of mg/cm3.

> 中文：不同sources之间的材料密度通常差异很大，必须根据具体应用仔细选择。还必须定义密度单位。这些通常以 g/cm3 为单位，但在极端情况下可以以更方便的单位给出。例如，真空的密度可以以 mg/cm3 为单位表示。

<a id="modifying-the-gate-material-database-修改gate材料数据库"></a>
## Modifying the Gate material database

**中文：修改Gate材料数据库**

<a id="new-element-新元素"></a>
### New element

**中文：新元素**

Defining a new element is a simple and straightforward process. Simply open the *GateMaterials.db* file with the text editor of your choice. At the top of the file is the header named **\[Elements\]** and somewhere in the middle of the file is another header named **\[Materials\]**. All element definitions required by the application must be included between these two headers. The format for entering an element is given by the elements name, symbol, atomic number, and molar mass. Below is an example:

> 中文：定义新元素是一个简单而直接的过程。只需使用您选择的文本编辑器打开 *GateMaterials.db* 文件即可。文件顶部是名为 **\[Elements\]** 的标头，文件中间的某个位置是另一个名为 **\[Materials\]** 的标头。应用程序所需的所有元素定义必须包含在这两个标头之间。输入元素的格式由元素名称、符号、原子序数和摩尔质量给出。下面是一个例子：

    Element Example GateMaterials.db:

    [Elements]
    Hydrogen:   S= H   ; Z=  1. ; A=   1.01  g/mole  
    Helium:     S= He  ; Z=  2. ; A=   4.003 g/mole
    Lithium:    S= Li  ; Z=  3. ; A=   6.941 g/mole
    Beryllium:  S= Be  ; Z=  4. ; A=   9.012 g/mole
    Boron:      S= B   ; Z=  5. ; A=  10.811 g/mole
    Carbon:     S= C   ; Z=  6. ; A=  12.01  g/mole

In this example the name of the element is given first and is followed by a colon. Next, the standard symbol for the element is given by S=symbolic name followed by a semi-colon. The atomic number and molar mass follow the symbolic name given by *Z=atomic number* with a semi-colon and by *A=molar mass units* for the molar mass and its units.

> 中文：在此示例中，首先给出元素的名称，后跟冒号。接下来，元素的标准符号由 S=符号名称后跟分号给出。原子序数和摩尔质量遵循*Z=原子序数*（带分号）和*A=摩尔质量单位*（摩尔质量及其单位）给出的符号名称。

<a id="new-material-新材料"></a>
### New material

**中文：新材料**

Materials are defined in a similar manner to elements but contain some additional parameters to account for their density and composition. Defining density is straightforward and performed the same way for all materials. However, material compositions require different definitions depending upon their form. These compositional forms are pure substances, chemical compounds, and mixtures of elements.

> 中文：材料的定义方式与元素类似，但包含一些附加参数来说明其密度和成分。定义密度很简单，并且对于所有材料都以相同的方式执行。然而，材料成分根据其形式需要不同的定义。这些组成形式是纯物质、化合物和元素混合物。

To add or modify a material in the material database, the *GateMaterials.db* file should be open using a text editor. The new entry should be inserted below the header named *Materials*. All material definitions required by the application must be included below this second header. Material definitions require several lines. The first line specifies their name, density, number of components, and an optional parameter describing the materials state (solid, liquid, or gas). The second and following lines specify the individual components and their relative abundances that make up this material.

> 中文：要在材料数据库中添加或修改材料，应使用文本编辑器打开 *GateMaterials.db* 文件。新条目应插入名为 *Materials* 的标题下方。应用程序所需的所有材料定义必须包含在第二个标题下方。材质定义需要多行。第一行指定它们的名称、密度、成分数量以及描述材料状态（固体、液体或气体）的可选参数。第二行及后续行指定了构成该材料的各个成分及其相对丰度。

The compositional forms of materials that Gate uses are pure substances, chemical compounds, mixtures of elements, and mixtures of materials. Gate defines each of these cases slightly differently and each will be dealt with separately below. In every case, the elements being used in a material definition must be previously defined as elements.

> 中文：Gate使用的材料的组成形式有纯物质、化合物、元素混合物和材料混合物。 Gate 对每种情况的定义略有不同，下面将分别处理每种情况。在每种情况下，材料定义中使用的元素都必须事先定义为元素。

<a id="elements-as-materials-元素作为材料"></a>
#### Elements as materials

**中文：元素作为材料**

Substances made of a pure element are the easiest materials to define. On the first line, enter the name of the material (the name of the material can be the same as that of the element), its density, its number of constituents (which is one in this case), and optionally its state (solid, liquid, or gas). The default state is gaseous. On the second line enter the element that it is composed of and the number of atoms of that element (in the case of an element as a material this number is 1). For example:

> 中文：由纯元素制成的物质是最容易定义的材料。在第一行中，输入材料的名称（材料的名称可以与元素的名称相同）、密度、成分数量（在本例中为一个）以及可选的状态（固体、液体或气体）。 The default state is gaseous.在第二行输入组成它的元素以及该元素的原子数（在元素作为材料的情况下，该数字为 1）。例如：

    Elements as materials example GateMaterials.db:

    [Materials]
    Vacuum: d=0.000001 mg/cm3 ; n=1 
           +el: name=Hydrogen ; n=1
    Aluminium: d=1.350 g/cm3 ; n=1 ; state=solid
           +el: name=auto ; n=1
    Uranium: d=18.90 g/cm3 ; n=1 ; state=solid
           +el: name=auto ; n=1

On the first line the density (with units) is defined by *d=material density units* and is separated by a semi-colon from the number of constituents in the material defined by *n=number of elements*. If the optional material form parameter is used it is also separated by a semi-colon. The available forms are gas, liquid, and solid. On the second line the individual elements and their abundances are defined by *+el: name=name of the element* ; *n=number of atoms*. If the name of the element and the material are the same, the element name can be defined by *+el: name=auto* command.

> 中文：在第一行，密度（带单位）由 *d=材料密度单位* 定义，并用分号与由 *n=元素数量* 定义的材料成分数量分隔。如果使用可选的材料形式参数，则也用分号分隔。可用的形式有气体、液体和固体。在第二行，各个元素及其丰度由 *+el 定义： name=元素名称*； *n=原子数*。如果元素名称与材质相同，则可以通过*+el:name=auto*命令定义元素名称。

<a id="compounds-as-materials-化合物作为材料"></a>
#### Compounds as materials

**中文：化合物作为材料**

Chemical compounds are defined based upon the elements they are made of and their chemical formula. The first line is identical to the first line of a pure substance except that the number of constituent elements is now greater than one. On the second and subsequent lines, the individual elements and their abundances are defined by *+el: name=name of the element*;\*n=number of atoms\*.

> 中文：化合物是根据其组成元素及其化学式来定义的。第一行与纯物质的第一行相同，只是组成元素的数量现在大于一个。在第二行及后续行中，各个元素及其丰度由 *+el 定义：name=元素名称*;\*n=原子数\*。

For example:

> 中文：例如：

    Compounds as materials example GateMaterials.db:

    [Materials]
    NaI: d=3.67 g/cm3; n=2;  state=solid
           +el: name=Sodium ; n=1
           +el: name=Iodine ; n=1

    PWO: d=8.28 g/cm3; n=3 ; state=Solid
           +el: name=Lead; n=1
           +el: name=Tungsten; n=1
           +el: name=Oxygen; n=4

<a id="mixtures-as-materials-混合物作为材料"></a>
#### Mixtures as materials

**中文：混合物作为材料**

Mixture of elements are defined by indicating the mass fraction of the elements that make up the mixture. The first line of this definition is identical to the first line of the definition of a chemical compound. On the second and subsequent lines, the individual elements and their mass fractions are defined by *+el: name=name of element*;\*f=mass fraction\*.

> 中文：元素混合物通过指示组成混合物的元素的质量分数来定义。该定义的第一行与化合物定义的第一行相同。在第二行及后续行中，各个元素及其质量分数由 *+el 定义：name=元素名称*;\*f=质量分数\*。

In the case of material mixtures, the sum of the mass fractions should be one. For example:

> 中文：对于材料混合物，质量分数之和应为 1。例如：

    Mixtures as materials example GateMaterials.db:

    [Materials]
    Lung:  d=0.26 g/cm3 ; n=9
           +el: name=Hydrogen  ; f=0.103
           +el: name=Carbon    ; f=0.105
           +el: name=Nitrogen  ; f=0.031
           +el: name=Oxygen    ; f=0.749
           +el: name=Sodium    ; f=0.002
           +el: name=Phosphor  ; f=0.002
           +el: name=Sulfur    ; f=0.003
           +el: name=Chlorine  ; f=0.003
           +el: name=Potassium ; f=0.002

    SS304:  d=7.92 g/cm3 ; n=4 ; state=solid
           +el: name=Iron      ; f=0.695
           +el: name=Chromium  ; f=0.190
           +el: name=Nickel    ; f=0.095
           +el: name=Manganese ; f=0.020

<a id="mixtures-of-materials-as-materials-材料混合物作为材料"></a>
#### Mixtures of materials as materials

**中文：材料混合物作为材料**

Another way material can be defined is as mixtures of other materials and elements. As an example:

> 中文：材料的另一种定义方式是其他材料和元素的混合物。举个例子：

    Mixtures of mixtures as materials example GateMaterials.db:

    [Materials]
    Aerogel:  d=0.200 g/cm3 ; n=3
            +mat: name=SiO2     ; f=0.625
            +mat: name=Water    ; f=0.374
            +el:  name=Carbon   ; f=0.001

In this example, the material, Aerogel, is defined to be made up of two materials, silicon dioxide and water, and one element, carbon. Mass fractions of the silicon dioxide, water, and carbon are given to specify the atom densities of the material when related to the density of the Aerogel. When specifying materials rather than elements the *+mat: name=identifier* must be used.

> 中文：在此示例中，材料气凝胶被定义为由两种材料（二氧化硅和水）以及一种元素（碳）组成。当与气凝胶的密度相关时，给出二氧化硅、水和碳的质量分数以指定材料的原子密度。当指定材料而不是元素时，必须使用 *+mat: name=identifier*。

<a id="ionization-potential-电离势"></a>
## Ionization potential

**中文：电离势**

The ionization potential is the energy required to remove an electron to an atom or a molecule. By default, the ionization potential is calculated thanks to the Bragg’s additivity rule. It is possible to define the ionization potential of each material defined in gate. For example:

> 中文：电离势是将电子移至原子或分子所需的能量。默认情况下，电离势是根据布拉格加和性规则计算的。可以定义门中定义的每种材料的电离势。例如：

    /gate/geometry/setIonisationPotential Water 75 eV

<!-- Source: setting_up_the_physics.rst -->

<a id="setting-up-the-physics-设置物理"></a>
# Setting up the physics

**中文：设置物理**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="new-physics-list-mechanism-新的物理列表机制"></a>
## New physics list mechanism

**中文：新的物理列表机制**

**WARNING : big change from Gate V7.0**

> 中文：**WARNING：与 Gate V7.0 相比的巨大变化**

Up to now, physic lists were set in GATE according to macro files containing list of command to add physical processes. From GATE Version 7.0, we highly recommend to switch to the "physic list builder" mechanism. The physic-list builders are provided by the Geant4 community. To use a builder, use the "addPhyslicsList" command as follow:

> 中文：到目前为止，物理列表根据包含添加物理进程的命令列表的宏文件设置在GATE中。从GATE版本7.0开始，我们强烈建议切换到“物理列表生成器”机制。物理列表构建器由Geant4社区提供。要使用构建器，请使用“addPhyslicsList”命令，如下所示：

    /gate/physics/addPhysicsList QGSP_BERT_EMV

The name of the builder is one of the following for the electromagnetic physic-lists:

> 中文：构建者的名称是电磁物理列表的以下名称之一：

- emstandard
- emstandard_opt1
- emstandard_opt2
- emstandard_opt3
- emlivermore
- emlivermore_polar
- empenelope

中文：
- 恩标准
- emstandard_opt1
- emstandard_opt2
- emstandard_opt3
- 埃姆利弗莫尔
- emlivermore_polar
- 埃梅内洛普

And for the hadronic physics list builders:

> 中文：对于强子物理列表构建者：

- QGSP
- QGSP_EMV
- QGSC
- QGSC_EMV
- QGSP_EFLOW
- QGSP_BERT
- QGSP_BERT_EMV
- QGSP_BERT_HP
- QGSP_BERT_TRV
- QGSP_BIC
- QGSP_BIC_HP
- QGSP_NEQ
- QGSP_EMV_NQE
- QGSP_BERT_NQE
- QGSP_INCLXX
- FTFP_BERT
- FTFP
- FTFP_EMV
- ...

中文：
- QGSP
- QGSP_EMV
- QGSC
- QGSC_EMV
- QGSP_EFLOW
- QGSP_BERT
- QGSP_BERT_EMV
- QGSP_BERT_HP
- QGSP_BERT_TRV
- QGSP_BIC
- QGSP_BIC_HP
- QGSP_NEQ
- QGSP_EMV_NQE
- QGSP_BERT_NQE
- QGSP_INCLXX
- FTFP_BERT
- FTFP
- FTFP_EMV
- ...

See more details in the [Geant4 physics reference manual](http://geant4-userdoc.web.cern.ch/geant4-userdoc/UsersGuides/PhysicsListGuide/html/index.html). Another (short, old) guide can be found [here](http://geant4.in2p3.fr/IMG/pdf_PhysicsLists.pdf).

> 中文：请参阅[Geant4物理参考手册](http://geant4-userdoc.web.cern.ch/geant4-userdoc/UsersGuides/PhysicsListGuide/html/index.html)中的更多详细信息。可以在[此处](http://geant4.in2p3.fr/IMG/pdf_PhysicsLists.pdf)找到另一个（简短的、旧的）指南。

The production cuts special cuts can still be used as exemplified below:

> 中文：生产削减特殊削减仍然可以使用，如下所示：

    /gate/physics/Gamma/SetCutInRegion      world 10 mm
    /gate/physics/Electron/SetCutInRegion   world 10 mm
    /gate/physics/Positron/SetCutInRegion   world 10 mm
    /gate/physics/Proton/SetCutInRegion     world 10 mm

    /gate/physics/Gamma/SetCutInRegion      patient 1 mm
    /gate/physics/Electron/SetCutInRegion   patient 1 mm
    /gate/physics/Positron/SetCutInRegion   patient 1 mm
    /gate/physics/Proton/SetCutInRegion     patient 1 mm

    /gate/physics/SetMaxStepSizeInRegion patient 1 mm
    /gate/physics/ActivateStepLimiter proton

<a id="physics-list-selection-物理列表选择"></a>
## Physics list selection

**中文：物理列表选择**

Processes have three possible states: "Available", "Enabled" and "Initialized". In a simulation, GATE uses initialized processes. By default, all processes are only "Available". To initialize processes you want to use, you have to choose them in the list of available processes and put them in the list of "Enabled" processes with the *addProcess*/\*removeProcess\* commands. Then, you have to define models, data sets or energy range if it is necessary. Enabled processes are initialized when the command */gate/run/initialize* is called. After initialization, physics list cannot be modified. Processes must be initialized before the source definition.

> 中文：进程具有三种可能的状态：“可用”、“启用”和“初始化”。在simulation、GATE中使用初始化的进程。默认情况下，所有进程仅“可用”。要初始化要使用的进程，您必须在可用进程列表中选择它们，并使用 *addProcess*/\*removeProcess\* 命令将它们放入“已启用”进程列表中。然后，如果有必要，您必须定义模型、数据集或能量范围。当调用命令 */gate/run/initialize* 时，启用的进程将被初始化。初始化后，物理列表无法修改。进程必须在source定义之前初始化。

To obtain the list of processes available, enabled or initialized:

> 中文：要获取可用、启用或初始化的进程列表：

    /gate/physics/processList [State] [Particle]

    Parameter : State
    Parameter type  : s
    Omittable       : True
    Default value   : Available
    Candidates      : Available Enabled Initialized

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : All

User can print the list of initialized processes for each particles and the list of enabled processes with all informations (particles, models, data sets and energy range):

> 中文：用户可以打印每个粒子的初始化进程列表以及包含所有信息（粒子、模型、数据集和能量范围）的启用进程列表：

    /gate/physics/print [File name]

    Parameter : File Name
    Parameter type  : s
    Omittable       : False

<a id="particles-颗粒"></a>
### Particles

**中文：颗粒**

To designate a particle in a macro command for physics, you have to use the Geant4 name of the particle. The command ''/particle/list'' gives the list of particles available in GATE. Note that there are 5 particles defined for nuclei: "deuteron", "triton", "alpha", "He3" and a generic particle for all ions called "GenericIon". For more information about particles in Geant4, see Geant4 user support.

> 中文：要在物理宏命令中指定粒子，您必须使用粒子的Geant4名称。命令“/article/list”给出GATE中可用的粒子列表。请注意，为原子核定义了 5 个粒子：“deuteron”、“triton”、“alpha”、“He3”以及所有离子的通用粒子，称为“GenericIon”。有关Geant4中粒子的更多信息，请参阅Geant4用户支持。

User can also use a particle group name. For example, "Charged" designates all charged particles or “EM” designates gamma, e+ and e-. Here, the list of particle groups available in GATE:

> 中文：用户还可以使用粒子组名称。例如，“带电”表示所有带电粒子，或“EM”表示 gamma、e+ 和 e-。这里是GATE中可用的粒子组列表：

- Default : defaults particles defined for a process (see the "processList" command before for more informations)
- EM : e+, e-, gamma
- Charged : all charged particles

中文：
- 默认值：为进程定义的默认粒子（有关更多信息，请参阅前面的“processList”命令）
- EM：e+、e-、伽玛
- 带电：所有带电粒子

**\< ! \> Particle name in non-physics macro command could be slightly different in particular for ions!**

> 中文：**\<！ \> 非物理宏命令中的粒子名称可能略有不同，特别是对于离子！**

<a id="adding-a-process-添加进程"></a>
### Adding a process

**中文：添加进程**

To add a process to the list of "Enabled" processes for a particle or a group of particles:

> 中文：要将进程添加到一个粒子或一组粒子的“已启用”进程列表中：

    /gate/physics/addProcess [Process] [Particle]

    Parameter : Process
    Parameter type  : s
    Omittable       : False

    Parameter : Particle 
    Parameter type  : s
    Omittable       : True
    Default value   : Default

<a id="removing-a-process-删除进程"></a>
### Removing a process

**中文：删除进程**

To remove a process of the "Enabled" processes list:

> 中文：要删除“已启用”进程列表中的进程：

    /gate/physics/removeProcess [Process] [Particle]

    Parameter : Process
    Parameter type  : s
    Omittable       : False

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : Default

<a id="models-and-data-sets-模型和数据集"></a>
### Models and Data sets

**中文：模型和数据集**

Some processes have several models or several data sets available. To known if you can choose a model or a data set for a process, use the commands:

> 中文：有些过程有多个模型或多个可用数据集。要了解是否可以为流程选择模型或数据集，请使用以下命令：

    /gate/physics/processes/[Process Name]/modelList [Particle]
    /gate/physics/processes/[Process Name]/dataSetList [Particle]

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : Default

To select or unselect a model or a data set, use the command:

> 中文：要选择或取消选择模型或数据集，请使用以下命令：

    /gate/physics/processes/[Process Name]/setModel   [Model Name] [Particle]
    /gate/physics/processes/[Process Name]/unSetModel [Model Name] [Particle]
    /gate/physics/processes/[Process Name]/setDataSet   [DataSet Name] [Particle]
    /gate/physics/processes/[Process Name]/unSetDataSet [DataSet Name] [Particle]

    Parameter : Model/DataSet Name
    Parameter type  : s
    Omittable       : False
    Candidates      : .............

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : Default

Models can be selected for an energy range or for specific materials or elements. To do this, use commands:

> 中文：可以针对能量范围或特定材料或元素选择模型。为此，请使用命令：

    /gate/physics/processes/[Process Name]/[Model Name]/setEmax [Value] [Unit] [Particle] [Option]
    /gate/physics/processes/[Process Name]/[Model Name]/setEmin [Value] [Unit] [Particle] [Option]

    Parameter : Value
    Parameter type  : d
    Omittable       : False
    Default value   : 0.0

    Parameter : Unit
    Parameter type  : s
    Omittable       : False
    Default value   : MeV
    Candidates      : eV keV MeV GeV

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : Default

    Parameter : Option
    Parameter type  : s
    Omittable       : True
    Default value   : NoOption

The parameter "Option" allow to define material or element for this model (see chapter on detector construction for more informations on materials and elements). For example:

> 中文：参数“选项”允许定义该模型的材料或元件（有关材料和元件的更多信息，请参阅探测器构造章节）。例如：

    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 100 keV
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 200 keV GenericIon Water

A command allows to clear energy ranges defined for a model:

> 中文：命令允许清除为模型定义的能量范围：

    /gate/physics/[Process Name]/[Model Name]/clearEnergyRange [Particle]

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : All

<a id="physics-processes-物理过程"></a>
## Physics processes

**中文：物理过程**

<a id="electromagnetic-processes-电磁过程"></a>
### Electromagnetic processes

**中文：电磁过程**

Electromagnetic processes are used to simulate the electromagnetic interaction of particles with matter. The mean free path of a process, $`\lambda`$, also called the interaction length, can be given in terms of the total cross section:

> 中文：电磁过程用于模拟粒子与物质的电磁相互作用。过程的平均自由程 $`\lambda`$，也称为相互作用长度，可以用总横截面给出：

$`\lambda(E) =  \left( \sum_{i} \left[n_{i} \cdot \sigma(Z_{i},E) \right] \right)^{-1}`$

> 中文：$`\lambda(E) =  \left( \sum_{i} \left[n_{i} \cdot \sigma(Z_{i},E) \right] \right)^{-1}`$

where $`\sigma(Z_{i},E)`$ is the cross section of the process for atom $`i`$ composing the material. Cross-sections per atom and mean free path values are tabulated during initialization.

> 中文：其中 $`\sigma(Z_{i},E)`$ 是构成材料的原子 $`i`$ 过程的横截面。每个原子的横截面和平均自由程值在初始化期间制成表格。

In Geant4, three models are available for electromagnetic processes:

> 中文：在Geant4中，三种模型可用于电磁过程：

- Standard processes are effective between 1 keV and 100 TeV
- Low energy processes are effective between 250 eV and 100 GeV (there is also the LivermorePolarizedModel for polarized gamma)
- Penelope processes are effective between 250 eV and 1 GeV

中文：
- 标准工艺在 1 keV 和 100 TeV 之间有效
- 低能量过程在 250 eV 和 100 GeV 之间有效（偏振伽马还有 LivermorePolarizedModel）
- Penelope 过程在 250 eV 和 1 GeV 之间有效

Models and cross-sections are based on the theoretical calculations and on exploitation of evaluated data. For the standard processes based on data, models and cross-sections rely on parameterizations of these data. Because atomic shell structure is more important in most cases at low energies, the low energy processes make direct use shell cross section data. The data used for the determination of cross-sections and for sampling of the final state are extracted from a set of freely distributed evaluated data libraries:

> 中文：模型和横截面基于理论计算和评估数据的利用。对于基于数据的标准过程，模型和横截面依赖于这些数据的参数化。由于原子壳层结构在大多数情况下在低能量下更为重要，因此低能过程直接使用壳层横截面数据。用于确定横截面和最终状态采样的数据是从一组自由分布的评估数据库中提取的：

- EPDL97 (Evaluated Photons Data Library)
- EEDL (Evaluated Electrons Data Library)
- EADL (Evaluated Atomic Data Library)
- stopping power data
- binding energy values based on data of Scofield .

中文：
- EPDL97（评估光子数据库）
- EEDL（评估电子数据库）
- EADL（评估原子数据库）
- 停止功率数据
- 基于 Scofield 数据的结合能值。

The Penelope models have been specifically developed for Monte Carlo simulation and great care was given to the low energy description (i.e. atomic effects, etc.). These processes are the Geant4 implementation of the physics models developed for the PENELOPE code (PENetration and Energy LOss of Positrons and Electrons), version 2001.

> 中文：Penelope 模型是专门为 Monte Carlo simulation 开发的，并且非常注重低能量描述（i.e.原子效应等）。这些过程是为PENELOPE代码（正电子和电子的PENetration和能量LOss）2001版开发的物理模型的Geant4实现。

**\*\< ! \> For the low energy processes, the download of G4EMLOW data files is required.**

> 中文：**\*\<！ \> 对于低能量过程，需要下载G4EMLOW数据文件。**

**\*\< ! \> Positron have no low energy process.'**\*

> 中文：**\*\<！ \> 正电子没有低能过程。'**\*

**\*\< ! \> Since Geant4 9.3, users can mixed electromagnetic models.**\*

> 中文：**\*\<！ \> 自Geant4 9.3 起，用户可以混合电磁模型。**\*

<a id="photoelectric-effect-光电效应"></a>
#### Photoelectric effect

**中文：光电效应**

The photoelectric effect is the absorption of a photon by an atomic electon with the ejection of this electron from the atom. The energy of the outgoing electron is:

> 中文：光电效应是原子电子吸收光子并从原子中发射电子。出射电子的能量为：

$`E = h \nu - L`$

> 中文：$`E = h \nu - L`$

where $`L`$ is the binding energy of the electron. Since a free electron cannot absorb a photon and also conserve momentum, the photoelectric effect always occurs on bound electrons while the nucleus absorbs the recoil momentum. The cross-section calculation is complex due to the combinaison of the electron Dirac wave functions. It is simulated by using a parameterized photon absorption cross section to determine the mean free path, atomic shell data to determine the energy of the ejected electron, and the K-shell angular distribution to sample the direction of the electron.

> 中文：其中 $`L`$ 是电子的结合能。由于自由电子不能吸收光子也不能守恒动量，因此光电效应总是发生在束缚电子上，而原子核吸收反冲动量。由于电子狄拉克波函数的组合，截面计算很复杂。它是通过使用参数化光子吸收截面来确定平均自由程、原子壳层数据来确定喷射电子的能量以及 K 壳层角分布来采样电子方向来进行模拟的。

The cross-section depends on the atomic number $`Z`$ of the material. The photoelectric process is favored by high $`Z`$ materials. In the current implementation the relaxation of the atom is not simulated, but instead is counted as a local energy deposit. For low energy process, the deexcitation of the atom is simulated.

> 中文：横截面取决于材料的原子序数$`Z`$。光电工艺受到高$`Z`$材料的青睐。在当前的实现中，并未模拟原子的弛豫，而是将其计为局部能量沉积。对于低能过程，模拟原子的去激发。

To add photoelectric effect in GATE:

> 中文：在GATE中添加光电效应：

    /gate/physics/addProcess PhotoElectric gamma

Note that the two following macro are equivalent because the default particle for the photoelectric process is the gamma only:

> 中文：请注意，以下两个宏是等效的，因为光电过程的默认粒子仅为伽马：

> /gate/physics/addProcess PhotoElectric /gate/physics/addProcess PhotoElectric Default /gate/physics/addProcess PhotoElectric gamma

> /gate/physicals/addProcess PhotoElectric /gate/physicals/addProcess PhotoElectric 默认 /gate/physicals/addProcess PhotoElectric gamma

Then, choose the model:

> 中文：然后，选择型号：

    /gate/physics/processes/PhotoElectric/setModel StandardModel 

or:

> 中文：或者：

    /gate/physics/processes/PhotoElectric/setModel LivermoreModel 

or:

> 中文：或者：

    /gate/physics/processes/PhotoElectric/setModel LivermorePolarizedModel

or:

> 中文：或者：

    /gate/physics/processes/PhotoElectric/setModel PenelopeModel

<a id="compton-scattering-康普顿散射"></a>
#### Compton scattering

**中文：康普顿散射**

Compton process describes the photon scattering by free electrons. Although electrons are bound in matter, the electron can be considered as essentially free for photons of energy much greater than the binding energy of the electron.

> 中文：康普顿过程描述了自由电子的光子散射。尽管电子在物质中被束缚，但对于能量远大于电子束缚能的光子来说，电子可以被认为基本上是自由的。

In the simulation, an empirical cross section formula is used, which reproduces the cross section data down to 10 keV. The final state is generated following the Klein-Nishina formula. For low energy incident photons, the simulation of the Compton scattering process is performed according to the same procedure used for the standard Compton scattering simulation, with the addition that Hubbel’s atomic form factor (or scattering function) is taken into account. The angular and energy distribution of the incoherently scattered photon is then given by the product of the Klein-Nishina formula and the scattering function.

> 中文：在simulation中，使用了经验截面公式，该公式可再现低至 10 keV 的截面数据。最终状态是根据克莱因-仁科公式生成的。对于低能量入射光子，康普顿散射过程的simulation按照与标准康普顿散射simulation相同的程序进行，此外还考虑了哈勃原子形状因子（或散射函数）。非相干散射光子的角度和能量分布由克莱因-仁科公式和散射函数的乘积给出。

To add Compton scattering in GATE:

> 中文：要在 GATE 中添加康普顿散射：

    /gate/physics/addProcess Compton gamma

Note that the two following macro are equivalent because the defaut particle for the Compton process is only the gamma:

> 中文：请注意，以下两个宏是等效的，因为康普顿过程的默认粒子只是伽马：

    /gate/physics/addProcess Compton
    /gate/physics/addProcess Compton Default
    /gate/physics/addProcess Compton gamma

Then, choose the model:

> 中文：然后，选择型号：

    /gate/physics/processes/Compton/setModel StandardModel 

or:

> 中文：或者：

    /gate/physics/processes/Compton/setModel LivermoreModel 

or:

> 中文：或者：

    /gate/physics/processes/Compton/setModel LivermorePolarizedModel

or:

> 中文：或者：

    /gate/physics/processes/Compton/setModel PenelopeModel

<a id="rayleigh-scattering-瑞利散射"></a>
#### Rayleigh scattering

**中文：瑞利散射**

Thomson and Rayleigh scattering are linked to Compton scattering. Thomson scattering is similer to Compton scattering in the classical limit *i.e.* the scattering of photons by free electrons. For Rayleigh scattering, all the electrons of the atom contribute in a coherent way (this process is also called coherent scattering).

> 中文：汤姆逊和瑞利散射与康普顿散射有关。汤姆逊散射类似于经典极限 *i.e.* 中的康普顿散射，即自由电子对光子的散射。对于瑞利散射，原子的所有电子以相干方式做出贡献（该过程也称为相干散射）。

For these processes, no energy is transferred to the target. The direction of the photon is the only modified parameter. Atoms are not excited or ionized. At high energies, the cross-sections of Thomson and Rayleigh scattering are very small and are neglected. For these reasons, the Rayleigh process is defined only for low energy and Penelope models:

> 中文：对于这些过程，没有能量转移到目标。光子的方向是唯一修改的参数。原子没有被激发或电离。在高能量下，汤姆逊和瑞利散射的横截面非常小，可以忽略不计。由于这些原因，瑞利过程仅针对低能量和 Penelope 模型定义：

    /gate/physics/addProcess RayleighScattering gamma
    /gate/physics/processes/RayleighScattering/setModel LivermoreModel 
    /gate/physics/processes/RayleighScattering/setModel LivermorePolarizedModel
    /gate/physics/processes/RayleighScattering/setModel PenelopeModel

<a id="pair-production-配对生产"></a>
#### Pair production

**中文：配对生产**

The process of pair production describes the transformation of a photon into an electron-positron pair. In order to conserve momentum, this can only occur in the presence of a third body, usually a nucleus. Moreover, the minimum energy required to create a pair is equal to the sum of the electron mass and positron mass (1.022 MeV).

> 中文：电子对产生过程描述了光子转变为电子-正电子对。为了保存动量，这只能在存在第三体（通常是原子核）的情况下发生。此外，产生电子对所需的最小能量等于电子质量和正电子质量之和 (1.022 MeV)。

To add pair production process in GATE:

> 中文：在GATE中添加配对生产过程：

    /gate/physics/addProcess GammaConversion

Then, choose the model:

> 中文：然后，选择型号：

    /gate/physics/processes/GammaConversion/setModel StandardModel 

or:

> 中文：或者：

    /gate/physics/processes/GammaConversion/setModel LivermoreModel 

or:

> 中文：或者：

    /gate/physics/processes/GammaConversion/setModel LivermorePolarizedModel

or:

> 中文：或者：

    /gate/physics/processes/GammaConversion/setModel PenelopeModel

<a id="ionization-电离"></a>
#### Ionization

**中文：电离**

A charged particle passing through matter loses energy due to inelastic collision with atomic electrons of the material. Lost energy is transferred to the atom causing ionization or excitation. The ionization energy loss is calculated using the Bethe-Bloch formula. The particle energy loss $`E`$ is divided into continuous energy loss and production of secondary electrons. The production threshold is defined as the minimum energy $`E_{cut}`$ above which secondary particles will be produced and tracked. When $`E < E_{cut}`$, $`E`$ is included into the continuous energy loss and when $`E > E_{cut}`$, secondary electrons are produced. Energy loss due to excitation is included into continuous energy loss.

> 中文：穿过物质的带电粒子由于与材料的原子电子的非弹性碰撞而损失能量。损失的能量转移到原子，引起电离或激发。使用 Bethe-Bloch 公式计算电离能量损失。粒子能量损失$`E`$分为连续能量损失和二次电子的产生。产生阈值定义为最小能量$`E_{cut}`$，超过该能量将产生并跟踪次级粒子。当$`E < E_{cut}`$、$`E`$包含在连续能量损失中，当$`E > E_{cut}`$时，产生二次电子。由于激励引起的能量损失包含在连续能量损失中。

The mean excitation potential $`I`$ is the main parameter of the Bethe-Bloch formula. This quantity can be defined by user for each material (see chapter about geometry and materials).

> 中文：平均激发势 $`I`$ 是 Bethe-Bloch 公式的主要参数。用户可以为每种材料定义此数量（请参阅有关几何形状和材料的章节）。

There are three processes to handle ionization:

> 中文：处理电离有三个过程：

- for electron and positron:

中文：
- 对于电子和正电子：

      /gate/physics/addProcess ElectronIonisation e+
      /gate/physics/addProcess ElectronIonisation e-

- for hadrons and ions:

中文：
- 对于强子和离子：

      /gate/physics/addProcess HadronIonisation [Particle Name]

- for ions:

中文：
- 对于离子：

      /gate/physics/addProcess IonIonisation [Particle Name]

The electron ionization process has three models available:

> 中文：电子电离过程有三种可用模型：

    /gate/physics/processes/ElectronIonisation/setModel StandardModel e+
    /gate/physics/processes/ElectronIonisation/setModel StandardModel e-
    /gate/physics/processes/ElectronIonisation/setModel LivermoreModel e-
    /gate/physics/processes/ElectronIonisation/setModel PenelopeModel e+
    /gate/physics/processes/ElectronIonisation/setModel PenelopeModel e-

The new Geant4 model selection has not yet implemented for hadron ionization process in GATE V6.2. So users have to the old process/model selection.

> 中文：新的Geant4模型选择尚未在GATEV6.2中的强子电离过程中实施。所以用户不得不选择旧的工艺/模型。

The low energy model have a specific process for ionization of hadrons, ions, muons and taus:

> 中文：低能模型具有强子、离子、μ子和τ子电离的特定过程：

    /gate/physics/addProcess LowEnergyHadronIonisation

For the energy range between 1 keV and 2 MeV, this process has several models for the parametrization of electronic and nuclear stopping power:

> 中文：对于 1 keV 到 2 MeV 之间的能量范围，该过程有几个用于电子和核阻止功率参数化的模型：

    /gate/physics/processes/LowEnergyHadronIonisation/setModel Elec_Ziegler1977p proton

Electronic stopping power models:

> 中文：电子制动力型号：

- Elec_ICRU_R49p (default)
- Elec_ICRU_R49He
- Elec_Ziegler1977p
- Elec_Ziegler1977He
- Elec_Ziegler1985p
- Elec_SRIM2000p

中文：
- Elec_ICRU_R49p（默认）
- Elec_ICRU_R49He
- Elec_Ziegler1977p
- Elec_Ziegler1977He
- Elec_Ziegler1985p
- Elec_SRIM2000p

Nuclear stopping power models:

> 中文：核停止功率模型：

- Nuclear_ICRU_R49 (default)
- Nuclear_Ziegler1977
- Nuclear_Ziegler1985

中文：
- Nuclear_ICRU_R49（默认）
- Nuclear_Ziegler1977
- Nuclear_Ziegler1985

It is possible to enable/disable nuclear stopping power for all hadrons and ions ionization processes:

> 中文：可以启用/禁用所有强子和离子电离过程的核停止能力：

    /gate/physics/processes/[Process name]/setNuclearStoppingOn
    /gate/physics/processes/[Process name]/setNuclearStoppingOff

Example:

> 中文：例子：

    /gate/physics/processes/HadronIonisation/setNuclearStoppingOff

<a id="bremsstrahlung-轫致辐射"></a>
#### Bremsstrahlung

**中文：轫致辐射**

Bremsstrahlung process is the production of an electromagnetic radiation by a charged particle accelerated in the field of another charged particle, such as a nucleus. The cross-section of bremsstrahlung is inversely proportional to the mass squared. Thus this process is more important for electron and positron than other charge particles. As for ionization process, above a given threshold energy the energy loss is simulated by the explicit production of photons. Below the threshold, emission of soft photons is treated as a continuous energy loss. The bremsstrahlung energy spectrum is continuous:

> 中文：轫致辐射过程是一个带电粒子在另一个带电粒子（例如原子核）的场中加速而产生电磁辐射。轫致辐射的横截面与质量的平方成反比。因此，这个过程对于电子和正电子来说比其他带电粒子更重要。对于电离过程，在给定阈值能量之上，通过光子的显式产生来模拟能量损失。低于阈值，软光子的发射被视为连续的能量损失。轫致辐射能谱是连续的：

    /gate/physics/addProcess Bremsstrahlung e+
    /gate/physics/addProcess Bremsstrahlung e-

The electron ionization process has three models available:

> 中文：电子电离过程有三种可用模型：

    /gate/physics/processes/Bremsstrahlung/setModel StandardModel e+
    /gate/physics/processes/Bremsstrahlung/setModel StandardModel e-
    /gate/physics/processes/Bremsstrahlung/setModel LivermoreModel e-
    /gate/physics/processes/Bremsstrahlung/setModel PenelopeModel e+
    /gate/physics/processes/Bremsstrahlung/setModel PenelopeModel e-

<a id="positron-and-electron-annihilation-正电子和电子湮灭"></a>
#### Positron and electron annihilation

**中文：正电子和电子湮灭**

In Geant4, the process which simulated the in-flight annihilation of a positron with an atomic electron is attached to positron. As is usually done in shower programs, it is assumed here that the atomic electron is initially free and at rest. Also, annihilation processes producing one, or three or more, photons are ignored because these processes are negligible compared to the annihilation into two photons:

> 中文：在Geant4中，模拟正电子与原子电子在飞行中湮灭的过程被附加到正电子上。正如在淋浴程序中通常所做的那样，这里假设原子电子最初是自由且静止的。此外，产生一个、三个或更多光子的湮灭过程被忽略，因为这些过程与湮灭成两个光子相比可以忽略不计：

    /gate/physics/addProcess G4PositronAnnihilation e+

Then, choose the model:

> 中文：然后，选择型号：

    /gate/physics/processes/G4PositronAnnihilation/setModel StandardModel 

or:

> 中文：或者：

    /gate/physics/processes/G4PositronAnnihilation/setModel PenelopeModel

An improvement of the positron-electron annihilation has been developed to take into account the $`\gamma\gamma`$ non-colinearity . The mean value of the angle distribution is $`\simeq 0.5^{0}`$ (do not need model selection):

> 中文：正电子-电子湮灭的改进已被开发以考虑$`\gamma\gamma`$非共线性。角度分布的平均值为$`\simeq 0.5^{0}`$（不需要选型）：

    /gate/physics/addProcess PositronAnnihilation  e+

<a id="single-and-multiple-scattering-单次和多次散射"></a>
#### Single and multiple Scattering

**中文：单次和多次散射**

In addition to inelastic collisions with atomic electrons, charged particles passing through matter also suffer repeated elastic Coulomb scatterings from nuclei. Elastic cross section is huge when particle energy decreases, so multiple scattering approach (MSC) should be introduced in order to have acceptable CPU performance of the simulation. The MSC model used in GEANT4 belongs to the class of condensed algorithm in which the global effects of the collisions are simulated at the end of a track segment (step). The global effects generally computed in these codes are the net displacement, energy loss, and change of direction of the charged particle. The model is based on Lewis' MSC theory and uses model functions to determine the angular and spatial distributions after a step. The functions have been chosen in such a way as to give the same moments of the (angular and spatial) distributions as the Lewis theory. Two processes are available for multiple scattering. These processes are similar but they allow to define some sets of options for group of particles (electron/positron and hadron). The new Geant4 model selection has not yet implemented for multiple scattering process in GATE V6.2. So users have to the old process/model selection. The old MultipleScattering is now deprecated:

> 中文：除了与原子电子的非弹性碰撞之外，穿过物质的带电粒子还会遭受来自原子核的重复弹性库仑散射。当粒子能量降低时，弹性横截面很大，因此应引入多重散射方法（MSC），以获得可接受的simulation的CPU性能。 GEANT4中使用的MSC模型属于压缩算法类别，其中碰撞的全局影响在轨道段（步骤）的末端进行模拟。这些代码中通常计算的全局效应是带电粒子的净位移、能量损失和方向变化。该模型基于 Lewis MSC 理论，并使用模型函数来确定一步后的角度和空间分布。这些函数的选择方式是为了给出与路易斯理论相同的（角度和空间）分布矩。有两种过程可用于多重散射。这些过程相似，但它们允许为粒子组（电子/正电子和强子）定义一些选项集。新的Geant4模型选择尚未在GATEV6.2中针对多重散射过程实现。所以用户不得不选择旧的工艺/模型。旧的 MultipleScattering 现已弃用：

    /gate/physics/addProcess eMultipleScattering e-
    /gate/physics/addProcess eMultipleScattering e+

    /gate/physics/addProcess hMultipleScattering proton
    /gate/physics/addProcess hMultipleScattering alpha
    /gate/physics/addProcess hMultipleScattering GenericIon
    ...

Single elastic scattering process is an alternative to the multiple scattering process. The advantage of the single scattering process is in possibility of usage of theory based cross sections, in contrary to the Geant4 multiple scattering model, which uses a number of phenomenological approximations on top of Lewis theory. Because each of elastic collisions are simulated the simulation CPU time of charged particles significantly increasing in comparison with the multiple scattering approach:

> 中文：单弹性散射过程是多重散射过程的替代方法。单次散射过程的优点是可以使用基于理论的横截面，这与Geant4多重散射模型相反，后者在刘易斯理论之上使用了许多唯象近似。因为每次弹性碰撞都是模拟的，所以与多重散射方法相比，带电粒子的simulationCPU时间显着增加：

    /gate/physics/addProcess SingleScattering ...

<a id="muon-electromagnetic-processes-介子电磁过程"></a>
#### Muon electromagnetic processes

**中文：μ介子电磁过程**

Muons have their own electromagnetic processes:

> 中文：μ子有自己的电磁过程：

- Ionization:

中文：
- 电离：

      /gate/physics/addProcess MuIonisation mu+
      /gate/physics/addProcess MuIonisation mu-

- Bremsstrahlung:

中文：
- 轫致辐射：

      /gate/physics/addProcess MuBremsstrahlung mu+
      /gate/physics/addProcess MuBremsstrahlung mu-

- Direct production of (e+, e-) pairs by mu+ and mu-:

中文：
- mu+ 和 mu- 直接产生 (e+, e-) 对：

      /gate/physics/addProcess MuPairProduction mu+
      /gate/physics/addProcess MuPairProduction mu-

For ionization, the low energy model can handle muons.

> 中文：对于电离，低能模型可以处理μ子。

<a id="electromagnetic-options-电磁选项"></a>
#### Electromagnetic options

**中文：电磁选项**

**\< ! \> This part is recommanded for advanced users only!**

> 中文：**\<！ \> 这部分仅推荐给高级用户！**

**\< ! \> Valid only from Geant4 version 9.2 - Gate V6.0 & V6.0.p01**

> 中文：**\<！ \> 仅从 Geant4 版本 9.2 起有效 - Gate V6.0 和 V6.0.p01**

**\< ! \> In Geant4 version 9.2, options are available only for standard processes - Gate V6.0 & V6.0.p01**

> 中文：**\<！ \> 在 Geant4 版本 9.2 中，选项仅适用于标准流程 - Gate V6.0 和 V6.0.p01**

**\< ! \> In case of using Gate V6.2, users must compile with Geant4 version 9.5 patch 01 - This Gate release is NOT compatible with previous Geant4 version**

> 中文：**\<！ \> 如果使用 Gate V6.2，用户必须使用 Geant4 版本 9.5 补丁 01 进行编译 - 此 Gate 版本NOT 与之前的 Geant4 版本兼容**

Options are available for steering the standard electromagnetic processes. Some options modify all electromagnetic processes initialized in the simulation (Global options). Some options have to be defined for each processes.

> 中文：提供了用于控制标准电磁过程的选项。某些选项会修改simulation（全局选项）中初始化的所有电磁过程。必须为每个进程定义一些选项。

*Global options:*

> 中文：*全局选项：*

The following options manage the DEDX, mean free path and cross sections tables. User can defined the table range (default 0.1 keV - 100 TeV):

> 中文：以下选项管理DEDX、平均自由程和横截面表。用户可以定义表格范围（默认 0.1 keV - 100 TeV）：

    /gate/physics/setEMin 0.1 keV
    /gate/physics/setEMax 10 GeV

the number of bins of the DEDX table (default = 84):

> 中文：DEDX 表的 bin 数量（默认 = 84）：

    /gate/physics/setDEDXBinning 500

and the number of bins of the mean free path table (default = 84):

> 中文：以及平均自由路径表的 bin 数量（默认 = 84）：

    /gate/physics/setLambdaBinning 500

Using cubic spline interpolation of DEDX and cross section tables, better interpolation was found to increase stability when varying transport parameters, such as cuts, of energy deposition of hadrons. Cubic spline interpolation is enabled by default. If the option was disable, the old linear interpolation is used:

> 中文：使用DEDX的三次样条插值和横截面表，发现更好的插值可以在改变强子能量沉积的传输参数（例如切割）时提高稳定性。默认情况下启用三次样条插值。如果禁用该选项，则使用旧的线性插值：

    /gate/physics/setSplineFlag true
    /gate/physics/setSplineFlag false

*Step function*

> 中文：*步进功能*

Continuous energy loss imposes a limit on the step size because of the energy dependence of the cross sections. It is generally assumed in MC programs that the particle cross sections are approximately constant along a step, i.e. the step size should be small enough that the change in cross section, from the beginning of the step to the end, is also small. In principle one must use very small steps in order to insure an accurate simulation, however the computing time increases as the step size decreases. A good compromise is to limit the step size by not allowing the stopping range of the particle to decrease by more than a value *\[Ratio\]* during the step (\[Ratio\] = $`\Delta`$ range/range). This condition works well for particles with kinetic energies \> 1 MeV, but for lower energies it gives very short step sizes.

> 中文：由于横截面的能量依赖性，连续的能量损失对步长施加了限制。在MC程序中通常假设粒子横截面沿着步骤i.e近似恒定。台阶尺寸应足够小，以便从台阶开始到结束的横截面变化也很小。原则上，必须使用非常小的步长才能确保准确的simulation，但是计算时间随着步长的减小而增加。一个好的折衷方案是限制步长，不允许粒子的停止范围在步长期间减少超过一个值*\[Ratio\]*（\[Ratio\] = $`\Delta`$范围/范围）。此条件对于动能 \> 1 MeV 的粒子效果很好，但对于较低能量的粒子，它给出的步长非常短。

To cure this problem a lower limit on the step size was introduced (*\[Final range\]*). The step size limit varies smoothly with decreasing energy from the value *\[Ratio\]* to the lowest possible value range cut *\[Final range\]*. By default for electron, \[Ratio\] = 0.2 and \[Final range\] = 0.1 mm:

> 中文：为了解决这个问题，引入了步长的下限（*\[最终范围\]*）。步长限制随着能量从值 *\[Ratio\]* 到最低可能值范围切割 *\[Final range\]* 的减小而平滑变化。默认情况下，电子的\[比率\] = 0.2 且\[最终范围\] = 0.1 mm：

    /gate/physics/processes/[Process name]/SetStepFunction [Particle] [Ratio] [Final range] [Unit]

    Parameter : [Particle]
    Parameter type  : s
    Omittable       : False

    Parameter : [Ratio] (step/range)
    Parameter type  : d
    Omittable       : False

    Parameter : [Final range]
    Parameter type  : d
    Omittable       : False

    Parameter : [Unit]
    Parameter type  : s
    Omittable       : False

Example:

> 中文：例子：

    /gate/physics/processes/ElectronIonisation/setStepFunction e+ 0.01 1 mm

*Linear loss limit*

> 中文：*线性损耗限制*

This cut is an other approach to limit the step size. In a step, the energy loss by a particle with a kinetic energy $`E`$ cannot exceed a value $`E_{cut}`$ such as $`E_{cut}`$/$`E`$ \< *\[Ratio\]*. By default for the ionization of an electron, the limit is 0.01:

> 中文：这种切割是限制步长的另一种方法。在一个步骤中，动能为 $`E`$ 的粒子的能量损失不能超过 $`E_{cut}`$ 值，例如 $`E_{cut}`$/$`E`$ \< *\[Ratio\]*。默认情况下，电子电离的限值为 0.01：

    /gate/physics/processes/IonIonisation/setLinearLossLimit [Particle] [Ratio]

    Parameter : Particle or Group of particles
    Parameter type  : s
    Omittable       : False

    Parameter : Limit
    Parameter type  : d
    Omittable       : False

Example:

> 中文：例子：

    /gate/physics/processes/HadronIonisation/setLinearLossLimit proton 0.0001

*Geometrical step limit type*

> 中文：*几何步限位型*

This option allow to choose the transport algorithm for the multiple scattering process near to boundary. The two options proposed are *safety* and *distanceToBoundary* For instance, the *distanceToBoundary* algorithm limit the step size near to geometrical boundaries: only single scattering is applied very close to the boundaries:

> 中文：此选项允许为边界附近的多重散射过程选择传输算法。提出的两个选项是 *safety* 和 *distanceToBoundary* 例如，*distanceToBoundary* 算法将步长限制在几何边界附近：仅在非常接近边界的地方应用单次散射：

    /gate/physics/processes/MultipleScattering/setGeometricalStepLimiterType [Particle] [Limit type]

    Parameter : Particle or Group of particles
    Parameter type  : s
    Omittable       : False

    Parameter : Limit type
    Parameter type  : s
    Omittable       : False

Example:

> 中文：例子：

    /gate/physics/processes/MultipleScattering/setGeometricalStepLimiterType proton distanceToBoundary

<a id="hadronic-processes-强子过程"></a>
### Hadronic processes

**中文：强子过程**

Hadronic processes described the interactions between incident hadrons/ions and the target nuclei. We also include decays of hadron and nuclei in this part. There is no strict frontier between nucleon-nucleon collision processes but we can distinguish four main process types in function of the energy and the impact parameter. At low energies, collisions lead to incomplete fusion in central collisions and to elastic scattering or inelastic scattering in peripherical collisions. At higher energies, there is fragmentation into several lighter fragments or nucleons for central collisions and into participant and the spectator regions for peripherical collisions. In Geant4, fusion, inelastic scattering and fragmentation processed are included in the inelastic process type. Inelastic processes had three main steps:

> 中文：强子过程描述了入射强子/离子与目标核之间的相互作用。这部分我们还包括强子和原子核的衰变。核子-核子碰撞过程之间没有严格的边界，但我们可以根据能量和碰撞参数区分四种主要的过程类型。在低能量下，碰撞会导致中心碰撞中的不完全融合以及外围碰撞中的弹性散射或非弹性散射。在较高能量下，中心碰撞会碎裂成几个较轻的碎片或核子，而外围碰撞会碎裂成Actor和观众区域。在Geant4中，融合、非弹性散射和碎裂处理都包含在非弹性处理类型中。非弹性过程分为三个主要步骤：

- cascade: the incident particle interacts strongly with the target and produces secondary particles
- preequilibrium (thermalization process): the excited target nucleus switches into equilibrated state by emitting excitons and light nuclei.
- de-excitation: the equilibrated nuclear residues evaporates into nucleons/light nuclei or breaks up into several fragments.

中文：
- 级联：入射粒子与目标强烈相互作用并产生二次粒子
- 预平衡（热化过程）：激发的目标核通过发射激子和轻核转变为平衡状态。
- 去激发：平衡后的核残基蒸发成核子/轻核或分裂成几个碎片。

Each hadronic process may have one or more data sets associated with it. The term "data set" is meant, in a broad sense, to be an object that encapsulates methods and data for calculating total cross sections for a given process. The methods and data may take many forms, from a simple equation using a few hard-wired numbers to a sophisticated parameterization using large data tables. For the evaluation of cross sections, the list has a LIFO (Last In First Out) priority, meaning that data sets added later to the list will have priority over those added earlier to the list.

> 中文：每个强子过程可能有一个或多个与其关联的数据集。术语“数据集”在广义上是指封装用于计算给定过程的总横截面的方法和数据的对象。方法和数据可以采用多种形式，从使用一些硬连线数字的简单方程到使用大型数据表的复杂参数化。对于横截面的评估，列表具有 LIFO（后进先出）优先级，这意味着后来添加到列表中的数据集将优先于先前添加到列表中的数据集。

The final state is produced using models coupled to processes. In Geant4, any model can be run together with any other model and the ranges of applicability for the different models can be steered. This way, highly specialized models (valid only for one material and particle, and applicable only in a very restricted energy range) can be used in the same application, together with more general code, in a coherent fashion. Each model has an intrinsic range of applicability, and the model chosen for a simulation depends very much on the use-case. Three types of hadronic models have been implemented: parametrization driven models, data driven models, and theory driven models.

> 中文：最终状态是使用与流程耦合的模型产生的。在Geant4中，任何模型都可以与任何其他模型一起运行，并且可以控制不同模型的适用范围。这样，高度专业化的模型（仅对一种材料和粒子有效，并且仅适用于非常有限的能量范围）可以与更通用的代码一起以连贯的方式在同一应用中使用。每个模型都有其固有的适用范围，为 simulation 选择的模型在很大程度上取决于用例。已经实现了三种类型的强子模型：参数化驱动模型、数据驱动模型和理论驱动模型。

Most of hadronic processes need an explicit choice of models while a lots of processes have a default data set.

> 中文：大多数强子过程需要显式选择模型，而许多过程都有默认数据集。

<a id="main-geant4-models-主要geant4型号"></a>
#### Main Geant4 models

**中文：主要Geant4型号**

*LHEP*

> 中文：*LHEP*

LHEP is the model used by default. It is based on code GHEISHA developed since 1978 by H. Fesefeldt to simulate hadron-nucleus interactions. The low energy part is valid from few hundred MeV to 20 GeV. The model is based on the principle of the intranuclear cascade and only the first hadron-nucleus interaction is simulated in detail. Other interactions in the nucleus are simulated by generating additional hadrons, simply treated as secondary particles can themselves generate their own intranuclear cascade. LHEP is a fully parameterized model but the physical meaning of the large number of adjustable parameters is sometimes unclear. Its main assets are the broad energy range covered, good reproduction of average values of distributions and computation times.

> 中文：LHEP 是默认使用的模型。它基于 H. Fesefeldt 自 1978 年以来开发的代码GHEISHA，用于模拟强子与原子核的相互作用。低能量部分的有效范围为几百MeV至20GeV。该模型基于核内级联原理，仅详细模拟第一次强子-核相互作用。原子核中的其他相互作用是通过产生额外的强子来模拟的，简单地视为次级粒子本身可以产生自己的核内级联。 LHEP是一个完全参数化的模型，但大量可调参数的物理意义有时不清楚。其主要优点是覆盖的能量范围广泛、分布平均值的良好再现和计算时间。

Example: G4LCapture, G4LENeutronInelastic, G4LFission, G4LCapture, G4LEProtonInelastic, G4LEPionMinusInelastic, G4LEPionPlusInelastic...

> 中文：示例：G4LCapture、G4LENeutronInelastic、G4LFission、G4LCapture、G4LEProtonInelastic、G4LEPionMinusInelastic、G4LEPionPlusInelastic...

*Bertini cascade*

> 中文：*贝尔蒂尼级联*

The intranuclear cascade model of Bertini has been developed by H W. Bertini in 1963. This code includes the intranuclear cascade model of Bertini, a pre-equilibrium model, a simple model of nucleus explosion, a model of fission and evaporation model.

> 中文：Bertini核内级联模型由H W. Bertini于1963年开发。该代码包括Bertini核内级联模型、预平衡模型、简单的核爆炸模型、裂变和蒸发模型。

*Binary cascade*

> 中文：*二进制级联*

The Geant4 Binary Cascade is an intranuclear cascade propagating primary and secondary particles in a nucleus. The energy range and type of projectile covered are the same as Bertini model. From a theoretical point of view, this model is much more evolved taking into account a large number of resonances and fully modeled in three dimensions. Interactions are between a primary or secondary particle and an individual nucleon of the nucleus, leading to the name Binary Cascade. Cross section data are used to select collisions. Where available, experimental cross sections are used by the simulation. Propagating of particles is the nuclear field is done by numerically solving the equation of motion. The cascade terminates when the average and maximum energy of secondaries is below threshold. The remaining fragments are treated by precompound and de-excitation models.

> 中文：Geant4二元级联是在原子核中传播初级粒子和次级粒子的核内级联。所覆盖的能量范围和弹丸类型与Bertini模型相同。从理论角度来看，考虑到大量共振，该模型更加进化，并且在三个维度上完全建模。初级或次级粒子与原子核的单个核子之间存在相互作用，因此被称为“二元级联”。横截面数据用于选择碰撞。如果有的话，simulation 使用实验横截面。粒子的传播是通过数值求解运动方程来完成核场的。当次级的平均和最大能量低于阈值时，级联终止。其余片段通过预复合和去激发模型进行处理。

*QMD*

> 中文：*QMD*

*Pre compound*

> 中文：*预复合*

<a id="elastic-scattering-弹性散射"></a>
#### Elastic scattering

**中文：弹性散射**

In elastic scattering, the projectile and the target particles do not changed during the collision and no other particles are produced. Two processes are available for hadrons and ions. The first one is the old elastic process:

> 中文：在弹性散射中，弹丸和目标颗粒在碰撞过程中不会发生变化，并且不会产生其他颗粒。有两种过程可用于强子和离子。第一个是老的弹性流程：

    /gate/physics/addProcess HadronElastic Default
    /gate/physics/processes/HadronElastic/setModel G4LElastic Default

or:

> 中文：或者：

    /gate/physics/addProcess HadronElastic 
    /gate/physics/processes/HadronElastic/setModel G4LElastic 

or:

> 中文：或者：

    /gate/physics/addProcess HadronElastic proton
    /gate/physics/processes/HadronElastic/setModel G4LElastic proton
    /gate/physics/addProcess HadronElastic alpha
    /gate/physics/processes/HadronElastic/setModel G4LElastic alpha
    .........

This process has a default dataset (G4HadronElasticDataSet) and 6 models

> 中文：此过程有一个默认数据集 (G4HadronElasticDataSet) 和 6 个模型

- G4LElastic
- G4NeutronHPElastic
- G4NeutronHPorLElastic
- G4ElasticHadrNucleusHE
- G4LEpp
- G4LEnp

中文：
- G4LElastic
- G4NeutronHPElastic
- G4NeutronHPorLElastic
- G4ElasticHadrNucleusHE
- G4LEpp
- G4LEnp

The alternative process is an improvement of the first process. It is supposed to be a good mix between the models of the fist process:

> 中文：替代工艺是第一个工艺的改进。它应该是第一个过程的模型之间的良好组合：

    /gate/physics/addProcess HadronElastic
    /gate/physics/processes/HadronElastic/setModel G4HadronElastic
    /gate/physics/processes/HadronElastic/setDataSet G4HadronElasticDataSet

For this process, there is only one model and a main dataset (G4HadronElasticDataSet). An other dataset for low energy neutrons is also available (G4NeutronHPElasticData).

> 中文：对于此过程，只有一个模型和一个主数据集 (G4HadronElasticDataSet)。还提供了其他低能中子数据集（G4NeutronHPElasticData）。

<a id="inelastic-process-for-proton-质子的非弹性过程"></a>
#### Inelastic process for proton

**中文：质子的非弹性过程**

This process manage inelastic interaction of proton with matter. For example, the selection of two models with energy range for proton inelastic process (the only default particle is the proton):

> 中文：这个过程管理质子与物质的非弹性相互作用。例如，质子非弹性过程的两个能量范围模型的选择（唯一的默认粒子是质子）：

    /gate/physics/addProcess ProtonInelastic
    /gate/physics/processes/ProtonInelastic/setModel G4BinaryCascade
    /gate/physics/processes/ProtonInelastic/G4BinaryCascade/setEmin 170 MeV
    /gate/physics/processes/ProtonInelastic/G4BinaryCascade/setEmax 500 GeV
    /gate/physics/processes/ProtonInelastic/setModel PreCompound
    /gate/physics/processes/ProtonInelastic/PreCompound/setEmin 0 MeV
    /gate/physics/processes/ProtonInelastic/PreCompound/setEmax 170 MeV

This process has a default dataset (G4HadronInelasticDataSet) and an alternative dataset (G4ProtonInelasticCrossSection). There are 6 models available:

> 中文：此过程有一个默认数据集 (G4HadronInelasticDataSet) 和一个替代数据集 (G4ProtonInelasticCrossSection)。有 6 种型号可供选择：

- G4LEProtonInelastic
- G4BertiniCascade
- G4BinaryCascade
- PreCompound
- G4QMDReaction

中文：
- G4LEProtonInelastic
- G4BertiniCascade
- G4BinaryCascade
- PreCompound
- G4QMDReaction

<a id="inelastic-process-for-ion-离子的非弹性过程"></a>
#### Inelastic process for ion

**中文：离子的非弹性过程**

This process manage inelastic interaction of ions with matter. This process is valid for GenericIon, alpha, deuteron and triton. For example, a complete selection of models and data set for ions:

> 中文：该过程管理离子与物质的非弹性相互作用。此过程对于 GenericIon、α、氘核和 Triton 有效。例如，离子的完整模型和数据集选择：

    /gate/physics/addProcess IonInelastic Default
    /gate/physics/processes/IonInelastic/setModel G4BinaryLightIonReaction Default
    /gate/physics/processes/IonInelastic/setModel G4LEDeuteronInelastic deuteron
    /gate/physics/processes/IonInelastic/setModel G4LETritonInelastic triton
    /gate/physics/processes/IonInelastic/setModel G4LEAlphaInelastic alpha
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 80 MeV deuteron
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmax 20 GeV deuteron
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 80 MeV triton
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmax 20 GeV triton
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 80 MeV alpha
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmax 20 GeV alpha
    /gate/physics/processes/IonInelastic/G4LEDeuteronInelastic/setEmin 0 MeV deuteron
    /gate/physics/processes/IonInelastic/G4LEDeuteronInelastic/setEmax 80 MeV deuteron
    /gate/physics/processes/IonInelastic/G4LETritonInelastic/setEmin 0 MeV triton
    /gate/physics/processes/IonInelastic/G4LETritonInelastic/setEmax 80 MeV triton
    /gate/physics/processes/IonInelastic/G4LEAlphaInelastic/setEmin 0 MeV alpha
    /gate/physics/processes/IonInelastic/G4LEAlphaInelastic/setEmax 80 MeV alpha
    /gate/physics/processes/IonInelastic/setDataSet G4IonsShenCrossSection GenericIon
    /gate/physics/processes/IonInelastic/setDataSet G4TripathiLightCrossSection deuteron
    /gate/physics/processes/IonInelastic/setDataSet G4TripathiLightCrossSection triton
    /gate/physics/processes/IonInelastic/setDataSet G4TripathiLightCrossSection alpha

The IonInelastic process includes the G4IonInelasticProcess for GenericIon, the G4DeuteronInelasticProcess for deuteron, the G4TritonInelasticProcess for triton and the G4AlphaInelasticProcess for alpha. The G4QMDReaction model and the G4BinaryLightIonReaction model are available for all ions. For GenericIon, one additional model (G4BinaryLightIonReaction) and 5 datasets are available :

> 中文：IonInelastic过程包括针对GenericIon的G4IonInelasticProcess、针对氘核的G4DeuteronInelasticProcess、针对海卫一的G4TritonInelasticProcess和针对α的G4AlphaInelasticProcess。 G4QMDReaction 模型和G4BinaryLightIonReaction 模型适用于所有离子。对于GenericIon，可以使用一个附加模型（G4BinaryLightIonReaction）和 5 个数据集：

- G4TripathiCrossSection
- G4IonsKoxCrossSection
- G4IonsShenCrossSection
- G4IonsSihverCrossSection
- G4TripathiLightCrossSection

中文：
- G4TripathiCrossSection
- G4IonsKoxCrossSection
- G4IonsShenCrossSection
- G4IonsSihverCrossSection
- G4TripathiLightCrossSection

Alpha, deuteron and triton have a default data set (G4HadronInelasticDataSet) and a alternative dataset (G4TripathiLightCrossSection). There are also specific models for each particle: G4LEDeuteronInelastic, G4LETritonInelastic, G4LEAlphaInelastic.

> 中文：Alpha、deuteron 和 triton 有一个默认数据集 (G4HadronInelasticDataSet) 和一个替代数据集 (G4TripathiLightCrossSection)。每个粒子还有特定的模型：G4LEDeuteronInelastic、G4LETritonInelastic、G4LEAlphaInelastic。

<a id="pions-介子"></a>
#### Pions

**中文：介子**

The inelastic interaction of pi+ and pi- with matter is handled by PionPlusInelastic and PionMinusInelastic processes. These processes have two specific models (G4LEPionMinusInelastic - G4LEPionPlusInelastic) and three common models:

> 中文：pi+ 和 pi- 与物质的非弹性相互作用由 PionPlusInelastic 和 PionMinusInelastic 过程处理。这些流程有两个特定模型 (G4LEPionMinusInelastic - G4LEPionPlusInelastic) 和三个通用模型：

- Bertini Cascade
- Binary Cascade
- Leading Particle Bias

中文：
- 贝尔蒂尼级联
- 二进制级联
- 主导粒子偏差

The default dataset is G4HadronInelasticDataSet. There is an alternative dataset: G4PiNuclearCrossSection:

> 中文：默认数据集为G4HadronInelasticDataSet。有一个替代数据集：G4PiNuclearCrossSection：

    /gate/physics/addProcess PionPlusInelastic pi+
    /gate/physics/processes/PionPlusInelastic/setModel G4LEPionPlusInelastic pi+
    /gate/physics/addProcess PionMinusInelastic pi-
    /gate/physics/processes/PionMinusInelastic/setModel G4LEPionMinusInelastic pi-

<a id="neutrons-中子"></a>
#### Neutrons

**中文：中子**

The interactions of neutrons at low energies are split into four parts. We consider radiative capture, elastic scattering, fission, and inelastic scattering as separate processes. Each processes have standard models and datasets like others particles. In additions, some "high precision" models and datasets are provided for low energy interactions. The high precision neutron models depend on an evaluated neutron data library (G4NDL) for cross sections, angular distributions and final state information. G4NDL data comes largely from the ENDF/B-VI library.

> 中文：低能中子的相互作用分为四个部分。我们将辐射捕获、弹性散射、裂变和非弹性散射视为单独的过程。每个过程都有像其他粒子一样的标准模型和数据集。此外，还提供了一些用于低能量相互作用的“高精度”模型和数据集。高精度中子模型依赖于评估中子数据库（G4NDL）的横截面、角度分布和最终状态信息。 G4NDL 数据主要来自ENDF/B-VI 库。

**\< ! \> For the low energy processes, the download of G4NDL data files is required.**

> 中文：**\<！ \> 对于低能量过程，需要下载G4NDL数据文件。**

*Radiative Capture*

> 中文：*辐射捕获*

The G4LCapture model generates the final state for neutron capture. The G4NeutronHPCapture model generates the final state for neutron capture using the high precision neutron model. The G4NeutronHPorLCapture model generates the final state for neutron capture using the high precision neutron model when sufficient high precision data is available for the selected element or isotope. When there is insufficient data, the neutron is captured using the less precise Low Energy Parameterized model.

> 中文：G4LCapture模型生成中子俘获的最终状态。 G4NeutronHPCapture模型使用高精度中子模型生成中子捕获的最终状态。当所选元素或同位素有足够的高精度数据时，G4NeutronHPorLCapture模型使用高精度中子模型生成中子捕获的最终状态。当数据不足时，使用不太精确的低能量参数化模型捕获中子。

The G4HadronCaptureDataSet is the default dataset for this process. The alternative high precision dataset is G4NeutronHPCaptureData:

> 中文：G4HadronCaptureDataSet 是此过程的默认数据集。替代的高精度数据集是G4NeutronHPCaptureData：

    /gate/physics/addProcess NeutronCapture
    /gate/physics/processes/NeutronCapture/setModel G4LCapture

*Inelastic scattering*

> 中文：*非弹性散射*

The G4NeutronInelasticProcess is similar than proton inelastic and ion inelastic processes. In addtion to the standard models (G4LENeutronInelastic, G4BertiniCascade, G4BinaryCascade, PreCompound, LeadingParticleBias), two models using the high precision data are available. The G4NeutronHPInelastic model generates the final state for inelastic neutron scattering. The G4NeutronHPorLEInelastic model generates the final state for inelastic neutron scattering using the high precision neutron model when sufficient high precision data is available for the selected element or isotope. When there is insufficient data, the neutron is scattered inelastically using the less precise Low Energy Parameterized model (G4LENeutronInelastic).

> 中文：G4NeutronInelasticProcess 与质子非弹性和离子非弹性过程类似。除了标准型号（G4LENeutronInelastic、G4BertiniCascade、G4BinaryCascade、PreCompound、LeadingParticleBias）外，还有两种使用高精度数据的模型。 G4NeutronHPInelastic模型生成非弹性中子散射的最终状态。当所选元素或同位素有足够的高精度数据时，G4NeutronHPorLEInelastic模型使用高精度中子模型生成非弹性中子散射的最终状态。当数据不足时，中子会使用不太精确的低能量参数化模型（G4LENeutronInelastic）进行非弹性散射。

The G4HadronInelasticDataSet is the default dataset for this process. An alternative dataset is the G4NeutronInelasticCrossSection. The high precision dataset is G4NeutronHPInelasticData:

> 中文：G4HadronInelasticDataSet 是此过程的默认数据集。替代数据集是G4NeutronInelasticCrossSection。高精度数据集为G4NeutronHPInelasticData：

    /gate/physics/addProcess NeutronInelastic
    /gate/physics/processes/NeutronInelastic/setModel PreCompound

*Fission*

> 中文：*裂变*

The G4LFission model generates the final state for fission. The G4NeutronHPFission model generates the final state for neutron-induced fission using the high precision neutron model. The G4NeutronHPorLFission model generates the final state for neutron-induced fission using the high precision neutron model when sufficient high precision data is available for the selected element or isotope. When there is insufficient data, neutron-induced fission is performed using the less precise Low Energy Parameterized model.

> 中文：G4LFission模型生成裂变的最终状态。 G4NeutronHPFission模型使用高精度中子模型生成中子诱发裂变的最终状态。当所选元素或同位素有足够的高精度数据时，G4NeutronHPorLFission模型使用高精度中子模型生成中子诱发裂变的最终状态。当数据不足时，使用不太精确的低能参数化模型进行中子诱发裂变。

The G4HadronFissionDataSet is the default dataset for this process. The alternative high precision dataset is G4NeutronHPFissionData:

> 中文：G4HadronFissionDataSet 是此过程的默认数据集。替代的高精度数据集是G4NeutronHPFissionData：

    /gate/physics/addProcess Fission
    /gate/physics/processes/Fission/setModel G4LFission

<a id="particle-decay-粒子衰变"></a>
#### Particle decay

**中文：粒子衰变**

Particle decay is the spontaneous process of one elementary particle transforming into other elementary particles. If the particles created are not stable, the decay process can continue. The majority of decays in Geant4 are implemented using the G4PhaseSpaceDecayChannel class. It simulates phase space decays with isotropic angular distributions in the center-of-mass system:

> 中文：粒子衰变是一种基本粒子转变为另一种基本粒子的自发过程。如果产生的粒子不稳定，衰变过程就会继续。 Geant4 中的大部分衰减都是使用 G4PhaseSpaceDecayChannel 类实现的。它模拟质心系统中具有各向同性角分布的相空间衰减：

    /gate/physics/addProcess Decay

<a id="radioactive-decay-放射性衰变"></a>
#### Radioactive decay

**中文：放射性衰变**

Radioactive decay is the process in which an unstable atomic nucleus spontaneously loses energy by emitting ionizing particles and radiation. In Geant4, the decay of radioactive nuclei by $`\alpha`$, $`\beta+`$, and $`\beta`$ emission and by electron capture are taken into account. The simulation model is empirical and data-driven, and uses the Evaluated Nuclear Structure Data File (ENSDF).

> 中文：放射性衰变是不稳定原子核通过发射电离粒子和辐射自发失去能量的过程。在Geant4中，考虑了$`\alpha`$、$`\beta+`$和$`\beta`$发射以及电子捕获引起的放射性核衰变。 simulation模型是经验和数据驱动的，并使用评估核结构数据文件（ENSDF）。

**\< ! \> The download of radioactive decay data files is required.**:

> 中文：**\<！ \> 需要下载放射性衰变数据文件。**：

> /gate/physics/addProcess RadioactiveDecay

> /gate/physical/addProcess RadioactiveDecay

<a id="optical-physics-processes-光学物理过程"></a>
### Optical physics processes

**中文：光学物理过程**

For detailed information, see `generating_and_tracking_optical_photons-label` .

> 中文：有关详细信息，请参阅`generating_and_tracking_optical_photons-label`。

<a id="bulk-absorption-大量吸收"></a>
#### Bulk Absorption

**中文：大量吸收**

This process kills the optical photon. It requires the Material properties filled by the user with the Absorption length (average distance traveled by a photon before being absorbed by the medium):

> 中文：这个过程杀死了光学光子。它需要用户用吸收长度（光子在被介质吸收之前行进的平均距离）填充材料属性：

    /gate/physics/addProcess OpticalAbsorption

<a id="rayleigh-scattering-瑞利散射-2"></a>
#### Rayleigh Scattering

**中文：瑞利散射**

This process depends on the particle’s polarization. A photon which is not assigned a polarization at production may not be Rayleigh scattered. The photon is scattered in a new direction that is required to be perpendicular to the photon’s new polarization in such a way that the final direction, initial and final polarizations are all in one plane. The process requires the Material properties filled with Rayleigh scattering length (average distance traveled by a photon before it is Rayleigh scattered in the medium).

> 中文：这个过程取决于粒子的极化。在生产时未指定偏振的光子可能不会发生瑞利散射。光子被散射到一个新的方向，该方向需要垂直于光子的新偏振，这样最终方向、初始和最终偏振都在一个平面上。该过程需要用瑞利散射长度（光子在介质中瑞利散射之前行进的平均距离）填充材料属性。

N.B: For Water ONLY, when scattering lengths are not specified but the user, the Geant4 code calculates them following the Einstein-Smoluchowski formula:

> 中文：N.B：对于水ONLY，当用户未指定散射长度时，Geant4代码将按照 Einstein-Smoluchowski 公式计算它们：

    /gate/physics/addProcess OpticalRayleigh

<a id="mie-scattering-米氏散射"></a>
#### Mie Scattering

**中文：米氏散射**

Mie Scattering is an analytical solution of Maxwell’s equations for scattering of optical photons by spherical particles. It is significant only when the radius of the scattering object is of order of the wave length.The analytical expressions for Mie Scattering are very complicated since they are a series sum of Bessel functions.One common approximation made is call Henyey-Greenstein (HG). The implementation in GATE (Geant4) follows the HG approximation and the treatment of polarization and momentum are similar to that of Rayleigh scattering.

> 中文：米氏散射是球形粒子散射光学光子的麦克斯韦方程组的解析解。仅当散射物体的半径为波length.The量级时，这一点才有意义。米氏散射的解析表达式非常复杂，因为它们是贝塞尔functions.One通用近似的级数和，称为 Henyey-Greenstein (HG)。 GATE（Geant4）中的实现遵循HG近似，并且偏振和动量的处理与瑞利散射类似。

The process requires Material properties to be filled by the user with Mie scattering length data (MIEHG). In practice, the user not only needs to provide the attenuation length of Mie scattering, but also needs to provide the constant parameters of the approximation: MIEHG_FORWARD, MIEHG_BACKWARD, and MIEHG_FORWARD_RATIO:

> 中文：该过程要求用户使用米氏散射长度数据 (MIEHG) 填充材料属性。在实际应用中，用户不仅需要提供米氏散射的衰减长度，还需要提供近似的常数参数：MIEHG_FORWARD、MIEHG_BACKWARD和MIEHG_FORWARD_RATIO：

    /gate/physics/addProcess OpticalMie

<a id="processes-at-boundaries-边界处的流程"></a>
#### Processes at Boundaries

**中文：边界处的流程**

The optical boundary process design relies on the concept of surfaces: physical properties of the surface itself (stored in Materials.xml) and characteristics of the surface specifying the two ordered pairs of physical volumes touching at the surface (Surface.xml).

> 中文：光学边界处理设计依赖于表面的概念：表面本身的物理属性（存储在Materials.xml中）以及指定接触表面（Surface.xml）的物理volumes的两个有序对的表面特征。

When the surface concept is not needed, and a perfectly smooth surface exists between two dielectric materials, the only relevant property is the index of refraction, a quantity stored with the material:

> 中文：当不需要表面概念并且两种介电材料之间存在完美光滑的表面时，唯一相关的属性是折射率，即与材料一起存储的量：

    /gate/physics/addProcess OpticalBoundary

<a id="wavelength-shifting-or-fluorescence-波长移动或荧光"></a>
#### Wavelength Shifting or Fluorescence

**中文：波长移动或荧光**

Fluorescence is the result of a three-stage process that occurs in certain molecules called fluorophores or fluorescent dyes. A fluorescent probe is a fluorophore designed to respond to a specific stimulus or to localize within a specific region of a biological specimen. The process responsible for the fluorescence involves the creation of an excited electronic singlet state by optical absorption and subsequent emission of an optical photon of lower energy than the excitation photon:

> 中文：荧光是在某些称为荧光团或荧光染料的分子中发生的三阶段过程的结果。荧光探针是一种荧光团，旨在响应特定刺激或定位在生物样本的特定区域内。产生荧光的过程涉及通过光学吸收创建激发电子单重态，并随后发射能量低于激发光子的光学光子：

    /gate/physics/addProcess OpticalWLS

<a id="dna-physics-processes-dna物理过程"></a>
### DNA physics processes

**中文：DNA物理过程**

Thé Geant4 DNA processes can be setup using the following command lines:

> 中文：可以使用以下命令行设置Geant4DNA进程：

    /gate/physics/addPhysicsList emDNAphysics_option4

Available DNA physics lists: emDNAphysics, emDNAphysics_option1, emDNAphysics_option2, emDNAphysics_option3, emDNAphysics_option4, emDNAphysics_option5, emDNAphysics_option6, emDNAphysics_option7, emDNAphysics_option8.

> 中文：可用的 DNA 物理列表：emDNAphysicals、emDNAphysics_option1、emDNAphysics_option2、emDNAphysics_option3、emDNAphysics_option4、emDNAphysics_option5、emDNAphysics_option6、emDNAphysics_option7、emDNAphysics_option8。

Users can also setup the DNA physics lists only for specific regions while keeping the available physics list in other regions using the following command lines:

> 中文：用户还可以使用以下命令行仅为特定区域设置DNA物理列表，同时保留其他区域的可用物理列表：

    /gate/physics/addPhysicsList emstandard_opt4
    /process/em/AddDNARegion Region1 DNA_Opt4
    /process/em/AddDNARegion Region3 DNA_Opt4

Note that the DNA physics lists names to use are: DNA_Opt0, DNA_Opt2, DNA_Opt4, DNA_Opt4a, DNA_Opt6, DNA_Opt6a, DNA_Opt7. In this example, Region1 and Region3 have to be created as specific geometries in the macro file.

> 中文：请注意，DNA物理列表使用的名称为：DNA_Opt0、DNA_Opt2、DNA_Opt4、DNA_Opt4a、DNA_Opt6、DNA_Opt6a、DNA_Opt7。在此示例中，必须将 Region1 和 Region3 创建为宏文件中的特定几何图形。

<a id="x-ray-at-boundary-边界处的-x-射线"></a>
### X-ray at boundary

**中文：边界处的 X 射线**

Provided that you compile Gate with GATE_USE_XRAYLIB ON , *i.e.*, that you activate the dependency to the [xraylib](https://github.com/tschoonj/xraylib), you can account for x-ray refraction by using:

> 中文：如果您使用 GATE_USE_XRAYLIB ON、 *i.e.* 编译 Gate，并激活对 [xraylib](https://github.com/tschoonj/xraylib) 的依赖，则可以使用以下方法来解释 X 射线折射：

    /gate/physics/addProcess XrayBoundary

This will only work with shapes described analytically because the orthogonal to a boundary is not well defined in voxelized volume.

> 中文：这仅适用于分析描述的形状，因为在体素化volume中没有很好地定义与边界的正交。

The process is computed following what is described in [Wang et al, NSS/MIC, 2009](http://dx.doi.org/10.1109/NSSMIC.2009.5402180).

> 中文：该过程按照 [Wang et al, NSS/MIC, 2009](http://dx.doi.org/10.1109/NSSMIC.2009.5402180) 中的描述进行计算。

An example is available at [GateContrib: XRayRefraction](https://github.com/OpenGATE/GateContrib/tree/master/imaging/CT/XRayRefraction).

> 中文：示例可参见 [GateContrib: XRayRefraction](https://github.com/OpenGATE/GateContrib/tree/master/imaging/CT/XRayRefraction)。

<a id="magnetic-field-磁场"></a>
## Magnetic field

**中文：磁场**

A magnetic field can be defined. It will be attached and thus active in the whole world volume. It is currently not possible to confine the field to another volume. The following command can be used to activate and define the magnetic field properties:

> 中文：可以定义磁场。它将被附着并因此在整个世界volume中活跃。目前不可能将该字段限制为另一个volume。以下命令可用于激活和定义磁场属性：

    /gate/geometry/setMagField  Bx  By  Bz  Unit

Here is the help for the command:

> 中文：这是该命令的帮助：

    Command /gate/geometry/setMagField
    Guidance :
    Define magnetic field.

    Parameter : Bx
     Parameter type  : d
     Omittable       : False

    Parameter : By
     Parameter type  : d
     Omittable       : False

    Parameter : Bz
     Parameter type  : d
     Omittable       : False

    Parameter : Unit
     Parameter type  : s
     Omittable       : True
     Default value   : tesla
     Candidates      : T kG G tesla kilogauss gauss

<a id="electromagnetic-field-电磁场"></a>
## Electromagnetic field

**中文：电磁场**

A custom electromagnetic field can be generated from an external look-up table (e.g., text file) containing the spatial positions (x, y, z) in centimeter and their associated electric and magnetic field strengths (Ex, Ey, Ez) in volt per meter and (Bx, By, Bz) in tesla. The 3 dimensional field grid is read in and interpolated to the entire simulation geometry determined by the minimum and maximum value of the grid using a linear interpolation method. The structure of the input file is shown in `em_input_file`.

> 中文：可以从外部查找表（e.g.，文本文件）生成自定义电磁场，其中包含以厘米为单位的空间位置（x、y、z）及其相关的电场和磁场强度（Ex、Ey、Ez）（以伏特/米为单位）和（Bx、By、Bz）（以特斯拉为单位）。使用线性插值方法读入 3 维场网格并插值到由网格的最小值和最大值确定的整个 simulation 几何形状。输入文件的结构如`em_input_file`所示。

![Figure 1: em_input_file](../figures/em_input_file.png)

*Input file for electromagnetic vector field maps.*

> 中文：*电磁矢量场图的输入文件。*

The coordinates specified in the input file are assumed to be absolute cartesian coordinates. The first line of the file must be the number of values per coordinate, e.g., for a field reaching from −5cm ≤ x,y,z ≤ 5cm and a grid size of 1cm, the number of values per coordinate is 11. The permittivity and permeability of various materials are assumed to be already taken into account in the field strength. The method can also be used for pure magnetic or electric fields, by setting the corresponding field values to zero.

> 中文：输入文件中指定的坐标假定为绝对笛卡尔坐标。文件的第一行必须是每个坐标值的数量，e.g.，对于范围从 −5cm ≤ x,y,z ≤ 5cm 且网格大小为 1cm 的场，每个坐标值的数量为 11。假设各种材料的介电常数和磁导率已在场强中考虑在内。通过将相应的场值设置为零，该方法还可用于纯磁场或纯电场。

The following command can be used to activate and define the electromagnetic field:

> 中文：以下命令可用于激活和定义电磁场：

    /gate/geometry/setElectMagTabulateField3D PATH_TO_TEXT_FILE

    **Warning about Cherenkov process:**

It has been shown in recent Gate releases that activating the Cherenkov using in the physics list /gate/physics/addPhysicsList empenelope (or others) /gate/physics/addProcess Cerenkov is not enough to add the Cerenkov process in a Volume one **needs** to define an appropriate physics cut in the volume of interest, for the particule type of interest /gate/physics/Electron/SetCutInRegion Volume 0.1 mm in order to generate Cherenkov photon. The reason of the feature is still unclear.

> 中文：最近的 Gate 版本显示，在物理列表 /gate/physicals/addPhysicsList empenelope （或其他） /gate/physicals/addProcess Cerenkov 中使用激活 Cherenkov 不足以将 Cerenkov 过程添加到 Volume 中，**需要** 在感兴趣的 volume 中为感兴趣的粒子类型定义适当的物理切割/gate/physicals/Electron/SetCutInRegion Volume 0.1 mm 以产生切伦科夫光子。该功能的原因尚不清楚。

<!-- Source: cut_and_variance_reduction_technics.rst -->

<a id="cut-and-variance-reduction-technics-削减和方差减少技术"></a>
# Cut and Variance Reduction Technics

**中文：削减和方差减少技术**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="production-threshold-step-limiter-and-special-cuts-生产阈值-步数限制器和特殊切割"></a>
## Production threshold, step limiter and special cuts

**中文：生产阈值、步数限制器和特殊切割**

<a id="production-threshold-生产门槛"></a>
### Production threshold

**中文：生产门槛**

To avoid infrared divergence, charged particles processes (ionization and bremsstrahlung) require a threshold below which no secondary particles will be generated. Because of this requirement, gammas, electrons and positrons require production thresholds which the user should define. This threshold should be defined as a distance, or range cut-off, which is internally converted to an energy for individual materials. Production thresholds are defined for a geometrical region. In GATE, each volume is considered as a geometrical region. If no cut is defined, the region inherited the threshold of the parent volume. The default cut value of the world is set to 1.0 mm:

> 中文：为了避免红外发散，带电粒子过程（电离和轫致辐射）需要一个阈值，低于该阈值将不会生成二次粒子。由于这一要求，伽马、电子和正电子需要由用户定义的产生阈值。该阈值应定义为距离或范围截止，它在内部转换为单个材料的能量。生产阈值是针对几何区域定义的。在GATE中，每个volume被视为一个几何区域。如果未定义剪切，则该区域继承父级volume的阈值。世界的默认切割值设置为 1.0 毫米：

    /gate/physics/Gamma/SetCutInRegion      [Volume Name]  [Cut value] [Unit] 
    /gate/physics/Electron/SetCutInRegion   [Volume Name]  [Cut value] [Unit]
    /gate/physics/Positron/SetCutInRegion   [Volume Name]  [Cut value] [Unit]

For example:

> 中文：例如：

    /gate/physics/Gamma/SetCutInRegion     world  1.0 mm

The list of production threshold in range and in energy for each volume can be display with the command:

> 中文：每个volume的范围和能量生产阈值列表可以使用以下命令显示：

    /gate/physics/displayCuts

User should use this command after the initilization.

> 中文：用户应在初始化后使用该命令。

<a id="x-ray-cuts-and-auger-electrons-in-photo-electric-process-光电过程中的-x-射线切割和螺旋电子"></a>
### X-Ray cuts and auger electrons in photo-electric process

**中文：光电过程中的 X 射线切割和螺旋电子**

Secondary electron and photon production in low energy photo-electric process (livermore and penelope models) could be customized.

> 中文：低能光电过程中的二次电子和光子产生（利弗莫尔和佩内洛普模型）可以定制。

The auger electron could be activated in livermore and penelope models:

> 中文：俄歇电子可以在利弗莫尔和佩内洛普模型中被激活：

    /gate/physics/processes/PhotoElectric/setAugerElectron true

In livermore model, an energy threshold could be defined from which secondary particles are produced. The threshold is defined for the whole world of the simulation:

> 中文：在利弗莫尔模型中，可以定义产生二次粒子的能量阈值。阈值是针对 simulation 的整个世界定义的：

    /gate/physics/processes/PhotoElectric/setDeltaRayCut [value] [unit]
    /gate/physics/processes/PhotoElectric/setXRayCut [value] [unit]

<a id="step-limiter-步数限制器"></a>
### Step limiter

**中文：步数限制器**

**\< ! \> This part is recommended for advanced users only!**

> 中文：**\<！ \> 此部分仅推荐给高级用户！**

The step limiter can be considered as a process with fixed step size. It allows to limit the maximum size of step. As for production threshold, the step limiter is defined for a geometrical region and the region can inherit the step limiter of the parent volume. User have to define the step size in the region:

> 中文：步长限制器可以被认为是一个具有固定步长的过程。它允许限制步长的最大尺寸。对于生产阈值，为几何区域定义步长限制器，并且该区域可以继承父代volume的步长限制器。用户必须定义​​该区域的步长：

    /gate/physics/SetMaxStepSizeInRegion [Volume Name] [Step size] [Unit]

For example:

> 中文：例如：

    /gate/physics/SetMaxStepSizeInRegion world  1.0 mm

Then, the step limiter process has to be add to particles:

> 中文：然后，必须将步长限制器过程添加到粒子中：

    /gate/physics/ActivateStepLimiter proton

<a id="special-cuts-特别剪裁"></a>
### Special cuts

**中文：特别剪裁**

**\< ! \> This part is recommended for advanced users only!**

> 中文：**\<！ \> 此部分仅推荐给高级用户！**

The user can define four cuts to limit the tracking of a particle:

> 中文：用户可以定义四种切割来限制粒子的跟踪：

- the maximum total track length
- the maximum total time of flight
- the minimum kinetic energy
- the minimum remaining range

中文：
- 最大总轨道长度
- 最长总飞行时间
- 最小动能
- 最小剩余范围

While step limiter is affected to a step, special cuts are affected to a track. When a particle is stopped, the energy is deposited locally. As for production threshold, the special cuts are defined for a geometrical region and the region can inherit the special cuts of the parent volume.

> 中文：步数限制器影响步数，而特殊剪切则影响轨道。当粒子停止时，能量会局部沉积。至于生产阈值，特殊切割是针对几何区域定义的，并且该区域可以继承父代volume的特殊切割。

User have to define the values of the special cuts in the region and activate the cuts for particles:

> 中文：用户必须定义​​该区域中特殊切割的值并激活粒子的切割：

    /gate/physics/SetMaxToFInRegion world 5 s
    /gate/physics/SetMinKineticEnergyInRegion world 1 keV
    /gate/physics/SetMaxTrackLengthInRegion world 0.01 mm
    /gate/physics/SetMinRemainingRangeInRegion world 0.02 mm
    /gate/physics/ActivateSpecialCuts proton 

The user does not have to define all the cuts. The *ActivateSpecialCuts* command is effective for all the special cuts that are defined.

> 中文：The user does not have to define all the cuts. *ActivateSpecialCuts* 命令对所有定义的特殊剪切均有效。

<a id="variance-reduction-方差减少"></a>
## Variance reduction

**中文：方差减少**

Two standard reduction variance techniques are available in GATE: splitting and russian roulette. The weight of secondary particles is recalculated in function of the number of secondaries generated. User can also defined filters to increase the efficiency of these techniques.

> 中文：GATE 中提供了两种标准减少方差技术：分割和俄罗斯轮盘赌。二次粒子的重量根据生成的二次粒子的数量重新计算。用户还可以定义filters来提高这些技术的效率。

**\< ! \> User have to verify that all the tools he used in his simulation take into account particle weight!**

> 中文：**\<！ \> 用户必须验证他在simulation中使用的所有工具是否考虑了粒子重量！**

<a id="splitting-and-russian-roulette-分裂和俄罗斯轮盘赌"></a>
### Splitting and russian roulette

**中文：分裂和俄罗斯轮盘赌**

<a id="splitting-分裂"></a>
#### Splitting

**中文：分裂**

In this technique, the final state of the process is generated N times and the weight of each secondary is 1/N:

> 中文：在该技术中，过程的最终状态生成 N 次，每个次级的权重为 1/N：

    /gate/physics/processes/Bremsstrahlung/activateSplitting [Particle] [N]

    Parameter : [Particle]
    Parameter type  : s
    Omittable       : False

    Parameter : [N]
    Parameter type  : i
    Omittable       : False

Example: to split 100 times the electron bremsstrahlung photon (not that we specify that the e- is the particle which do the bremsstrahlung, but the split is applied on the generated photon):

> 中文：示例：将电子轫致辐射光子分裂 100 倍（不是说我们指定 e- 是进行轫致辐射的粒子，而是将分裂应用于生成的光子）：

    /gate/physics/processes/Bremsstrahlung/activateSplitting e- 100

<a id="russian-roulette-俄罗斯轮盘赌"></a>
#### Russian roulette

**中文：俄罗斯轮盘赌**

In this technique, Russian roulette is played on secondary particles. The survival probability is 1/N and the weight of each secondary is N:

> 中文：在这种技术中，俄罗斯轮盘赌是在次级粒子上玩的。生存概率为 1/N，每个次级的权重为 N：

    /gate/physics/processes/Bremsstrahlung/activateRussianRoulette [Particle] [N]

    Parameter : [Particle]
    Parameter type  : s
    Omittable       : False

    Parameter : [N]
    Parameter type  : i
    Omittable       : False

Example: to keep 2% of electron bremsstrahlung photon (2/100 = 1/50):

> 中文：示例：保留 2% 的电子轫致辐射光子 (2/100 = 1/50)：

    /gate/physics/processes/Bremsstrahlung/activateRussianRoulette e- 50

<a id="selective-splitting-and-russian-roulette-选择性分裂和俄罗斯轮盘赌"></a>
### Selective splitting and russian roulette

**中文：选择性分裂和俄罗斯轮盘赌**

To increase the efficiency of the splitting and the russian roulette technique, user can add selections criteria on the incident (primary) or secondary particles. The selection is done with filters. The filters for splitting and russian roulette are the same as for Actors. For example, to split bremsstrahlung photons with a vector direction inside a cone of 20 degrees around the x axis:

> 中文：为了提高分裂和俄罗斯轮盘赌技术的效率，用户可以添加事件（初级）或次级粒子的选择标准。选择通过filters完成。分割和俄罗斯轮盘赌的filters与Actors相同。例如，要以绕 x 轴 20 度的圆锥内的矢量方向分割轫致辐射光子：

    /gate/physics/processes/Bremsstrahlung/addFilter angleFilter secondaries
    /gate/physics/processes/Bremsstrahlung/secondaries/angleFilter/setAngle 20
    /gate/physics/processes/Bremsstrahlung/secondaries/angleFilter/setDirection 1 0 0

There are several filters types: filters on particle, particle ID, energy, direction, volume... See the chapter on Actor for a description of all filters.

> 中文：有几种filters类型：粒子filters、粒子ID、能量、方向、volume...有关所有filters的描述，请参阅关于Actor的章节。

<a id="tle-and-setle-track-length-estimator-tle-和-settle-轨道长度估计器"></a>
### TLE and seTLE (Track Length Estimator)

**中文：TLE 和 setTLE（轨道长度估计器）**

See the TLEDoseActor and SETLEDoseActor `tle_and_setle_track_length_estimator-label`.

> 中文：请参阅TLEDoseActor 和SETLEDoseActor `tle_and_setle_track_length_estimator-label`。

<!-- Source: source_and_particle_management.rst -->

<a id="source-source"></a>
# Source

**中文：Source**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

To introduce a source into a GATE simulation, the user has to define the type of source (voxelized, linacBeam, phaseSpace, PencilBeam, TPSPencilBeam or GPS) and its feature (angle, energy, and position). Many activity distributions are available in GATE. At each new event, the source manager decides randomly which source decays, and generates for it one or more primary particles.

> 中文：要将source引入GATEsimulation中，用户必须定义​​source的类型（体素化、linacBeam、phaseSpace、PencilBeam、TPSPencilBeam或GPS）及其特征（角度、能量和位置）。 GATE 中提供了许多活动分发。在每个新事件中，source管理器随机决定哪个source衰变，并为其生成一个或多个初级粒子。

<a id="creating-a-source-创建source"></a>
## Creating a source

**中文：创建source**

Different type of sources can be defined in the same GATE simulation. Each source is independent. The command to create a source is given below:

> 中文：不同类型的sources可以在同一个GATEsimulation中定义。每个source都是独立的。创建source的命令如下：

    /gate/source/NAME

where "NAME" defines the name of the source.

> 中文：其中“NAME”定义了source的名称。

<a id="adding-a-source-添加source"></a>
### Adding a source

**中文：添加source**

The next step is to add the source. For this, user has to type the following GATE command:

> 中文：下一步是添加source。为此，用户必须键入以下GATE命令：

    /gate/source/addSource NAME

or:

> 中文：或者：

    /gate/source/addSource NAME gps

In this example, a source "NAME" is added. Once a source has been added, a series of properties must be assigned to it. These properties are: activity, type of particle(s), energy distribution, energy value or bounds, angular emission, spatial distribution and location, and half-life. The commands required to assign these properties are described in the following paragraphs.

> 中文：在此示例中，添加了source“NAME”。添加source后，必须为其分配一系列属性。这些属性是：活性、粒子类型、能量分布、能量值或界限、角发射、空间分布和位置以及半衰期。以下段落描述了分配这些属性所需的命令。

<a id="defining-the-type-of-source-定义-source-的类型"></a>
### Defining the type of source

**中文：定义 source 的类型**

**Ion source**

> 中文：**离子source**

The ion source type can simulate any ion by defining its atomic number (Z), atomic weight (A), ionic charge in units of energy (Q), and its excitation energy in keV (E). It incorporates both the radioactive decay and the atomic de-excitation. This is the most "realistic" way of simulating a radionuclide; however, it is also the slowest.

> 中文：离子source类型可以通过定义其原子序数（Z）、原子量（A）、以能量为单位的离子电荷（Q）及其以keV为单位的激发能（E）来模拟任何离子。它结合了放射性衰变和原子去激发。这是模拟放射性核素最“现实”的方式；然而，它也是最慢的。

To use the ion source:

> 中文：要使用离子 source：

    /gate/source/NAME/gps/particle ion
    /gate/source/NAME/gps/ion 8 15 0 0
    /gate/source/NAME/setForcedUnstableFlag true
    /gate/source/NAME/useDefaultHalfLife

In the above example, an ion source of oxygen-15 has been defined with Z=8, A=15, Q=0, E=0 . If it is too slow, other options are available, as described below.

> 中文：在上面的示例中，氧 15 的离子source已定义为 Z=8、A=15、Q=0、E=0。如果速度太慢，可以使用其他选项，如下所述。

**Simple particles**

> 中文：**简单粒子**

You can choose from a long list of simple particles $`( e^{-} , e^{+}`$ , gamma, etc) to use in your simulations (use the help command to obtain the full list). For example:

> 中文：您可以从一长串简单粒子 $`( e^{-} , e^{+}`$、gamma 等）中进行选择以在模拟中使用（使用 help 命令获取完整列表）。例如：

    /gate/source/NAME/gps/particle gamma

defines a photon source and:

> 中文：定义光子source并且：

    /gate/source/NAME/gps/particle e+

defines a positron source. If you choose to use a particle, you will have to define more properties. As an example, the correct use of a positron source simulating fluorine-18 is:

> 中文：定义正电子source。如果您选择使用粒子，则必须定义更多属性。例如，模拟氟 18 的正电子source的正确使用是：

    /gate/source/NAME/gps/particle e+
    /gate/source/NAME/gps/energytype Fluor18
    /gate/source/NAME/setForcedUnstableFlag true
    /gate/source/NAME/setForcedHalfLife 6586 s

In the above example, more properties of fluorine-18 have been added by using the helper keyword Fluor18 (see below): half-life and energy distribution. Note that the branching ratios are not respected with this kind of simulation because no decay is simulated, i.e. emission is 100% positron. You may want to lower the activity by an appropriate factor to take this better point into account.

> 中文：在上面的示例中，通过使用辅助关键字 Fluor18（见下文）添加了氟 18 的更多属性：半衰期和能量分布。请注意，这种 simulation 不考虑分支比，因为没有模拟衰减，i.e。发射为100%正电子。您可能希望将活动降低适当的系数以考虑到这一点。

**Helper keywords**

> 中文：**辅助关键字**

These keywords are defined to help you to define the particle properties. The first three keywords define an positron energy distribution resulting from common beta emitters, and the last one defines a special two-particle source.

> 中文：定义这些关键字是为了帮助您定义粒子属性。前三个关键字定义了由常见 β 发射器产生的正电子能量分布，最后一个关键字定义了特殊的双粒子source。

For instance, **Fluor18** defines the positron energy spectrum of fluorine-18. Note that this keyword define only the energy spectrum, you still have to specify the particle $`e^{+}`$ and the half-life.

> 中文：例如，**Fluor18** 定义了氟 18 的正电子能谱。请注意，该关键字仅定义能谱，您仍然必须指定粒子 $`e^{+}`$ 和半衰期。

**Back-to-back** This keyword is implemented for PET simulations where two annihilation photons are generated at 180 degrees. This type of source is faster to simulate than the ion source or the positron source and allows for selecting emission angle. To use the back-to-back source type:

> 中文：**背对背** 此关键字是针对 PET 模拟实现的，其中两个湮灭光子以 180 度生成。这种类型的source比离子source或正电子source的模拟速度更快，并且允许选择发射角度。要使用背对背source类型：

    /gate/source/NAME/setType backtoback

Note that there are no radioactive decays simulated when using the back-to-back type and that you still have to define the particle (gamma), energy type (Mono) and energy-value (0.511 MeV). The back-to-back source does not consider photon accolinearity by default, but it can be enabled with the command "setAccolinearityFlag". If the accolinearity flag is set to True, a default value of 0.5 degrees (FWHM) is used for creating the accolinear angular distribution. However, the user can specify a custom value for accolinearity. In that case, the command "setAccoValue" expects the FWHM of the distribution:

> 中文：请注意，使用背靠背类型时不会模拟放射性衰变，并且您仍然必须定义粒子（伽马）、能量类型（单声道）和能量值（0.511 MeV）。默认情况下，背靠背source不考虑光子共线性，但可以使用命令“setAccolinearityFlag”启用。如果共线性标志设置为 True，则使用默认值 0.5 度 (FWHM) 创建共线性角分布。但是，用户可以指定共线性的自定义值。在这种情况下，命令“setAccoValue”需要分布的FWHM：

    /gate/source/NAME/setType backtoback
    /gate/source/NAME/setAccolinearityFlag True
    /gate/source/NAME/setAccoValue 0.5 deg

Please note, the default value of 0.5 degrees would override `/gate/source/NAME/setAccoValue 0.0 deg`. In case accolinearity should not be simulated, please set the "AccolinearityFlag" to False or omit the commands related to accolinearity. Note: In the past, there has been an issue with the accolinearity flag, see <https://github.com/OpenGATE/Gate/issues/381> for details.

> 中文：请注意，默认值 0.5 度将覆盖 `/gate/source/NAME/setAccoValue 0.0 deg`。如果不需要模拟共线性，请将“AccolinearityFlag”设置为False或省略与共线性相关的命令。注意：过去，共线性标志存在问题，请参阅<https://github.com/OpenGATE/Gate/issues/381>了解详细信息。

To debug, you can save the angle of the photons in an output file with that command:

> 中文：要进行调试，您可以使用该命令将光子的角度保存在输出文件中：

    /gate/source/setDebugPositronAnnihilationFlag True
    /gate/output/debugPositronAnnihilation/setFileName output/dataAcoBTB.bin

**FastI124**

> 中文：**FastI124**

FastI124 is a special source implementing a simplified decay scheme of the non-pure beta emitter iodine-124 in which positrons are emitted but not neutrinos, there is no nuclear recoil, gammas are emitted if their emission probability is \> 1%; and no atomic de-excitation occurs (no x-rays, Auger electrons). These simplifications allow for an increase in speed with respect to the ion source while retaining important features of iodine-124, i.e. gammas may be emitted concurrently with positrons to possibly create "dirty" coincidences. Since decay is simulated, branching ratios are respected hence no activity compensation is necessary.

> 中文：FastI124是特殊的source，实施非纯β发射体碘124的简化衰变方案，其中发射正电子但不发射中微子，没有核反冲，如果发射概率为\> 1%，则发射伽马射线；并且不会发生原子去激发（没有 X 射线、俄歇电子）。这些简化可以提高离子 source 的速度，同时保留碘 124、i.e 的重要特征。伽马射线可以与正电子同时发射，从而可能产生“肮脏”的巧合。由于模拟了衰变，因此考虑了支化比，因此不需要活性补偿。

To use the fastI124 source:

> 中文：要使用 fastI124 source：

    /gate/source/NAME/setType fastI124

The source takes care of particle definitions (gamma, positron) and energy distribution so that there is no need to specify a particle or mention its energy.

> 中文：source 负责粒子定义（伽马、正电子）和能量分布，因此无需指定粒子或提及其能量。

**Defining the activity**

> 中文：**定义活动**

To define the activity of the given source, the user defines the amount of activity and its unit using the following command:

> 中文：要定义给定source的活动，用户使用以下命令定义活动量及其单位：

    /gate/source/NAME/setActivity 5. becquerel

In this example, the total activity of the source referred to as "NAME" is set to 5 Bq. The activity can be defined in Curie (Ci) as well as in Becquerel (Bq).

> 中文：在此示例中，被称为“NAME”的source的总活性被设置为5 Bq。活度可以用居里 (Ci) 和贝克勒尔 (Bq) 来定义。

<a id="defining-the-energy-定义能量"></a>
### Defining the energy

**中文：定义能量**

**Energy distribution**

> 中文：**能量分配**

If the source does not take care of the type of energy distribution (e.g. fastI124), then it has to be explicitly defined. This can be achieved either by using a pre-defined spectrum (see helper keywords above) or by using built-in distributions.

> 中文：如果source不考虑能量分布的类型（e.g.fastI124），则必须明确定义它。这可以通过使用预定义的频谱（请参阅上面的帮助关键字）或使用内置分布来实现。

Candidates for built-in energy distributions are: mono-energetic "Mono", linear "Lin", powerlaw "Pow", exponential "Exp", Gaussian "Gauss", bremstrahlung "Brem", black-body "Bbody", cosmic diffuse gamma ray "Cdg", user-defined histogram "UserSpectrum", arbitrary point-wise spectrum "Arb", and user-defined energy per nucleon histogram "Epn". Capitalization is important: only strings given exactly as above will be recognized.

> 中文：内置能量分布的候选包括：单能“Mono”、线性“Lin”、幂律“Pow”、指数“Exp”、高斯“Gauss”、轫致辐射“Brem”、黑体“Bbody”、宇宙扩散伽马射线“Cdg”、用户定义直方图“UserSpectrum”、任意点谱“Arb”和用户定义的每个核子能量直方图“Epn”。大写很重要：只有完全按照上面给出的字符串才会被识别。

In the following example, all particles have the same energy:

> 中文：在以下示例中，所有粒子都具有相同的能量：

    /gate/source/NAME/gps/energytype Mono

**Energy value**

> 中文：**能量值**

You may have to specify the energy value (or bounds) depending on the type of energy distribution you have selected. For example, for monoenergetic distributions (like back-to-back sources), you specify the energy value with:

> 中文：您可能必须根据您选择的能量分布类型指定能量值（或界限）。例如，对于单能分布（如连续sources），您可以使用以下方式指定能量值：

    /gate/source/NAME/gps/monoenergy 511. keV

In the case of ions, the kinetic energy must be 0 since the ions are at rest:

> 中文：对于离子，动能必须为 0，因为离子处于静止状态：

    /gate/source/NAME/gps/monoenergy 0. ev

Any type of energy unit within the International System of Units (SI) can be used: eV, GeV, MeV, keV...

> 中文：可以使用国际单位制 (SI) 内的任何类型的能量单位：eV、GeV、MeV、keV...

**Examples**

> 中文：**示例**

1)  ion source for fluorine-18:

> 中文：1) 氟 18 的离子 source：

        /gate/source/NAME/gps/particle ion
        /gate/source/NAME/gps/ion 9 18 0 0
        /gate/source/NAME/gps/monoenergy 0. keV
        /gate/source/NAME/setForcedUnstableFlag true # WARNING - DEBUG - New command line to debug the use of ion particle type
        /gate/source/F18/useDefaultHalfLife

2)  positron source for flourine-18:

> 中文：2) 氟 18 的正电子source：

        /gate/source/NAME/gps/particle e+
        /gate/source/NAME/gps/energytype Fluor18
        /gate/source/NAME/setForcedUnstableFlag true
        /gate/source/NAME/setForcedHalfLife 6586 s

3)  backtoback for fluorine-18:

> 中文：3) 氟18的背对背：

        /gate/source/NAME/setType backtoback
        /gate/source/NAME/gps/particle gamma
        /gate/source/NAME/gps/monoenergy 511. keV
        /gate/source/NAME/setForcedUnstableFlag true
        /gate/source/NAME/setForcedHalfLife 6586 s

4)  fast iodine-124 source:

> 中文：4) 快速碘-124source：

        /gate/source/NAME/setType fastI124
        /gate/source/NAME/setForcedUnstableFlag true
        /gate/source/NAME/setForcedHalfLife 360806 s

![Figure 1: Properties of radioactive source](../figures/Table_rad_source_properties.jpg)

*Properties of radioactive source*

> 中文：*放射性source*的特性

Another way to define the energy of a radioactive source is to use the energytype UserSpectrum. You can define 3 different user spectra: a discrete spectrum, a histogram or a linear interpolated spectrum

> 中文：定义放射性source能量的另一种方法是使用能量类型UserSpectrum。您可以定义 3 种不同的用户光谱：离散光谱、直方图或线性插值光谱

**Example**:

> 中文：**例子**：

    ###################### Mode 1: Discrete Spectrum ###################
    /gate/source/addsource spectrumLine gps
    /gate/source/spectrumLine/gps/particle gamma
    /gate/source/spectrumLine/gps/energytype UserSpectrum
    /gate/source/spectrumLine/gps/setSpectrumFile ../data/DiscreteSpectrum.txt
    /gate/source/spectrumLine/setIntensity 1
    #################### Mode 1: Discrete Spectrum ####################

    #################### Mode 2: Histogram ####################
    /gate/source/addSource histogram gps
    /gate/source/histogram/gps/particle e-
    /gate/source/histogram/gps/energytype UserSpectrum
    /gate/source/histogram/gps/setSpectrumFile ../data/Histogram.txt
    /gate/source/histogram/setIntensity 10
    #################### Mode 2: Histogram ####################

    #################### Mode 3: Linear interpolation spectrum ####################
    /gate/source/addSource interpolationSpectrum gps
    /gate/source/interpolationSpectrum/gps/particle e-
    /gate/source/interpolationSpectrum/gps/energytype UserSpectrum
    /gate/source/interpolationSpectrum/gps/setSpectrumFile ../data/InterpolationSpectrum.txt
    /gate/source/interpolationSpectrum/setIntensity 10
    #################### Mode 3: Linear interpolation spectrum ####################

The user spectra are specified by a text file. The first number on the first line indicates the mode as follows: 1 - discrete, 2 - histogram, and 3 - interpolated spectrum. The second number on the first line specifies the energy, in MeV, of the lower edge of the first bin in histogram mode. (Though ignored in the discrete and interpolated modes, it must be present for the file to parse correctly.) The remaining lines specify the energy, in MeV, and the associated probability weighting. The probabilities will normalized by the GATE software.

> 中文：用户光谱由文本文件指定。第一行的第一个数字表示模式如下：1 - 离散，2 - 直方图，3 - 插值频谱。第一行的第二个数字指定直方图模式下第一个 bin 下边缘的能量（以 MeV 为单位）。 （尽管在离散和插值模式中被忽略，但它必须存在才能使文件正确解析。）其余行在MeV中指定能量以及相关的概率权重。概率将由GATE软件标准化。

The discrete spectrum generates particles with one of the listed energies:

> 中文：离散光谱生成具有所列能量之一的粒子：

    ################DiscreteSpectrum.txt ###################
    1   0
    0.2   0.2
    0.4   0.4
    0.6   0.6
    0.8   0.8
    1.0   1.0
    1.2   0.8
    1.4   0.6
    1.6   0.4
    1.8   0.2
    ###################################################

In histogram mode, the energy specified on each line corresponds to the upper edge of the respective bin. The energies of the generated particles will be between the minimum energy, specified on the first line of the file, and the upper edge of the last bin. Within each bin, the energies are distributed uniformly:

> 中文：在直方图模式下，每条线上指定的能量对应于相应箱的上边缘。生成的粒子的能量将介于文件第一行指定的最小能量和最后一个 bin 的上边缘之间。在每个箱内，能量均匀分布：

    ################## Histogram.txt #####################
    2   2
    2.2   0.2
    2.4   0.4
    2.6   0.6
    2.8   0.8
    3.0   1
    3.2   0.8
    3.4   0.6
    3.6   0.4
    3.8   0.2
    ##################################################

In interpolated mode, the energy of the generated particle will fall between the first and last energy specified, according to the probability distribution created by piecewise-linear interpolation between the points provided:

> 中文：在插值模式下，根据提供的点之间的分段线性插值创建的概率分布，生成的粒子的能量将落在指定的第一个和最后一个能量之间：

    ################ InterpolationSpectrum.txt #############
    3   0
    4.2   0.2
    4.4   0.4
    4.6   0.6
    4.8   0.8
    5.0   1
    5.2   0.8
    5.4   0.6
    5.6   0.4
    5.8   0.2
    #################################################

The following image present the result obtain for the 3 examples (available in example_UserSpectrum repository)

> 中文：下图显示了 3 个示例获得的结果（可在 example_UserSpectrum 存储库中找到）

![Figure 2: 3 different User spectra](../figures/UserSpectrum.jpg)

*3 different User spectra*

> 中文：*3种不同的用户光谱*

<a id="defining-the-angular-distribution-of-the-emission-定义发射的角分布"></a>
### Defining the angular distribution of the emission

**中文：定义发射的角分布**

An emission angle distribution can be defined with the angular span using:

> 中文：发射角分布可以使用角跨度定义：

    /gate/source/NAME/gps/angtype iso
    /gate/source/NAME/gps/mintheta 90. deg
    /gate/source/NAME/gps/maxtheta 90. deg
    /gate/source/NAME/gps/minphi 0. deg
    /gate/source/NAME/gps/maxphi 360. deg

In this case, all particles have the same polar angle (theta) of 90 degrees. They are all emitted along directions orthogonal to the z-axis. The particles are emitted with an azimuthal angle (phi) between 0 and 360 degrees, along all possible directions.

> 中文：在这种情况下，所有粒子都具有相同的 90 度极角 (theta)。它们都沿着与 z 轴正交的方向发射。粒子沿所有可能的方向以 0 到 360 度之间的方位角 (phi) 发射。

By default, a full span of 0-180 degrees for the polar angle and 0-360 degrees for the azimuthal angle are defined. The emission span can be reduced for back-to-back sources to speed up the simulation.

> 中文：默认情况下，极角定义为 0-180 度，方位角定义为 0-360 度。可以减少连续sources的发射跨度以加速simulation。

<a id="defining-the-shape-of-the-source-定义-source-的形状"></a>
### Defining the shape of the source

**中文：定义 source 的形状**

The last step is to define its geometry. The following command defines the type of source distribution:

> 中文：最后一步是定义其几何形状。以下命令定义source分布的类型：

    /gate/source/NAME/gps/type Volume

In the above description, a volumic source distribution has been chosen. Other types of source distribution can be used: *Point*, *Beam*, *Plane*, or *Surface*. The default value is *Point*.

> 中文：在上面的描述中，选择了Volumesource分布。可以使用其他类型的source分布：*点*、*梁*、*平面*或*表面*。默认值为*点*。

For a *Plane* source, the source shape type can be *Circle*, *Annulus*, *Ellipsoid*, *Square*, or *Rectangle*. For both *Surface* and *Volume* sources, this can be *Sphere*, *Ellipsoid*, *Cylinder*, or *Para*. The default source is a *Point* source and so *Shape* is not set to any of the above types. Each shape has its own parameters:

> 中文：对于 *平面* source，source 形状类型可以是 *圆形*、*环形*、*椭圆体*、*正方形* 或 *矩形*。对于 *Surface* 和 *Volume* sources，这可以是 *Sphere*、*Ellipsoid*、*Cylinder* 或 *Para*。默认 source 是 *Point* source，因此 *Shape* 未设置为上述任何类型。每个形状都有自己的参数：

    /gate/source/NAME/gps/shape Cylinder
    /gate/source/NAME/gps/radius 1. cm
    /gate/source/NAME/gps/halfz 1. mm

In the previous commands, the source is a cylinder with a radius of 1 cm and a length of 2 mm. Very often, the half-length is given rather than the full length.

> 中文：在前面的命令中，source 是一个半径为 1 厘米、长度为 2 毫米的圆柱体。很多时候，给出的是半长而不是全长。

- To define a circle, the radius (*radius*) should be set. (In reality it is not really a circle but a disk).
- To define an annulus, the inner (*radius0*) and outer radii (*radius*) should be given.
- To define an ellipse, square , or rectangle, the half-lengths along x (*halfx*) and y (*halfy*) have to be given.
- To define a sphere, only the radius (*radius*) only has to be specified.
- To define an ellipsoid, its half-lenghths in x (*halfx*), y (*halfy*), and z (*halfz*) have to be given.
- To define a cylinder with its axis along the z-axis, only the radius (*radius*) and the z half-length (*halfz*) have to be specified.
- To define parallelepipeds, the x (*halfx*), y (*halfy*), and z (*halfz*) half-lengths, and the angles alpha (*paralp*), theta (*parthe*), and phi (*parphi*) have to be given.

中文：
- 要定义圆，应设置半径 (*radius*)。 （实际上它并不是一个真正的圆，而是一个圆盘）。
- 要定义圆环，应给出内半径 (*radius0*) 和外半径 (*radius*)。
- 要定义椭圆形、正方形或矩形，必须给出沿 x (*halfx*) 和 y (*halfy*) 的半长。
- 要定义球体，只需指定半径 (*radius*)。
- 要定义椭球体，必须给出 x (*halfx*)、y (*halfy*) 和 z (*halfz*) 的半长。
- 要定义其轴沿 z 轴的圆柱体，只需指定半径 (*radius*) 和 z 半长 (*halfz*)。
- 要定义平行六面体，必须给出 x (*halfx*)、y (*halfy*) 和 z (*halfz*) 半长以及角度 alpha (*paralp*)、theta (*parthe*) 和 phi (*parphi*)。

<a id="define-the-placement-of-the-source-定义-source-的位置"></a>
### Define the placement of the source

**中文：定义 source 的位置**

The position of the source distribution can be defined using:

> 中文：source分布的位置可以使用以下方式定义：

    /gate/source/NAME/gps/centre 1. 0. 0. cm

In that example, the centre of the source distribution is 1 cm off-centered along the x-axis.

> 中文：在该示例中，source 分布的中心沿 x 轴偏离中心 1 厘米。

<a id="movement-of-a-source-source的移动"></a>
### Movement of a source

**中文：source的移动**

<a id="attach-to-a-volume-附加到volume"></a>
#### Attach to a volume

**中文：附加到volume**

The source can be attached to a volume:

> 中文：source 可以附加到 volume：

    /gate/source/[Source name]/attachTo   [Volume Name]

If the volume moves during the simulation, the source moves along with the volume. Note that when attaching a source to a volume, the source's placement becomes relative to the volume.

> 中文：如果volume在simulation期间移动，则source与volume一起移动。请注意，将 source 附加到 volume 时，source 的位置将相对于 volume 进行。

<a id="confining-a-source-限制source"></a>
#### Confining a source

**中文：限制source**

**Note: this is the old way of moving a source. It is very inefficient. Please consider using the "Attach to a volume" method instead.**

> 中文：**注意：这是移动 source 的旧方法。这是非常低效的。请考虑改用“附加到volume”方法。**

To define sources in movement, the source distribution have to be confined in a Geant4 volume. This volume will be animated using the usual GATE command as described in Chapter 4 of this manual.

> 中文：为了定义运动中的sources，source分布必须被限制在Geant4volume中。此volume 将使用本手册第 4 章中所述的常用GATE 命令进行动画处理。

The command:

> 中文：命令：

    /gate/source/NAME/gps/confine NAME_phys

specifies that the emission must be confined to a volume of the Geant4 geometry. In this case, the emission distribution is the intersection of the General Particle Source (GPS) and the Geant4 volume. The Geant4 volume must be specified by its physical volume name: GATEname + '\_phys'.

> 中文：指定发射必须限制在 Geant4 几何形状的 volume 内。在这种情况下，发射分布是一般粒子Source（GPS）和Geant4volume的交集。 Geant4 volume 必须由其物理 volume 名称指定：GATEname + '\_phys'。

One should note that the confinment slows down the simulation, the confinement volume must have an intersection with the GPS shape, and the confinement volume must not be too large as compared to the GPS shape.

> 中文：应该注意的是，约束会减慢simulation的速度，约束volume必须与GPS形状相交，并且约束volume与GPS形状相比不得太大。

A complete example of a moving source can be found in the SPECT benchmark or in the macro hereafter:

> 中文：移动source的完整示例可以在SPECT基准或下面的宏中找到：

    # Define the shape/dimensions of the moving source
    /gate/MovingSource/geometry/setRmax 5. cm
    /gate/MovingSource/geometry/setRmin 0. cm
    /gate/MovingSource/geometry/setHeight 20. cm
    /gate/MovingSource/moves/insert translation
    /gate/MovingSource/translation/setSpeed 0 0 0.04 cm/s

    # Define the shape/dimensions of the large sourcecontainer
    # that should contain the full trajectory of the moving source
    /gate/source/SourceContainer/gps/type Volume
    /gate/source/SourceContainer/gps/shape Cylinder
    /gate/source/SourceContainer/gps/radius 4. cm
    /gate/source/SourceContainer/gps/halfz 30. cm
    # Define the placement of the SourceContainer
    /gate/source/SourceContainer/gps/centre 0. 0. 0. cm
    # Define the source as a gamma source
    /gate/source/SourceContainer/gps/particle gamma
    # Define the gamma energy
    /gate/source/SourceContainer/gps/energy 140. keV
    # Set the activity of the source
    /gate/source/SourceContainer/setActivity 5000. Bq
    # Define a confinement and confine the large container to
    # the MovingSource at a position defined by the time and
    # the translation speed
    /gate/source/SourceContainer/gps/confine MovingSource_phys

<a id="example-two-gammas-示例-两个伽玛"></a>
#### Example: two gammas

**中文：示例：两个伽玛**

The following example gives a script to insert a point source of back-to-back type:

> 中文：以下示例提供了一个插入背对背类型的点source的脚本：

    # A new source with an arbitrary name #(``twogamma'') is created
    /gate/source/addSource twogamma
    # The total activity of the source is set
    /gate/source/twogamma/setActivity 0.0000001 Ci
    # The source emits pairs of particles back-to-back
    /gate/source/twogamma/setType backtoback
    # The particles emitted by the source are gammas
    /gate/source/twogamma/gps/particle gamma
    # The gammas have an energy of 511 keV
    /gate/source/twogamma/gps/energytype Mono
    /gate/source/twogamma/gps/monoenergy 0.511 MeV
    # The source is a full sphere with radius 0.1 mm,
    # located at the centre of the FOV
    /gate/source/twogamma/gps/type Volume
    /gate/source/twogamma/gps/shape Sphere
    /gate/source/twogamma/gps/radius 0.1 mm
    /gate/source/twogamma/gps/centre 0. 0. 0. cm
    # The angular distribution of emission angles is isotropic
    /gate/source/twogamma/gps/angtype iso
    # The parameters below mean that the source emits
    # at all angles along the z axis
    /gate/source/twogamma/gps/mintheta 0. deg
    /gate/source/twogamma/gps/maxtheta 180. deg
    # Uncomment the parameters below if you want the source
    # to emit in an XY (transverse) plane
    /gate/source/twogamma/gps/mintheta 90. deg
    /gate/source/twogamma/gps/maxtheta 90. deg
    # The parameters below mean that the source emits
    # at all angles in the transverse (XY) directions
    /gate/source/twogamma/gps/minphi 0. deg
    /gate/source/twogamma/gps/maxphi 360. deg

<a id="defining-a-cold-source-定义感冒source"></a>
### Defining a cold source

**中文：定义感冒source**

To define a cold (i.e. with no activity) volume in a phantom, a dedicated command is available.

> 中文：要在体模中定义冷（i.e.无活动）volume，可以使用专用命令。

The command:

> 中文：命令：

    /gate/source/NAME/gps/Forbid Volume_Name

The following example explains how to use this option. First you must define a volume that defines the cold region:

> 中文：以下示例说明了如何使用此选项。首先，您必须定义一个 volume 来定义冷区域：

    /gate/world/daughters/name cold_area
    /gate/world/daughters/insert cylinder
    /gate/cold_area/vis/forceWireframe
    /gate/cold_area/vis/setColor green
    /gate/cold_area/geometry/setRmax 3.0 cm
    /gate/cold_area/geometry/setHeight 1. cm

Then you describe your source with the Forbid command:

> 中文：然后你用禁止命令描述你的source：

    /gate/source/addSource number1
    /gate/source/number1/setActivity 100000. becquerel
    /gate/source/number1/gps/particle gamma
    /gate/source/number1/setType backtoback
    /gate/source/number1/gps/type Volume
    /gate/source/number1/gps/shape Cylinder
    /gate/source/number1/gps/radius 5. cm
    /gate/source/number1/gps/halfz 0.5 cm
    /gate/source/number1/gps/centre 0. 0. 0. cm
    /gate/source/number1/gps/monoenergy 511. keV
    /gate/source/number1/gps/angtype iso
    /gate/source/number1/gps/Forbid cold_area_phys
    /gate/source/number1/dump 1
    /gate/source/list

It is important to remember that the /gate/run/initialize command must have been executed prior to using the Forbid command because phantom geometries are not available until after they are initialized.

> 中文：请务必记住，必须在使用 Forbid 命令之前执行 /gate/run/initialize 命令，因为幻影几何图形只有在初始化后才可用。

<a id="visualizing-a-source-可视化source"></a>
### Visualizing a source

**中文：可视化source**

To check that sources are at the right location in the geometry, you can use the following command:

> 中文：要检查 sources 是否位于几何图形中的正确位置，可以使用以下命令：

    /gate/source/[Source name]/visualize

along with a real time viewer (e.g. OpenGL). To visualize a source, Gate will randomly pick a certain number of points within the source and display them on the screen, along with the geometry. The full syntax is:

> 中文：以及实时查看器（e.g.OpenGL）。为了可视化 source，Gate 将在 source 内随机选取一定数量的点，并将它们与几何图形一起显示在屏幕上。完整的语法是：

    /gate/source/[Source name]/visualize count color size

where name is the name of the source, count is the number of random points to pick up (must be \> 0 and \<= 10000), color is the color to assign to those points (valid colors are: white, gray, grey, black, red, green, blue, cyan, magenta, yellow), and size is the screen size (in pixels) of each point (must be \> 0 and \<= 20 ).

> 中文：其中 name 是 source 的名称，count 是要选取的随机点的数量（必须为 \> 0 和 \<= 10000），color 是分配给这些点的颜色（有效颜色为：白色、灰色、灰色、黑色、红色、绿色、蓝色、青色、品红色、黄色），而 size 是每个点的屏幕尺寸（以像素为单位）（必须为 \> 0 和 \<= 20）。

Depending on the size and shape of the source, more or fewer points may be necessary.

> 中文：根据source的大小和形状，可能需要更多或更少的点。

- Example:

中文：
- 例子：

      /gate/source/backgroundSource/visualize 2000 yellow 3
      /gate/source/hotRegion/visualize 5000 red 2

<a id="intensity-强度"></a>
### Intensity

**中文：强度**

If several sources have been added and no activity is defined, user can use intensity to define the source priorities. A high intensity correspond to a high priority. For each event, the source is randomly selected taking into account the intensity of each sources:

> 中文：如果添加了多个sources并且未定义任何活动，用户可以使用强度来定义source优先级。高强度对应于高优先级。对于每个事件，考虑到每个 sources 的强度，随机选择 source：

    /gate/source/MyBeam/setIntensity [value]

<a id="pencil-beam-source-笔形光束source"></a>
## Pencil Beam source

**中文：笔形光束source**

> [!WARNING]
> Prior to GATE 9.2, the time column did not produce usable output due to an uninitialized variable in the pencil beam source.
>
> This also affects the simulation of neutrons, which may be partially or entirely cut from all events of the run.
>
> If you rely on the global event time or the simulation of neutrons, make sure to use GATE 9.2 or newer.

> [!WARNING]
> 在GATE 9.2之前，由于笔形光束source中存在未初始化的变量，时间列不会产生可用的输出。
>
> 这也会影响中子的simulation，它可能会部分或全部从运行的所有事件中被切断。
>
> 如果您依赖全局事件时间或中子 simulation，请确保使用 GATE 9.2 或更新版本。

The simulation source can be a pencil beam. This source allows for characterizing a beam of particles having energy and optical properties. This beam can be used for instance in order to characterize a clinical beam interacting in a passive beam line or to characterize a spot from an active scanning beam delivery system.

> 中文：simulationsource可以是笔形光束。该source允许表征具有能量和光学特性的粒子束。该光束可用于例如表征在无源光束线中相互作用的临床光束或表征来自主动扫描光束传输系统的光斑。

Create the source:

> 中文：创建source：

    /gate/source/addSource [Source name] PencilBeam

One can select the type of particle used for the pencil beam (proton, e-, etc.):

> 中文：人们可以选择用于笔形束的粒子类型（质子、电子等）：

    /gate/source/  [Source name]  /setParticleType [particle_type]

Alternatively, one can define a specific type of ion, by defining the particle type as "GenericIon" and then specifying the particle parameters of the ion to be generated: Z: AtomicNumber, A: AtomicMass, Q: Charge of Ion (in unit of e), E: Excitation energy (in keV). As an example, the definition of a C12 ion beam is given:

> 中文：或者，可以通过将粒子类型定义为“GenericIon”，然后指定要生成的离子的粒子参数来定义特定类型的离子：Z：AtomicNumber，A：AtomicMass，Q：离子电荷（以 e 为单位），E：激发能量（以 keV 为单位）。作为示例，给出了 C12 离子束的定义：

    /gate/source/  [Source name]  /setParticleType GenericIon
    /gate/source/PBS/setIonProperties 6 12 6 0

The energy spectrum of the source is Gaussian and is defined by a mean energy and standard deviation:

> 中文：source 的能谱是高斯分布的，由平均能量和标准差定义：

    /gate/source/ [Source name] /setEnergy [mean_energy] [Unit]
    /gate/source/ [Source name] /setSigmaEnergy [energy_standard_deviation] [Unit]

The source position can be set as follows:

> 中文：source位置可以设置如下：

    /gate/source/ [Source name] /setPosition [Pos_X Pos_Y Pos_Z] [Unit]

The pencil beam shape is Gaussian. The spot size can is defined by the standard deviation of the normal probability density function in x and y directions. The beam default direction being +z:

> 中文：笔形光束形状为高斯光束。光斑尺寸可以由 x 和 y 方向上的正态概率密度函数的标准偏差来定义。光束默认方向为 +z：

    /gate/source/ [Source name] /setSigmaX [spot_size_X] [Unit]
    /gate/source/ [Source name] /setSigmaY [spot_size_Y] [Unit]

The beam is also characterized by its divergences: Theta in the XoZ plan and Phi in the YoZ plan. The beam divergence is defined by the standard deviation of the normal probability density function:

> 中文：光束的特征还在于它的发散度：XoZ 平面中的 Theta 和 YoZ 平面中的 Phi。光束发散度由正态概率密度函数的标准差定义：

    /gate/source/ [Source name] /setSigmaTheta [divergence_Theta] [Unit]
    /gate/source/ [Source name] /setSigmaPhi [divergence_Phi] [Unit]

The correlation between spot size and divergence (in the two plans) is characterized by the beam emittance. The beam emittance is defined by the standard deviation of the normal probability density function. The Emittance of the beam has to be lower (or equal) than the ellipse phase space area: \[Emittance_X_Theta\] \<= Pi\* \[divergence_Theta\] \* \[spot_size_X\] and \[Emittance_Y_Phi\] \<= Pi\* \[divergence_Phi\] \* \[spot_size_Y\].

> 中文：光斑尺寸和发散度（在两个平面中）之间的相关性由光束发射率来表征。光束发射率由正态概率密度函数的标准偏差定义。光束的发射率必须低于（或等于）椭圆相空间面积：\[Emittance_X_Theta\] \<= Pi\* \[divergence_Theta\] \* \[spot_size_X\] 和 \[Emittance_Y_Phi\] \<= Pi\* \[divergence_Phi\] \* \[spot_size_Y\]。

Please note that for emittance, the unit cannot be selected and has to be "mm\*mrad":

> 中文：请注意，对于发射度，单位无法选择，必须为“mm\*mrad”：

    /gate/source/ [Source name] /setEllipseXThetaEmittance [Emittance_X_Theta] mm*mrad
    /gate/source/ [Source name] /setEllipseYPhiEmittance [Emittance_Y_Phi] mm*mrad

When defining the beam parameters, one can define the beam convergence or divergence in the two plans (XoZ and YoZ), by setting the "RotationNorm" either to "positive" for a convergent beam or to "negative" for a divergent beam:

> 中文：定义光束参数时，可以通过将“RotationNorm”设置为“正”（对于会聚光束）或“负”（对于发散光束）来定义两个计划（XoZ和YoZ）中的光束会聚或发散：

    /gate/source/ [Source name] /setEllipseXThetaRotationNorm [negative or positive]
    /gate/source/ [Source name] /setEllipseYPhiRotationNorm [negative or positive]

Users can also define the direction of the beam, which is by default +z (0 0 1), by rotating the beam along the x, y and z axis. For instance, to rotate the beam direction around the x-axis by 90°:

> 中文：用户还可以通过沿 x、y 和 z 轴旋转光束来定义光束方向，默认为 +z (0 0 1)。例如，要将光束方向绕 x 轴旋转 90°：

    /gate/source/ [Source name] /setRotationAxis 1 0 0
    /gate/source/ [Source name] /setRotationAngle 90 deg

A TestFlag can be turned on for advanced testing of the source only. It provides additional output:

> 中文：仅可打开 TestFlag 进行 source 的高级测试。它提供额外的输出：

    /gate/source/ [Source name] /setTestFlag true

The number of particles simulated is defined using the conventional command:

> 中文：模拟的粒子数量使用常规命令定义：

    /gate/application/setTotalNumberOfPrimaries [number_of_primaries]

**Example**

> 中文：**例子**

In the following example, we defined a 180 MeV proton beam, with 1 MeV energy spread. The beam is asymmetrical and convergent. The direction is -Y:

> 中文：在以下示例中，我们定义了 180 MeV 质子束，能量扩散为 1 MeV。光束是不对称且会聚的。方向为-Y：

    /gate/source/addSource PBS PencilBeam
    /gate/source/PBS/setParticleType proton
    /gate/source/PBS/setEnergy 188.0 MeV
    /gate/source/PBS/setSigmaEnergy 1.0 MeV
    /gate/source/PBS/setPosition 0 0 0 mm
    /gate/source/PBS/setSigmaX 2 mm
    /gate/source/PBS/setSigmaY 4 mm
    /gate/source/PBS/setSigmaTheta 3.3 mrad
    /gate/source/PBS/setSigmaPhi 3.8 mrad
    /gate/source/PBS/setEllipseXThetaEmittance 15 mm*mrad
    /gate/source/PBS/setEllipseXThetaRotationNorm negative
    /gate/source/PBS/setEllipseYPhiEmittance 20 mm*mrad
    /gate/source/PBS/setEllipseYPhiRotationNorm negative
    /gate/source/PBS/setRotationAxis 1 0 0
    /gate/source/PBS/setRotationAngle 90 deg
    /gate/application/setTotalNumberOfPrimaries 10

**Pencil beam source coordinate system**

> 中文：**笔形光束source坐标系**

![Figure 3: PBS coordinate](../figures/PBS-coordinate.jpg)

*PBS coordinate*

> 中文：*PBS坐标*

<a id="tps-pencil-beam-source-tps笔形光束source"></a>
## TPS Pencil Beam source

**中文：TPS笔形光束source**

The source of the simulation can be a stack of pencil beams. This source has been designed in order to allow the simulation of real treatment plans for active beam scanning delivery techniques.

> 中文：simulation的source可以是一堆笔形梁。此source 的设计是为了允许主动光束扫描传输技术的真实治疗计划simulation。

For a more practical understanding of the source, the user is invited to execute the TPS source validation procedure available in the GitHub [GateContrib](https://github.com/OpenGATE/GateContrib) of Gate, in the GATE-RTion branch.

> 中文：为了更实际地了解source，请用户执行TPSsource验证程序，可在Gate的GATE-RTion分支的GitHub[GateContrib](https://github.com/OpenGATE/GateContrib)中使用。

Create the source:

> 中文：创建source：

    /gate/source/addSource [Source name]  TPSPencilBeam

One can select the type of particle used for the pencil beam (proton, e-, etc.):

> 中文：人们可以选择用于笔形束的粒子类型（质子、电子等）：

    /gate/source/ [Source name] /setParticleType [particle_type]

Alternatively, one can define a specific type of ion, by defining the particle type as "GenericIon" and then specifying the particle parameters of the ion to be generated: Z: AtomicNumber, A: AtomicMass, Q: Charge of Ion (in unit of e), E: Excitation energy (in keV). As an example, the definition of a C12 ion beam is given:

> 中文：或者，可以通过将粒子类型定义为“GenericIon”，然后指定要生成的离子的粒子参数来定义特定类型的离子：Z：AtomicNumber，A：AtomicMass，Q：离子电荷（以 e 为单位），E：激发能量（以 keV 为单位）。作为示例，给出了 C12 离子束的定义：

    /gate/source/  [Source name]  /setParticleType GenericIon
    /gate/source/PBS/setIonProperties 6 12 6 0

A treatment plan is made of one or multiple fields, each field being described by a gantry angle and a collection of pencil beams having different energies, directions, weights etc. user has to select the "plan description file" of the simulation:

> 中文：治疗计划由一个或多个区域组成，每个区域由龙门架角度和具有不同能量、方向、重量等的笔形光束集合来描述。用户必须选择simulation的“计划描述文件”：

    /gate/source/ [Source name] /setPlan [plan_description_file]

It is possible to simulate all fields simultaneously or only some of them, by using the setting the "setAllowedFieldID" or "setNotAllowedField" commands. In the example below, all fields will be simulated except the field \[field_ID_3\]:

> 中文：通过使用“setAllowedFieldID”或“setNotAllowedField”命令的设置，可以同时模拟所有字段或仅模拟其中的某些字段。在下面的示例中，将模拟除字段 \[field_ID_3\] 之外的所有字段：

    /gate/source/ [Source name] /setNotAllowedFieldID [field_ID_3]

In the example below, only the field \[field_ID_3\] will be simulated:

> 中文：在下面的示例中，仅模拟字段 \[field_ID_3\]：

    /gate/source/ [Source name] /setAllowedFieldID [field_ID_3]

In case a single field for delivery is selected, it is also possible to select a specific layer in that field:

> 中文：如果选择了单个交付字段，也可以在该字段中选择特定层：

    /gate/source/ [Source name] /setAllowedFieldID [field_ID]
    /gate/source/ [Source name] /selectLayerID [n; n=0 being the first layer]

In case a single field and a single layer for delivery are selected, it is also possible to select a specific spot in that field:

> 中文：如果选择单个字段和单个层进行交付，也可以在该字段中选择特定点：

    /gate/source/ [Source name] /setAllowedFieldID [field_ID]
    /gate/source/ [Source name] /selectLayerID [n; n=0 being the first layer]
    /gate/source/ [Source name] /selectSpotID [m; m=0 being the first spot of that layer]

In the "plan description file", each single spot is characterized by its position at treatment isocenter and also by its weight or metersetweight (intensity). In some cases the spot metersetweight provided by in the "treatment plan file" corresponds directly to a number of particles N (first scenario). In this case, the user should use the following command:

> 中文：在“计划描述文件”中，每个单个点的特征在于其在治疗等中心点的位置以及其重量或计量重量（强度）。在某些情况下，“处理计划文件”中提供的点计量重量直接对应于颗粒数量N（第一种情况）。在这种情况下，用户应使用以下命令：

    /gate/source/ [Source name] /setSpotIntensityAsNbIons true

In other cases, the spot metersetweight provided by in the "treatment plan file" corresponds to a number of Monitor Units MU (or counts) and the relationship between MU and number of particles N must be inserted in the simulation (second scenario). In this case, the user should use the command below and provide a polynomial description of the calibration curve (N/MU) as a function of energy E into the "source description file" (default option):

> 中文：在其他情况下，“处理计划文件”中提供的点计量重量对应于多个监控单元MU（或计数），并且MU和粒子数量N之间的关系必须插入simulation（第二种情况）中。在这种情况下，用户应使用以下命令，并将校准曲线 (N/MU) 的多项式描述作为能量 E 的函数提供到“source 描述文件”（默认选项）中：

    /gate/source/ [Source name] /setSpotIntensityAsNbIons false

It is possible to simulate each spot either with the same probability (flat generation) or stochasticaly by accounting for the spot intensity (probability density function). The second option is strongly advised (for efficiency) and used by default. In case the first option will be selected, the intensity of each spot will be set to 1 and the scoring of each spot will be weighted by the initial spot intensity. It is possible to select the first or second option by setting the "FlatGenerationFlag" to true or false, respectively:

> 中文：可以以相同的概率（平坦生成）或通过考虑点强度（概率密度函数）随机地模拟每个点。强烈建议使用第二个选项（为了提高效率）并默认使用。如果选择第一个选项，则每个点的强度将设置为 1，并且每个点的评分将按初始点强度进行加权。可以通过将“FlatGenerationFlag”分别设置为 true 或 false 来选择第一个或第二个选项：

    /gate/source/ [Source name] /setFlatGenerationFlag [true or false]

The delivery of each spot in the treatment plan can either be sorted (from first spot read in the "treatment plan file" to the latest) or randomly (i.e. in a stochastic fashion) accordingly the spot intensity (default option):

> 中文：治疗计划中每个点的交付可以根据点强度（默认选项）进行排序（从“治疗计划文件”中读取的第一个点到最新的点）或随机（i.e.以随机方式）：

    /gate/source/ [Source name] /setSortedSpotGenerationFlag [true or false]

The physical properties of each single pencil beam delivered are computed using the "source description file". This file consists in a set of polynomial equations allowing to define the physical and optical properties of each single pencil beam with energy, as well as the calibration N/MU as a function of energy (in case the option setSpotIntensityAsNbProtons is set to false). Pencil beam properties are those described in the previous section "Pencil Beam source":

> 中文：使用“source描述文件”计算所交付的每个单笔形光束的物理属性。该文件由一组多项式方程组成，允许用能量定义每个笔形光束的物理和光学属性，以及作为能量函数的校准 N/MU（如果选项 setSpotIntensityAsNbProtons 设置为 false）。笔形光束属性如前一节“笔形光束source”中所述：

    /gate/source/ [Source name] /setSourceDescriptionFile [source_description_file]

Irradiation systems can be tuned with either a convergent beam or a divergent beam. By default, the system is defined as divergent:

> 中文：照射系统可以用会聚光束或发散光束进行调谐。默认情况下，系统被定义为发散：

    /gate/source/ [Source name] /setBeamConvergence [true or false]

In some cases, it could be that one axis is divergent and the other convergent (or vice-versa). The following options allow setting the convergence/divergence properties of the beam separately:

> 中文：在某些情况下，可能一个轴发散而另一轴收敛（或反之亦然）。以下选项允许单独设置光束的会聚/发散属性：

    /gate/source/ [Source name] /setBeamConvergenceXTheta [true or false]
    /gate/source/ [Source name] /setBeamConvergenceYPhi [true or false]

The polynomial function describing the energy spread of the beam can be provided either in percentage of the mean energy (default option) or in absolute MeV:

> 中文：描述光束能量分布的多项式函数可以以平均能量的百分比（默认选项）或绝对MeV的形式提供：

    /gate/source/ [Source name] /setSigmaEnergyInMeVFlag [true or false]

A TestFlag can be turned on for advanced testing of the source only. It provides additional output:

> 中文：仅可打开 TestFlag 进行 source 的高级测试。它提供额外的输出：

    /gate/source/ [Source name] /setTestFlag true

The number of particles simulated is defined using the conventional command:

> 中文：模拟的粒子数量使用常规命令定义：

    /gate/application/setTotalNumberOfPrimaries 10

**Example**

> 中文：**例子**

The following example shows how to simulate a proton treatment plan based on the 2 following input files: "MyPlanDescriptionFile.txt" and "MySourceDescriptionFile.txt". The beam is considered convergent and the spot intensities are defined as number of protons:

> 中文：以下示例显示如何根据以下 2 个输入文件模拟质子治疗计划：“MyPlanDescriptionFile.txt”和“MySourceDescriptionFile.txt”。光束被认为是会聚的，光斑强度定义为质子数：

    /gate/source/addSource PBS TPSPencilBeam
    /gate/source/PBS/setParticleType proton
    /gate/source/PBS/setPlan MyPlanDescriptionFile.txt
    /gate/source/PBS/setNotAllowedFieldID 1
    /gate/source/PBS/setFlatGenerationFlag false
    /gate/source/PBS/setSourceDescriptionFile MySourceDescriptionFile.txt
    /gate/source/PBS/setSpotIntensityAsNbIons true
    /gate/source/PBS/setBeamConvergence true
    /gate/application/setTotalNumberOfPrimaries 10

**About the "source_description_file"**

> 中文：**关于“source_description_file”**

It contains the source to isocenter distance, and scanning magnets distance to isocenter in x- and y-directions. These parameters allow for computing the position and direction of each single pencil beam at the source position defined by the user (nozzle entrance or exit). It contains 9 polynomial equations: 2 describing the energy properties (mean energy in MeV and energy spread in % or MeV), 6 describing the optical properties of the beam (spot size in mm, beam divergence in rad and beam emittance in mm.rad; each in x- and y-directions), 1 describing the beam monitor calibration in number of particles per monitor unit (N/MU). Polynomials are functions of the system energy, which is read in the "plan description file" for each pencil beam. For each polynomial, one has to give the polynomial order and then the polynomial parameters. For instance, for a second order polynomial (ax² + bx + c), one has to give the polynomial order: 2, followed by the a, b and c parameters in this order. Please note that their is no choice about the units used for the different polynomials!! Please have a look to example "example_Radiotherapy/example5" in the source code. Warning, it is possible to override the definition of the energy spread (% or MeV) directly in the source description file, by adding “%” or “PERCENT” or “percent” or “MeV” directly before the polynomial order in the source description file.

> 中文：它包含 source 到等中心点的距离，以及扫描磁体到 x 和 y 方向等中心点的距离。这些参数允许计算用户定义的source位置（喷嘴入口或出口）处的每个单笔形光束的位置和方向。它包含 9 个多项式方程：2 个描述能量属性（以 MeV 为单位的平均能量和以 % 或 MeV 为单位的能量扩散），6 个描述光束的光学属性（以 mm 为单位的光斑尺寸，以 rad 为单位的光束发散度，以 mm.rad 为单位的光束发射率；每个在 x 和 y 方向），1 个以每个监视器单元的粒子数 (N/MU) 为单位描述光束监视器校准。多项式是系统能量的函数，可在每个笔形光束的“计划描述文件”中读取。对于每个多项式，必须给出多项式阶数，然后给出多项式参数。例如，对于二阶多项式 (ax² + bx + c)，必须给出多项式阶数：2，然后按此顺序给出 a、b 和 c 参数。请注意，他们无法选择不同多项式所使用的单位！请查看 source 代码中的示例“example_Radiotherapy/example5”。警告，可以通过直接在 source 描述文件中的多项式阶数之前添加“%”或“PERCENT”或“百分比”或“MeV”，直接覆盖source描述文件中的能量扩散（%或MeV）的定义。

**About the "plan_description_file"**

> 中文：**关于“plan_description_file”**

It contains many informations about the plan, but not all of them are taken into account for the simulation, as for instance the number of fractions. These additional informations may be used in further releases. Please have a look to example "example_Radiotherapy/example5" and "Gate/examples/example_Radiotherapy/example5/data/PlanDescriptionToGATE.txt" file. Warning, the unused fields of the plan description file cannot be removed. The main parameters of the file are the number of fields, gantry angle for each field, energy of each layer from each field, number of spots in each layer, spot description (position in x- and y- direction at isocenter and intensity) for each spot from each layer.

> 中文：它包含有关计划的许多信息，但 simulation 并未考虑所有信息，例如分数的数量。这些附加信息可能会在进一步的版本中使用。请查看示例“example_Radiotherapy/example5”和“Gate/examples/example_Radiotherapy/example5/data/PlanDescriptionToGATE.txt”文件。警告，计划描述文件中未使用的字段无法删除。文件的主要参数是场数、每个场的龙门架角度、每个场每层的能量、每层中的点数量、每层每个点的点描述（等中心点在 x 和 y 方向上的位置和强度）。

**TPS Pencil Beam source coordinate system in relationship with the Pencil Beam Source**

> 中文：**TPS 笔形光束 source 与笔形光束 Source** 相关的坐标系

The Pencil Beam source (PBS) is set-up according to IEC coordinate system; i.e. beam direction +Z, spot position in X and Y (see picture below)

> 中文：笔形光束source（PBS）根据IEC坐标系设置； i.e。光束方向 +Z，X 和 Y 方向的光斑位置（见下图）

![Figure 4: TPS coordinate](../figures/TPS-coordinate.jpg)

*TPS coordinate*

> 中文：*TPS坐标*

The TPS PencilBeam source (TPS) consists in a collection of PencilBeam sources and DICOM image coordinate system is considered as shown in the picture. Relationship between the two sources (from IEC coordinates to DICOM coordinates) is summarized in the table below:

> 中文：TPS PencilBeam source (TPS) 由PencilBeam sources 和DICOM 图像坐标系的集合组成，如图所示。两个sources（从IEC坐标到DICOM坐标）之间的关系总结如下表：

|            | PBS source (+X, +Y, +Z) |
|------------|-------------------------|
| Gantry 0   | TPS source (+X, +Z, +Y) |
| Gantry 90  | TPS source (+Y, +Z, -X) |
| Gantry 180 | TPS source (-X, +Z, -Y) |
| Gantry 270 | TPS source (-Y, +Z, +X) |

中文：
|  | PBSsource（+X，+Y，+Z） |
|------------|-------------------------|
| 龙门架 0 | TPSsource（+X，+Z，+Y） |
| 龙门90 | TPSsource（+Y，+Z，-X） |
| 龙门180 | TPSsource（-X，+Z，-Y） |
| 龙门270 | TPSsource（-Y，+Z，+X） |

PBS source

> 中文：PBSsource

**Activated default options: SUMMARY**

> 中文：**激活的默认选项：SUMMARY**

| TPS source characteristic | Active option by default | Related command |
|----|----|----|
| Spot weight (intensity) | Number of Monitor Unit (MU) | setSpotIntensityAsNbIons false |
| Dose scoring weight | Set to 1 | setFlatGenerationFlag false |
| Spot delivery | Random (stochastic fashion) | setSortedSpotGenerationFlag false |
| Beam convergence | Divergent | setBeamConvergence false |
| Beam energy spread\* | Percentage | setSigmaEnergyInMeVFlag false |

中文：
| TPSsource特性 | 默认激活选项 | 相关命令 |
|----|----|----|
| 点重（强度） | 监控单元数量 (MU) | setSpotIntensityAsNbIons false |
| 剂量评分权重 | 设置为 1 | setFlatGenerationFlag false |
| 现货发货 | 随机（随机时尚） | setSortedSpotGenerationFlag false |
| 光束会聚 | 发散型 | setBeamConvergence false |
| 光束能量扩散\* | 百分比 | setSigmaEnergyInMeVFlag false |

Activated default options

> 中文：激活的默认选项

*\*warning: it can be overwritten based on your source description file!*

> 中文：*\*警告：它可以根据您的source描述文件被覆盖！*

<a id="the-fasty90-source-快速y90source"></a>
## The fastY90 source

**中文：快速Y90source**

*The fastY90 source will be part of GATE release 8.0, but it is also available in the development versions of GATE 7.2 availiable on GitHub as of June 2016*

> 中文：*fastY90 source 将成为 GATE 版本 8.0 的一部分，但它也可用于 GATE 7.2 的开发版本，自 2016 年 6 月起可在 GitHub 上使用*

The *fastY90* source can be used to simulate PET or SPECT imaging of Y90 sources. Rather than simulating the full electron transport of the emitted beta particle, the *fastY90* source uses a pre-calculated bremsstrahlung kernel to generate the photons directly to speed up the simulation. Note that since the kernel has been calculated using a point source in water, simulations that use this source are only valid for modelling sources inside water or materials of similar density and Zeff. For accurate simulation, the attenuating media must also extend somewhat beyond the range of the source by several mm. Although the size of the pre-calculated kernel has a radius of 12 mm, more than 95% of all bremsstrahlung is generated within 6 mm of the source, a higher fraction if only the higher energy bremsstrahlung is considered.

> 中文：*fastY90* source 可用于模拟 Y90 sources 的 PET 或 SPECT 成像。 *fastY90* source 不是模拟发射的 β 粒子的完整电子传输，而是使用预先计算的轫致辐射内核来直接生成光子以加速 simulation。请注意，由于内核是使用水中的点 source 计算的，因此使用此 source 的模拟仅对水中或具有相似密度和 Zeff 的材料内的sources 建模有效。为了获得精确的simulation，衰减介质还必须稍微超出source的范围几毫米。尽管预先计算的核的半径为 12 毫米，但超过 95% 的轫致辐射是在 source 的 6 毫米范围内产生的，如果仅考虑较高能量的轫致辐射，则比例更高。

The *fastY90* model includes the positron arising from internal pair production (0+/0+ transition), though not the 2.186 MeV gamma (2+/0+ transition).

> 中文：*fastY90* 模型包括由内部电子对产生（0+/0+ 跃迁）产生的正电子，但不包括 2.186 MeV 伽玛（2+/0+ 跃迁）。

To use the fastY90 source:

> 中文：要使用 fastY90 source：

    /gate/source/addSource mySource fastY90

Simuations with the *fastY90* source can be further sped up by adding a low energy cutoff to the bremsstrahlung generation, effictively ignoring those bremsstrahlung photons with too little energy to play any role in imaging. For example:

> 中文：通过在轫致辐射生成中添加低能量截止，可以进一步加快 *fastY90* source 的模拟，从而有效地忽略那些能量太少而无法在成像中发挥任何作用的轫致辐射光子。例如：

    /gate/source/mySource/setMinBremEnergy  50 keV

The Y90 decay produces a positron with a prevalence of about 31.86 ppm. Although the model defaults to this value, it can be modified (for testing purposes, for example) by the setPositronProbabiliity command:

> 中文：Y90 衰变产生的正电子的分布率约为 31.86 ppm。尽管模型默认为此值，但可以通过 setPositronProbability 命令对其进行修改（例如，出于测试目的）：

    /gate/source/mySource/setPositronProbability  0.00003186

**Using a voxelized distribution with the fastY90 source**

> 中文：**使用带有 fastY90 source** 的体素化分布

The *fastY90* source can be used with a voxelized distribution. The voxelized distribution must be in the Interfile format, with a header file that contains, at minimum, the name of the data file, the matrix size, and the scale factor:

> 中文：*fastY90* source 可与体素化分布一起使用。体素化分布必须采用 Interfile 格式，并具有至少包含数据文件名称、矩阵大小和比例因子的头文件：

    /gate/source/mySource/loadVoxelizedPhantom tia_map.h.hdr

    !INTERFILE :=
    !name of data file :=tia_map.v
    matrix size[1] := 256
    matrix size[2] := 256
    matrix size[3] := 147
    scale factor (mm/pixel) [1]:= 1.91
    scale factor (mm/pixel) [2]:= -1.91
    scale factor (mm/pixel) [3]:= -2.00

The data file must be a raw binary containing data in IEEE 32-bit floating point format. The voxelized distribution will be scaled internally to create a 3D probability map of the geometry of the source, but the total activity is set by the setActivity command as for any other source. By default, the location of the voxelized source will be centred at the origin. The position of the voxelized distribution can also be changed using the setVoxelizedPhantomPosition command to specify the position of the first pixel in the data file:

> 中文：数据文件必须是包含 IEEE 32 位浮点格式数据的原始二进制文件。体素化分布将在内部进行缩放，以创建 source 几何形状的 3D 概率图，但与任何其他 source 一样，总活动由 setActivity 命令设置。默认情况下，体素化的 source 的位置将以原点为中心。体素化分布的位置也可以使用 setVoxelizedPhantomPosition 命令来更改，以指定数据文件中第一个像素的位置：

    gate/source/mySource/setVoxelizedPhantomPosition -3.5 6.0 -10.0 cm

<a id="extendedvsource-extendedvsource"></a>
## ExtendedVSource

**中文：ExtendedVSource**

The *ExtendedVSource* is an extension of the basic GATE's VSource class, which provides the model for the positronium decay.

> 中文：*ExtendedVSource* 是基本GATE 的VSource 类的扩展，它提供了正电子衰变的模型。

All properties of VSource source are inherited by ExtendedVSource.

> 中文：VSource source 的所有属性均由ExtendedVSource 继承。

Two positronium decays channels are provided: two-photon decay (parapositronium (pPs) decay) and three-photon decay (orthopositronium (oPs) decay). Additionally, it is possible to add de-excitation (prompt) gamma to the decay model.

> 中文：提供两个正电子素衰变通道：双光子衰变（顺正电子素 (pPs) 衰变）和三光子衰变（正正电子素 (oPs) 衰变）。此外，还可以在衰减模型中添加去激励（即时）伽玛。

<a id="creating-a-source-创建source-2"></a>
### Creating a source

**中文：创建source**

To create a source use command:

> 中文：要创建source，请使用命令：

    /gate/source/addSource NAME Extended

and choose the model:

> 中文：并选择型号：

    /gate/source/NAME/setType MODEL

There are 4 possible models:

> 中文：有 4 种可能的模型：

- **sg** - single photon emission
- **pPs** - two-photon emission from pPs decay
- **oPs** - three-photon emission from oPs decay
- **Ps** - mixed emission ( mixed photon emission from oPs and pPs decays )

中文：
- **sg** - 单光子发射
- **pPs** - pPs 衰变产生的双光子发射
- **oPs** - oPs 衰变产生的三光子发射
- **Ps** - 混合发射（来自 oPs 和 pPs 衰变的混合光子发射）

Additionally one can add a prompt gamma emission (gamma emitted during the de-excitation).

> 中文：此外，还可以添加即时伽马发射（在去激励期间发射伽马）。

To do that use a command:

> 中文：为此，请使用命令：

    /gate/source/NAME/setEnableDeexcitation true
    /gate/source/NAME/setPromptGammaEnergy ENERGY UNIT

*ENERGY* is a float number, *UNIT* is energy unit (eV, keV, MeV, ...)

> 中文：*ENERGY* 是浮点数，*UNIT* 是能量单位（eV、keV、MeV、...）

<a id="other-commands-其他命令"></a>
### Other commands

**中文：其他命令**

For all models following commands are available:

> 中文：对于所有型号，都可以使用以下命令：

- **setFixedEmissionDirection** - set fixed emission direction of single gamma or prompt gamma:

中文：
- **setFixedEmissionDirection** - 设置单个伽玛或提示伽玛的固定发射方向：

      /gate/source/NAME/setFixedEmissionDirection X Y Z

- **setEnableFixedEmissionDirection** - set enable/disable fixed emission direction of single gamma or prompt gamma:

中文：
- **setEnableFixedEmissionDirection** - 设置启用/禁用单个伽玛或提示伽玛的固定发射方向：

      /gate/source/NAME/setEnableFixedEmissionDirection true

For **sg** model there is a dedicated command to set emitted photon energy **setEmissionEnergy**:

> 中文：对于 **sg** 模型，有一个专用命令来设置发射光子能量 **setEmissionEnergy**：

    /gate/source/NAME/setEmissionEnergy ENERGY UNIT

The positronium mean lifetime can be set for the following models: **pPs**, **oPs** and **Ps** . The mean lifetime values in the vacuum are used as defaults. The lifetime per event is randomly chosen from the exponential distribution. Each annihilation gamma has time increased by this value. To set the mean positronium lifetime use a command **setPostroniumLifetime**:

> 中文：可以为以下模型设置正电子平均寿命：**pPs**、**oPs** 和 **Ps**。真空中的平均寿命值用作默认值。每个事件的生命周期是从指数分布中随机选择的。每个湮灭伽玛的时间都会增加该值。要设置平均正电子寿命，请使用命令 **setPostriumLifetime**：

    /gate/source/NAME/setPostroniumLifetime POSITRONIUM TIMEVALUE TIMEUNIT

where *POSITRONIUM* is a name of positronium type (pPs or oPs), *TIMEVALUE* is float number, *TIMEUNIT* is time unit (ns, ps, ...).

> 中文：其中 *POSITRONIUM* 是正电子素类型的名称（pPs 或 oPs），*TIMEVALUE* 是浮点数，*TIMEUNIT* 是时间单位（ns、ps、...）。

For the **Ps** model it is required to define a fraction (normalized to 1) of emitting photons from pPs and oPs decay. User must define a fraction for one type of positronium - the second one will be calculated automatically. To do that use a command **setPositroniumFraction**:

> 中文：对于 **Ps** 模型，需要定义 pPs 和 oPs 衰变发射光子的分数（标准化为 1）。用户必须定义​​一种正电子素的分数 - 第二种正电子素将自动计算。为此，请使用命令 **setPositroniumFraction**：

    /gate/source/NAME/setPositroniumFraction POSITRONIUM PROBABILITY

where *POSITRONIUM* is a name of positronium type (pPs or oPs), *PROBABILITY* is a float number in range from 0 to 1.

> 中文：其中 *POSITRONIUM* 是正电子素类型的名称（pPs 或 oPs），*PROBABILITY* 是 0 到 1 范围内的浮点数。

<a id="dedicated-branches-专设分支机构"></a>
### Dedicated branches

**中文：专设分支机构**

For this source 3 additional branches in **Hits** tree are provided :

> 中文：对于此source，在 **Hits** 树中提供了 3 个附加分支：

- **gammaType** - describes the type of the gamma
- **sourceType** - describes the source type
- **decayType** - describes from which decay channel of positronium is emitted gamma

中文：
- **gammaType** - 描述伽玛的类型
- **sourceType** - 描述source类型
- **decayType** - 描述正电子素的衰变通道从哪个通道发射伽马

Int is a type of value stored in all three branches . Meaning of values in each branch is described in the tables below

> 中文：Int 是存储在所有三个分支中的值类型。每个分支中的值的含义如下表所示

| Value | Description                                    |
|-------|------------------------------------------------|
| 0     | photon/particle not emitted by ExtendedVSource |
| 1     | single photon (emitted by sg model)            |
| 2     | annhilation gamma                              |
| 3     | prompt gamma                                   |

中文：
| 价值 | 描述 |
|-------|------------------------------------------------|
| 0 | ExtendedVSource 未发射光子/粒子 |
| 1 | 单光子（由 sg 模型发射） |
| 2 | 湮灭伽马 |
| 3 | 瞬发伽玛 |

Description of values in gammaType branch

> 中文：gammaType 分支中值的描述

| Value | Description                     |
|-------|---------------------------------|
| 0     | not ExtendedVSource's source    |
| 1     | single gamma emitter (sg model) |
| 2     | parapositronium (pPs)           |
| 3     | orthopositronium (oPs)          |

中文：
| 价值 | 描述 |
|-------|---------------------------------|
| 0 | 不是 ExtendedVSource 的 source |
| 1 | 单伽马发射器（sg 型号） |
| 2 | 仲正电子铵 (pPs) |
| 3 | 正正电子铵 (OPS) |

Description of values in sourceType branch

> 中文：sourceType 分支中值的描述

| Value | Description |
|----|----|
| 0 | unknown decay |
| 1 | standard decay channel (pPs--\>2 gamma, oPs--\>3 gamma) |
| 2 | de-excitation and decay channel (pPs--\>2 gamma + prompt, oPs--\>3 gamma + prompt) |

中文：
| 价值 | 描述 |
|----|----|
| 0 | 未知的衰变 |
| 1 | 标准衰减通道（pPs--\>2 gamma，ops--\>3 gamma） |
| 2 | 去激励和衰减通道（pPs--\>2 gamma + 提示，oPs--\>3 gamma + 提示） |

Description of values in decayType branch

> 中文：DecayType 分支中值的描述

<!-- Source: voxelized_source_and_phantom.rst -->

<a id="voxelized-source-and-phantom-voxelizedsource和幻影"></a>
# Voxelized source and phantom

**中文：Voxelizedsource和幻影**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="introduction-介绍-2"></a>
## Introduction

**中文：介绍**

Voxelized source and phantom's purpose is the use of digital phantoms or patient data as inhomogeneous anthropomorphic attenuation maps or emission sources so as to simulate and thus reproduce realistic acquisitions.

> 中文：Voxelizedsource和体模的目的是使用数字体模或患者数据作为非均匀拟人衰减图或发射sources以便模拟并再现真实的采集。

From its first public release, GATE is able to read digital phantom or clinic data stored in various image file formats so as to allow users to read attenuation maps or emission data from these voxelized phantoms and sources.

> 中文：自首次公开发布以来，GATE 能够读取以各种图像文件格式存储的数字体模或临床数据，以便允许用户从这些体素化体模和 sources 中读取衰减图或发射数据。

To read in voxelized geometry, GATE requires a text file for the description of materials (AttenuationRange.dat for instance) and a 3D image stored in one of the following formats: **ASCII**, **Interfile** (8-bit, 16- or 32-bit Signed and Unsigned, and 32- or 64-bit Real), **Analyze**, **MetaImage** and **DICOM**. The text file must provide a number of subdivisions, define intervals associated to each subdivision and attach them with a correlated material name.

> 中文：要读取体素化几何图形，GATE 需要用于描述材料的文本文件（例如AttenuationRange.dat）以及以以下格式之一存储的 3D 图像：**ASCII**、**Interfile**（8 位、16 或 32 位有符号和无符号，以及 32 或 64 位实数）、**分析**、**MetaImage** 和**DICOM**。文本文件必须提供多个细分，定义与每个细分相关的间隔，并附加相关的材料名称。

Example of AttenuationRange.dat file:

> 中文：AttenuationRange.dat 文件示例：

    # Number of subdivisions
    3
    # Define the intervals and attach a correlated material
    0 10 Air
    11 200 Water
    201 255 SpineBone

To read in voxelized sources, GATE requires a text file for the description of activity levels (ActivityRange.dat for instance) and a 3D image stored in one of the following formats: **ASCII**, **Interfile** (8-bit, 16- or 32-bit Signed and Unsigned, and 32- or 64-bit Real), **Analyze**, **MetaImage** and **DICOM**. The text file must provide a number of subdivisions, define intervals associated to each subdivision and attach them with a correlated activity (in Bq). The possibility to extend image file formats for voxelized sources is still under development.

> 中文：要读取体素化的sources、GATE，需要一个用于描述活动级别的文本文件（例如ActivityRange.dat）以及以以下格式之一存储的 3D 图像：**ASCII**、**文件间**（8 位、16 位或 32 位有符号和无符号以及 32 位或 64 位实数）、**分析**、 **MetaImage** 和 **DICOM**。文本文件必须提供多个细分，定义与每个细分相关的间隔，并将它们附加到相关活动（以 Bq 为单位）。扩展体素化sources图像文件格式的可能性仍在开发中。

Example of ActivityRange.dat file:

> 中文：ActivityRange.dat 文件示例：

    # Number of subdivisions
    6
    # Define the intervals and attach a correlated activity (in Bq)
    200 210 1.
    211 220 3.
    221 230 5.
    231 240 10.
    241 250 20.
    251 255 40.

<a id="voxelized-phantoms-voxelized幻影"></a>
## Voxelized phantoms

**中文：Voxelized幻影**

<a id="description-of-voxelized-geometry-体素化几何描述"></a>
### Description of voxelized geometry

**中文：体素化几何描述**

To import digital phantom or patient data as a voxelized geometry, GATE to use a special "navigator" algorithm that allow to quickly track particles from voxel to voxel. There are several navigators available. We recommend "\*\*ImageNestedParametrisedVolume\*\*" for most use.

> 中文：要将数字体模或患者数据导入为体素化几何图形，GATE 使用特殊的“导航器”算法，可以快速跟踪从体素到体素的粒子。有几个可用的导航器。对于大多数用途，我们建议使用“\*\*ImageNestedParametrisedVolume\*\*”。

<a id="regular-parameterization-method-常规参数化方法"></a>
#### Regular parameterization method

**中文：常规参数化方法**

Since Geant4.9.1 a new navigation algorithm, dubbed regular navigation, can be used for the tracking of particles in voxelized volumes. The regular navigation algorithm performs fast direct neighbouring voxel identification without a large memory overhead. This is the major source of acceleration of the implemented regular navigation algorithm. In addition, boundaries between voxels which share the same material can be ignored. Using this option, the geometry only limits tracking at the boundary between voxels with different materials, providing a significant reduction of the number of propagation steps. The regular navigator uses a new algorithm that performs this search only for the neighbours of the actual voxel. It therefore highly reduces the time spent on this search, as much as the number of voxels is large. It also includes a new method called ComputeStepSkippingEqualMaterials; when a boundary is encountered, the navigator searches for the next voxel it should enter and check if its material is the same as the actual one. If this is the case, this method is directly called again without passing through the navigator manager which loads the new properties of the next voxel, etc. Therefore the fewer the materials, the faster the simulation. In conclusion, the time saved using the regular navigator is directly dependent on the number of voxels and the number of different materials contained in the voxelized phantom. The better acceleration factors were obtained while simulating PET acquisitions (3 different materials: air, water, bone) with finely sampled phantom definitions. This factor could be around 3 in those cases. However in any case, even with a lot of different materials, this navigator will always be faster than using older navigators such as parameterizedBoxMatrix or compressedMatrix. That is the reason why these navigators still be progressively deprecated.

> 中文：自Geant4.9.1起，一种新的导航算法（称为常规导航）可用于跟踪体素化volumes中的粒子。常规导航算法执行快速直接相邻体素识别，而不需要大量内存开销。这是所实施的常规导航算法加速的主要source。此外，共享相同材料的体素之间的边界可以忽略。使用此选项，几何结构仅限制在具有不同材料的体素之间的边界处的跟踪，从而显着减少传播步骤的数量。常规导航器使用一种新算法，仅针对实际体素的邻居执行此搜索。因此，由于体素的数量很大，因此它大大减少了搜索所花费的时间。它还包括一个名为 ComputeStepSkippingEqualMaterials 的新方法；当遇到边界时，导航器会搜索它应该进入的下一个体素，并检查其材质是否与实际材质相同。如果是这种情况，则直接再次调用该方法，而不通过导航器管理器加载下一个体素的新属性等。因此材料越少，simulation就越快。总之，使用常规导航器节省的时间直接取决于体素的数量以及体素化模型中包含的不同材料的数量。在使用精细采样的模型定义模拟PET采集（3种不同的材料：空气、水、骨骼）时获得了更好的加速因子。在这些情况下，该系数可能约为 3。但无论如何，即使使用许多不同的材质，该导航器也始终比使用较旧的导航器（例如parameterizedBoxMatrix 或compressedMatrix）更快。这就是为什么这些导航器仍然逐渐被弃用的原因。

Additionally, as the SkipEqualMaterials method can lead to fewer G4steps, one may want to force the stepping process at each boundary. In that case, the method can be inactivated using the following command:

> 中文：此外，由于SkipEqualMaterials方法可以导致更少的G4steps，人们可能想要在每个边界强制执行步进过程。在这种情况下，可以使用以下命令停用该方法：

    /gate/world/anyname/setSkipEqualMaterials 0

Also the particle tracking will inevitably be less effective.

> 中文：此外，粒子追踪的效果也将不可避免地降低。

<a id="nested-parameterization-method-嵌套参数化方法"></a>
#### Nested parameterization method

**中文：嵌套参数化方法**

Another method of creating parametrized volumes in Geant4, using nested parametrization and the corresponding navigation algorithm has been available in GATE since version 6.1. Based on parametrized approach, this method allows GATE storing a single voxel representation in memory and dynamically changing its location and composition at run-time during the navigation. The main advantage of this method is high efficiency in memory space. While reusing the same mechanism as parameterized volume, Nested representation also splits the 3D volume along the three principal directions, allowing logarithmic finding of neighbouring voxels. Nested approach supposes geometry has three-dimensional regular reputation of same shape and size of volumes without gap between volumes and material of such volumes are changing according to the position. Instead of direct three-dimensional parameterized volume, one can use replicas for the first and second axes sequentially, and then use one-dimensional parameterization along the third axis. This approach requires much less memory access and consumption for geometry optimization and gives much faster navigation for ultra-large number of voxels. Using Nested representation, images are split into sub-volumes of homogeneous composition, which are parallelepipeds, either of the voxel size or larger. The main drawback is that all the particles are forced to stop at the boundaries of all parallelepipeds, generating a supplementary step and additional time cost, even if the two neighboring parallelepipeds share the same content. Such artificial steps occur very often as human organs are far from being parallelepipedic.

> 中文：自 6.1 版起，在 Geant4 中创建参数化 volumes 的另一种方法是使用嵌套参数化和相应的导航算法，该方法已在 GATE 中提供。基于参数化方法，该方法允许GATE在内存中存储单个体素表示，并在导航期间在运行时动态改变其位置和组成。该方法的主要优点是内存空间效率高。在重用与参数化volume相同的机制的同时，嵌套表示还沿着三个主要方向分割 3D volume，从而允许对相邻体素进行对数查找。嵌套方法假设几何形状具有相同形状和尺寸的volumes的三维规则声誉，volumes之间没有间隙，并且这种volumes的材料根据位置而变化。可以顺序使用第一轴和第二轴的副本，然后沿第三轴使用一维参数化，而不是直接三维参数化volume。这种方法需要更少的内存访问和几何优化消耗，并为超大数量的体素提供更快的导航。使用嵌套表示，图像被分割成均匀成分的子volumes，它们是平行六面体，具有体素大小或更大。主要缺点是，即使两个相邻的平行六面体共享相同的内容，所有粒子都被迫停在所有平行六面体的边界处，从而产生补充步骤和额外的时间成本。由于人体器官远非平行六面体，因此这种人工步骤经常发生。

<a id="regionalized-parameterization-method-区域化参数化方法"></a>
#### Regionalized parameterization method

**中文：区域化参数化方法**

Recently, some GATE developers have proposed a new method for efficient particle transportation in voxelized geometry for Monte Carlo simulations, especially for calculating dose distribution in CT images for radiation therapy. The proposed approach, based on an implicit volume representation named segmented volume, coupled with an adapted segmentation procedure and a distance map, allows them to minimize the number of boundary crossings, which slows down simulation. Before being implemented within GATE, the method was developed using the GEANT4 toolkit and compared to four other methods: one box per voxel, parameterized volumes, octree-based volumes, and nested parameterized volumes. For each representation, they compared dose distribution, time, and memory consumption. The proposed method allows them to decrease computational time by up to a factor of 15, while keeping memory consumption low, and without any modification of the transportation engine. Speeding up is related to the geometry complexity and the number of different materials used. They obtained an optimal number of steps with removal of all unnecessary steps between adjacent voxels sharing a similar material. However, the cost of each step is increased. When the number of steps cannot be decreased enough, due for example, to the large number of material boundaries, such a method is not considered suitable. Thus, optimizing the representation of an image in memory potentially increases computing efficiency.

> 中文：最近，一些GATE开发人员提出了一种用于蒙特卡罗模拟的体素化几何中有效粒子传输的新方法，特别是用于计算放射治疗的CT图像中的剂量分布。所提出的方法基于名为分段volume的隐式volume表示，加上经过调整的分段程序和距离图，允许他们最大限度地减少边界交叉的数量，从而减慢simulation的速度。在GATE内实施之前，该方法是使用GEANT4工具包开发的，并与其他四种方法进行了比较：每个体素一个框、参数化volumes、基于八叉树的volumes和嵌套参数化volumes。对于每种表示，他们比较了剂量分布、时间和内存消耗。所提出的方法使他们能够将计算时间减少多达 15 倍，同时保持较低的内存消耗，并且无需对运输引擎进行任何修改。加速与几何复杂性和使用的不同材料的数量有关。他们获得了最佳的步数，并删除了共享相似材料的相邻体素之间的所有不必要的步数。然而，每一步的成本都增加了。当步骤的数量不能足够减少时，例如由于大量的材料边界，这种方法被认为是不合适的。因此，优化内存中图像的表示可能会提高计算效率。

**Warning**. In some situations, for example computation of dose distribution, StepLimiter could be required to avoid too large steps. In doubt, use ImageNestedParametrisation.

> 中文：**警告**。在某些情况下，例如剂量分布的计算，可能需要StepLimiter以避免太大的步长。如有疑问，请使用ImageNestedParametrisation。

<a id="fictitious-interaction-虚拟互动"></a>
#### Fictitious interaction

**中文：虚拟互动**

**Important note:** so far, this method is available in GATE v7.0 version using Interfile reader only.

> 中文：**重要提示：** 到目前为止，此方法仅在使用 Interfile reader 的 GATE v7.0 版本中可用。

For detailed information, please refer to Fictitious interaction section

> 中文：详细信息请参考虚拟交互部分

<a id="description-of-voxelized-phantoms-体素化模型的描述"></a>
### Description of voxelized phantoms

**中文：体素化模型的描述**

Regular, Nested and Regionalized parametrization methods together with their corresponding navigation algorithms are available in GATE V7.0 for voxelized phantoms. Note that so far their current implementations do not support voxel visualization attributes on a per material basis.

> 中文：GATE V7.0 中提供了用于体素化模型的常规、嵌套和区域化参数化方法及其相应的导航算法。请注意，到目前为止，他们当前的实现不支持基于每种材料的体素可视化属性。

To create a parameterized phantom object using any of the three above-mentioned methods, one can use the corresponding command lines as follows:

> 中文：要使用上述三种方法中的任何一种创建参数化幻像对象，可以使用相应的命令行，如下所示：

    /gate/world/daughters/name anyname 
    /gate/world/daughters/insert  ImageRegularParametrisedVolume

Or:

> 中文：或者：

    /gate/world/daughters/name anyname 
    /gate/world/daughters/insert ImageNestedParametrisedVolume

Or:

> 中文：或者：

    /gate/world/daughters/name anyname 
    /gate/world/daughters/insert ImageRegionalizedVolume

All these three methods supports 3D images stored in various image file formats, which is automatically defined from their extension:

> 中文：所有这三种方法都支持以各种图像文件格式存储的 3D 图像，这些图像文件格式是根据其扩展名自动定义的：

- ASCII
- Interfile format: header .h33 + raw image .i33
- Analyze format: header .hdr + raw image .img
- MetaImage format: header. mhd + raw image .raw
- DICOM format: a series of .dcm files

中文：
- ASCII
- 文件间格式：标头 .h33 + 原始图像 .i33
- 分析格式： header .hdr + raw image .img
- MetaImage 格式：标题。 mhd + 原始图像.raw
- DICOM 格式：一系列 .dcm 文件

<a id="conversion-into-material-definitions-转换为材料定义"></a>
#### Conversion into material definitions

**中文：转换为材料定义**

Whatever the navigation algorithm selected, conversion of image grayscales into material definitions is performed as follows:

> 中文：无论选择哪种导航算法，图像灰度到材质定义的转换均按如下方式执行：

When already defined in GateMaterials.db file, appropriate material properties are assigned to each voxel encoded value using either a range translator (to be used with images providing label values) or a units to materials conversion descriptor (to be used with images providing label or HU values).

> 中文：当已在GateMaterials.db文件中定义时，使用范围转换器（与提供标签值的图像一起使用）或单位到材料转换描述符（与提供标签或HU值的图像一起使用）将适当的材料属性分配给每个体素编码值。

<a id="range-translator-范围转换器"></a>
##### Range translator

**中文：范围转换器**

Tables read by the range translator have a prescribed format.

> 中文：范围转换器读取的表具有规定的格式。

The first line defines the number of material subdivisions (i.e. the number of subsequent lines). The following lines describe the intervals (i.e. range) of encoded values (bits or segmented values) associated to each subdivision (i.e material), followed by a material name. A particular material will be assigned to each voxel whose value falls within the material range.

> 中文：第一行定义材质细分的数量（i.e.后续行的数量）。以下几行描述了与每个细分（i.e材质）关联的编码值（位或分段值）的间隔（i.e范围），后跟材质名称。特定材质将分配给值落在材质范围内的每个体素。

One can keep specifying visibility boolean (true or false) and color attribute values (red, green, blue components and transparency coefficient) within the range translator as he did when using a previous GATE version. However, as previously mentioned, so far current implementations of any of the three new parametrization methods do not support voxel visualization attributes on a per material basis, hence preventing the voxelized phantom from being displayed.

> 中文：人们可以在范围转换器内继续指定可见性布尔值（true 或 false）和颜色属性值（红色、绿色、蓝色分量和透明度系数），就像使用以前的 GATE 版本时所做的那样。然而，如前所述，到目前为止，三种新参数化方法中任何一种的当前实现都不支持基于每种材料的体素可视化属性，因此阻止了体素化模型的显示。

Example of a range translation table (AttenuationRange.dat, for instance):

> 中文：范围转换表的示例（例如AttenuationRange.dat）：

    4 
    0 0 Air false 0.0 0.0 0.0 0.2
    4 4 Water true 1.0 0.0 1.0 0.2
    5 5 Water true 0.0 1.0 0.0 0.2
    6 15 SpineBone true 0.0 0.0 1.0 0.2

In this example, the number of material subdivisions is 4. Material Air is assigned to pixels with value 0, Water to pixels with value 4 and 5, and SpineBone to pixels with value between 6 and 15.

> 中文：在此示例中，材质细分数为 4。材质空气分配给值为 0 的像素，水分配给值为 4 和 5 的像素，SpineBone 分配给值为 6 到 15 之间的像素。

<a id="units-to-materials-conversion-descriptor-单位到材料转换描述符"></a>
##### Units to materials conversion descriptor

**中文：单位到材料转换描述符**

Units to materials conversion descriptor is a simple text file with three columns: Label or HU_start, Label or HU_end and material_name. It allows to associate a material to each label or HU voxel encoded value in the image. This text file can be written by hand or generated with the automated method, especially for HU values (see `for_rt_applications_only_automated_hu_stoichiometric_calibration-label`)

> 中文：单位到材料转换描述符是一个简单的文本文件，包含三列：标签或HU_start、标签或HU_end和material_name。它允许将材质与图像中的每个标签或HU体素编码值相关联。该文本文件可以手动编写或使用自动方法生成，特别是对于 HU 值（请参阅`for_rt_applications_only_automated_hu_stoichiometric_calibration-label`）

Example of a units to materials conversion descriptor (AttenuationRange.dat, for instance):

> 中文：单位到材料转换描述符的示例（例如AttenuationRange.dat）：

    6 
    0 1  Air
    1 4  Water
    4 6  Bone
    6 16 SpineBone

In this example, the material Air is assigned to pixels with value 0, Water to pixels with value between 1 and 3 and 4 and 5, and SpineBone to pixels with value between 6 and 15.

> 中文：在此示例中，材质“空气”分配给值为 0 的像素，“水”分配给值为 1 到 3 和 4 到 5 之间的像素，SpineBone 分配给值为 6 到 15 之间的像素。

<a id="example-of-voxelized-phantom-description-macro-体素化模型描述宏示例"></a>
#### Example of voxelized phantom description macro

**中文：体素化模型描述宏示例**

Example:

> 中文：例子：

    # VOXELIZED PHANTOM BASED ON PATIENT DATA
    /gate/world/daughters/name                        patient

    # INSERT THE PARAMETERIZATION METHOD AND THE CORRESPONDING NAVIGATION ALGORITHM THE MOST APPROPRIATE TO YOUR SIMULATION
    /gate/world/daughters/insert                      ImageRegularParametrisedVolume
    /gate/world/daughters/insert                      ImageNestedParametrisedVolume
    /gate/world/daughters/insert                      ImageRegionalizedVolume

    # READ IMAGE HEADER FILE (.H33 FOR INTERFILE, .MHD FOR METAIMAGE AND .HDR FOR ANALYZE FORMATS)
    ## In this example, patient.h33 is the header filename of the image stored in Interfile file format. This file format is simple. It consists of two files: 1) patient.h33 is a ASCII file
    with the header description of the image (sizes, spacing and origin and other information), and 2) pixels values as binary patient.i33 data. 
    /gate/patient/geometry/setImage                   data/patient.h33

    # [OPTIONAL]
    ## patient-HUmaterials.db is a text file with patient-related material description. If all the wanted material are already into the GateMaterials.db you do not need such additional file.
    HU means Hounsfield Units because RT applications mainly used CT images. However, any image type can be used (with floating point voxel value). 
    /gate/geometry/setMaterialDatabase                data/patient-HUmaterials.db

    # INSERT THE TRANSLATOR THAT WILL CONVERT THE IMAGE FROM DIGITAL VALUES TO MATERIAL INFORMATION
    # RANGE TRANSLATOR (LABEL VALUES)
    /gate/patient/geometry/setRangeToMaterialFile     data/patient-HU2mat.dat
    #UNITS TO MATERIALS CONVERSION DESCRIPTOR (LABEL OR HU VALUES)
    ## When dealing with HU values, this text file can be written by hand or generated with the automated method (see Automated HU stoichiometric calibration). 
    /gate/patient/geometry/setHUToMaterialFile        data/patient-HU2mat.dat

    # AS WITH OTHER OBJECTS, ADDITIONAL OPTIONS REGARDING THE POSITION OF THIS PHANTOM CAN ALSO BE SPECIFIED
    /gate/patient/placement/setTranslation            0. 0. 0. mm
    /gate/patient/placement/setRotationAxis           1 0 0
    /gate/patient/placement/setRotationAngle          0 deg

    # ADD THIS COMMAND LINE, IF YOU WANT TO RETRIEVE INFORMATION ABOUT THE COMPTON AND RAYLEIGH INTERACTIONS WITHIN THIS PHANTOM VOLUME
    /gate/hof_brain/attachPhantomSD

    # FOR IMAGEREGULARPARAMETRISEDVOLUME NAVIGATOR ONLY. COMMAND USED TO SPEED-UP NAVIGATION
    /gate/hof_brain/setSkipEqualMaterials             1

Example of Interfile format header:

> 中文：文件间格式标头示例：

    !INTERFILE := 
    !GENERAL IMAGE DATA := 
    !type of data := Tomographic 
    !total number of images := 16 
    study date := 1997:11:28 
    study time := 00:00:00 
    imagedata byte order := LITTLEENDIAN 
    !number of images/energy window := 16 
    !process status := Reconstructed 
    !matrix size [1] := 32 
    !matrix size [2] := 32 
    !number format := unsigned integer 
    !number of bytes per pixel := 2 
    scaling factor (mm/pixel) [1] := +8.8
    scaling factor (mm/pixel) [2] := +8.8 
    !number of projections := 16 
    !extent of rotation := 
    !time per projection (sec) := 0 
    study duration (sec) := 0 
    !maximum pixel count := +2.000000e+02 
    patient orientation := head_in patient
    rotation := supine 
    !GENERAL DATA := 
    !data offset in bytes := 0 
    !name of data file := brain_phantom.i33

Using such an image reader, digital phantom or patient data can be read in as voxelized attenuation geometries. Additionally, when a sensitive detector (phantomSD) is associated to this phantom, the system can retrieve information about the Compton and Rayleigh interactions within this volume.

> 中文：使用这样的图像读取器，可以将数字体模或患者数据读入体素化的衰减几何形状。此外，当敏感探测器 (phantomSD) 与该模型关联时，系统可以检索有关该 volume 内的康普顿和瑞利相互作用的信息。

![Figure 1: Attenuation map](../figures/Attenuation_map.jpg)

*attenuation map from digital Hoffman phantom (left:data - right: after translation to material definition).*

> 中文：*数字霍夫曼模型的衰减图（左：数据 - 右：转换为材料定义后）。*

<a id="for-rt-applications-only-automated-hu-stoichiometric-calibration-仅适用于rt应用-自动hu化学计量校准"></a>
#### For RT applications only: Automated HU stoichiometric calibration

**中文：仅适用于RT应用：自动HU化学计量校准**

To generate a correspondence between HU (voxel values) and material, you may use the following commands:

> 中文：要生成 HU（体素值）和材质之间的对应关系，您可以使用以下命令：

    /gate/HounsfieldMaterialGenerator/SetMaterialTable                  data/Schneider2000MaterialsTable.txt 
    /gate/HounsfieldMaterialGenerator/SetDensityTable                   data/Schneider2000DensitiesTable.txt
    /gate/HounsfieldMaterialGenerator/SetDensityTolerance               0.1 g/cm3
    /gate/HounsfieldMaterialGenerator/SetOutputMaterialDatabaseFilename data/patient-HUmaterials.db
    /gate/HounsfieldMaterialGenerator/SetOutputHUMaterialFilename       data/patient-HU2mat.txt
    /gate/HounsfieldMaterialGenerator/Generate

In this case, you need to provide:

> 中文：在这种情况下，您需要提供：

- "Schneider2000MaterialsTable.txt" calibration text file allowing to split the HU range into several materials (see \[Schneider2000\]).
- "Schneider2000DensitiesTable.txt" calibration text file to indicate the relation between HU and mass density (g/cm3). It is normaly given by calibration of you CT scanner. It is critical that you note that density values you provide must match to the HU values you declare, so if you set initial HU values for the materials you have to provide initial density values also. It is a common mistake that you provide the mean density, making Gate overestimate it when perform the interpolation, so be careful.
- the parameter "DensityTolerance" allows the user to define the density tolerance. Even if it is possible to generate a new Geant4 material (atomic composition and density) for each different HU, it would lead to too much different materials, with a long initialization time. So we define a single material for a range of HU belonging to the same material range (in the first calibration Table) and with densities differing for less than the tolerance value.
- the files "patient-HUmaterials.db" and "patient-HU2mat.txt" are generated and can be used with setMaterialDatabase and SetHUToMaterialFile macros.

中文：
- “Schneider2000MaterialsTable.txt”校准文本文件允许将HU范围分割成多种材料（参见\[Schneider2000\]）。
- “Schneider2000DensitiesTable.txt”校准文本文件，指示HU和质量密度（g/cm3）之间的关系。它通常是通过您的CT扫描仪的校准给出的。请务必注意，您提供的密度值必须与您声明的 HU 值相匹配，因此，如果您为材料设置初始 HU 值，则还必须提供初始密度值。一个常见的错误是您提供了平均密度，使得 Gate 在执行插值时高估了它，所以要小心。
- 参数“DensityTolerance”允许用户定义密度公差。即使可以为每个不同的HU生成新的Geant4材料（原子组成和密度），也会导致不同材料过多，初始化时间较长。因此，我们为属于相同材料范围（在第一个校准表中）的HU范围定义单一材料，并且密度差异小于公差值。
- 生成文件“患者-HUmaterials.db”和“病人-HU2mat.txt”，并且可以与 setMaterialDatabase 和 SetHUToMaterialFile 宏一起使用。

Examples are available `gatert-label`

> 中文：示例可用`gatert-label`

<a id="voxelized-sources-voxelizedsources"></a>
## Voxelized sources

**中文：Voxelizedsources**

Since release V7.1, possibilities to read in voxellized sources within GATE have been extended. They all require the user to provide 3D image stored in one of the following formats: Interfile (8-bit, 16- or 32-bit Signed and Unsigned, and 32- or 64-bit Real), Analyze, MetaImage and DICOM.

> 中文：自版本 V7.1 以来，读取 GATE 内的体素化 sources 的可能性已得到扩展。它们都要求用户提供以下列格式之一存储的 3D 图像：Interfile（8 位、16 或 32 位有符号和无符号，以及 32 或 64 位实数）、分析、MetaImage 和 DICOM。

<a id="conversion-into-activity-values-转换为活动值"></a>
### Conversion into activity values

**中文：转换为活动值**

Each voxel of the grayscale image is converted into actual activity value using either a linear or a range (same kind as the voxelized phantom one) translation table.

> 中文：使用线性或范围（与体素化模型相同的类型）转换表将灰度图像的每个体素转换为实际活动值。

An example of a range translation table from voxel encoded values to activities (ActivityRange.dat in the example) is shown below:

> 中文：从体素编码值到活动（示例中的ActivityRange.dat）的范围转换表的示例如下所示：

    3
    4 4   1
    5 5   3
    14 15 5

where you specify the number of subdivisions or intervals (3 in this example), followed by the intervals definition and the correlated activity attached to each interval. If the number in the ASCII file, for a given voxel, is for instance between 14 and 15, then the activity for that voxel is set to 5. Bq. The resulting voxelized source has thus a discretized number of activity values (preliminar segmentation).

> 中文：您可以在其中指定细分或间隔的数量（本例中为 3），后跟间隔定义和附加到每个间隔的相关活动。例如，如果ASCII文件中对于给定体素的数字在14和15之间，则该体素的活动被设置为5.Bq。由此产生的体素化source具有离散数量的活动值（初步分割）。

<a id="position-位置"></a>
### Position

**中文：位置**

By default the activity image is placed in the "first quarter", i.e. the image is placed starting at 0 0 0 mm (x, y, z). This is different from the placing of volumes in Geant4 and GATE where volumes are centered on their geometrical center. In order to align the activity image with a phantom volume, a translation is needed which in the simplest case (where the activity image has the same size and position as the volume) is a translation of half the size of the volume in the negative direction.

> 中文：默认情况下，活动图像放置在“第一季度”，i.e。图像从 0 0 0 mm (x, y, z) 开始放置。这与将volumes放置在Geant4和GATE中不同，其中volumes以其几何中心为中心。为了将活动图像与模型volume对齐，需要进行平移，在最简单的情况下（活动图像具有与volume相同的大小和位置），平移是负方向上volume大小的一半的平移。

However, when the activity image and volume have different size and/or offset, the above translation should be added to the the image and phantom offset in order to correctly place the phantom and the activity image.

> 中文：然而，当活动图像和volume具有不同的尺寸和/或偏移量时，应将上述平移添加到图像和模型偏移量中，以便正确放置模型和活动图像。

Example below:

> 中文：下面的例子：

    #Activity image of 100 100 100 mm with an offset of 50 50 50 mm
    #Phantom volume of 200 200 200 mm with an offset of 0 0 0 mm
    #Phantom placement by GATE will be -100 -100 -100 mm
    #The translation to apply is:
    #translation = (50 50 50) + (0 0 0) + (-100 -100 -100) = (-50 -50 -50)
    /gate/source/activityImage/setPosition -50 -50 -50 mm

Note: when reading .mhd images GATE doesn't take into account the Offset keyword. To take the Offset keyword into account for the geometry the method /gate/volumeName/geometry/TranslateTheImageAtThisIsoCenter x y z unit has to be applied. For the source, the method /gate/source/sourceName/TranslateTheSourceAtThisIsoCenter x y z unit has to be applied. These methods can be used to align the source on the geometry.

> 中文：注意：读取 .mhd 图像时 GATE 不考虑 Offset 关键字。要在几何中考虑 Offset 关键字，必须应用 /gate/volumeName/geometry/TranslateTheImageAtThisIsoCenter x y z 单位方法。对于source，必须应用方法/gate/source/sourceName/TranslateTheSourceAtThisIsoCenter x y z 单位。这些方法可用于对齐几何图形上的source。

<a id="example-of-voxelized-source-description-macro-体素化source描述宏示例"></a>
### Example of voxelized source description macro

**中文：体素化source描述宏示例**

Example of voxelized source description macro reading in an InterFile image as source distributions is detailed below:

> 中文：InterFile图像中的体素化source描述宏读取为source分布的示例详述如下：

    !!!WARNING: Macro commands related to voxelized source description have been modified in GATE V7.1!!!
    Older ones are being deprecated and will be removed from the next release

    # DECLARATION OF THE FACT THAT A VOXELIZED SOURCE WILL BE USED 
    # Always use the keyword voxel to declare the type
    /gate/source/addSource                                            hof_brain voxel
    # DECLARATION THAT THE VOXELIZED SOURCE WILL BE ENTERED USING IMAGE DATA
    /gate/source/hof_brain/reader/insert                              image

    # INSERT THE TRANSLATOR THAT WILL CONVERT THE IMAGE FROM DIGITAL VALUES TO ACTIVITY VALUES 
    # Example for a linear translator: this scales all image values directly into activities
    /gate/source/hof_brain/imageReader/translator/insert              linear
    /gate/source/hof_brain/imageReader/linearTranslator/setScale      1. Bq
    # Example for a range translator (can not be used simultaneously)
    # Here the values of the image file are discretized in intervals and are then converted to predefined activities  
    /gate/source/hof_brain/imageReader/translator/insert              range 
    /gate/source/hof_brain/imageReader/rangeTranslator/readTable      ActivityRange.dat 
    /gate/source/hof_brain/imageReader/rangeTranslator/describe       1

    # THE FOLLOWING LINE ALLOWS YOU TO INSERT THE IMAGE DATA USING THE APPROPRIATE EXTENSION FILE
    /gate/source/hof_brain/imageReader/readFile                       hof_brain_phantom.h33 
    /gate/source/hof_brain/imageReader/verbose                        1

    # THE DEFAULT POSITION OF THE VOXELIZED SOURCE IS IN THE 1ST QUARTER
    # SO THE VOXELIZED SOURCE HAS TO BE SHIFTED OVER HALF ITS DIMENSION IN THE NEGATIVE DIRECTION ON EACH AXIS  
    /gate/source/hof_brain/setPosition                                -128. -128. 0. mm 
    /gate/source/hof_brain/dump                                       1 

    # THE FOLLOWING LINES CHARACTERIZE THE SIZE (NO DIFFERENCE WITH AN ANALYTICAL SOURCE) 
    /gate/source/voxel/setType backtoback 
    /gate/source/voxel/gps/particle gamma 
    /gate/source/voxel/gps/energytype Mono 
    /gate/source/voxel/gps/monoenergy 140. keV 
    /gate/source/voxel/gps/angtype iso 
    /gate/source/voxel/gps/mintheta 0. deg 
    /gate/source/voxel/gps/maxtheta 90. deg 
    /gate/source/voxel/gps/minphi 0. deg 
    /gate/source/voxel/gps/maxphi 360. deg

Using this image file reader any digital phantom or patient data, stored in any image format among ASCII, Interfile, Analyze, MetaImage and DICOM, can be read in as emission distribution. Afterwards, activity levels can be used to determine the number of primary particles for each voxel.

> 中文：使用此图像文件读取器，以ASCII、Interfile、Analyze、MetaImage和DICOM之间的任何图像格式存储的任何数字体模或患者数据都可以作为发射分布读取。然后，活动水平可用于确定每个体素的初级粒子的数量。

An example of the Hoffman brain phantom, where the gray scales have been translated to activity distributions is shown in `Emission_map`.

> 中文：`Emission_map`中显示了霍夫曼大脑模型的示例，其中灰度已转换为活动分布。

![Figure 2: Emission map](../figures/Emission_map.jpg)

*emission map from digital Hoffman phantom (left:data - right: translated activity values).*

> 中文：*来自数字霍夫曼模型的发射图（左：数据 - 右：转换后的活动值）。*

<a id="dose-collection-剂量收集"></a>
## Dose collection

**中文：剂量收集**

To collect absorbed dose deposited in the phantom, attach the phantom sensitive detector with the new attachVoxelPhantomSD command (and not attachPhantomSD) and add a dose output module:

> 中文：要收集沉积在体模中的吸收剂量，请使用新的attachVoxelPhantomSD命令（而不是attachPhantomSD）连接体模敏感探测器并添加剂量输出模块：

    /gate/anyname/attachVoxelPhantomSD 
    /gate/anyname/addOutput outputModuleName 

The output module responds to the following commands:

> 中文：输出模块响应以下命令：

    /gate/output/outputModuleName/saveUncertainty [true|false] 
    /gate/output/outputModuleName/setFileName anyFileName 

The output file is a binary file (number format is 4 bytes float) containing the absorbed dose in cGy. It has the same dimensions as the phantom. The output module optionally writes a second binary file containing the uncertainty on absorbed dose expressed as a fraction between 0 and 1. The uncertainty file also has the same dimensions as the phantom and its creation is controlled by the saveUncertainty command. The file name is the same as the absorbed dose file with a capital **U** appended. By default, the output file name is **doseMatrix.bin** and the uncertainty file is not created.

> 中文：输出文件是一个二进制文件（数字格式为 4 字节浮点数），其中包含以 cGy 为单位的吸收剂量。它具有与幻影相同的尺寸。输出模块可选择写入第二个二进制文件，其中包含吸收剂量的不确定性，以 0 到 1 之间的分数表示。不确定性文件也具有与体模相同的尺寸，并且其创建由 saveUncertainty 命令控制。文件名与吸收剂量文件相同，并附加大写 **U**。默认情况下，输出文件名为 **doseMatrix.bin**，并且不会创建不确定性文件。

**Example**:

> 中文：**例子**：

    # Create a simple phantom called CCD 
    /gate/world/daughters/name CCD 
    /gate/world/daughters/insert parameterizedBoxMatrix

    # Read the file : a 300x300x1 array 
    /gate/CCD/geometry/insertReader image 
    /gate/CCD/imageReader/insertTranslator tabulated 
    /gate/CCD/imageReader/tabulatedTranslator/readTable ccdTable.dat 
    /gate/CCD/imageReader/readFile ccd300Phantom.dat

    # Place the phantom and rotate it so that it is in the XZ plane 
    /gate/CCD/placement/setTranslation 0 -82.269 0 mm 
    /gate/CCD/placement/setRotationAxis 1 0 0 
    /gate/CCD/placement/setRotationAngle 90 deg

    # Attach the phantom SD and the output module 
    /gate/CCD/attachVoxelPhantomSD 
    /gate/CCD/addOutput doseOutput 
    /gate/output/doseOutput/saveUncertainty true 
    /gate/output/doseOutput/setFileName ccdDose.bin

**Comments**

> 中文：**评论**

Depending on the phantom dimensions, the use of a parameterizedBoxMatrix may increase memory usage by up to a factor of 2 and increase CPU time by 5-50.

> 中文：根据模型维度，使用参数化BoxMatrix 可能会将内存使用量增加多达 2 倍，并将 CPU 时间增加 5-50。

If you plan to collect only dose in the phantom, it is suggested that you disable other types of output, for example:

> 中文：如果您计划仅收集体模中的剂量，建议您禁用其他类型的输出，例如：

    /gate/output/ascii/disable

![Figure 3: A simple voxellized phantom without transparency](../figures/Image1.jpg)

*A simple voxellized phantom without transparency*

> 中文：*不透明的简单体素化模型*

![Figure 4: A simple voxellized phantom with transparency](../figures/Image2.jpg)

*A simple voxellized phantom with transparency*

> 中文：*具有透明度的简单体素化模型*

**Dose uncertainty calculations**

> 中文：**剂量不确定度计算**

The relative uncertainty on dose is calculated on a per voxel basis. Let $`\{d_{i}\} i = 1,...,N`$ be the sequence of energy deposits in voxels $`i`$ , the relative statistical uncertainty in dose is defined as follow according to Chetty IJ et al. Int J Radiat Oncol Biol Phys. 2006 Jul 15;65(4):1249-59. [doi: 10.1016/j.ijrobp.2006.03.039](https://doi.org/10.1016/j.ijrobp.2006.03.039) . PMID: 16798417.  
:

> 中文：剂量的相对不确定性是按每个体素计算的。令 $`\{d_{i}\} i = 1,...,N`$ 为体素 $`i`$ 中的能量沉积序列，剂量的相对统计不确定性根据 Chetty IJ 等人定义如下。国际放射肿瘤生物学杂志。 2006 年 7 月 15 日；65(4)：1249-59。 [doi：10.1016/j.ijrobp.2006.03.039](https://doi.org/10.1016/j.ijrobp.2006.03.039)。 PMID：16798417。：

$`s=\frac{\sqrt{\frac{1}{N - 1} \lbrack \frac{\sum d_{i}^{2}}{N}-(\frac{\sum d_{i}}{N})^{2}\rbrack}}{\frac{\sum d_{i}}{N}}`$

> 中文：$`s=\frac{\sqrt{\frac{1}{N - 1} \lbrack \frac{\sum d_{i}^{2}}{N}-(\frac{\sum d_{i}}{N})^{2}\rbrack}}{\frac{\sum d_{i}}{N}}`$

or simplified:

> 中文：或简化：

$`s=\frac{1}{\sum d_{i}}\sqrt{\frac{N\sum d_{i}^{2} - (\sum d_{i})^{2}}{N-1}}`$

> 中文：$`s=\frac{1}{\sum d_{i}}\sqrt{\frac{N\sum d_{i}^{2} - (\sum d_{i})^{2}}{N-1}}`$

<a id="real-time-motion-management-for-voxellized-source-and-phantom-体素source和体模的实时运动管理"></a>
## Real-time motion management for voxellized source and phantom

**中文：体素source和体模的实时运动管理**

- Generate N frames for the phantom corresponding to the time acquisition desired for example 50 frames for 5s so each frame is for .1 s ;

- I assume the 50 frames are NCAT_frame\_.i33, NCAT_frame_2.i33, NCAT_frame_3.i33, NCAT_frame_4.i33 \$...\$ NCAT_frame_N.i33:

中文：
- 为模型生成 N 帧，对应于所需的时间采集，例如 50 帧持续 5 秒，因此每帧持续 0.1 秒；

- 我假设 50 帧是 NCAT_frame\_.i33、NCAT_frame_2.i33、NCAT_frame_3.i33、NCAT_frame_4.i33 \$...\$ NCAT_frame_N.i33：

      /gate/world/daughters/name Ncat
      /gate/world/daughters/insert compressedMatrix
      /gate/Ncat/geometry/insertReader interfile
      /gate/RTPhantom/insert RTVPhantom
      /gate/RTVPhantom/AttachTo Ncat
      /gate/RTVPhantom/setBaseFileName NCAT
      /gate/RTVPhantom/setHeaderFileName NCAT_header.h33
      /gate/RTVPhantom/SetNumberOfFrames 50
      /gate/RTVPhantom/SetTimePerFrame 0.1 s
      /gate/Ncat/interfileReader/insertTranslator range
      /gate/Ncat/interfileReader/rangeTranslator/readTable range.dat
      /gate/Ncat/interfileReader/rangeTranslator/describe 1
      /gate/Ncat/attachPhantomSD
      /gate/Ncat/placement/setTranslation  0. 0. 0. mm
      /gate/Ncat/interfileReader/describe 1 

The header NCAT_header.h33 looks like:

> 中文：标题NCAT_header.h33看起来像：

    !matrix size [1] := 128 
    !matrix size [2] := 128 
    !number format := unsigned integer 
    scaling factor (mm/pixel) [1] := +3.125000e+00 
    scaling factor (mm/pixel) [2] := +3.125000e+00 
    !number of slices := 128 
    slice thickness (pixels) := +3.125000e+00 

For the activity source:

> 中文：对于活动source：

    # V O X E L    S O U R C E
    /gate/source/addSource voxel voxel
    /gate/source/voxel/reader/insert interfile
    /gate/RTVPhantom/AttachToSource voxel
    /gate/source/voxel/interfileReader/translator/insert range
    /gate/source/voxel/interfileReader/rangeTranslator/readTable activityRange_test.dat
    /gate/source/voxel/interfileReader/rangeTranslator/describe 1
    /gate/source/voxel/setType backtoback
    /gate/source/voxel/gps/particle gamma
    /gate/source/voxel/setForcedUnstableFlag true
    /gate/source/voxel/setForcedHalfLife 6586.2 s
    /gate/source/voxel/gps/energytype Mono
    /gate/source/voxel/gps/monoenergy 0.511 MeV
    /gate/source/voxel/setPosition  -200. -200. -200 mm
    /gate/source/voxel/gps/confine NULL
    /gate/source/voxel/gps/angtype iso
    /gate/source/voxel/dump 1

    #TIME ACTIVITY option
    /gate/source/voxel/interfileReader/SetTimeActivityTablesFrom TimeActivity_Tables.dat
    /gate/source/voxel/interfileReader/SetTimeSampling 0.001 s

The activityRange_test.dat is a text file looking like this:

> 中文：activityRange_test.dat 是一个文本文件，如下所示：

    12
    46    46     0
    61    61     0
    123   123    0
    215   215    0
    246   246    0
    261   261    0
    352   352    352
    369   369    0
    770   770    0
    831   831    0
    2300  2300   0
    950   950    950

The TimeActivity_Tables.dat is a text file looking like this:

> 中文：TimeActivity_Tables.dat 是一个文本文件，如下所示：

    2
    950  lesion.dat
    352  liver.dat

Where the value 950 is the key corresponding in the attenuation map to the lesion and 352 is the key corresponding in the attenuation map to the liver.

> 中文：其中值950是衰减图中对应于病变的关键，而352是衰减图中对应于肝脏的关键。

Note that lesion.dat is a text file which contains the time activity table curve for the lesion, as explain here:

> 中文：请注意，lesion.dat 是一个文本文件，其中包含病变的时间活动表曲线，如下所述：

    19
    0       0
    0.01    89.5
    0.02    158.8
    0.03    199.3
    0.04    228.1
    0.05    250.4
    0.06    268.7
    0.08    297.4
    0.1     319.7
    0.15    360.3
    0.2     389.1
    0.3     429.6
    0.4     458.4
    0.5     480.7
    0.6     498.9
    0.7     514.3
    0.8     527.7
    0.9     539.5
    1       550.0

Where first column is the time in second and the second one is the activity in Bq at time t.

> 中文：其中第一列是秒中的时间，第二列是时间 t 时 Bq 中的活动。

<a id="examples-示例-2"></a>
## Examples

**中文：示例**

You can find several examples related to the use of voxelized phantom and source in the new repository dedicated to examples (<https://github.com/OpenGATE/GateContrib>).

> 中文：您可以在专用于示例的新存储库 (<https://github.com/OpenGATE/GateContrib>) 中找到与使用体素化模型和 source 相关的几个示例。

- [A complete simulation description about How To Use the new voxelized approach for imaging applications](https://github.com/OpenGATE/GateContrib/tree/master/imaging/PhantomSource/Voxelized_Phantom_Source)

中文：
- [关于如何使用新的体素化方法进行成像应用的完整simulation描述](https://github.com/OpenGATE/GateContrib/tree/master/imaging/PhantomSource/Voxelized_Phantom_Source)

Since GATE v7.0, this new approach is common for both imaging and RT applications. Users need to execute the mainMacro.mac file to start the complete example.

> 中文：自GATE v7.0 起，这种新方法对于成像和RT 应用都很常见。用户需要执行mainMacro.mac文件才能启动完整的示例。

The list of macro files which are involved in this example is the following:

> 中文：本例中涉及到的宏文件列表如下：

> - mainMacro.mac
> - MoveVisu.mac
> - VoxelizedPhantom.mac
> - VoxelizedSource.mac
> - MoveVisu.mac
> - Verbose.mac

> - mainMacro.mac
> - MoveVisu.mac
> - VoxelizedPhantom.mac
> - VoxelizedSource.mac
> - MoveVisu.mac
> - Verbose.mac

The phantom used in this application (Interfile Format)

> 中文：本应用程序中使用的模型（文件间格式）

> - Raw data: brain_phantom.i33
> - Header file: brain_phantom.h33

> - 原始数据：brain_phantom.i33
> - 头文件：brain_phantom.h33

And the associated ASCII files to convert phantom voxel values in material properties and activity values

> 中文：以及关联的 ASCII 文件，用于转换材料属性和活动值中的幻像体素值

> - range_atten_brain.dat
> - activity_range_brain.dat

> - range_atten_brain.dat
> - activity_range_brain.dat

- [Example of photon beam in patient CT image](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/Radiotherapy/example2)

中文：
- [患者CT图像中的光子束示例](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/Radiotherapy/example2)

Two different navigators are tested NestedParameterized and Regionalized, with two number of materials.

> 中文：两种不同的导航器使用两种材料进行了NestedParameterized和区域化测试。

Output is a 3D dose distribution map (with associated uncertainty).

> 中文：输出是 3D 剂量分布图（具有相关的不确定性）。

- [Comparison between MetaImage and DICOM formats](https://github.com/OpenGATE/GateContrib/tree/master/imaging/DICOM/mhd-dcm-comparison)

中文：
- [MetaImage 和 DICOM 格式之间的比较](https://github.com/OpenGATE/GateContrib/tree/master/imaging/DICOM/mhd-dcm-comparison)

The main simulation files are constructed as follows:

> 中文：主要的simulation文件的构造如下：

> - main-\[series name\]-\[input format\].mac
> - \[series name\] : ffp, ffs, hfp, hfs
> - \[input format\]: mhd, dcm

> - main-\[系列名称\]-\[输入格式\].mac
> - \[系列名称\] : ffp, ffs, hfp, hfs
> - \[输入格式\]: mhd, dcm

Each main file will generate two mhd images:

> 中文：每个主文件都会生成两个mhd图像：

> - one containing the density dump of the image (density-\[series name\]-\[input format\].mhd/.raw)
> - one containing the deposited dose in the image (DA-\[series name\]-\[input format\]-Dose.mhd/.raw)

> - 包含图像密度转储的一个（密度-\[系列名称\]-\[输入格式\].mhd/.raw）
> - 包含图像中沉积剂量的图像（DA-\[系列名称\]-\[输入格式\]-Dose.mhd/.raw）

Comparison between input formats can be made by the diff command:

> 中文：输入格式之间的比较可以通过 diff 命令进行：

    diff DA-[seriesA]-mhd-Dose.raw DA-[seriesA]-dcm-Dose.raw

<!-- Source: tools_to_interact_with_the_simulation_actors.rst -->

<a id="tools-to-interact-with-the-simulation-actors-与simulation交互的工具-actors"></a>
# Tools to Interact with the Simulation : Actors

**中文：与Simulation交互的工具：Actors**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

Actors are tools which allow to interact with the simulation. They can collect information during the simulation, such as energy deposit, number of particles created in a given volume, etc. They can also modify the behavior of the simulation. Actors use hooks in the simulation : run (begin/end), event(begin/end), track(begin/end), step.

> 中文：Actors 是允许与simulation 交互的工具。它们可以在simulation期间收集信息，例如能量沉积、给定volume中产生的粒子数量等。它们还可以修改simulation的行为。 Actors 在simulation 中使用钩子：运行（开始/结束）、事件（开始/结束）、跟踪（开始/结束）、步骤。

<a id="general-purpose-通用型"></a>
## General Purpose

**中文：通用型**

<a id="add-an-actor-添加actor"></a>
### Add an actor

**中文：添加actor**

Use the command:

> 中文：使用命令：

    /gate/actor/addActor [Actor Type]  [Actor Name]

<a id="attach-to-a-volume-附加到volume-2"></a>
### Attach to a volume

**中文：附加到volume**

Tells that the actor is attached to the volume \[Volume Name\]. For track and step levels, the actor is activated for step inside the volume and for tracks created in the volume. If no attach command is provided then the actor is activated in any volume. The children of the volume inherit the actor:

> 中文：告知 actor 附加到 volume \[Volume 名称\]。对于轨迹和步进级别，actor 会针对 volume 内的步进以及在 volume 中创建的轨迹激活。如果未提供附加命令，则在任何 volume 中激活actor。 volume 的子代继承 actor：

    /gate/actor/[Actor Name]/attachTo   [Volume Name]

<a id="save-output-保存输出"></a>
### Save output

**中文：保存输出**

This command allow to save the data of the actor to the file \[File Name\]. The particular behaviour (format, etc.) depends on the type of the actor:

> 中文：该命令允许将actor的数据保存到文件\[文件名\]。特定行为（格式等）取决于actor的类型：

    /gate/actor/[Actor Name]/save   [File Name]

It is possible to save the output every N events with the command:

> 中文：可以使用以下命令每 N 个事件保存输出：

    /gate/actor/[Actor Name]/saveEveryNEvents   [N]

It is possible to save the output every N seconds with the command:

> 中文：可以使用以下命令每 N 秒保存一次输出：

    /gate/actor/[Actor Name]/saveEveryNSeconds [N]

<a id="3d-matrix-actor-image-actor-3d-矩阵actor-图像actor"></a>
### 3D matrix actor (Image actor)

**中文：3D 矩阵actor（图像actor）**

Some actors, such as the `dose_measurement_doseactor-label`, can store some information into a 3D image (or matrix) according to the spatial position of the hit. User can specify the resolution of the 3D matrix (in this case, the size is equal to the size of the bounding box of the attached volume). Alternatively, user can specify the size to allow smaller matrices (never bigger).

> 中文：有些actors，例如`dose_measurement_doseactor-label`，可以根据命中的空间位置将一些信息存储到3D图像（或矩阵）中。用户可以指定 3D 矩阵的分辨率（在这种情况下，大小等于所附volume的边界框的大小）。或者，用户可以指定大小以允许更小的矩阵（永远不会更大）。

- "attachTo" : the scoring value is stored in the 3D matrix only when a hit occur in the attached volume. If the size of the volume is greater than the 3D matrix, hit occurring out of the matrix are not recorded. Conversely, if the 3D matrix is larger than the attached volume, part which is outside the volume will never record hit (even if it occurs) because hit is performed out of the volume.

- "type" : In Geant4, when a hit occurs, the energy is deposited along a step line. A step is defined by two positions the 'PreStep' and the 'PostStep'. The user can choose at which position the actor have to store the information (edep, dose ...) : it can be at PreStep ('pre'), at PostStep ('post'), at the middle between PreStep and PostStep ('middle') or distributed from PreStep to PostStep ('random'). According to the matrix size, such line can be located inside a single dosel or cross several dosels. Preferred type of hit is "random", meaning that a random position is computed along this step line and all the energy is deposited inside the dosel that contains this point.

- the attached volume can be a voxelized image. The scoring matrix volume (dosels) are thus different from the geometric voxels describing the image:

中文：
- “attachTo”：仅当附加的volume中发生命中时，评分值才会存储在3D矩阵中。如果volume的大小大于3D矩阵，则不会记录发生在矩阵之外的命中。相反，如果 3D 矩阵大于所附的volume，则volume之外的部分将永远不会记录命中（即使发生），因为命中是在volume之外执行的。

- “type”：在Geant4中，当发生击中时，能量沿着阶梯线沉积。步骤由两个位置“PreStep”和“PostStep”定义。用户可以选择actor必须存储信息的位置（edep、剂量...）：它可以位于PreStep（“前”）、PostStep（“后”）、PreStep和PostStep（“中间”）之间的中间位置或从PreStep到PostStep（“随机”）分布。根据矩阵尺寸，该线可以位于单个剂量内或跨越多个剂量。优选的命中类型是“随机”，这意味着沿着该阶梯线计算随机位置，并且所有能量都沉积在包含该点的剂量内。

- 附加的volume可以是体素化图像。因此，评分矩阵volume（剂量）与描述图像的几何体素不同：

      /gate/actor/[Actor Name]/attachTo       waterbox
      /gate/actor/[Actor Name]/setSize        5 5 5 cm
      /gate/actor/[Actor Name]/voxelsize      10 20 5 mm
      /gate/actor/[Actor Name]/setPosition    1 0 0 mm
      /gate/actor/[Actor Name]/stepHitType    random

- If you would like the dose actor to use exactly the same voxels as the input image, then the safest way to configure this is with *setResolution*. Otherwise, when setting *voxelsize*, rounding errors may cause the dosels to be slightly different, in particular in cases where the voxel size is not a nice round number (e.g. 1.03516 mm on a dimension with 512 voxels). Such undesired rounding effects have been observed Gate release 7.2 and may be fixed in a later release.

中文：
- 如果您希望剂量actor使用与输入图像完全相同的体素，那么最安全的配置方法是使用*setResolution*。否则，在设置 *voxelsize* 时，舍入误差可能会导致剂量略有不同，特别是在体素大小不是一个好的舍入数的情况下（512 体素的尺寸上的e.g. 1.03516 mm）。 Gate 版本 7.2 中已观察到此类不良舍入效应，并且可能会在后续版本中修复。

<a id="list-of-available-actors-可用actors列表"></a>
## List of available Actors

**中文：可用Actors列表**

<a id="simulation-statistic-simulation统计"></a>
### Simulation statistic

**中文：Simulation统计**

This actor counts the number of steps, tracks, events, runs in the simulation. If the actor is attached to a volume, the actor counts the number of steps and tracks in the volume. The output is an ASCII file:

> 中文：此actor 计算simulation 中的步数、轨迹、事件和跑步数。如果actor附加到volume，则actor计算volume中的步数和轨迹数。输出是一个 ASCII 文件：

    /gate/actor/addActor SimulationStatisticActor     MyActor
    /gate/actor/MyActor/save                          MyOutput.txt

<a id="electromagnetic-em-properties-电磁-em-特性"></a>
### Electromagnetic (EM) properties

**中文：电磁 (EM) 特性**

This actor allows extracting EM properties for all materials defined in a simulation, as listed below:

> 中文：此actor允许提取simulation中定义的所有材料的EM属性，如下所列：

- Density (mass density in g/cm³)
- e-density (electronic density in e-/mm³)
- RadLength (radiation length in mm)
- I (ionization potential in eV)
- EM-DEDX (EM mass stopping power in MeV.cm²/g)
- Nucl-DEDX (nuclear mass stopping power in MeV.cm²/g)
- Tot-DEDX (total mass stopping power in MeV.cm²/g)

中文：
- 密度（质量密度，单位为 g/cm3）
- e-密度（电子密度，单位为 e-/mm3）
- RadLength（辐射长度，单位：毫米）
- I（电离势，单位为 eV）
- EM-DEDX（EM质量阻止本领，单位为MeV.cm²/g）
- Nucl-DEDX（核质量阻止本领，单位为MeV.cm²/g）
- Tot-DEDX（总质量阻止本领，单位为MeV.cm²/g）

EM properties are calculated relative to a specific particle type and energy, as defined by the user. For instance, EM properties corresponding to a 30 MeV neutron can be calculated using the following command lines:

> 中文：EM属性是相对于用户定义的特定粒子类型和能量计算的。例如，对应于 30 MeV 中子的 EM 属性可以使用以下命令行计算：

    /gate/actor/addActor EmCalculatorActor            MyActor
    /gate/actor/MyActor/setParticleName               proton
    /gate/actor/MyActor/setEnergy                     150 MeV
    /gate/actor/MyActor/save                          MyOutput.txt

<a id="dose-measurement-doseactor-剂量测量-doseactor"></a>
### Dose measurement (DoseActor)

**中文：剂量测量 (DoseActor)**

The DoseActor builds 3D images of the energy deposited (edep), dose deposited and the number of hits in a given box volume (other types of volumes not supported; for a possible workaround see here [here](http://lists.opengatecollaboration.org/pipermail/gate-users/2022-May/013041.html)). It takes into account the weight of particles. It can store multiple information into a 3D grid, each information can be enabled by using:

> 中文：DoseActor 在给定框中构建沉积能量 (edep)、沉积剂量和命中次数的 3D 图像volume（不支持其他类型的volumes；有关可能的解决方法，请参阅此处[此处](http://lists.opengatecollaboration.org/pipermail/gate-users/2022-May/013041.html)）。它考虑了颗粒的重量。它可以将多个信息存储到 3D 网格中，每个信息可以通过使用以下方式启用：

    /gate/actor/[Actor Name]/enableEdep             true
    /gate/actor/[Actor Name]/enableUncertaintyEdep  true
    /gate/actor/[Actor Name]/enableSquaredEdep      true
    /gate/actor/[Actor Name]/enableDose             true
    /gate/actor/[Actor Name]/enableUncertaintyDose  true
    /gate/actor/[Actor Name]/enableDose             true
    /gate/actor/[Actor Name]/enableUncertaintyDose  true
    /gate/actor/[Actor Name]/enableSquaredDose      true
    /gate/actor/[Actor Name]/enableNumberOfHits     true

Informations can be disable by using "false" instead of "true" (by default all states are false):

> 中文：可以使用“false”而不是“true”来禁用信息（默认情况下所有状态均为 false）：

    /gate/actor/[Actor Name]/enableEdep             false

The unit of edep is MeV and the unit of dose is Gy. The dose/edep squared is used to calculate the uncertainty when the output from several files are added. The uncertainty is the relative statistical uncertainty. The "SquaredDose" flag allows to store the sum of squared dose (or energy). It is very useful when using GATE on several workstations with numerous jobs. To compute the final uncertainty, you only have to sum the dose map and the squared dose map to estimate the final uncertainty according to the uncertainty equations.

> 中文：edep 的单位是MeV，剂量的单位是Gy。剂量/edep 平方用于计算添加多个文件的输出时的不确定性。不确定性是相对统计不确定性。 “SquaredDose”标志允许存储剂量（或能量）的平方和。当在具有大量作业的多个工作站上使用GATE时，它非常有用。要计算最终的不确定性，您只需将剂量图和剂量图的平方相加，即可根据不确定性方程估计最终的不确定性。

It is possible to normalize the maximum dose value to 1:

> 中文：可以将最大剂量值标准化为 1：

    /gate/actor/[Actor Name]/normaliseDoseToMax   true

For normalization purposes, further commands are also available:

> 中文：为了标准化目的，还可以使用更多命令：

    /gate/actor/[Actor Name]/normaliseDoseToWater   true

or:

> 中文：或者：

    /gate/actor/[Actor Name]/normaliseDoseToIntegral   true

For the output, the suffixes Edep, Dose, NbOfHits, Edep-Uncertainty, Dose-Uncertainty, Edep-Squared or Dose-Squared are added to the output file name given by the user. You can use several files types: ASCII file (.txt), root file (.root), Analyze (.hdr/.img) and MetaImage (.mhd/.raw) (mhd is recommended!). The root file works only for 1D and 2D distributions:

> 中文：对于输出，后缀 Edep、Dose、NbOfHits、Edep-Uncertainty、Dose-Uncertainty、Edep-Squared 或 Dose-Squared 将添加到用户指定的输出文件名中。您可以使用多种文件类型：ASCII 文件 (.txt)、根文件 (.root)、分析 (.hdr/.img) 和 MetaImage (.mhd/.raw)（建议使用 mhd！）。根文件仅适用于 1D 和 2D 分布：

    /gate/actor/addActor DoseActor             MyActor
    /gate/actor/MyActor/save                   MyOutputFile.mhd
    /gate/actor/MyActor/attachTo               MyVolume
    /gate/actor/MyActor/stepHitType            random
    /gate/actor/MyActor/setSize                5 5 5 m
    /gate/actor/MyActor/setResolution          1 1 3000 
    /gate/actor/MyActor/enableEdep             true
    /gate/actor/MyActor/enableUncertaintyEdep  true
    /gate/actor/MyActor/enableSquaredEdep      false
    /gate/actor/MyActor/enableDose             false
    /gate/actor/MyActor/normaliseDoseToMax     false

Water equivalent doses (or dose to water) can be also calculated, in order to estimate doses calculated using water equivalent path length approximations, such as in Treatment Planning Systems (TPS). The commands previously presented for the "dose" also work for the "dose to water" as shown below:

> 中文：还可以计算水当量剂量（或水剂量），以便估计使用水当量路径长度近似值计算的剂量，例如在治疗计划系统（TPS）中。先前针对“剂量”提供的命令也适用于“水剂量”，如下所示：

    /gate/actor/[Actor Name]/enableDoseToWater                   true
    /gate/actor/[Actor Name]/enableUncertaintyDoseToWater        true
    /gate/actor/[Actor Name]/normaliseDoseToWater                true

**New image format : MHD**

> 中文：**新图像格式：MHD**

Gate now can read and write mhd/raw image file format. This format is similar to the previous hdr/img one but should solve a number of issues. To use it, just specify .mhd as extension instead of .hdr. The principal difference is that mhd stores the 'origin' of the image, which is the coordinate of the (0,0,0) pixel expressed in the *physical world* coordinate system (in general in millimetres). Typically, if you get a DICOM image and convert it into mhd ([vv](http://vv.creatis.insa-lyon.fr) can conveniently do this), the mhd will keep the same pixel coordinate system as the DICOM.

> 中文：Gate现在可以读写mhd/raw图像文件格式。这种格式与之前的 hdr/img 格式类似，但应该可以解决许多问题。要使用它，只需指定 .mhd 作为扩展名而不是 .hdr。主要区别在于 mhd 存储图像的“原点”，即在*物理世界*坐标系（通常以毫米为单位）中表示的 (0,0,0) 像素的坐标。通常，如果您获得 DICOM 图像并将其转换为 mhd（[vv](http://vv.creatis.insa-lyon.fr) 可以方便地执行此操作），mhd 将保持与 DICOM 相同的像素坐标系。

In GATE, if you specify the macro "TranslateTheImageAtThisIsoCenter" with the coordinate of the isocenter that is in a DICOM-RT-plan file, the image will be placed such that this isocenter is at position (0,0,0) of the mother volume (often the world). This is very useful to precisely position the image as indicated in a RT plan. Also, when using a DoseActor attached to a mhd file, the output dose distribution can be stored in mhd format. In this case, the origin of the dose distribution will be set such that it corresponds to the attached image (easy superimposition display).

> 中文：在 GATE 中，如果您使用 DICOM-RT-plan 文件中的等中心点坐标指定宏“TranslateTheImageAtThisIsoCenter”，则图像将被放置，使得该等中心点位于母 volume（通常是世界）的位置 (0,0,0)。这对于精确定位 RT 计划中所示的图像非常有用。此外，当使用附加到 mhd 文件的 DoseActor 时，输出剂量分布可以以 mhd 格式存储。在这种情况下，剂量分布的原点将被设置为与附加图像相对应（容易叠加显示）。

Additional information can be found here: <span class="title-ref">here \<http://lists.opengatecollaboration.org/pipermail/gate-users/2021-March/012331.html\></span>

> 中文：其他信息可在此处找到：<span class="title-ref">here \<http://lists.opengatecollaboration.org/pipermail/gate-users/2021-March/012331.html\></span>

Note however, that the mhd module is still experimental and not complete. It is thus possible that some mhd images cannot be read. Use and enjoy at your own risk, please contact us if you find bugs and be warmly acknowledged if you correct bugs.

> 中文：但请注意，mhd 模块仍处于实验阶段且不完整。因此，某些 mhd 图像可能无法读取。使用和享受的风险由您自行承担，如果您发现错误，请与我们联系，如果您纠正错误，我们将表示热烈的感谢。

<a id="dose-by-regions-各地区剂量"></a>
#### Dose by regions

**中文：各地区剂量**

The dose actor can also calculate dose and energy deposited in regions defined by a set of voxels and outputs the result in a text file. These regions are read from a .mhd image file containing labels (integers) which must be of the same size as the dose actor. Each label in the image defines a region where all energies will be summed and the dose calculated during the simulation. A region must contain voxels of the same material for the dose calculation to be correct. This output allows to get the statistical uncertainties for a set of voxels.

> 中文：剂量actor还可以计算由一组体素定义的区域中沉积的剂量和能量，并将结果输出到文本文件中。这些区域是从包含标签（整数）的 .mhd 图像文件中读取的，标签的大小必须与剂量actor相同。图像中的每个标签定义了一个区域，所有能量将在该区域中求和，并在simulation期间计算剂量。区域必须包含相同材料的体素，剂量计算才能正确。此输出允许获得一组体素的统计不确定性。

To activate this output:

> 中文：要激活此输出：

    /gate/actor/[Actor Name]/inputDoseByRegions     data/regionImage.mhd
    /gate/actor/[Actor Name]/outputDoseByRegions    output/DoseByRegions.txt

It is possible to define additional regions composed of original regions (of the same material) by specifying a new region label followed by a colon and the list of original region labels:

> 中文：可以通过指定新区域标签后跟冒号和原始区域标签列表来定义由原始区域（相同材料）组成的附加区域：

    /gate/actor/[Actor Name]/addRegion              1000: 89, 90, 91
    /gate/actor/[Actor Name]/addRegion              1001: 92, 93, 94

The output ascii file contains one line per region with the following information:

> 中文：输出 ascii 文件每个区域包含一行，其中包含以下信息：

    #id  vol(mm3)    edep(MeV)   std_edep    sq_edep     dose(Gy)    std_dose    sq_dose     n_hits  n_event_hits
    0    158092650.2908  13.08421506078  0.053474625991  0.489560086787  1.10061390e-11  0.053474625991  3.46402200e-25  40288   814

An example can be found in the GateContrib GitHub repository under [dosimetry/doseByRegions](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/doseByRegions).

> 中文：可以在 GateContrib GitHub 存储库中的 [dosimetry/doseByRegions](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/doseByRegions) 下找到示例。

<a id="dose-calculation-algorithms-剂量计算算法"></a>
#### Dose calculation algorithms

**中文：剂量计算算法**

When storing a dose (D=edep/mass) with the DoseActor, mass is computed by using the material density at the step location and using the volume of the dosel. If the size of the image voxel is smaller than the size of the dosel of the DoseActor it can lead to undesired results. Two algorithms are available for the DoseActor.

> 中文：当使用 DoseActor 存储剂量 (D=edep/质量) 时，通过使用步骤位置处的材料密度和剂量的 volume 来计算质量。如果图像体素的尺寸小于DoseActor的剂量尺寸，则可能导致不期望的结果。 DoseActor 有两种算法可用。

<a id="volume-weighting-algorithm-volume加权算法"></a>
##### Volume weighting algorithm

**中文：Volume加权算法**

This algorithm is used by default. The absorbed dose of each material is ponderated by the fraction of materials volume:

> 中文：默认情况下使用此算法。每种材料的吸收剂量由材料volume的分数计算：

    /gate/actor/[Actor Name]/setDoseAlgorithm VolumeWeighting

<a id="mass-weighting-algorithm-质量加权算法"></a>
##### Mass weighting algorithm

**中文：质量加权算法**

This algorithm calculates the dose of each dosel by taking the deposited energy and dividing it by its mass:

> 中文：该算法通过获取沉积能量并将其除以其质量来计算每个剂量的剂量：

    /gate/actor/[Actor Name]/setDoseAlgorithm MassWeighting

**Mass image :**

> 中文：**质量图像：**

Mass images (.txt, .root, .mhd) can be imported and exported to be used by the mass weighting algorithm.

> 中文：可以导入和导出质量图像（.txt、.root、.mhd）以供质量加权算法使用。

- Export:

中文：
- 出口：

      /gate/actor/[Actor Name]/exportMassImage path/to/MassImage

- Import:

中文：
- 进口：

      /gate/actor/[Actor Name]/importMassImage path/to/MassImage

- The unit of mass images is kg.

- When the mass weighting algorithm is used on a unvoxelized volume, depending on the dosel's resolution of the DoseActor the computation can take a very long time.

- **Important note :** If no mass image is imported when using the mass weighting algorithm Gate will calculate the mass during the simulation (this can take a lot of time).

中文：
- 质量图像的单位是kg。

- 当质量加权算法用于未体素化的volume时，根据DoseActor的剂量分辨率，计算可能需要很长时间。

- **重要提示：** 如果使用质量加权算法时未导入质量图像，Gate 将在simulation 期间计算质量（这可能需要很长时间）。

The command 'exportMassImage' can be used to generate the mass image of the DoseActor's attached volume one time for all and import it with the 'importMassFile' command.

> 中文：命令“exportMassImage”可用于一次性生成DoseActor所附加的volume的质量图像，并使用“importMassFile”命令将其导入。

**Limitations :**

> 中文：**限制：**

- **With voxelized phantom :**
  - The MassWeighting algorithm works with phantoms imported with *ImageRegularParametrisedVolume* and *ImageNestedParametrisedVolume*.
  - For now it's not possible to choose an actor resolution smaller than the phantom's resolution.
  - It is mandatory to attach the actor directly to the phantom.
- **With unvoxelized geometry :** The dosel's resolution must be reasonably low otherwise the time of calculation can be excessively long! (and can need a lot of memory!)

中文：
- **带有体素化模型：**
  - MassWeighting 算法适用于通过 *ImageRegularParametrisedVolume* 和 *ImageNestedParametrisedVolume* 导入的模型。
  - 目前无法选择小于体模分辨率的 actor 分辨率。
  - 必须将 actor 直接连接到体模上。
- **对于非体素化几何：**剂量的分辨率必须相当低，否则计算时间可能会过长！ （并且可能需要大量内存！）

<a id="tet-mesh-dose-actor-tet-mesh-剂量actor"></a>
### Tet-Mesh Dose Actor

**中文：Tet-Mesh 剂量Actor**

The **TetMeshDoseActor** can only be attached to 'TetMeshBox' volumes. It scores dose for each tetrahedron of the tetrahedral mesh contained in the TetMeshBox. Example usage:

> 中文：**TetMeshDoseActor** 只能附加到“TetMeshBox”volumes。它对TetMeshBox中包含的四面体网格的每个四面体的剂量进行评分。用法示例：

    /gate/actor/addActor              TetMeshDoseActor doseSensor
    /gate/actor/doseSensor/attachTo   meshPhantom
    /gate/actor/doseSensor/save       output/phantom_dose.csv

The output of the TetMeshDoseActor is a csv-file tabulating the results, e.g.:

> 中文：TetMeshDoseActor的输出是一个列出结果的csv文件，e.g：

    # Tetrahedron-ID, Dose [Gy], Relative Uncertainty, Sum of Squared Dose [Gy^2], Volume [cm^3], Density [g / cm^3], Region Marker
    0, 1.33e-08, 1.30e-01, 3.03e-18, 1.94e-02, 9.49e-01, 1
    1, 1.96e-09, 9.99e-01, 3.86e-18, 1.13e-04, 9.49e-01, 1
    ...

Each row corresponds to one tetrahedron. The region marker column identifies to which macroscopic structure a tetrahedron belongs to -- it is equal to the region attribute defined for this tetrahedron in the '.ele' file the TetMeshBox is constructed from.

> 中文：每一行对应一个四面体。区域标记列标识了四面体属于哪个宏观结构——它等于在构造TetMeshBox的“.ele”文件中为此四面体定义的区域属性。

<a id="biological-dose-measurement-biodoseactor-生物剂量测量-biodoseactor"></a>
### Biological dose measurement (BioDoseActor)

**中文：生物剂量测量 (BioDoseActor)**

The BioDoseActor builds 3D images of:

> 中文：BioDoseActor 构建以下 3D 图像：

    the energy deposited (edep)
    physical and biological doses deposited
    alphamix and sqrtbetamix deposited
    the number of hits

in a given box volume. The biological dose is computed as:

> 中文：在给定的框中volume。生物剂量计算如下：

    :math:`\frac{-\alpha_{ref} + \sqrt{\alpha_{ref}^2 + 4\,\beta_{ref}\,({\alpha_{mix}}\,Z + ({\sqrt{\beta_{mix}}}\,Z)^2 )}}{2\,\beta_{ref}}`

It takes into account the weight of particles. It can store multiple information into a 3D grid, each information can be enabled by using:

> 中文：它考虑了颗粒的重量。它可以将多个信息存储到 3D 网格中，每个信息可以通过使用以下方式启用：

    /gate/actor/[Actor Name]/enableEdep                true
    /gate/actor/[Actor Name]/enableDose                true
    /gate/actor/[Actor Name]/enableAlphaMix            true
    /gate/actor/[Actor Name]/enableSqrtBetaMix         true
    /gate/actor/[Actor Name]/enableRBE                 true
    /gate/actor/[Actor Name]/enableUncertainty         true
    /gate/actor/[Actor Name]/enableUncertaintyDetails  true
    /gate/actor/[Actor Name]/enableHitEventCount       true

Informations can be disabled by using "false" (default) instead of "true". The unit of edep is MeV, the unit of dose is Gy, the unit of biological dose is Gy RBE. The uncertainty outputs are relative statistical uncertainties.

> 中文：可以使用“false”（默认）而不是“true”来禁用信息。 edep的单位是MeV，剂量的单位是Gy，生物剂量的单位是GyRBE。不确定性输出是相对统计不确定性。

For the output, the suffixes:

> 中文：对于输出，后缀：

    _edep
    _dose
    _alphamix
    _sqrtbetamix
    _biodose
    _rbe
    _hitevent_count
    _dose_uncertainty
    _biodose_uncertainty

are added to the output file name given by the user.

> 中文：添加到用户指定的输出文件名中。

The user must provide a cell line and a biophysical model:

> 中文：用户必须提供细胞系和生物物理模型：

    /gate/actor/[Actor Name]/setCellLine         HSG
    /gate/actor/[Actor Name]/setBioPhysicalModel NanOx

which will be combined to make a filename: data/{CellLine}\_{BioPhysicalModel}.db, for example data/HSG_NanOx.db. Only HSG (Human Salivary Gland) cell line is provided. Two biophysical models are available: NanOx (carbon, proton) and MMKM (carbon). User can provide its own data files (cell line associated to a biophysical model database).

> 中文：将组合起来形成文件名：data/{CellLine}\_{BioPhysicalModel}.db，例如 data/HSG_NanOx.db。仅提供HSG（人类唾液腺）细胞系。有两种生物物理模型可用：NanOx（碳，质子）和MMKM（碳）。用户可以提供自己的数据文件（与生物物理模型数据库关联的细胞系）。

The user must also provide the alpha and beta reference values corresponding to the cell line:

> 中文：用户还必须提供与细胞系对应的 alpha 和 beta 参考值：

    /gate/actor/[Actor Name]/setAlphaRef         0.313
    /gate/actor/[Actor Name]/setBetaRef          0.0615

If the user wants to reach a large dose value output to The user can use a dose scale factor in order to reach a large dose value without needing to run higher number of primary particles. The dose scale factor is set with this command (default 1):

> 中文：如果用户想要达到大的剂量值输出，则用户可以使用剂量比例因子以便达到大的剂量值，而不需要运行更多数量的初级粒子。使用此命令设置剂量比例因子（默认为 1）：

    /gate/actor/[Actor Name]/setDoseScaleFactor  1e3

It will multiply the dose value (and affect the biological dose value). Note that it will not affect the relative uncertainty, so it can be used once some uncertainty threshold has been reached.

> 中文：它将乘以剂量值（并影响生物剂量值）。请注意，它不会影响相对不确定性，因此一旦达到某个不确定性阈值就可以使用它。

Usage example:

> 中文：使用示例：

    /gate/actor/addActor                    BioDoseActor MyBio
    /gate/actor/MyBio/attachTo              MyVolume
    /gate/actor/MyBio/setVoxelSize          200 200 1 mm
    /gate/actor/MyBio/setPosition           0 0 0
    /gate/actor/MyBio/setCellLine           HSG
    /gate/actor/MyBio/setBioPhysicalModel   NanOx
    /gate/actor/MyBio/setAlphaRef           0.313
    /gate/actor/MyBio/setBetaRef            0.0615
    /gate/actor/MyBio/enableDose            true
    /gate/actor/MyBio/save                  output/{particleName}.mhd

<a id="kill-track-杀戮轨迹"></a>
### Kill track

**中文：杀戮轨迹**

This actor kills tracks entering the volume. The output is the number of tracks killed. It is stored an ASCII file:

> 中文：此actor 会杀死进入volume 的轨迹。输出是被杀死的轨道数。它存储为 ASCII 文件：

    /gate/actor/addActor KillActor       MyActor
    /gate/actor/MyActor/save             MyOutputFile.txt
    /gate/actor/MyActor/attachTo         MyVolume

<a id="stop-on-script-停止在脚本上"></a>
### Stop on script

**中文：停止在脚本上**

This actor gets the output of a script and stop the simulation if this output is true:

> 中文：此actor 获取脚本的输出，如果此输出为真，则停止simulation：

    /gate/actor/addActor  StopOnScriptActor     MyActor
    /gate/actor/MyActor/save                    MyScript

It is possible to save all the other actors before stopping the simulation with the command:

> 中文：在停止 simulation 之前，可以使用以下命令保存所有其他 actors：

    /gate/actor/MyActor/saveAllActors           true

<a id="track-length-轨道长度"></a>
### Track length

**中文：轨道长度**

This actor stores the length of each tracks in a root file. It takes into account the weight of particles. They are three commands to define the boundaries and the binning of the histogram:

> 中文：该actor存储根文件中每个轨道的长度。它考虑了颗粒的重量。它们是定义直方图边界和分箱的三个命令：

    /gate/actor/addActor  TrackLengthActor      MyActor
    /gate/actor/MyActor/save                    MyOutputFile.root
    /gate/actor/MyActor/setLmin                 0 mm
    /gate/actor/MyActor/setLmax                 1 cm
    /gate/actor/MyActor/setNumberOfBins         200

<a id="energy-spectrum-能谱"></a>
### Energy spectrum

**中文：能谱**

This actor builds one file containing N histograms. By default 3 histograms are enabled: The fluence and energy deposition spectra differential in energy and the energy deposition spectrum as a function of LET. Ideally one specifies the lower (Emin) and upper (Emax) boundary of the histogram and the resolution/number of bins:

> 中文：此actor 构建一个包含 N 个直方图的文件。默认情况下，启用 3 个直方图：能量注量和能量沉积光谱差异以及能量沉积光谱作为 LET 的函数。理想情况下，指定直方图的下边界 (Emin) 和上边界 (Emax) 以及分辨率/箱数：

    /gate/actor/addActor  EnergySpectrumActor                MyActor
    /gate/actor/MyActor/save                                 MyOutputFile.root
    /gate/actor/MyActor/energySpectrum/setEmin               0 eV
    /gate/actor/MyActor/energySpectrum/setEmax               200 MeV
    /gate/actor/MyActor/energySpectrum/setNumberOfBins       2000

    /gate/actor/MyActor/enableLETSpectrum                            true
    /gate/actor/MyActor/LETSpectrum/setLETmin                      0 keV/um
    /gate/actor/MyActor/LETSpectrum/setLETmax                      100 keV/um
    /gate/actor/MyActor/LETSpectrum/setNumberOfBins              1000

    /gate/actor/MyActor/energyLossHisto/setEdepMin               0.0001 keV 
    /gate/actor/MyActor/energyLossHisto/setEdepMax               200 keV
    /gate/actor/MyActor/energyLossHisto/setNumberOfEdepBins       1000    

By default an equidistant bin width is applied. However, a logarithmic bin width may be enabled:

> 中文：默认情况下，应用等距的 bin 宽度。但是，可以启用对数 bin 宽度：

    /gate/actor/MyActor/setLogBinWidth                   true

In that case the lower boundary of the histogram should not be 0. If 0 is specified as lower boundary, it is replaced with a $`\epsilon`$ \> 0 internally.

> 中文：在这种情况下，直方图的下边界不应为 0。如果将 0 指定为下边界，则在内部将其替换为 $`\epsilon`$ \> 0。

To normalize the 1D histograms to the number of simulated primary events enable:

> 中文：要将一维直方图标准化为模拟主要事件的数量，请启用：

    /gate/actor/MyActor/normalizeToNbPrimaryEvents                   true

To score the energy relative to unit particle mass \[MeV/u\] instead of total energy \[MeV\] enable:

> 中文：要对相对于单位粒子质量 \[MeV/u\] 而不是总能量 \[MeV\] 的能量进行评分，请启用：

    /gate/actor/MyActor/setEnergyPerUnitMass                   true

The number of particles entering a volume differential in energy: (this is not fluence):

> 中文：进入 volume 能量差的粒子数量：（这不是注量）：

    /gate/actor/MyActor/enableNbPartSpectrum         true

The fluence differential in energy corrected by 1/cos($`\phi`$) with $`\phi`$ being the angle of the particle entering a volume. This works only for planes perpendicular to the z direction. No correction for cos($`\phi`$) = 0 is applied. Only particles entering the volume are scored:

> 中文：能量注量差由 1/cos($`\phi`$) 校正，$`\phi`$ 是粒子进入volume的角度。这仅适用于垂直于 z 方向的平面。不应用 cos($`\phi`$) = 0 的校正。仅对进入volume的粒子进行评分：

    /gate/actor/MyActor/enableFluenceCosSpectrum           true

The fluence differential in energy summing up the track length of the particle. The outcome of this vector needs to be divided by the volume of the geometry the actor was attached to:

> 中文：能量的注量差总结了粒子的轨迹长度。该向量的结果需要除以 actor 所附加的几何图形的 volume：

    /gate/actor/MyActor/enableFluenceTrackSpectrum         true

The energy deposition differential in energy is scored using GetTotalEnergyDeposit():

> 中文：能量的能量沉积差异使用GetTotalEnergyDeposit()进行评分：

    /gate/actor/MyActor/enableEdepSpectrum         true

the energy deposition per event ('edepHisto'), the energy deposition per track ('edepTrackHisto') and the energy loss per track ('eLossHisto') and the energy deposition per step ('edepStepHisto'). These histograms are stored in a root file. They take into account the weight of particles:

> 中文：每个事件的能量沉积 ('edepHisto')、每个轨道的能量沉积 ('edepTrackHisto') 和每个轨道的能量损失 ('eLossHisto') 以及每步的能量沉积 ('edepStepHisto')。这些直方图存储在根文件中。他们考虑了颗粒的重量：

    /gate/actor/MyActor/enableEdepHisto      true
    /gate/actor/MyActor/enableEdepTimeHisto      true
    /gate/actor/MyActor/enableEdepTrackHisto     true
    /gate/actor/MyActor/enableEdepStepHisto      true
    /gate/actor/MyActor/enableElossHisto     true
    /gate/actor/MyActor/energyLossHisto/setEmin              0 eV
    /gate/actor/MyActor/energyLossHisto/setEmax              15 MeV
    /gate/actor/MyActor/energyLossHisto/setNumberOfBins      120

To score the energy deposition differential in $`Q = charge^2 / E_{kin}`$:

> 中文：要对能量沉积差异进行评分，单位为 $`Q = charge^2 / E_{kin}`$：

    /gate/actor/MyActor/enableQSpectrum                  true
    /gate/actor/MyActor/QSpectrum/setQmin                0 keV/um
    /gate/actor/MyActor/QSpectrum/setQmax                100 keV/um
    /gate/actor/MyActor/QSpectrum/setNumberOfBins            1000

By default histograms are saved as .root files. The histograms will be (in addition) converted to ASCII format files by enabling:

> 中文：默认情况下，直方图保存为 .root 文件。通过启用以下功能，直方图将（另外）转换为 ASCII 格式文件：

    /gate/actor/MyActor/saveAsText               true

<a id="production-and-stopping-particle-position-生产及停止颗粒位置"></a>
### Production and stopping particle position

**中文：生产及停止颗粒位置**

This actor stores in a 3D image the position where particles are produced and where particles are stopped. For the output, the suffixes 'Prod' and 'Stop' are added to the output file name given by the user. You can use several files types: ASCII file (.txt), root file (.root), (.mhd/.raw or .hdr/.img). The root file works only for 1D and 2D distribution:

> 中文：此actor 在 3D 图像中存储粒子产生的位置和粒子停止的位置。对于输出，后缀“Prod”和“Stop”将添加到用户指定的输出文件名中。您可以使用多种文件类型：ASCII 文件 (.txt)、根文件 (.root)、（.mhd/.raw 或 .hdr/.img）。根文件仅适用于 1D 和 2D 分布：

    /gate/actor/addActor ProductionAndStoppingActor      MyActor
    /gate/actor/MyActor/save                             MyOutputFile.mhd
    /gate/actor/MyActor/attachTo                         MyVolume
    /gate/actor/MyActor/setResolution                    10 10 100
    /gate/actor/MyActor/stepHitType                      post

**\< ! \> In Geant4, secondary production occurs at the end of the step, the recommended state for 'stepHitType' is 'post'**

> 中文：**\<！ \> 在Geant4中，二次生产发生在步骤结束时，'stepHitType'的推荐状态是'post'**

The "prod" output contains the 3D distribution of the location where particles are created (their first step), and the "stop" contains the 3D distribution of the location where particles stop (end of track). Each voxel of both images thus contains the number of particles that was produced (resp. stopped) in this voxel. Source code is: https://github.com/OpenGATE/Gate/blob/develop/source/digits_hits/src/GateProductionAndStoppingActor.cc

> 中文：“prod”输出包含创建粒子的位置（第一步）的 3D 分布，“stop”包含粒子停止位置（轨道末端）的 3D 分布。因此，两个图像的每个体素都包含在该体素中产生（或停止）的粒子数量。 Source代码是：https://github.com/OpenGATE/Gate/blob/develop/source/digits_hits/src/GateProductionAndStoppingActor.cc

<a id="secondary-production-二次生产"></a>
### Secondary production

**中文：二次生产**

This actor creates a root file and stores the number of secondaries in function of the particle type. Ionisation electrons are dissociated from electrons produced by other processes. Decay positrons are dissociated from positrons produced by other processes. Gammas are classified in four categories: gammas produced by EM processes, gammas produced by hadronic processes, gammas produced by decay processes and other gammas:

> 中文：该actor创建一个根文件并存储粒子类型函数中的次级数量。电离电子与其他过程产生的电子分离。衰变正电子从其他过程产生的正电子中解离出来。伽玛分为四类：EM过程产生的伽玛、强子过程产生的伽玛、衰变过程产生的伽玛和其他伽玛：

    /gate/actor/addActor  SecondaryProductionActor     MyActor
    /gate/actor/MyActor/save                           MyOutputFile.root
    /gate/actor/MyActor/attachTo                       MyVolume

<a id="delta-kinetic-energy-动能增量"></a>
### Delta kinetic energy

**中文：动能增量**

This actor sums the relative and absolute $`\Delta`$ (kinetic energy) and stores the results in two files (with suffixes "-RelStopPower" and "-StopPower"). It also stores the map of the hits to allow users to calculate the mean values:

> 中文：该actor对相对和绝对$`\Delta`$（动能）求和并将结果存储在两个文件中（带有后缀“-RelStopPower”和“-StopPower”）。它还存储命中图，以便用户计算平均值：

    /gate/actor/addActor   StoppingPowerActor       MyActor
    /gate/actor/MyActor/save                        MyOutputFile.hdr
    /gate/actor/MyActor/attachTo                    MyVolume
    /gate/actor/MyActor/setResolution               10 10 100
    /gate/actor/MyActor/stepHitType                 random

<a id="number-of-particles-entering-volume-进入volume的粒子数"></a>
### Number of particles entering volume

**中文：进入volume的粒子数**

This actor builds a map of the number of particules produced outside of the actor volume and interacting in the volume. The particle is recorded once in each voxel where it interacting:

> 中文：该actor构建了在actorvolume之外产生并在volume中相互作用的粒子数量的图。粒子在相互作用的每个体素中记录一次：

    /gate/actor/addActor    ParticleInVolumeActor       MyActor
    /gate/actor/MyActor/save                            MyOutputFile.hdr
    /gate/actor/MyActor/attachTo                        MyVolume
    /gate/actor/MyActor/setResolution                   10 10 100
    /gate/actor/MyActor/stepHitType                     post

<a id="q-value-q值"></a>
### Q-value

**中文：Q值**

This actor calculates the Q-values of interactions:

> 中文：此actor计算相互作用的 Q 值：

    /gate/actor/addActor     QvalueActor         MyActor
    /gate/actor/MyActor/save                     MyOutputFile.hdr
    /gate/actor/MyActor/attachTo                 MyVolume
    /gate/actor/MyActor/setResolution            10 10 100
    /gate/actor/MyActor/stepHitType              random

<a id="crosssectionproductionactor-crosssectionproductionactor"></a>
### CrossSectionProductionActor

**中文：CrossSectionProductionActor**

The CrossSectionProductionActor derives the production of C-11 or O-15 from the equation proposed by (Parodi et al, 2007). The cross section data are provided directly in the class code. By default, only the production of the C-11 is activated.

> 中文：CrossSectionProductionActor 根据（Parodi 等人，2007 年）提出的方程式得出 C-11 或 O-15 的产量。横截面数据直接在类代码中提供。默认情况下，仅激活 C-11 的生产。

**WARNING**: The size of the image has to be given in mm

> 中文：**WARNING**：图像的尺寸必须以毫米为单位

The current limit in cross section data is 199 MeV. Other data can be added in the class:

> 中文：横截面数据的当前限制为 199 MeV。可以在类中添加其他数据：

    /gate/actor/addActor                CrossSectionProductionActor beta
    /gate/actor/beta/attachTo           volume
    /gate/actor/beta/save               output_dump/test_small.hdr
    /gate/actor/beta/addO15             true
    /gate/actor/beta/addC11             true
    /gate/actor/beta/setVoxelSize       1 1 1 mm
    /gate/actor/beta/saveEveryNEvents   100000

<a id="washoutactor-washoutactor"></a>
### WashOutActor

**中文：WashOutActor**

The bilogical washout follows the Mizuno model (H. Mizuno et al. Phys. Med. Biol. 48, 2003). The activity distributions of the washout actor associated volume are continuously modified as a function of the acquisition time in terms of the following equation :

> 中文：生物清洗遵循 Mizuno 模型（H. Mizuno 等人 Phys. Med. Biol. 48, 2003）。与 volume 相关的冲洗 actor 的活性分布根据以下等式作为采集时间的函数不断修改：

$`Cwashout(t)=Mf.exp(-t/Tf.ln2)+Mm.exp(-t/Tm.ln2)+Ms.exp(-t/Ts.ln2)`$

> 中文：$`Cwashout(t)=Mf.exp(-t/Tf.ln2)+Mm.exp(-t/Tm.ln2)+Ms.exp(-t/Ts.ln2)`$

Where 3 components are defined (fast, medium and slow) with two parameters for each : the half life T and the fraction M (Mf + Mm + Ms = 1).

> 中文：其中定义了 3 个组件（快、中、慢），每个组件有两个参数：半衰期 T 和分数 M (Mf + Mm + Ms = 1)。

Users should provide a table as an ASCII file with the washout parameters values for any radioactive source in the associated volume. In order to take into account the physiological properties of each tissue, it is important to highlight that one independent radioactive source should be defined per each material involved in the simulation:

> 中文：用户应提供一个表格作为ASCII文件，其中包含相关volume中任何放射性source的冲洗参数值。为了考虑每种组织的生理特性，重要的是要强调，应为 simulation 中涉及的每种材料定义一个独立的放射性source：

    /gate/actor/addActor                               WashOutActor [ACTOR NAME]
    /gate/actor/[ACTOR NAME]/attachTo                   [VOLUME NAME]
    /gate/actor/[ACTOR NAME]/readTable          [TABLE FILE NAME]

Example of \[TABLE FILE NAME\]: How to specify different parameters which are associated to the washout model - This ASCII file will be used by the washout Actor:

> 中文：\[TABLE FILE NAME\] 示例：如何指定与冲蚀模型相关的不同参数 - 该 ASCII 文件将由冲蚀 Actor 使用：

    2 
    [SOURCE 1 NAME]   [MATERIAL 1 NAME]     [Mf VALUE]  [Tf VALUE IN SEC]   [Mm VALUE]  [Tm VALUE IN SEC]   [Ms VALUE]  [Ts VALUE IN SEC] 
    [SOURCE 2 NAME]   [MATERIAL 2 NAME]     [Mf VALUE]  [Tf VALUE IN SEC]   [Mm VALUE]  [Tm VALUE IN SEC]   [Ms VALUE]  [Ts VALUE IN SEC] 
    ...
    ...

<a id="fluence-actor-particle-counting-fluence-actor-粒子计数"></a>
### Fluence Actor (particle counting)

**中文：Fluence Actor（粒子计数）**

This actor counts the number of time a (new) particle is passing through a volume; output as an image:

> 中文：该actor计算（新）粒子穿过volume的次数；输出为图像：

    /gate/actor/addActor FluenceActor      Detector
    /gate/actor/Detector/save              output/detector.mhd
    /gate/actor/Detector/attachTo          DetectorPlane
    /gate/actor/Detector/stepHitType       pre
    /gate/actor/Detector/setSize           10 410 410 mm
    /gate/actor/Detector/setResolution     1 256 256
    /gate/actor/Detector/enableScatter     true

<a id="tle-and-setle-track-length-estimator-tle-和-settle-轨道长度估计器-2"></a>
### TLE and seTLE (Track Length Estimator)

**中文：TLE 和 setTLE（轨道长度估计器）**

TLE is the Track Length Estimator method initially proposed by \[Williamson1997\] allowing very fast dose computation for low energy photon beam (about below 1 MeV). About 1000x faster than analog Monte-Carlo. The second method, seTLE for split-exponential TLE, was proposed in \[Smekens2014\] and is about 15x faster than TLE.

> 中文：TLE 是最初由 \[Williamson1997\] 提出的轨迹长度估算器方法，允许对低能光子束进行非常快速的剂量计算（大约低于 1MeV）。比模拟蒙特卡罗快约 1000 倍。第二种方法，用于分割指数TLE的seTLE，是在\[Smekens2014\]中提出的，比TLE快约15倍。

- Williamson J F 1987 Monte Carlo evaluation of kerma at a point for photon transport problems Med. Phys. 14 567–76
- 6.  Smekens, J. M. Létang, C. Noblet, S. Chiavassa, G. Delpon, N. Freud, S. Rit, and D. Sarrut, "Split exponential track length estimator for Monte-Carlo simulations of small-animal radiation therapy", Physics in medicine and biology, vol. 59, issue 24, pp. 7703-7715, 2014 [pdf](http://iopscience.iop.org/0031-9155/59/24/7703/pdf/0031-9155_59_24_7703.pdf)
- 6.  Baldacci, A. Mittone, A. Bravin, P. Coan, F. Delaire, C. Ferrero, S. Gasilov, J. M. Létang, D. Sarrut, F. Smekens, et al., "A track length estimator method for dose calculations in low-energy x-ray irradiations: implementation, properties and performance", Zeitschrift Fur Medizinische Physik, 2014.
- 1.  Mittone, F. Baldacci, A. Bravin, E. Brun, F. Delaire, C. Ferrero, S. Gasilov, N. Freud, J. M. Létang, D. Sarrut, et al., "An efficient numerical tool for dose deposition prediction applied to synchrotron medical imaging and radiation therapy.", Journal of synchrotron radiation, vol. 20, issue Pt 5, pp. 785-92, 2013

中文：
- Williamson J F 1987 年蒙特卡洛评估光子输运问题中的比释动量 Med。物理。 14 567–76
- 6. Smekens、J. M. Létang、C. Noblet、S. Chiavassa、G. Delpon、N. Freud、S. Rit 和 D. Sarrut，“小动物放射治疗蒙特卡罗模拟的分割指数轨迹长度估计器”，医学和生物学物理学，Volume。 59，第 24 期，第 7703-7715 页，2014 年 [pdf](http://iopscience.iop.org/0031-9155/59/24/7703/pdf/0031-9155_59_24_7703.pdf)
- 6. Baldacci、A. Mittone、A. Bravin、P. Coan、F. Delaire、C. Ferrero、S. Gasilov、J. M. Létang、D. Sarrut、F. Smekens 等人，“低能 X 射线照射剂量计算的轨迹长度估计方法：实施、特性和性能”，Zeitschrift Fur Medizinische Physik，2014 年。
- 1. Mittone、F. Baldacci、A. Bravin、E. Brun、F. Delaire、C. Ferrero、S. Gasilov、N. Freud、J. M. Létang、D. Sarrut 等人，“应用于同步加速器医学成像和放射治疗的剂量沉积预测的有效数值工具。”，同步加速器辐射杂志，Volume。 20，第 5 期，第 785-92 页，2013 年

Usage is very simple just replace the DoseActor by TLEDoseActor. See examples/example_Radiotherapy/example10 in the Gate source code:

> 中文：用法非常简单，只需将DoseActor替换为TLEDoseActor即可。请参阅 Gate source 代码中的示例/example_Radiotherapy/example10：

    /gate/actor/addActor                  TLEDoseActor  tle
    /gate/actor/tle/attachTo           phantom
    /gate/actor/tle/stepHitType           random
    /gate/actor/tle/setVoxelSize          2 2 2 mm
    /gate/actor/tle/enableDose            true
    /gate/actor/tle/save                  output/dose-tle.mhd

or:

> 中文：或者：

    /gate/actor/addActor                             SETLEDoseActor setle
    /gate/actor/setle/attachTo                       phantom
    /gate/actor/setle/setVoxelSize                   2 2 2 mm
    /gate/actor/setle/enableHybridino                true
    /gate/actor/setle/setPrimaryMultiplicity         200
    /gate/actor/setle/setSecondaryMultiplicity       400
    /gate/actor/setle/enableDose                     true
    /gate/actor/setle/save                           output/dose-setle.mhd

A detailed documentation is available here: <http://midas3.kitware.com/midas/download/item/316877/seTLE.pdf>

> 中文：详细文档可在此处获取：<http://midas3.kitware.com/midas/download/item/316877/seTLE.pdf>

<a id="fixed-forced-detection-ct-固定强制检测ct"></a>
### Fixed Forced Detection CT

**中文：固定强制检测CT**

This actor is a *Variance Reduction Technique* for the simulation of CT.

> 中文：此actor是CT的simulation的*方差减少技术*。

The fixed forced detection technique (Colijn & Beekman 2004, Freud et al. 2005, Poludniowski et al. 2009) relies on the deterministic computation of the probability of the scattered photons to be aimed at each pixel of the detector. The image of scattered photons is obtained from the sum of these probabilities.

> 中文：固定强制检测技术（Colijn & Beekman 2004、Freud et al. 2005、Poludniowski et al. 2009）依赖于散射光子瞄准探测器每个像素的概率的确定性计算。散射光子的图像是从这些概率的总和中获得的。

The probability of each scattering point to contribute to the center of the j−th pixel is the product of two terms:

> 中文：每个散射点对第 j−th 像素的中心有贡献的概率是两项的乘积：

- the probability of the photon to be scattered in the direction of the pixel
- the probability of the scattered photon to reach the detector and to be detected

中文：
- 光子沿像素方向散射的概率
- 散射光子到达探测器并被探测到的概率

**Fixed Forced Detection summary**

> 中文：**修复强制检测摘要**

1)  Deterministic simulation of the primary (DRR)
2)  Low statistics Monte Carlo simulation ⇒ Compute scattering points
3)  Fixed forced detection (deterministic)

> 中文：1) 初级 (DRR) 的确定性simulation 2) 低统计蒙特卡罗simulation ⇒ 计算散射点 3) 固定强制检测（确定性）

Inputs:

> 中文：输入：

    /gate/actor/addActor    FixedForcedDetectionActor        MyActor
    /gate/actor/MyActor/attachTo                             world
    /gate/actor/MyActor/setDetector                          DetectorPlane
    /gate/actor/MyActor/setDetectorResolution                128 128
    /gate/actor/MyActor/responseDetectorFilename             responseDetector.txt

The detector response δ(E) is modeled with a continuous energy-function that describes the average measured signal for a given incident energy E. The output signal in each image depends on the detector response (parameter responseDetectorFilename). For examples, if δ(E)=1, then the output signal is the number of photons, and if δ(E)=E (as responseDetector.txt in the github example), then the output signal is the total energy of photons.

> 中文：探测器响应 δ(E) 使用连续能量函数进行建模，该函数描述给定入射能量 E 的平均测量信号。每个图像中的输出信号取决于探测器响应（参数 responseDetectorFilename）。例如，如果 δ(E)=1，则输出信号是光子的数量，如果 δ(E)=E（如 github 示例中的responseDetector.txt），则输出信号是光子的总能量。

One can separate compton, rayleigh and fluorescence photons, secondary (compton+rayleigh+fluorescence), primary or total (secondary+primary). flatfield is available to compute the measured primary signal if there is no object, which is useful for CT to apply the Beer Lambert law. The attenuation is ln(flatfield/primary) to get the line integral, i.e., the input of most CT reconstruction algorithms. To include the secondary signal (compton+rayleigh+fluorescence) in the attenuation, one can use the images saved by the actor to recompute the attenuation (for example using ITK in Python). The formula for the attenuation would be ln(flatfield / (primary+secondary)).

> 中文：可以分离康普顿、瑞利和荧光光子、次级（康普顿+瑞利+荧光）、初级或全部（次级+初级）。如果没有物体，平场可用于计算测量的主信号，这对于 CT 应用比尔朗伯定律很有用。衰减为 ln(平场/初级)，以获得线积分i.e.，这是大多数CT重建算法的输入。为了在衰减中包含辅助信号（康普顿+瑞利+荧光），可以使用actor保存的图像来重新计算衰减（例如在Python中使用ITK）。衰减的公式为 ln(平场/(初级+次级))。

- **attachTo** ⇒ Attaches the sensor to the given volume
- **saveEveryNEvents** ⇒ Save sensor every n Events.
- **saveEveryNSeconds** ⇒ Save sensor every n seconds.
- **addFilter** ⇒ Add a new filter
- **setDetector** ⇒ Set the name of the volume used for detector (must be a Box).
- **setDetectorResolution** ⇒ Set the resolution of the detector (2D).
- **geometryFilename** ⇒ Set the file name for the output RTK geometry filename corresponding to primary projections.
- **primaryFilename** ⇒ Set the file name for the primary x-rays (printf format with runId as a single parameter).
- **materialMuFilename** ⇒ Set the file name for the attenuation lookup table. Two paramaters: material index and energy.
- **attenuationFilename** ⇒ Set the file name for the attenuation image (printf format with runId as a single parameter).
- **responseDetectorFilename** ⇒ Input response detector curve.
- **flatFieldFilename** ⇒ Set the file name for the flat field image (printf format with runId as a single parameter).
- **comptonFilename** ⇒ Set the file name for the Compton image (printf format with runId as a single parameter).
- **rayleighFilename** ⇒ Set the file name for the Rayleigh image (printf format with runId as a single parameter).
- **fluorescenceFilename** ⇒ Set the file name for the fluorescence image (printf format with runId as a single parameter).
- **secondaryFilename** ⇒ Set the file name for the scatter image (printf format with runId as a single parameter).
- **enableSquaredSecondary** ⇒ Enable squared secondary computation
- **enableUncertaintySecondary** ⇒ Enable uncertainty secondary computation
- **totalFilename** ⇒ Set the file name for the total (primary + scatter) image (printf format with runId as a single parameter).
- **phaseSpaceFilename** ⇒ Set the file name for storing all interactions in a phase space file in root format.
- **setInputRTKGeometryFilename** ⇒ Set filename for using an RTK geometry file as input geometry.
- **noisePrimaryNumber** ⇒ Set a number of primary for noise estimate in a phase space file in root format.
- **energyResolvedBinSize** ⇒ Set energy bin size for having an energy resolved output. Default is 0, i.e., off.

中文：
- **attachTo** ⇒ 将传感器连接到给定的volume
- **saveEveryNEvents** ⇒ 每 n 个事件保存传感器。
- **saveEveryNSeconds** ⇒ 每 n 秒保存一次传感器。
- **添加过滤器** ⇒ 添加新的filter
- **setDetector** ⇒ 设置用于检测器的volume的名称（必须是一个Box）。
- **setDetectorResolution** ⇒ 设置探测器的分辨率 (2D)。
- **geometryFilename** ⇒ 设置与主投影对应的输出RTK几何文件名的文件名。
- **primaryFilename** ⇒ 设置主 X 射线的文件名（printf 格式，runId 作为单个参数）。
- **materialMuFilename** ⇒ 设置衰减查找表的文件名。两个参数：物质指数和能量。
- **attenuationFilename** ⇒ 设置衰减图像的文件名（printf 格式，runId 作为单个参数）。
- **responseDetectorFilename** ⇒ 输入响应检测器曲线。
- **flatFieldFilename** ⇒ 设置平场图像的文件名（printf 格式，runId 作为单个参数）。
- **comptonFilename** ⇒ 设置 Compton 映像的文件名（printf 格式，runId 作为单个参数）。
- **rayleighFilename** ⇒ 设置瑞利图像的文件名（printf 格式，runId 作为单个参数）。
- **荧光文件名** ⇒ 设置荧光图像的文件名（printf 格式，runId 作为单个参数）。
- **secondaryFilename** ⇒ 设置散点图像的文件名（printf 格式，runId 作为单个参数）。
- **enableSquaredSecondary** ⇒ 启用平方二次计算
- **enableUncertaintySecondary** ⇒ 启用不确定性二次计算
- **totalFilename** ⇒ 设置总（主+散点）图像的文件名（printf 格式，runId 作为单个参数）。
- **phaseSpaceFilename** ⇒ 设置用于以根格式存储相空间文件中所有交互的文件名。
- **setInputRTKGeometryFilename** ⇒ 设置使用RTK几何文件作为输入几何的文件名。
- **noisePrimaryNumber** ⇒ 在根格式的相空间文件中设置用于噪声估计的主数。
- **energyResolvedBinSize** ⇒ 设置能量箱大小以获得能量解析输出。默认值为 0，i.e.，关闭。

An example is available at example_CT/fixedForcedDetectionCT.

> 中文：example_CT/fixedForcedDetectionCT 提供了一个示例。

The GateHybridForcedDetectionActor works for:

> 中文：GateHybridForcedDetectionActor 适用于：

- One voxelized (CT) volume, the rest must be of the same material as the world → No volume between voxelized volume and detector.
- Point sources (plane distribution focused).
- A given detector description.
- With some additional geometric limitations.

中文：
- 一个体素化 (CT) volume，其余部分必须与世界材质相同 → 体素化volume和探测器之间没有volume。
- 点sources（聚焦平面分布）。
- 给定的探测器描述。
- 有一些额外的几何限制。

The FFD implementation in Gate is based on the Reconstruction Toolkit. The deterministic part, the ray casting, is multi-threaded. One can control the number of threads by setting the environment variable ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS. If it is not set, the default is to have a many threads as cores in the machine.

> 中文：Gate 中的FFD 实现基于重建工具包。确定性部分（光线投射）是多线程的。可以通过设置环境变量ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS来控制线程数量。如果不设置，默认是机器中有很多线程作为核心。

<a id="fixed-forced-detection-ct-with-fresnel-phase-contrast-固定强制检测ct与菲涅耳相衬"></a>
### Fixed Forced Detection CT with Fresnel phase contrast

**中文：固定强制检测CT与菲涅耳相衬**

Provided that you also compile Gate with GATE_USE_XRAYLIB ON (in addition to RTK), i.e., that you activate the dependency to the [xraylib](https://github.com/tschoonj/xraylib), you can also account for the change of phase in the x-ray wave in the computation of primary images with the following options:

> 中文：如果您还使用 GATE_USE_XRAYLIB ON（除了 RTK）、i.e. 来编译 Gate，激活对 [xraylib](https://github.com/tschoonj/xraylib) 的依赖，您还可以使用以下选项在计算主图像时考虑 X 射线波的相位变化：

- **materialDeltaFilename** ⇒ Set the output file name for the refractive index decrement lookup table. Two paramaters: material index and energy.
- **fresnelFilename** ⇒ Set the output file name for the Fresnel diffraction image (printf format with runId as a single parameter).

中文：
- **materialDeltaFilename** ⇒ 设置折射率减量查找表的输出文件名。两个参数：物质指数和能量。
- **fresnelFilename** ⇒ 设置菲涅尔衍射图像的输出文件名（printf 格式，runId 作为单个参数）。

The output in fresnelFilename is computed following equation (2) of [Weber et al, Journal of Microscopy, 2018](http://doi.org/10.1111/jmi.12606).

> 中文：fresnelFilename 中的输出按照 [Weber et al, Journal of Microscopy, 2018](http://doi.org/10.1111/jmi.12606) 的方程 (2) 计算。

An example is available at [GateContrib: Fresnel_FFD](https://github.com/OpenGATE/GateContrib/tree/master/imaging/CT/Fresnel_FFD).

> 中文：示例可参见 [GateContrib: Fresnel_FFD](https://github.com/OpenGATE/GateContrib/tree/master/imaging/CT/Fresnel_FFD)。

<a id="fixed-forced-detection-spect-固定强制检测spect"></a>
### Fixed Forced Detection SPECT

**中文：固定强制检测SPECT**

This actor is a *Variance Reduction Technique* for the simulation of SPECT.

> 中文：此actor是SPECT的simulation的*方差减少技术*。

The fixed forced detection technique (Colijn & Beekman 2004, Freud et al. 2005, Poludniowski et al. 2009) relies on the deterministic computation of the probability of the scattered photons to be aimed at each pixel of the detector. The image of scattered photons is obtained from the sum of these probabilities.

> 中文：固定强制检测技术（Colijn & Beekman 2004、Freud et al. 2005、Poludniowski et al. 2009）依赖于散射光子瞄准探测器每个像素的概率的确定性计算。散射光子的图像是从这些概率的总和中获得的。

The probability of each scattering point to contribute to the center of the j−th pixel is the product of two terms:

> 中文：每个散射点对第 j−th 像素的中心有贡献的概率是两项的乘积：

- the probability of the photon to be scattered in the direction of the pixel
- the probability of the scattered photon to reach the detector and to be detected

中文：
- 光子沿像素方向散射的概率
- 散射光子到达探测器并被探测到的概率

Inputs:

> 中文：输入：

    /gate/actor/addActor    FixedForcedDetectionActor        MyActor
    /gate/actor/MyActor/attachTo                             world
    /gate/actor/MyActor/setDetector                          DetectorPlane
    /gate/actor/MyActor/setDetectorResolution                128 128
    /gate/actor/MyActor/setSourceType                        isotropic
    /gate/actor/MyActor/generatePhotons                      true

or:

> 中文：或者：

    /gate/actor/MyActor/connectARF                            true

- **attachTo** ⇒ Attaches the sensor to the given volume
- **setDetector** ⇒ Set the name of the volume used for detector (must be a Box).
- **setDetectorResolution** ⇒ Set the resolution of the detector (2D).
- **generatePhotons** ⇒ Generates weighted photons outside of the volume directed at each pixel of the detector.
- **connectARF** ⇒ Connects the output of the FFD to ARF tables (see `angular_response_functions_to_speed-up_planar_or_spect_simulations-label`).

中文：
- **attachTo** ⇒ 将传感器连接到给定的volume
- **setDetector** ⇒ 设置用于检测器的volume的名称（必须是一个Box）。
- **setDetectorResolution** ⇒ 设置探测器的分辨率 (2D)。
- **generatePhotons** ⇒ 生成指向探测器每个像素的 volume 之外的加权光子。
- **connectARF** ⇒ 将FFD 的输出连接到ARF 表（参见`angular_response_functions_to_speed-up_planar_or_spect_simulations-label`）。

An example is available at [GateContrib: SPECT_FFD](https://github.com/OpenGATE/GateContrib/tree/master/imaging/SPECT_FFD)

> 中文：示例可参见 [GateContrib: SPECT_FFD](https://github.com/OpenGATE/GateContrib/tree/master/imaging/SPECT_FFD)

The GateHybridForcedDetectionActor works for:

> 中文：GateHybridForcedDetectionActor 适用于：

- One voxelized (CT) volume, the rest must be of the same material as the world → No volume between voxelized volume and detector.
- With some additional geometric limitations.

中文：
- 一个体素化 (CT) volume，其余部分必须与世界材质相同 → 体素化volume和探测器之间没有volume。
- 有一些额外的几何限制。

<a id="promptgammatleactor-promptgammatleactor"></a>
### PromptGammaTLEActor

**中文：PromptGammaTLEActor**

This actor is used to investigate prompt gamma production in proton therapy simulations. It provides a speedup factor of around 1000 compared to analog MC. vpgTLE is broken up into three parts. Stage 0 is required to be run once, and each vpgTLE simulation is then broken up into Stage 1 and Stage 2. For each stage, you can find and example in the *examples/vpgTLE* directory.

> 中文：该actor用于研究质子治疗模拟中的瞬发伽马产生。与模拟MC相比，它提供了大约1000的加速系数。 vpgTLE 分为三个部分。阶段 0 需要运行一次，然后每个 vpgTLE simulation 分为阶段 1 和阶段 2。对于每个阶段，您可以在 *examples/vpgTLE* 目录中找到示例。

To understand the background, physics and mathematics of this example, refer to *Accelerated Prompt Gamma estimation for clinical Proton Therapy simulations* by B.F.B. Huisman.

> 中文：要了解此示例的背景、物理和数学，请参阅B.F.B的*临床质子治疗模拟的加速瞬发伽马估计*。豪氏威马。

<a id="let-actor-letactor"></a>
### LET Actor

**中文：LETActor**

This actor calculates the dose or track averaged linear energy transfer in units of keV/um:

> 中文：此actor以 keV/um 为单位计算剂量或轨迹平均线性能量传输：

    /gate/actor/addActor    LETActor       MyActor
    /gate/actor/MyActor/save               output/myLETactor.mhd
    /gate/actor/MyActor/attachTo           phantom
    /gate/actor/MyActor/setResolution      1 1 100
    /gate/actor/MyActor/setType            DoseAveraged

Options: DoseAveraged (default) or TrackAveraged. The implementation is equivalent to "Method C" in 'Cortes-Giraldo and Carabe, 2014, A critical study on different Monte Carlo scoring method of dose-average-linear energy transfer maps.' The stopping power is retrieved from the Geant4 EMCalculator method "ComputeElectronicDEDX". Method "A" could be enabled by setting the type to "DoseAveragedEdep", but this method is not recommended as it is not benchmarked and suffers from interplay effects with the geometric boundaries (voxel boundaries), step limiter and production cut values.

> 中文：选项：DoseAveraged（默认）或TrackAveraged。该实现相当于“Cortes-Giraldo 和 Carabe，2014 年，对剂量平均线性能量转移图的不同蒙特卡罗评分方法的批判性研究”中的“方法 C”。阻止本领从Geant4EMCalculator方法“ComputeElectronicDEDX”中检索。可以通过将类型设置为“DoseAveragedEdep”来启用方法“A”，但不建议使用此方法，因为它没有进行基准测试，并且会受到与几何边界（体素边界）、步长限制器和生产削减值的相互作用影响。

Merging several independent LET simulations (e.g. from runs on several CPUs on a cluster) requires special care. Track/Fluence and Dose- averaged LET are calculated from the quotient of a sum of weighted LET values and normalized by the sum of step lenghts or energy deposition. Merging several simulations requires that the numerator and denominator are summed up individually and those sums are divided. Therefore, for splitting the simulation into sevaral sub-simulations (e.g. parallel computation) enable:

> 中文：合并多个独立的LET模拟（e.g.来自集群上多个CPUs的运行）需要特别小心。径迹/通量和平均剂量LET是根据加权LET值之和的商计算的，并通过步长或能量沉积的总和进行归一化。合并多个模拟需要将分子和分母分别相加，然后将这些和相除。因此，为了将simulation分割成几个子模拟（e.g.并行计算），启用：

    /gate/actor/MyActor/doParallelCalculation true

The default value is false. Enabling this option will produce 2 output images for each LET actor and run, a file labeled as '-numerator' and one labeled as '-denominator'. Building the quotient of these two images results in the averaged LET image. Note that the numerator and denominator images have to be summed up before the division. The denominator file equals the dose and fluence if DoseAveraged and TrackAveraged is enabled, respectively, after normalizing by the mass or volume.

> 中文：默认值为 false。启用此选项将为每个 LET actor 生成 2 个输出图像并运行，一个标记为“-分子”的文件和一个标记为“-分母”的文件。对这两个图像求商会得到平均的LET图像。请注意，分子和分母图像必须在除法之前求和。如果在按质量或volume标准化后分别启用DoseAveraged和TrackAveraged，则分母文件等于剂量和注量。

By default, the stopping power of the material at the PreStepPoint is used. Often a conversion to the LET (in particular water) is of interest. To convert the stopping power to another material than present in the volume use:

> 中文：默认情况下，使用 PreStepPoint 处材料的阻止本领。通常，转换为LET（特别是水）是令人感兴趣的。要将阻止能力转换为 volume 中存在的另一种材料，请使用：

    /gate/actor/MyActor/setOtherMaterial G4_WATER

It may be of interest to separate the LET into several regions. Using following commands  
/gate/actor/MyActor/setLETthresholdMin 10 keV/um /gate/actor/MyActor/setLETthresholdMax 100 keV/um

> 中文：将 LET 分成几个区域可能会很有趣。使用以下命令 /gate/actor/MyActor/setLETthresholdMin 10 keV/um /gate/actor/MyActor/setLETthresholdMax 100 keV/um

will only score particles having a LET between 10 and 100 keV/um. In this way the average LETd,t in that region can be extracted. Note, when enabling the doParallelCalculation option also the dose and fluence of particles of particles with a certain LET can be extracted.

> 中文：只会对 LET 介于 10 到 100 keV/um 之间的粒子进行评分。通过这种方式，可以提取该区域中的平均值LETd,t。请注意，启用 doParallelCalculation 选项时，还可以提取具有特定 LET 的粒子的剂量和注量。

ID and particle filters can be used:

> 中文：ID 和粒子 filters 可用于：

    /gate/actor/MyActor/addFilter                    particleFilter
    /gate/actor/MyActor/particleFilter/addParticle   proton

Other options in the LET Actor are to calculate the fluence averaged kinetic Energy enabled by changing the setType to "AverageKinEnergy". Radiochromic EBT3 films suffer from a LET dependent response in proton beam radiotherapy. One correction method has been proposed in Resch et al. 2019, the \$g\_{Q,Q0}\$ factors can be calculated setting the type to "gqq0EBT3linear" or "gqq0EBT3fourth", which enables the first or fourth order polynomial correction function, respectively.

> 中文：LETActor中的其他选项是通过将setType更改为“AverageKinEnergy”来计算启用的注量平均动能。放射变色EBT3薄膜在质子束放射治疗中会出现LET依赖性反应。 Resch 等人提出了一种校正方法。 2019年，可以通过将类型设置为“gqq0EBT3线性”或“gqq0EBT3fourth”来计算\$g\_{Q,Q0}\$因子，这分别启用一阶或四阶多项式校正功能。

<a id="tissue-equivalent-proportional-counter-actor-组织当量正比计数器actor"></a>
### Tissue Equivalent Proportional Counter Actor

**中文：组织当量正比计数器Actor**

The tissue-equivalent proportional counter (TEPC) is a detector dedicated to the measurement of the lineal energy transfer (LET) distribution in a volume at the micrometric scale.These physical data, depending on the beam quality and the location of the detector in the beam, is mainly used to calculate the biological dose for high LET radiation and to characterize the beam quality for radioprotection issues.

> 中文：组织等效正比计数器（TEPC）是一种探测器，专用于测量微米scale.These物理数据中volume中的线性能量转移（LET）分布，具体取决于光束质量和探测器在光束中的位置，主要用于计算高LET辐射的生物剂量，并表征辐射防护问题的光束质量。

A TEPC is very similar to a classical gas ionization chamber. The major difference relies in the sensible volume, which is spherical and filled with low pressure tissue -equivalent gas instead of air. These characteristics allow the TEPC to mimic the shape and composition of the tiny structures in a cell nucleus (about 1 μm of diameter).

> 中文：TEPC 与经典的气体电离室非常相似。主要区别在于敏感的volume，它是球形的，充满低压组织等效气体而不是空气。这些特性使得TEPC能够模仿细胞核中微小结构（直径约1微米）的形状和组成。

**Quick use**

> 中文：**快速使用**

The principle of the TEPCactor is the same as the EnergySpectrumActor, except that the frequency of lineal energy is stored instead of the deposited energy. In order to obtain the lineal energy, the deposited energy is divided by the mean chord of the TEPC volume ($`\overline{L}=\frac{2}{3}\pi\varnothing_{TEPC}`$). This imposes creating a sphere as geometry for the TEPC.

> 中文：TEPCactor的原理与EnergySpectrumActor相同，只是存储的是线性能量的频率而不是沉积的能量。为了获得线性能量，将沉积的能量除以TEPCvolume（$`\overline{L}=\frac{2}{3}\pi\varnothing_{TEPC}`$）的平均弦。这强制创建一个球体作为TEPC的几何体。

**Generic commands** – The following commands allow to create, attach and save the result in a ROOT file (and a .txt file, if necessary):

> 中文：**通用命令** – 以下命令允许在 ROOT 文件（以及 .txt 文件，如果需要）中创建、附加和保存结果：

    /gate/actor/addActor TEPCActor  myTEPC
    /gate/actor/myTEPC/attachTo     myDetector
    /gate/actor/myTEPC/saveAsText   true
    /gate/actor/myTEPC/save         output/myLETspectrum.root

**Pressure command** – The pressure of the tissue-equivalent gas (propane-based material) is used to tune the size of the water equivalent sphere represented by the TEPC detector. In the literature, the density of such materials is generally defined for standard pressure and temperature conditions. Although the user can directly create a low pressure and density gas material in the “data/myGateMaterial.db” file, the following command allows to modify in-line the pressure in the TEPC material if this one is defined for standard pressure and temperature conditions:

> 中文：**压力命令** – 组织等效气体（丙烷基材料）的压力用于调整由TEPC探测器表示的水等效球体的大小。在文献中，此类材料的密度通常是在标准压力和温度条件下定义的。尽管用户可以直接在“data/myGateMaterial.db”文件中创建低压和密度气体材料，但如果该材料是针对标准压力和温度条件定义的，则以下命令允许在线修改TEPC材料中的压力：

    /gate/actor/myTEPC/setPressure   0.044 bar

**Output commands** – This list of commands makes it possible to change the scale of the LET distribution in order to correctly fit with the expected results. As the lineal energy distribution generally extends on several orders of magnitude, the default option is the logarithmic scale:

> 中文：**输出命令** – 此命令列表可以更改 LET 分布的比例，以便正确地符合预期结果。由于线性能量分布通常会扩展几个数量级，因此默认选项是对数刻度：

    /gate/actor/myTEPC/setLogscale     true
    /gate/actor/myTEPC/setNumberOfBins 150
    /gate/actor/myTEPC/setEmin         0.01 keV
    /gate/actor/myTEPC/setNOrders      6

This could be replaced by a linear scale:

> 中文：这可以用线性比例代替：

    /gate/actor/myTEPC/setLogscale      false
    /gate/actor/myTEPC/setNumberOfBins  150
    /gate/actor/myTEPC/setEmin          0 keV
    /gate/actor/myTEPC/setEmax          100 keV

The last command allows to normalize the distribution by the number of incident particles:

> 中文：最后一个命令允许通过入射粒子的数量对分布进行归一化：

    /gate/actor/myTEPC/setNormByEvent   true

**Example**

> 中文：**例子**

An example of a TEPC actor use is provided in the example repository under [dosimetry/TEPCActor](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/TEPCActor) folder. In this example, a TEPC detector is placed at different positions in a water tank and irradiated with a 155 MeV mono-energetic proton beam. This setup was used to validate the results against the TEPC measurements published by Kase et al. 2013. In this comparison, our key point was the optimization of the particle cuts and step limiters. Indeed, the lineal energy distribution at the micrometric scale is highly sensible to these two parameters. The particle cuts must be low enough to simulate any significant contribution in the lineal energy distribution and the step limiters must bec correctly tuned in order to avoid boundary effects on geometry elements, while keeping the global simulation time as low as possible. More information regarding the geometry and the physical parameters that were tested to obtain the final macro files are available in the example repository ([TEPCactor.pdf](https://github.com/OpenGATE/GateContrib/blob/master/dosimetry/TEPCActor/TEPCactor.pdf)).

> 中文：[dosimetry/TEPCActor](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/TEPCActor) 文件夹下的示例存储库中提供了 TEPC actor 使用的示例。在此示例中，TEPC 探测器放置在水箱中的不同位置，并用 155MeV 单能质子束照射。该设置用于根据 Kase 等人发布的TEPC测量来验证结果。 2013。在这次比较中，我们的关键点是粒子切割和步长限制器的优化。事实上，微米尺度的线性能量分布对这两个参数非常敏感。粒子切割必须足够低，以模拟线性能量分布中的任何显着贡献，并且必须正确调整步长限制器，以避免对几何元素的边界影响，同时保持全局simulation时间尽可能低。有关为获得最终宏文件而进行测试的几何形状和物理参数的更多信息，请参见示例存储库 ([TEPCactor.pdf](https://github.com/OpenGATE/GateContrib/blob/master/dosimetry/TEPCActor/TEPCactor.pdf))。

<a id="phase-space-actor-相空间actor"></a>
### Phase Space Actor

**中文：相空间Actor**

Example:

> 中文：例子：

    /gate/actor/addActor PhaseSpaceActor         MyActor
    /gate/actor/MyActor/save                     MyOutputFile.IAEAphsp
    /gate/actor/MyActor/attachTo                 MyVolume
    /gate/actor/MyActor/enableProductionProcess  false
    /gate/actor/MyActor/enableDirection          false
    /gate/actor/MyActor/useVolumeFrame

This actor records information about particles entering the volume which the actor is attached to. They are two file types for the output: root file (.root) and IAEA file (.IAEAphsp and .IAEAheader). The name of the particle, the kinetic energy, the position along the three axes, the direction along the three axes, the weight are recorded. In a IAEA file, each particle is designated by an integer while the full name of the particle is recorded in the root file. Particles in IAEA files are limited to photons, electrons, positrons, neutrons and protons. The root file has two additional pieces of information: the name of the volume where the particle was produced and the name of the process which produced the particle. It is possible to enable or disable some information in the phase space file:

> 中文：该actor记录了进入volume（actor所附）的粒子的信息。输出有两种文件类型：根文件 (.root) 和 IAEA 文件（.IAEAphsp 和 .IAEAheader）。记录粒子的名称、动能、沿三个轴的位置、沿三个轴的方向、重量。在IAEA文件中，每个粒子由一个整数指定，而粒子的全名记录在根文件中。 IAEA 文件中的粒子仅限于光子、电子、正电子、中子和质子。根文件有两条附加信息：生成粒子的volume的名称和生成粒子的进程的名称。可以启用或禁用相空间文件中的某些信息：

    /gate/actor/MyActor/enableEkine              false
    /gate/actor/MyActor/enableXPosition          false
    /gate/actor/MyActor/enableYPosition          false
    /gate/actor/MyActor/enableZPosition          false
    /gate/actor/MyActor/enableXDirection         false
    /gate/actor/MyActor/enableYDirection         false
    /gate/actor/MyActor/enableZDirection         false
    /gate/actor/MyActor/enableProductionVolume   false 
    /gate/actor/MyActor/enableProductionProcess  false
    /gate/actor/MyActor/enableParticleName       false
    /gate/actor/MyActor/enableWeight             false
    /gate/actor/MyActor/enableTrackLength        true

By default the frame used for the position and the direction of the particle is the frame of the world. To use the frame of the volume which the actor is attached to, the following command should be used:

> 中文：默认情况下，用于粒子位置和方向的框架是世界框架。要使用 actor 所附加的 volume 的框架，应使用以下命令：

    /gate/actor/source/useVolumeFrame

By default, the phase space stores particles entering the volume. To store particles exiting the volume, the following command should be used:

> 中文：默认情况下，相空间存储进入volume的粒子。要存储退出volume的粒子，应使用以下命令：

    /gate/actor/MyActor/storeOutgoingParticles true

To store all secondary particles created in the volume, use the command:

> 中文：要存储在volume中创建的所有次级粒子，请使用以下命令：

    /gate/actor/MyActor/storeSecondaries true

Phase spaces built with all secondaries should not be used as source because some particles could be generated several times.

> 中文：用所有次级粒子构建的相空间不应用作source，因为某些粒子可能会生成多次。

**With ROOT files**, to avoid very big files, it is possible to restrict the maximum size of the phase space. If a phase space reachs the maximum size, the files is closed and a new file is created. The new file has the same name and a suffix is added. The suffix is the number of the file. For instance, instead of one file of 10 GB, user may prefer 10 files of 1 GB. The value of the maximum size is not exactly the size of the file (value is the size of the TTree):

> 中文：**对于ROOT文件**，为了避免文件过大，可以限制相空间的最大大小。如果相空间达到最大大小，则关闭文件并创建一个新文件。新文件具有相同的名称并添加了后缀。后缀是文件的编号。例如，用户可能更喜欢 10 个 1 GB 文件，而不是 10 个 GB 的一个文件。最大大小的值并不完全是文件的大小（值是TTree的大小）：

    /gate/actor/MyActor/setMaxFileSize [Value] [Unit (B, kB, MB, GB)]

**The source of the simulation could be a phase space.** Gate read two types of phase space: root files and IAEA phase spaces. Both can be created with Gate. However, Gate could read IAEA phase spaces created with others simulations:

> 中文：**simulation的source可以是相空间。**门读取两种类型的相空间：根文件和IAEA相空间。两者都可以用 Gate 创建。然而，Gate 可以读取用其他模拟创建的IAEA相空间：

    /gate/source/addSource  [Source name]  phaseSpace

User can add several phase space files. All files should have the same informations about particles. The files are chained:

> 中文：用户可以添加多个相空间文件。所有文件都应具有相同的粒子信息。文件被链接起来：

    /gate/source/[Source name]/addPhaseSpaceFile [File name 1]
    /gate/source/[Source name]/addPhaseSpaceFile [File name 2]

If particles in the phase space are defined in the world frame, user has to used the command:

> 中文：如果相空间中的粒子是在世界框架中定义的，则用户必须使用以下命令：

    /gate/source/[Source name]/setPhaseSpaceInWorldFrame

If the particle type is not defined in the phase space file, user have to give the particle name. It is supposed that all particles have the same name:

> 中文：如果相空间文件中未定义粒子类型，则用户必须给出粒子名称。假设所有粒子都具有相同的名称：

    /gate/source/[Source name]/setParticleType [Particle name]

If user have several phase space sources, each source have the same intensity. User can also choose to give at each source an intensity proportionnal to the number of particles in the files attach to the source:

> 中文：如果用户有多个相空间sources，则每个source具有相同的强度。用户还可以选择为每个source提供与附加到source的文件中的粒子数量成比例的强度：

    /gate/source/[Source name]/useNbOfParticleAsIntensity true

For each run, if the number of events is higher than the number of particles in file, each particle is used several times with the same initial conditions. However, it is possible to rotate the particle position and direction around the z axis of the volume (make sure your phase space files have a rotational symmetry). The regular rotation is a rotation with a fixed angle:

> 中文：对于每次运行，如果事件数高于文件中的粒子数，则每个粒子会在相同的初始条件下使用多次。但是，可以围绕 volume 的 z 轴旋转粒子位置和方向（确保相空间文件具有旋转对称性）。正则旋转是固定角度的旋转：

$`\alpha = \frac{ 2 \pi }{ N_{used} }`$

> 中文：$`\alpha = \frac{ 2 \pi }{ N_{used} }`$

where $`N_{used}`$ is the number of time the particle is used:

> 中文：其中 $`N_{used}`$ 是粒子使用的次数：

    /gate/source/[Source name]/useRegularSymmetry

The random rotation is a rotation with a random angle:

> 中文：随机旋转是具有随机角度的旋转：

    /gate/source/[Source name]/useRandomSymmetry

By default, all particles in a phase space are used. The particles in the the phase space can be preselected in function of their position in the $`(x , y)`$ plan. For instance, a particle with a origin far from the collimator aperture is not useful and should be ignored. Particles in a $`r`$ cm-radius circle are selected. The particles outside the circle are ignored:

> 中文：默认情况下，使用相空间中的所有粒子。相空间中的粒子可以根据它们在 $`(x , y)`$ 计划中的位置进行预选。例如，原点远离准直器孔径的粒子是没有用的，应该被忽略。选择 $`r`$ cm 半径圆内的粒子。圆外的粒子被忽略：

    /gate/source/[Source name]/setRmax [r] [unit]

<a id="thermal-actor-热actor"></a>
### Thermal Actor

**中文：热Actor**

This actor records the optical photon deposited energy (photons absorbed by the tissue/material) in the volume which the actor is attached to. It also performs the diffusion of the deposited energy. The output file format is a 3D matrix (voxelised image img/hdr). The Pennes bioheat model is used to describe the diffusion of hear in biological perfused tissues. The Pennes equation is solved analytically via Fourier transformations and convolution theorem. The solution of the diffusion equation is equivalent to convolving the initial conditions (3D energy map) with a Gaussian with a standard deviation $`\sigma = \sqrt{2t K_1}`$, with t the diffusion time, $`K_1`$ the tissue thermal diffusivity. The blood perfusion term appears in the solution via an exponential function:

> 中文：该actor记录了actor所附的volume中的光学光子沉积能量（组织/材料吸收的光子）。它还执行沉积能量的扩散。输出文件格式是 3D 矩阵（体素化图像 img/hdr）。 Pennes 生物热模型用于描述生物灌注组织中的热扩散。 Pennes 方程通过傅里叶变换和Volume积定理进行解析求解。扩散方程的解相当于将初始条件（3D 能量图）与标准差为 $`\sigma = \sqrt{2t K_1}`$ 的高斯函数进行Volume积，其中 t 为扩散时间，$`K_1`$ 为组织热扩散率。血液灌注项通过指数函数出现在溶液中：

    /gate/actor/addActor ThermalActor                 MyActor
    /gate/actor/MyActor/save                          3DMap.hdr
    /gate/actor/MyActor/attachTo                      phantom
    /gate/actor/MyActor/stepHitType                   random
    /gate/actor/MyActor/setPosition                   0. 0. 0. mm
    /gate/actor/MyActor/setVoxelSize                  0.5 0.5 0.5 mm

Tissue thermal property:

> 中文：组织热性能：

    /gate/actor/MyActor/setThermalDiffusivity         0.32 mm2/s

Density and heat capacity should just be in the same unit for both blood and tissue. In the following example, the density is in kg/mm3 and the heat capacity in mJ kg-1 C-1:

> 中文：对于血液和组织来说，密度和热容量应该采用相同的单位。在以下示例中，密度单位为 kg/mm3，热容量单位为 mJ kg-1 C-1：

    /gate/actor/MyActor/setBloodDensity               1.06E-6
    /gate/actor/MyActor/setBloodHeatCapacity          3.6E6
    /gate/actor/MyActor/setTissueDensity              1.04E-6
    /gate/actor/MyActor/setTissueHeatCapacity         3.65E6
    /gate/actor/MyActor/setBloodPerfusionRate         0.004

During light illumination of a tissue, the thermal heat produced by the optical photons deposited energy does not accumulate locally in the tissue; it diffuses in biological tissues during illumination. This dynamic effect has been taken into account in the GATE code. The n seconds light illumination simulation is sampled into p time frame 3D images by setting the simulation parameter setNumberOfTimeFrames to p. Each of the p sample images is diffused for a duration of \[1, 2, ..., p-1\] x n/p seconds. The final image illustrating the heat distribution in the tissues at the end of the illumination time is obtained by adding all diffused images to the last n/p seconds illumination image. This thermal energy (or heat) map will continue to diffuse after illumination by setting the parameter setDiffusionTime to the value of interest. At a certain point in time after the initial temperature boost induced by nanoparticles, the temperature of the tissues will go back to its initial value due to diffusion. This boundary condition is taken into account in a post processing-step of the GATE simulation:

> 中文：在光照射组织期间，由光学光子沉积能量产生的热量不会在组织中局部积聚；它在光照期间在生物组织中扩散。 GATE 代码中已考虑到这种动态效应。通过将simulation参数setNumberOfTimeFrames设置为p，将n秒光照明simulation采样为p个时间帧3D图像。每个 p 个样本图像的扩散持续时间为 \[1, 2, ..., p-1\] x n/p 秒。通过将所有漫射图像添加到最后 n/p 秒的照明图像中，获得说明照明时间结束时组织中的热量分布的最终图像。通过将参数 setDiffusionTime 设置为感兴趣的值，该热能（或热量）图将在照明后继续扩散。在纳米颗粒引起初始温度升高后的某个时间点，组织的温度将由于扩散而回到其初始值。在GATEsimulation的后处理步骤中考虑了该边界条件：

    /gate/actor/MyActor/setNumberOfTimeFrames         5
    /gate/actor/MyActor/setDiffusionTime              5 s

<a id="merged-volume-actor-合并volumeactor"></a>
### Merged Volume Actor

**中文：合并VolumeActor**

Since GATE V8.0, the user has to possibility to add a G4VSolid (or a analytical solid such as: box, cylinder, tessellated, sphere etc...) within a voxellized volume (defined by ImageRegularParametrisedVolume or ImageNestedParametrisedVolume).

> 中文：自 GATE V8.0 起，用户可以在体素化 volume（由 ImageRegularParametrisedVolume 或 ImageNestedParametrisedVolume 定义）内添加 G4VSolid（或分析实体，例如：长方体、圆柱体、棋盘格、球体等...）。

To be done, the user needs an actor and MUST declare the volumes in a specific order.

> 中文：为此，用户需要以特定顺序使用 actor 和 MUST 声明 volumes。

Here is a schematic procedure:

> 中文：这是一个示意性过程：

1)  Declaring a volume containing the voxellized phantom AND the volume(s) to merge with the voxellized phantom
2)  Declaring the voxellized phantom
3)  Declaring all the analytical solid to add within the voxellized phantom

> 中文：1) 声明包含体素化模型 AND 和 volume(s) 的 volume 与体素化模型合并 2) 声明体素化模型 3) 声明要添加到体素化模型中的所有分析实体

Here is a simple example:

> 中文：这是一个简单的例子：

    # THE CONTAINER VOLUME
    /gate/world/daughters/name GlobalVol
    /gate/world/daughters/insert box
    /gate/GlobalVol/geometry/setXLength 90. mm
    /gate/GlobalVol/geometry/setYLength 90. mm
    /gate/GlobalVol/geometry/setZLength 90. mm
    /gate/GlobalVol/placement/setTranslation 0.0 0.0 0.0 mm
    /gate/GlobalVol/placement/setRotationAxis 1 0 0
    /gate/GlobalVol/placement/setRotationAngle 0 deg
    /gate/GlobalVol/setMaterial Air
    /gate/GlobalVol/vis/setColor cyan
    /gate/GlobalVol/describe

    # THE VOXELLIZED PHANTOM
    /gate/GlobalVol/daughters/name PhantomTest
    /gate/GlobalVol/daughters/insert ImageRegularParametrisedVolume
    /gate/PhantomTest/geometry/setImage phantom_test_without_box.h33
    /gate/PhantomTest/geometry/setRangeToMaterialFile range.dat
    /gate/PhantomTest/placement/setTranslation 0. 0. 0. mm
    /gate/PhantomTest/placement/setRotationAxis 1 0 0
    /gate/PhantomTest/placement/setRotationAngle 0 deg
    /gate/PhantomTest/setSkipEqualMaterials 0 
    /gate/PhantomTest/describe 

    # 2 ANALYTICAL VOLUMES TO MERGE WITHIN VOXELLIZED PHANTOM
    # FIRST VOLUME
    /gate/GlobalVol/daughters/name BoxAir
    /gate/GlobalVol/daughters/insert box
    /gate/BoxAir/geometry/setXLength 10.0 mm/gate/BoxAir/geometry/setYLength 10.0 mm
    /gate/BoxAir/geometry/setZLength 10.0 mm
    /gate/BoxAir/placement/setTranslation -30.0 0.0 0.0 mm
    /gate/BoxAir/placement/setRotationAxis 1 0 0
    /gate/BoxAir/placement/setRotationAngle 0 deg
    /gate/BoxAir/setMaterial Air
    /gate/BoxAir/vis/setColor cyan
    /gate/BoxAir/describe
    # SECOND VOLUME
    /gate/GlobalVol/daughters/name BoxLung
    /gate/GlobalVol/daughters/insert box
    /gate/BoxLung/geometry/setXLength 10.0 mm
    /gate/BoxLung/geometry/setYLength 10.0 mm
    /gate/BoxLung/geometry/setZLength 10.0 mm
    /gate/BoxLung/placement/setTranslation -10.0 0.0 0.0 mm
    /gate/BoxLung/placement/setRotationAxis 1 0 0
    /gate/BoxLung/placement/setRotationAngle 0 deg
    /gate/BoxLung/setMaterial Lung
    /gate/BoxLung/vis/setColor red
    /gate/BoxLung/describe

The final step is to declare the actor. This actor MUST be the first actor declared in the GATE macro. This actor is like a navigator and its influence during the simulation is very important. Here is the declaration of the actor associated to the above example:

> 中文：最后一步是声明 actor。该actorMUST是GATE宏中声明的第一个actor。这个actor就像一个导航仪，它在simulation期间的影响力非常重要。以下是与上述示例相关的 actor 的声明：

    /gate/actor/addActor MergedVolumeActor mergedVol
    /gate/actor/mergedVol/attachTo GlobalVol
    /gate/actor/mergedVol/volumeToMerge BoxAir,BoxLung

For this actor, the order of the declared volume and the declared actor is very important. In the case of dosimetry, the user could add the dosimetry actor (after the MergedVolumeActor) to retrieve the energy deposit in the volume as follows:

> 中文：对于此actor，声明的volume和声明的actor的顺序非常重要。在剂量测定的情况下，用户可以添加剂量测定actor（在MergedVolumeActor之后）以检索volume中的能量沉积，如下所示：

    /gate/actor/addActor DoseActor doseMeasurement
    /gate/actor/doseMeasurement/attachTo GlobalVol
    /gate/actor/doseMeasurement/save output/merged_volume.mhd
    /gate/actor/doseMeasurement/stepHitType random
    /gate/actor/doseMeasurement/setPosition 0 0 0 mm
    /gate/actor/doseMeasurement/setVoxelSize 0.5 0.5 0.5 mm
    /gate/actor/doseMeasurement/setSize 90.5 90.5 90.5 mm
    /gate/actor/doseMeasurement/enableEdep true
    /gate/actor/doseMeasurement/enableUncertaintyEdep true
    /gate/actor/doseMeasurement/enableSquaredEdep true
    /gate/actor/doseMeasurement/enableDose false
    /gate/actor/doseMeasurement/enableUncertaintyDose false
    /gate/actor/doseMeasurement/enableSquaredDose false
    /gate/actor/doseMeasurement/enableNumberOfHits true

A complete example is provided here.

> 中文：这里提供了一个完整的例子。

<a id="proton-nuclear-information-actor-质子核信息actor"></a>
### Proton Nuclear Information Actor

**中文：质子核信息Actor**

This actor records information on proton nuclear interactions (number and type). The information can be stored in a phase space file, as illustrated in [imaging/ProtonRadiography](https://github.com/OpenGATE/GateContrib/tree/master/imaging/ProtonRadiography).

> 中文：该actor记录了质子核相互作用的信息（数量和类型）。该信息可以存储在相空间文件中，如 [imaging/ProtonRadiography](https://github.com/OpenGATE/GateContrib/tree/master/imaging/ProtonRadiography) 中所示。

<a id="mumapactor-mumapactor"></a>
### MuMapActor

**中文：MuMapActor**

In PET recon, it need MuMap to attenuation correction, people can use MuMapActor to get MuMap and sourceMap. Note: voxel Mu Uint(default) is cm-1:

> 中文：在PET侦察中，需要MuMap进行衰减校正，人们可以使用MuMapActor得到MuMap和源图。注：体素 Mu Uint（默认）为 cm-1：

    /gate/actor/addActor MuMapActor getMuMap
    /gate/actor/getMuMap/attachTo world
    /gate/actor/getMuMap/save myMapFileName.mhd
    /gate/actor/getMuMap/setPosition 0 0 0 mm
    /gate/actor/getMuMap/setVoxelSize 2 2 2 mm
    /gate/actor/getMuMap/setResolution 128 128 100
    /gate/actor/getMuMap/setEnergy 511 keV
    /gate/actor/getMuMap/setMuUnit 1 1/mm ##assign Mu uint

<a id="filters-filters"></a>
## Filters

**中文：Filters**

Filters are used to add selectrion criteria on actors. They are also used with reduction variance techniques. They are filters on particle type, particle ID, energy, direction....

> 中文：Filters 用于在actors 上添加选择标准。它们还与减少方差技术一起使用。它们是粒子类型filters、粒子ID、能量、方向......

All filters listed below can be inverted and generate exact opposite selection:

> 中文：下面列出的所有filters都可以反转并生成完全相反的选择：

    /gate/actor/[Actor Name]/[Filter Name]/invert

<a id="filter-on-particle-type-filter-关于粒子类型"></a>
### Filter on particle type

**中文：Filter 关于粒子类型**

With this filter it is possible to select particle with the name \[Particle Name\]:

> 中文：使用此 filter 可以选择名称为 \[Particle Name\] 的粒子：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticle      [Particle Name]

User can select various particles. It is also possible to select particles which has a parent with the name \[Particle Name\]:

> 中文：用户可以选择各种粒子。还可以选择父级名称为“\[粒子名称\]”的粒子：

    /gate/actor/[Actor Name]/addFilter                           particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParentParticle    [Particle Name]

For ions, user should use the Geant4 nomenclature (C12\[0.0\], c11\[0.0\]...). These names are different from those used for physics. To select all ions except alpha, deuton and triton, there is the key word 'GenericIon'.

> 中文：对于离子，用户应使用Geant4命名法（C12\[0.0\]、c11\[0.0\]...）。这些名称与物理学中使用的名称不同。要选择除 α、氘核和氚核之外的所有离子，请使用关键字“GenericIon”。

It is also possible to filter on the atomic number (Z) and the mass number (A):

> 中文：也可以对原子序数 (Z) 和质量数 (A) 进行 filter：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z
    /gate/actor/[Actor Name]/particleFilter/addParticleA      A

with A and Z being integer values.

> 中文：其中 A 和 Z 是整数值。

To address all particles with atomic number Z1 OR atomic number Z2, Z3 ...:

> 中文：要寻址原子序数为 Z1 OR 原子序数 Z2、Z3 ... 的所有粒子：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z1
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z2
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z3

Within atomic number the logical connection on multiple entries is OR, whereas the two types of particle filters, atomic and mass number filter, are connected with logical AND.

> 中文：在原子序数内，多个条目的逻辑连接是OR，而两种类型的粒子filters，原子数和质量数filter，与逻辑AND连接。

To filter on the PDG number of a particle:

> 中文：到粒子编号 PDG 上的 filter：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticlePDG      PDG

Hence, there are 3 possibilities to filter (for example) for protons:

> 中文：因此，对于质子来说，filter（例如）有 3 种可能性：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      1
    /gate/actor/[Actor Name]/particleFilter/addParticleA      1

or:

> 中文：或者：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticle      proton

or:

> 中文：或者：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticlePDG      2212

Example: To kill electrons and positrons in the volume MyVolume:

> 中文：示例：要杀死 volume MyVolume 中的电子和正电子：

    /gate/actor/addActor     KillActor                    MyActor
    /gate/actor/MyActor/save                              MyOutputFile.txt
    /gate/actor/MyActor/attachTo                          MyVolume
    /gate/actor/MyActor/addFilter                         particleFilter
    /gate/actor/MyActor/particleFilter/addParticle        e-
    /gate/actor/MyActor/particleFilter/addParticle        e+

<a id="filter-on-particle-id-粒子-filter-id"></a>
### Filter on particle ID

**中文：粒子 Filter ID**

In an event, each track has an unique ID. The incident particle has an ID equal to 1. This filter select particles with the ID \[Particle ID\] or particles which has a parent with the ID \[Particle ID\]. As for particle filter, user can select many IDs:

> 中文：在一场比赛中，每条赛道都有一个唯一的ID。入射粒子的 ID 等于 1。此 filter 选择具有 ID \[粒子 ID\] 的粒子或具有 ID \[粒子 ID\] 父级的粒子。对于粒子filter，用户可以选择多个IDs：

    /gate/actor/[Actor Name]/addFilter               IDFilter
    /gate/actor/[Actor Name]/IDFilter/selectID       [Particle ID]

    /gate/actor/[Actor Name]/addFilter                     IDFilter
    /gate/actor/[Actor Name]/IDFilter/selectParentID       [Particle ID]

Example: To kill all particle exept the incident particle in the volume MyVolume (all particles are the children of the incident particle exept the incident particle itself):

> 中文：示例：要杀死 volume MyVolume 中除入射粒子外的所有粒子（除入射粒子本身外，所有粒子都是入射粒子的子代）：

    /gate/actor/addActor    KillActor                   MyActor
    /gate/actor/MyActor/save                            MyOutputFile.txt
    /gate/actor/MyActor/attachTo                        MyVolume
    /gate/actor/MyActor/addFilter                       IDFilter
    /gate/actor/MyActor/IDFilter/selectParentID         1

You cannot combine ID and particleFilter.

> 中文：您不能将ID和粒子过滤器结合起来。

<a id="filter-on-volume-filter-于-volume"></a>
### Filter on volume

**中文：Filter 于 volume**

This actor is especially useful for reduction variance techniques or for selections on daughter volumes.

> 中文：此actor 对于减少方差技术或子volumes 的选择特别有用。

Example: To kill particles in volume A and B, children of the volume MyVolume:

> 中文：示例：要杀死 volume A 和 B 中的粒子（volume MyVolume 的子粒子）：

    /gate/actor/addActor   KillActor                         MyActor
    /gate/actor/MyActor/save                                 MyOutputFile.txt
    /gate/actor/MyActor/attachTo                             MyVolume
    /gate/actor/MyActor/addFilter                            volumeFilter
    /gate/actor/MyActor/volumeFilter/addVolume               A
    /gate/actor/MyActor/volumeFilter/addVolume               B

<a id="filter-on-energy-filter-关于能源"></a>
### Filter on energy

**中文：Filter 关于能源**

This filter allows to select particles with a kinetic energy above a threshold Emin and/or below a threshold Emax:

> 中文：此filter允许选择动能高于阈值 Emin 和/或低于阈值 Emax 的粒子：

    /gate/actor/[Actor Name]/addFilter              energyFilter
    /gate/actor/[Actor Name]/energyFilter/setEmin   [Value]  [Unit]
    /gate/actor/[Actor Name]/energyFilter/setEmax   [Value]  [Unit]

Example: To kill particles with an energy above 5 MeV:

> 中文：示例：要杀死能量高于 5 MeV 的粒子：

    /gate/actor/addActor   KillActor                     MyActor
    /gate/actor/MyActor/save                             MyOutputFile.txt
    /gate/actor/MyActor/attachTo                         MyVolume
    /gate/actor/MyActor/addFilter                        energyFilter
    /gate/actor/MyActor/energyFilter/setEmin             5 MeV

<a id="filter-on-direction-filter-方向"></a>
### Filter on direction

**中文：Filter 方向**

This filter is used to select particle with direction inside a cone centered on the reference axis. The angle between the axis and the edge of the cone is in degree. The axis is defined with the (x,y,z) directions:

> 中文：此filter 用于选择方向位于以参考轴为中心的圆锥体内的粒子。轴线与圆锥体边缘之间的角度以度为单位。轴由 (x,y,z) 方向定义：

    /gate/actor/[Actor Name]/addFilter                    angleFilter
    /gate/actor/[Actor Name]/angleFilter/setAngle         [Value]
    /gate/actor/[Actor Name]/angleFilter/setDirection     [x] [y] [z]

Example: To kill particles in a cone of 20 degrees around x axis:

> 中文：示例：要杀死绕 x 轴 20 度圆锥内的粒子：

    /gate/actor/addActor    KillActor                         MyActor
    /gate/actor/MyActor/save                                  MyOutputFile.txt
    /gate/actor/MyActor/attachTo                              MyVolume
    /gate/actor/MyActor/addFilter                             angleFilter
    /gate/actor/MyActor/angleFilter/setAngle                  20
    /gate/actor/MyActor/angleFilter/setDirection              1 0 0

<a id="filter-on-material-type-filter-关于材料类型"></a>
### Filter on material type

**中文：Filter 关于材料类型**

The attached volume of the actor may contains different materials. This filter is used to select particles hit different materials:

> 中文：actor 所附的volume 可能包含不同的材料。此filter用于选择撞击不同材质的粒子：

    /gate/actor/[Actor Name]/addFilter                    materialFilter
    /gate/actor/[Actor Name]/materialFilter/addMaterial   [Material Name]

Example: To kill particles in the volume MyVolume that hits Water:

> 中文：示例：要杀死 volume MyVolume 中撞击水的粒子：

    /gate/actor/addActor    KillActor                         MyActor
    /gate/actor/MyActor/save                                  MyOutputFile.txt
    /gate/actor/MyActor/attachTo                              MyVolume
    /gate/actor/MyActor/addFilter                             materialFilter
    /gate/actor/MyActor/materialFilter/addMaterial            Water

<!-- Source: how_to_run_gate.rst -->

<a id="how-to-run-gate-如何运行门"></a>
# How to run Gate

**中文：如何运行门**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="interactive-mode-交互模式"></a>
## Interactive mode

**中文：交互模式**

To start Gate in interactive mode, simply type:

> 中文：要以交互模式启动 Gate，只需键入：

    $ Gate

and the following output (or something similar) will appear on the screen:

> 中文：并且屏幕上将出现以下输出（或类似的内容）：

    1  [G4] *************************************************************
    2  [G4]  Geant4 version Name: geant4-10-03    (4-December-2015)
    3  [G4]                       Copyright : Geant4 Collaboration
    4  [G4]                       Reference : NIM A 506 (2003), 250-303
    5  [G4]                             WWW : http://cern.ch/geant4
    6  [G4] *************************************************************
    7  [G4] 
    8  [Core-0] Initialization of geometry
    9  [Core-0] Initialization of physics
    10 [Core-0] Initialization of actors
    11 [Core-0] 
    12 [Core-0] **********************************************************************
    13 [Core-0]  GATE version name: gate_v8.0                                        
    14 [Core-0]                     Copyright : OpenGATE Collaboration                
    15 [Core-0]                     Reference : Phys. Med. Biol. 49 (2004) 4543-4561  
    16 [Core-0]                     Reference : Phys. Med. Biol. 56 (2011) 881-901    
    17 [Core-0]                     WWW : http://www.opengatecollaboration.org        
    18 [Core-0] **********************************************************************
    19 [Core-0] 
    20 [Core-0] You are using Geant4 version 10.3.0
    21 Idle> 

This output will vary depending on your Gate installation, that is which version of Geant4 software was installed and how it was installed.

> 中文：此输出将根据您的 Gate 安装而有所不同，即安装的 Geant4 软件版本以及安装方式。

Line 2 indicates the version of the Geant4 software in your installation. Lines 8-10 are initialization messages from Geant4. Line 13 indicates the version of the Gate software you are using. Finally, and if everything went right, then Gate outputs the interpreter command prompt (line 21). This means Gate is ready to read commands entered by the user.

> 中文：第 2 行指示您安装的Geant4软件的版本。第 8-10 行是来自Geant4的初始化消息。第 13 行表示您正在使用的 Gate 软件的版本。最后，如果一切顺利，Gate 将输出解释器命令提示符（第 21 行）。这意味着 Gate 已准备好读取用户输入的命令。

If you are not yet familiar with Gate commands, you can get help by typing *ls*:

> 中文：如果您还不熟悉 Gate 命令，可以通过输入 *ls* 获得帮助：

    1    Idle> ls
    2    Command directory path : /
    3     Sub-directories :
    4       /control/   UI control commands.
    5       /units/   Available units.
    6         /process/   Process Table control commands.
    7         /gate/   GATE detector control.
    8         /particle/   Particle control commands.
    9         /geometry/   Geometry control commands.
    10        /tracking/   TrackingManager and SteppingManager control commands.
    11        /event/   EventManager control commands.
    12        /cuts/   Commands for G4VUserPhysicsList.
    13        /run/   Run control commands.
    14        /random/   Random number status control commands.
    15        /material/   Commands for materials
    16        /hits/   Sensitive detectors and Hits
    17        /vis/   Visualization commands.
    18        /digi/   DigitizerModule
    19        /gps/   ...Title not available...
    Commands : 

When the *Sub-directories* names end with a \\ (slash), it means you can go deeper in that sub-directory. For instance, let's say you want to find out more about how to run macros:

> 中文：当*子目录*名称以 \\（斜杠）结尾时，这意味着您可以深入该子目录。例如，假设您想了解有关如何运行宏的更多信息：

    1      Idle> ls /control
    2      Command directory path : /control/
    3
    4
    5      Guidance :
    6      UI control commands.
    7
    8       Sub-directories : 
    9         /control/cout/   Control cout/cerr for local thread.
    10        /control/matScan/   Material scanner commands.
    11      Commands : 
    12        macroPath * Set macro search pathwith colon-separated list.
    13        execute * Execute a macro file.
    14        loop * Execute a macro file more than once.
    15        foreach * Execute a macro file more than once.
    16        suppressAbortion * Suppress the program abortion caused by G4Exception.
    17        verbose * Applied command will also be shown on screen.
    18        saveHistory * Store command history to a file.
    19        stopSavingHistory * Stop saving history file.
    20        alias * Set an alias.
    21        unalias * Remove an alias.
    22        listAlias * List aliases.
    23        getEnv * Get a shell environment variable and define it as an alias.
    24        getVal * Get the current value of the UI command and define it as an alias.
    25        echo * Display the aliased value.
    26        shell * Execute a (Unix) SHELL command.
    27        manual * Display all of sub-directories and commands.
    28        createHTML * Generate HTML files for all of sub-directories and commands.
    29        maximumStoredHistory * Set maximum number of stored UI commands.
    30        if * Execute a macro file if the expression is true.
    31        doif * Execute a macro file if the expression is true.
    32        add * Define a new alias as the sum of two values.
    33        subtract * Define a new alias as the subtraction of two values.
    34        multiply * Define a new alias as the multiplification of two values.
    35        divide * Define a new alias as the division of two values.
    36        remainder * Define a new alias as the remainder of two values.

A *\** at the end of the *Sub-directories* names means that it is the last level for that subdirectory. In line 13, it is explained that the command **/control/execute** executes a macro file. This command basically reads the macro file and executes the lines as they appear in the file. Suppose, you have a file named *myScanner.mac* that contains all the necessary commands to run a particular simulation. Then type:

> 中文：*子目录* 名称末尾的 *\** 表示它是该子目录的最后一级。第13行解释了命令**/control/execute**执行宏文件。该命令基本上读取宏文件并执行文件中出现的行。假设您有一个名为 *myScanner.mac* 的文件，其中包含运行特定simulation 所需的所有命令。然后输入：

    1   Idle> /control/execute myScanner.mac

to run the macro file. The macro file *myScanner.mac* can contain additional **/control/execute** commands to run other macro files and so on. Gate will read and execute those files in the order in which they appear. Notice that **/control/execute** does not start a simulation (data acquisition), it simply reads the commands and executes them. The command that starts the actual simulation is **/gate/application/startDAQ**, which is usually the last command found in you macro files.

> 中文：运行宏文件。宏文件 *myScanner.mac* 可以包含额外的 **/control/execute** 命令来运行其他宏文件等。 Gate 将按照这些文件出现的顺序读取并执行它们。请注意，**/control/execute** 不会启动simulation（数据采集），它只是读取命令并执行它们。启动实际simulation的命令是**/gate/application/startDAQ**，这通常是在宏文件中找到的最后一个命令。

Depending on the level of verbosity that you have specified in your macro, you will see more or less messages about the simulation. If your simulation contains visualization commands, you will see an OpenGL window appear with a beautiful picture of your scanner.

> 中文：根据您在宏中指定的详细级别，您将看到更多或更少有关 simulation 的消息。如果您的simulation包含可视化命令，您将看到一个OpenGL窗口出现，其中包含扫描仪的漂亮图片。

At the end of your simulation, the command line interpreter prompt will appear again. To exit the interpreter, type:

> 中文：在simulation结束时，命令行解释器提示符将再次出现。要退出解释器，请输入：

    Idle> exit
    Graphics systems deleted.
    Visualization Manager deleting...

You can display the help typing this command:

> 中文：您可以输入以下命令来显示帮助：

    $ Gate -h

and the following output (or something similar) will appear on the screen:

> 中文：并且屏幕上将出现以下输出（或类似的内容）：

    [Core-0] Gate command line help
    [Core-0] Usage: Gate [OPTION]... MACRO_FILE
    [Core-0] 
    [Core-0] Mandatory arguments to long options are mandatory for short options too.
    [Core-0]   -h, --help             print the help
    [Core-0]   -v, --version          print the version
    [Core-0]   -a, --param            set alias. format is '[alias1,value1] [alias2,value2] ...'
    [Core-0]   --d                    use the DigiMode
    [Core-0]   --qt                   use the Qt visualization mode

<a id="running-gate-in-qt-mode-在-qt-模式下运行gate"></a>
## Running GATE in Qt mode

**中文：在 Qt 模式下运行GATE**

First you need to compile Geant4 with the variable 'GEANT4_USE_QT' setting to 'ON'. You can visualize the position of your system using the Qt mode.

> 中文：首先，您需要编译Geant4，并将变量“GEANT4_USE_QT”设置为“ON”。您可以使用 Qt 模式可视化系统的位置。

Then you need to type the following command to your console:

> 中文：然后您需要在控制台中输入以下命令：

    $ Gate --qt

A window will display:

> 中文：将显示一个窗口：

![Figure 1: Gate Qt](../figures/GateQt.png)

*Gate Qt*

> 中文：*门Qt*

Afterwards you can launch your macro GATE using the 'Session:' section and typing /control/execute benchPET.mac. You will be able to visualize your system in the viewer windows:

> 中文：之后，您可以使用“会话：”部分并键入 /control/execute benchPET.mac 来启动宏GATE。您将能够在查看器窗口中可视化您的系统：

![Figure 2: Gate Qt](../figures/GateQt2.png)

*Gate Qt*

> 中文：*门Qt*

In order to use Qt you have to write this line in your GATE macro:

> 中文：为了使用 Qt，您必须在 GATE 宏中写入以下行：

    /vis/open OGLSQt

IMPORTANT!!!: Qt visualization mode is a visualization after the simulation. In fact you could zoom, translate, etc... only at the end of the simulation.

> 中文：IMPORTANT!!!：Qt 可视化模式是simulation之后的可视化。事实上，您只能在simulation的末尾进行缩放、平移等操作。

WARNING!!!!: Be sure to run the initialization with **/gate/run/initialize** before to start the visualization with **/vis/open**

> 中文：WARNING!!!!!!：在使用 **/vis/open** 启动可视化之前，请务必使用 **/gate/run/initialize** 运行初始化

<a id="running-parameterized-macros-运行参数化宏"></a>
## Running parameterized macros

**中文：运行参数化宏**

It is very common for users to run several simulations that differ in only a few parameters. For instance, a user might have designed a small animal PET scanner and would like to estimate its performance for five different crystal materials and three energy windows. In that case, the user does not need to write a complete set of macros for each simulation scenario. Instead, he can write parameterized macros. The actual values of the parameters are specified on the command line when running Gate or they can be defined with the interpreter.

> 中文：用户运行多个仅少数参数不同的模拟是很常见的。例如，用户可能设计了一个小动物PET扫描仪，并希望评估其对于五种不同晶体材料和三个能量窗口的性能。在这种情况下，用户不需要为每个simulation场景编写完整的宏集。相反，他可以编写参数化宏。参数的实际值在运行 Gate 时在命令行上指定，或者可以使用解释器定义。

For instance, suppose we want to parameterize the lower and upper level energy discriminators and the length of coincidence window. Here is the corresponding macro command lines:

> 中文：例如，假设我们想要参数化下层和上层能量鉴别器以及重合窗口的长度。以下是相应的宏命令行：

    #       D I G I T I Z E R
    1    /gate/digitizer/Singles/insert adder
    2    /gate/digitizer/Singles/insert readout
    3    /gate/digitizer/Singles/readout/setDepth 1
    4    /gate/digitizer/Singles/insert blurring
    5    /gate/digitizer/Singles/blurring/setResolution 0.26
    6    /gate/digitizer/Singles/blurring/setEnergyOfReference 511. keV
    7    /gate/digitizer/Singles/insert thresholder
    8    /gate/digitizer/Singles/thresholder/setThreshold {lld} keV
    9    /gate/digitizer/Singles/insert upholder
    10   /gate/digitizer/Singles/upholder/setUphold {uld} keV
    #       C O I N C I D E N C E   S O R T E R
    11   /gate/digitizer/Coincidences/setWindow {CoincWindow} ns

Lines 8, 10, and 11 define aliases for the lower level discriminator, the upper level discriminator, and the length of the coincidence window, respectively.

> 中文：第 8、10 和 11 行分别定义了下层鉴别器、上层鉴别器和重合窗口长度的别名。

An alias is always specified between **{** and **}** (curled brackets) and it can consist of any set of characters.

> 中文：别名始终在 **{** 和 **}**（大括号）之间指定，并且可以由任意字符集组成。

To pass actual values to the macro file, you can run Gate, for instance, as follows:

> 中文：要将实际值传递给宏文件，您可以运行 Gate，例如，如下所示：

    $ Gate -a [CoincWindow,10][lld,350][uld,650]

It is worth emphasizing the following points about aliases:

> 中文：关于别名，值得强调以下几点：

- The order of the aliases at the command line does not matter.
- Aliases are case sensitive, so **\[lld,350\]** is not the same as **\[LLD,350\]**.
- All aliases in your macro file(s) must be defined when you run Gate. If some are undefined the simulation will fail.

中文：
- 命令行中别名的顺序并不重要。
- 别名区分大小写，因此 **\[lld,350\]** 与 **\[LLD,350\]** 不同。
- 运行 Gate 时，必须定义宏文件中的所有别名。如果某些未定义，simulation 将失败。

<a id="how-to-launch-digigate-如何启动-digigate"></a>
## How to launch *DigiGate*

**中文：如何启动 *DigiGate***

GATE offers an operating mode dedicated to digitizer optimization, known as *DigiGate* (see `digitizer_and_readout_parameters-label`). *DigiGate* works by re-reading a previously generated ROOT hit-file.

> 中文：GATE 提供了一种专用于数字化仪优化的操作模式，称为 *DigiGate*（参见`digitizer_and_readout_parameters-label`）。 *DigiGate* 通过重新读取先前生成的ROOT命中文件来工作。

The use of **DigiGate** consists of two steps.

> 中文：**DigiGate** 的使用包含两个步骤。

- In the first step, the simulation runs according to **MacroTest.mac**. This macro file should save the **Hits** data in the root output file with the name **gate.root** (which is the default name).

- In the second step, the digitizer modifications are made in **MacroTest.mac** (like a new module for the energy resolution, or a different dead-time...), and then the analysis is repeated by using the **gate.root** file as an input file for the program **DigiGate**. This is achieved by launching **Gate** with a '-d' option:

中文：
- 第一步，simulation按照**MacroTest.mac**运行。此宏文件应将 **Hits** 数据保存在根输出文件中，名称为 **gate.root**（这是默认名称）。

- 在第二步中，在 **MacroTest.mac** 中进行数字化仪修改（例如用于能量分辨率的新模块，或不同的死区时间...），然后使用 **gate.root** 文件作为程序 **DigiGate** 的输入文件来重复分析。这是通过使用“-d”选项启动 **Gate** 来实现的：

      Gate < MacroTest.mac

-\> a root output file is produced with *Hits* information.

> 中文：-\> 使用 *Hits* 信息生成根输出文件。

-\> the digitizer of MacroTest.mac is changed along with the name of the root output file:

> 中文：-\> MacroTest.mac 的数字化仪与根输出文件的名称一起更改：

    Gate --d < MacroTest.mac 

-\> a new root output file is produced which incorporates the changes due to a different digitizer without having to repeat the particle generation and its propagation. user can use the following GATE command to read the hit file replaced the name **gate.root**:

> 中文：-\> 生成一个新的根输出文件，其中包含由于不同数字化仪而产生的更改，而无需重复粒子生成及其传播。用户可以使用以下GATE命令来读取替换名称**gate.root**的命中文件：

    /gate/hitreader/setFileName FileName

<a id="how-to-separate-the-phantom-and-detector-tracking-phase-space-approach-如何分离体模和探测器跟踪-相空间方法"></a>
## How to separate the phantom and detector tracking - Phase space approach

**中文：如何分离体模和探测器跟踪 - 相空间方法**

To speed-up the simulation, it is possible to split and separate the particle tracking. This is a phase space approach with the possibility to store the phantom tracking particle history in a root file and to use it as an input file for the detector tracking.

> 中文：为了加速simulation，可以分割和分离粒子跟踪。这是一种相空间方法，可以将模型跟踪粒子历史记录存储在根文件中并将其用作探测器跟踪的输入文件。

<a id="using-gate-in-the-tracker-mode-phantom-tracking-在跟踪器模式下使用-gate-幻象跟踪"></a>
### Using Gate in the tracker mode: phantom tracking

**中文：在跟踪器模式下使用 Gate：幻象跟踪**

Basically, as illustrated in the folder example_TrackerDetector, 3 major command lines are available to use the phantom tracker mode:

> 中文：基本上，如文件夹example_TrackerDetector所示，可以使用 3 个主要命令行来使用幻像跟踪器模式：

    # Selection of the tracking mode
    #
    /gate/stepping/SetMode Tracker
    #
    # Setting of the policy regarding the tracker mode
    #
    /gate/stepping/SetPolicy Option1
    /gate/stepping/SetPolicy Option2

The **Option1** variable can be chosen from the following list:

> 中文：**Option1** 变量可以从以下列表中选择：

- StopOnPhantomBoundary (Default): the particles are tracked until the last hit before the phantom boundary ;
- StopAfterPhantomBoundary: the particles are traked until the first hit after phantom boundary ;
- KillTrackAndSecondaries: StopOnPhantomBoundary + no secondary production.

中文：
- StopOnPhantomBoundary（默认）：跟踪粒子直到幻影边界之前的最后一次命中；
- StopAfterPhantomBoundary：跟踪粒子直到幻影边界后第一次命中；
- KillTrackAndSecondaries: StopOnPhantomBoundary + 无二次生产。

The **Option2** variable may be chosen from:

> 中文：**Option2** 变量可以选自：

- KeepAll (Default): all particles (primary and secondary) are stored
- KeepOnlyPrimaries: only source particles are stored
- KeepOnlyPhotons: only photons are stored
- KeepOnlyElectrons: only electrons are stored

中文：
- KeepAll（默认）：存储所有粒子（初级和次级）
- KeepOnlyPrimaries：仅存储source粒子
- KeepOnlyPhotons：仅存储光子
- KeepOnlyElectrons：仅存储电子

Two additional command line options are also available:

> 中文：还提供两个附加命令行选项：

    /gate/stepping/SetEnergyThreshold aThreshold keV

WIth this option, only particles reaching the phantom boundary with an energy greater than a threshold in energy of **aThreshold** (expressed in keV) will be stored:

> 中文：WIth此选项，只有到达幻影边界且能量大于**aThreshold**（以keV表示）能量阈值的粒子才会被存储：

    /gate/stepping/SetTextOutput status

with a status flag set as On or Off. This command will print *Tracks* information in the PostStepInfo.txt file.

> 中文：状态标志设置为“开”或“关”。此命令将打印 PostStepInfo.txt 文件中的 *Tracks* 信息。

Finally the tracker mode acquisition will generate N root files named OutPutRoot_TrackerData_number.root. The base output name, which is OutPutRoot in the case of this example, is chosen by the user with the usual output command line to set the file name:

> 中文：最后跟踪器模式采集将生成N个名为OutPutRoot_TrackerData_number.root的根文件。基本输出名称（在本示例中为 OutPutRoot）由用户使用通常的输出命令行来选择以设置文件名：

    /gate/output/root/setFileName OutPutRoot

<a id="using-gate-in-the-detector-mode-detector-tracking-在探测器模式下使用-gate-探测器跟踪"></a>
### Using Gate in the detector mode: detector tracking

**中文：在探测器模式下使用 Gate：探测器跟踪**

During the tracker mode acquisition, N files are generated with the following name architecture:

> 中文：在跟踪器模式采集期间，会生成具有以下名称架构的 N 个文件：

- OutPutRoot_TrackerData.root
- OutPutRoot_TrackerData_1.root
- OutPutRoot_TrackerData_2.root
- ...
- [OutPutRoot_TrackerData]()(N-1).root

中文：
- OutPutRoot_TrackerData.root
- OutPutRoot_TrackerData_1.root
- OutPutRoot_TrackerData_2.root
- ...
- [OutPutRoot_TrackerData]()(N-1).root

To use the Detector Mode, the user must select the mode and specify that N TrackerData files were generated during the tracker mode. All this can be done using the 2 following command lines:

> 中文：要使用检测器模式，用户必须选择模式并指定在跟踪器模式期间生成 N TrackerData 文件。所有这些都可以使用以下 2 个命令行来完成：

    /gate/stepping/SetMode Detector
    /gate/stepping/SetNumberOfTrackerDataFiles N

<a id="new-commands-in-detector-mode-探测器模式下的新命令"></a>
### New commands in detector mode

**中文：探测器模式下的新命令**

In Detector Mode, we need to tell GATE that N TrackerData files were generated during tracker mode and we should use these command lines:

> 中文：在检测器模式下，我们需要告诉GATEN个TrackerData文件是在跟踪器模式下生成的，我们应该使用这些命令行：

    /gate/stepping/SetMode Detector
    /gate/stepping/SetNumberOfTrackerDataFiles N

<a id="batch-mode-批处理模式"></a>
## Batch mode

**中文：批处理模式**

It is possible to run a Gate simulation in *batch* mode, i.e. without the need to enter the interpreter and run the **/control/execute** and **exit** commands each time.

> 中文：可以在*批处理*模式下运行门simulation，i.e。无需每次都进入解释器并运行 **/control/execute** 和 **exit** 命令。

If you want to run simulations in *batch* mode, you can do so by typing the alias values or (--qt parameter) before the file name of the macro you want to run. For example:

> 中文：如果要在*批*模式下运行模拟，可以通过在要运行的宏的文件名之前键入别名值或（--qt 参数）来实现。例如：

    $ Gate -a [CoincWindow,10][lld,350][uld,650] myScanner.mac

Or:

> 中文：或者：

    $ Gate --qt myScanner.mac

In order to return to command prompt, the last line in **myScanner.mac** file must be:

> 中文：为了返回命令提示符，**myScanner.mac** 文件中的最后一行必须是：

    exit

This is very important, especially when you are running a series of simulations in sequence. If Gate does not find the exit command, it will return to the user interface prompt and the rest of the simulations will not run.

> 中文：这非常重要，尤其是当您按顺序运行一系列模拟时。如果 Gate 没有找到退出命令，它将返回到用户界面提示符，并且其余的模拟将不会运行。

It is recommended to redirect the terminal output of the simulation (listing of physics processes, sources, run time, etc.) by writing it to a text file instead of printing it in the terminal. This allows one to store the terminal output of each simulation for later viewing. For example:

> 中文：建议通过将simulation（物理过程列表、sources、运行时等）的终端输出写入文本文件而不是在终端中打印来重定向。这允许存储每个simulation的终端输出以供以后查看。例如：

    $ Gate -a [CoincWindow,10][lld,350][uld,650] myScanner.mac > terminal_output.txt

The above command creates a file named terminal_output.txt and does not print to the terminal window.

> 中文：上述命令创建一个名为terminal_output.txt的文件，并且不会打印到终端窗口。

When running multiple simulations simultaneously from the command line in batch mode, it is often desirable to have the process run in the background. This can be accomplished by inserting an ampersand "&" symbol at the end of the command. For example:

> 中文：当以批处理模式从命令行同时运行多个模拟时，通常需要让进程在后台运行。这可以通过在命令末尾插入与号“&”来实现。例如：

    $ Gate -a [CoincWindow,10][lld,350][uld,650] myScanner.mac > terminal_output.txt &

It is recommended (although not compulsory) to avoid running visualization commands in batch mode.

> 中文：建议（尽管不是强制）避免在批处理模式下运行可视化命令。

<!-- Source: visualization.rst -->

<a id="visualization-可视化"></a>
# Visualization

**中文：可视化**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="introduction-介绍-3"></a>
## Introduction

**中文：介绍**

The visualization options in GATE provide the same functionalities as provided in GEANT4. Most options in GEANT4 to visualize detector geometry, particle trajectories, tracking steps, etc. are also available in GATE. The graphics systems that can be selected in GATE are: DAWNFILE, VRMLFILE (versions 1 and 2) and OpenGL in stored and immediate mode, with OpenGL required as an external library. Most of the libraries are freely available.

> 中文：GATE中的可视化选项提供与GEANT4中提供的相同的功能。 GEANT4 中用于可视化探测器几何结构、粒子轨迹、跟踪步骤等的大多数选项也可在 GATE 中使用。 GATE 中可以选择的图形系统有：存储和立即模式下的DAWNFILE、VRMLFILE（版本 1 和 2）和 OpenGL，需要 OpenGL 作为外部库。大多数图书馆都是免费提供的。

<a id="important-hints-重要提示"></a>
## Important Hints

**中文：重要提示**

When loading digital images using OpenGL, the OpenGL Immediate-X viewer is recommended instead of the frequently used Stored-X viewer.

> 中文：使用 OpenGL 加载数字图像时，建议使用 OpenGL Immediate-X 查看器，而不是常用的 Stored-X 查看器。

Using DAWN and VRMLVIEW, complicated geometries, like a huge number of crystals in a cylindrical PET system, may take very long to get rendered. To decrease the file size and to speed up the visualization, the following option may be used:

> 中文：使用DAWN和VRMLVIEW，复杂的几何形状，例如圆柱形PET系统中的大量晶体，可能需要很长时间才能渲染。要减小文件大小并加快可视化速度，可以使用以下选项：

    /gate/crystal/vis/setVisible 0 

Using that option, the individual crystals are not rendered but they are shown as a wireframe instead.

> 中文：使用该选项，单个晶体不会被渲染，而是显示为线框。

Another important point is since geant4 version 11, you need to be sure to initialize the simulation with **/gate/run/initialize** before the creation of the visualization with **/vis/open**

> 中文：另一个重要的一点是，从 geant4 版本 11 开始，您需要确保在使用 **/vis/open** 创建可视化之前使用 **/gate/run/initialize** 初始化 simulation

<a id="command-lines-命令行"></a>
## Command Lines

**中文：命令行**

Basic commands provided by the GEANT4-package can be used to set basic vizualisation options, as shown below.

> 中文：GEANT4-包提供的基本命令可用于设置基本可视化选项，如下所示。

<a id="visualization-with-opengl-opengl-可视化"></a>
### Visualization with OpenGL

**中文：OpenGL 可视化**

The best method is to let Geant4 choose the best OpenGL mode with **/vis/open OGL** and not force a mode which can be present or not on user system.

> 中文：最好的方法是让Geant4使用**/vis/open OGL**选择最佳的OpenGL模式，而不是强制选择用户系统上可以存在或不存在的模式。

- All OpenGL commands are available here:

中文：
- 所有OpenGL命令均可在此处获得：

<http://geant4.slac.stanford.edu/Presentations/vis/G4OpenGLTutorial/G4OpenGLTutorial.html>

> 中文：<http://geant4.slac.stanford.edu/Presentations/vis/G4OpenGLTutorial/G4OpenGLTutorial.html>

For example, if you wish to change the center of your simulation in order to zoom to a specific part of it, you can use the pan command and zoom in:

> 中文：例如，如果您希望更改 simulation 的中心以缩放到其特定部分，您可以使用平移命令并放大：

    /vis/viewer/panTo -5 -1
    /vis/viewer/zoom 4.

    # V I E W E R #
    /vis/open OGL
    # define the zoom factor
    /vis/viewer/zoom 1.5
    # Set the viewing angle
    /vis/viewer/set/viewpointThetaPhi 5 60
    # Set the drawing style 
    /vis/viewer/set/style surface
    # Tell the viewer to draw the volumes 
    /vis/drawVolume
    # The trajectories for each run should be drawn together 
    # don't store trajectories = 0; store trajectories = 1 
    /tracking/storeTrajectory 1
    # Requests viewer to refresh hits, tracks, etc., at end of event. 
    # Or to accumulate drawings. Detector remains or is redrawn. 
    /vis/scene/endOfEventAction accumulate 

![Figure 1: Vis open ogl](../figures/Vis_open_ogl.png)

*OGL*

> 中文：*OGL*

The following commands implement additional options relevant within GATE:

> 中文：以下命令实现 GATE 中相关的附加选项：

    # draw object in WireFrame Mode
    /gate/block/vis/forceWireframe 

or:

> 中文：或者：

    # draw object to appear as a solid 
    /gate/block/vis/forceSolid

    # define object color
    /gate/block/vis/setColor blue 

Instead of block as in the example here, objects like crystal, source, scanner can be assigned specific vizualization properties.

> 中文：与此处示例中的块不同，水晶、source、扫描仪等对象可以分配特定的可视化属性。

The "autoUpdate" capability has been removed since version 6.0.0 and manual geometry update has to be used instead. This can be done using the following command at any moment in the GATE command prompt environment:

> 中文：自 6.0.0 版本以来，“自动更新”功能已被删除，必须使用手动几何更新。这可以随时在GATE命令提示符环境中使用以下命令来完成：

    /gate/geometry/rebuild

Otherwise the complete geometry building is done when /gate/run/initialize command is given.

> 中文：否则，当给出 /gate/run/initialize 命令时，完整的几何构建就会完成。

<a id="visualization-of-images-图像可视化"></a>
## Visualization of Images

**中文：图像可视化**

Since 7.0, GATE can show images with OpenGL but only in Immediate mode and the volume of the image must be in WireFrame mode. This functionality works with X11 and Qt.

> 中文：从 7.0 开始，GATE 可以显示带有 OpenGL 的图像，但仅限于立即模式，并且图像的 volume 必须处于 WireFrame 模式下。此功能适用于 X11 和 Qt。

<a id="immediate-mode-立即模式"></a>
## Immediate mode

**中文：立即模式**

Command:

> 中文：命令：

    /vis/open OGLI

![Figure 2: Opengl immediate](../figures/Opengl_immediate.jpg)

*OpenGL Immediate mode*

> 中文：*OpenGL立即模式*

<a id="stored-mode-存储模式"></a>
## Stored mode

**中文：存储模式**

Command:

> 中文：命令：

    /vis/open OGLS

![Figure 3: Opengl stored](../figures/Opengl_stored.jpg)

*OpenGL Stored mode*

> 中文：*OpenGL存储模式*

<a id="visualization-with-dawn-dawn-可视化"></a>
### Visualization with DAWN

**中文：DAWN 可视化**

Instead of real-time visualization based on OpenGL, storing images in a file (mostly eps) for further processing might be useful. DAWN offers such options.

> 中文：与基于 OpenGL 的实时可视化不同，将图像存储在文件（主要是 eps）中以供进一步处理可能会很有用。 DAWN提供了这样的选项。

The package can be downloaded from the Internet and installed following the instruction given at <http://geant4.kek.jp/~tanaka/src/dawn_3_85e.taz>

> 中文：该软件包可以从 Internet 下载并按照 <http://geant4.kek.jp/~tanaka/src/dawn_3_85e.taz> 中给出的说明进行安装

To use DAWN and DAWNFILE in your macro, a specific open command should be used, in replacement of the opening of OpenGL:

> 中文：要在宏中使用DAWN和DAWNFILE，应使用特定的打开命令来代替OpenGL的打开：

    /vis/open DAWNFILE
    /vis/viewer/reset
    /vis/viewer/set/viewpointThetaPhi 30 0
    /vis/viewer/zoom 1.5
    /vis/drawVolume
    /tracking/storeTrajectory 1
    /vis/scene/endOfEventAction accumulate
    /vis/viewer/update /vis/viewer/refresh 

Specific environment variables have to be set in your shell script to have access to DAWN inside GATE. For instance, in a C-shell:

> 中文：必须在 shell 脚本中设置特定的环境变量才能访问 GATE 中的 DAWN。例如，在 C-shell 中：

    if ( Xn == Xy ) then
    setenv G4VIS_BUILD_DAWN_DRIVER 1 
    echo "On this machine the G4VIS_BUILD_DAWN_DRIVER= G4VIS_BUILD_DAWN_DRIVER"
    endif 

and also:

> 中文：还有：

    if ( Xn == Xy ) then
    setenv G4VIS_USE_DAWN 1$
    echo "On this machine the G4VIS_USE_DAWN= G4VIS_USE_DAWN"
    endif

<a id="visualization-with-vrml-vrml-可视化"></a>
### Visualization with VRML

**中文：VRML 可视化**

Sometimes, it may be helpful to check a geometry setup by interactively manipulating the visualized scene. These features are offered by the option VRML2FILE in connection with an appropriate viewer like vrmlview. Such a viewer can be freely downloaded from: <http://www.sim.no/products/VRMLview/>

> 中文：有时，通过交互操作可视化场景来检查几何设置可能会有所帮助。这些功能由选项 VRML2FILE 与适当的查看器（如 vrmlview）结合提供。此类查看器可以从以下位置免费下载：<http://www.sim.no/products/VRMLview/>

A specific environment variable has to be set first:

> 中文：必须首先设置一个特定的环境变量：

    setenv G4VRMLFILE_VIEWER vrmlview 

For using this option in Gate, the following line has to be added to the macro instead of the corresponding OpenGL opening:

> 中文：要在 Gate 中使用此选项，必须将以下行添加到宏中，而不是相应的 OpenGL 开头：

    /vis/open VRML2FILE 

Again, the environment variables have to be properly set (here C-schell example):

> 中文：同样，必须正确设置环境变量（此处为 C-schell 示例）：

    if [ Xn = Xy ] ;
    then G4VIS_BUILD_VRML_DRIVER=1 
    export G4VIS_BUILD_VRML_DRIVER
    echo "On this machine the G4VIS_BUILD_VRML_DRIVER=$G4VIS_BUILD_VRML_DRIVER"
    fi

    if [ Xn = Xy ] ;
    then G4VIS_USE_VRML=1
    export G4VIS_USE_VRML
    echo "On this machine the G4VIS_USE_VRML=$G4VIS_USE_VRML"
    fi

During processing in GATE, a file is written with the extension wrl.

> 中文：在GATE的处理过程中，会写入一个扩展名为wrl的文件。

<a id="axes-轴-2"></a>
### Axes

**中文：轴**

Any position in the *world* is defined with respect to a three-axis system: X, Y and Z. These three axes can be seen in the display window using:

> 中文：*世界*中的任何位置都是相对于三轴系统定义的：X、Y 和 Z。可以使用以下命令在显示窗口中看到这三个轴：

    /vis/scene/add/axes

<!-- Source: imaging_applications.rst -->

<a id="imaging-application-影像应用"></a>
# Imaging application

**中文：影像应用**

[list of examples](https://github.com/OpenGATE/GateContrib/tree/master/imaging)

> 中文：[示例列表](https://github.com/OpenGATE/GateContrib/tree/master/imaging)

<!-- Source: defining_a_system_scanner_ct_pet_spect_optical.rst -->

<a id="defining-a-system-定义一个系统"></a>
# Defining a system

**中文：定义一个系统**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="definition-定义-2"></a>
## Definition

**中文：定义**

A System is a key-concept of GATE. It provides a *template* of a predefined geometry to simulate a scanner. A system can be used to model several scanners sharing the same general geometrical characteristics. It can be considered as sort of a template described by key components organized in a certain way, what is called a *tree level structure*, each component having its own specific role or ordering.

> 中文：系统是GATE的关键概念。它提供了预定义几何形状的“模板”来模拟扫描仪。一个系统可用于对具有相同一般几何特征的多个扫描仪进行建模。它可以被视为一种由以某种方式组织的关键组件描述的模板，即所谓的“树级结构”，每个组件都有自己的特定角色或顺序。

For instance, in the cylindricalPET scanner system, the geometrical *volumes* containing crystals are grouped in matrices, themselves assembled in submodules and modules. At the top level of this structure, the sectors composed of modules are *repeated* on a cylindrical surface to build up the whole device. Thus, a family of PET scanners obeying this structure can be described using this system, illustrated in `5sector`, composed of volumes called *rsectors*, *modules*, *submodules*, *crystal* and finaly (crystal) *layer*.

> 中文：例如，在圆柱形PET扫描仪系统中，包含晶体的几何*volumes*被分组在矩阵中，它们本身组装在子模块和模块中。在该结构的顶层，由模块组成的扇区在圆柱形表面上“重复”以构建整个设备。因此，可以使用该系统来描述遵循此结构的一系列PET扫描仪，如`5sector`所示，由称为*rsectors*、*modules*、*submodules*、*crystal*和finally（crystal）*layer*的volumes组成。

Different systems are available in GATE : *scanner*, *SPECTHead*, *cylindricalPET*, *ecat*, *CPET*, *OPET* and *OpticalSystem*, which can be used to simulate most of the existing imaging devices.

> 中文：GATE 中提供了不同的系统：*扫描仪*、*SPECTHead*、*cylindricalPET*、*ecat*、*CPET*、*OPET* 和 *OpticalSystem*，可用于模拟大多数现有的成像设备。

![Figure 1: 5sector](../figures/5sector.jpg)

*Picture of a phantom and a cylindricalPET system composed of 5 rsectors, 4 modules (repeated along Z axis), 3 submodules (repeated along Y axis), 64 crystals (8 x 8) and 2 layers (red and yellow)*

> 中文：*由 5 个扇区、4 个模块（沿 Z 轴重复）、3 个子模块（沿 Y 轴重复）、64 个晶体 (8 x 8) 和 2 层（红色和黄色）组成的体模和圆柱形 PET 系统的图片*

<a id="choice-of-the-system-系统的选择"></a>
## Choice of the system

**中文：系统的选择**

It is possible to use GATE without using a system, but in that case, no information regarding particle interaction in the detector will be available. The reason is that the volumes where the *hits* (interactions that occur inside the detector parts of the scanner, see `digitizer_and_readout_parameters-label`) are recorded only for volumes belonging to a defined system (those volumes are declared as *crystalS*, *SD* for *sensitive detector*, see `attaching_the_sensitive_detectors-label`). When the user is only testing a scanner geometry, the use of a predefined system is not necessary. But if the user wants to record information related to the particle history inside the detector, the geometry has to be associated with a system. This section explains the elements and rules to associate a geometry with a system.

> 中文：可以在不使用系统的情况下使用GATE，但在这种情况下，将无法获得有关探测器中粒子相互作用的信息。原因是volumes中的*命中*（扫描仪的探测器部分内部发生的相互作用，参见`digitizer_and_readout_parameters-label`）仅记录属于定义系统的volumes（那些volumes被声明为*crystalS*，*SD*用于*敏感探测器*，参见`attaching_the_sensitive_detectors-label`）。当用户仅测试扫描仪几何形状时，不需要使用预定义的系统。但如果用户想要记录与探测器内的粒子历史相关的信息，则几何形状必须与系统相关联。本节介绍将几何图形与系统关联的元素和规则。

<a id="geometry-constraints-几何约束"></a>
### Geometry constraints

**中文：几何约束**

Except for the general system *scanner*, one should first take into account the *geometrical* shape of the different components (gantry, sector, bucket, etc.) and also the shape of the crystal or the detector material (*e.g.* scintillators).

> 中文：除了通用系统*扫描仪*之外，还应首先考虑不同组件（龙门架、扇形、桶等）的*几何*形状以及晶体或探测器材料（*e.g.*闪烁体）的形状。

Each *level* has to be assigned to a physical volume of the geometry. A level volume has to be fully enclosed in the upper level volume.

> 中文：每个*级别*都必须分配给几何体的物理volume。级别 volume 必须完全包含在上层 volume 中。

The number of levels has to be set and must conform to the specifications listed in `system_tab`. The numbering of different sensitive volumes is completely set by the choice of the system and conforms to a specific output format.

> 中文：必须设置级别数，并且必须符合`system_tab`中列出的规范。不同敏感volumes的编号完全由系统的选择来设置，并符合特定的输出格式。

The maximum number of components in each level depends on the output format since it can be limited by the number of bits used for the numbering of the crystals. See `data_output-label` for further details.

> 中文：每个级别中组件的最大数量取决于输出格式，因为它可能受到用于晶体编号的位数的限制。有关详细信息，请参阅`data_output-label`。

<a id="constraints-related-to-the-simulation-of-the-daq-electronics-与-daq-电子器件的-simulation-相关的限制"></a>
### Constraints related to the simulation of the DAQ electronics

**中文：与 DAQ 电子器件的 simulation 相关的限制**

Several points have to be considered when designing the simulation of the electronics cards. First, the whole readout electronic components should be analyzed in order to define its main components. This concerns not only the single channel simulation, with effects like thresholder response, but also the crosstalk between different channels including the electronic or the optical crosstalk among components in a same level. For a PET scanner, the coincidence between two channels have to be simulated, based on the *single component* simulations. In GATE, it is possible to introduce all these signal processing steps through the digitizer modules (see `digitizer_and_readout_parameters-label`), operating at different levels or depths, as shown in `keywords_tab`. The depth value is used here to tag a group of similar components operating at a certain level, which could be the scintillator block level (crystal with depth=5, or a group of crystal matrices with depth=1, depth values given in these examples refer to the cylindricalPET system).

> 中文：设计电子卡simulation时必须考虑几点。首先，应对整个读出电子器件进行分析，明确其主要部件。这不仅涉及单通道simulation（具有阈值响应等效应），还涉及不同通道之间的串扰，包括同一级别组件之间的电子或光学串扰。对于PET扫描仪，必须基于*单组件*模拟来模拟两个通道之间的重合。在GATE中，可以通过数字转换器模块引入所有这些信号处理步骤（参见`digitizer_and_readout_parameters-label`），在不同级别或深度上操作，如`keywords_tab`中所示。这里使用深度值来标记在某个级别上运行的一组相似组件，该级别可以是闪烁体块级别（深度=5的晶体，或深度=1的一组晶体矩阵，这些示例中给出的深度值指的是圆柱形PET系统）。

To simulate the electronic processing consistenly with the system used to model the detector, the following procedure should be used:

> 中文：为了模拟与用于探测器建模的系统一致的电子处理，应使用以下程序：

- Regroup the detector electronic components in different levels.
- List the signal processing to be used for rach of the resulting groups (see *adder*, *readout*, *dead time* in `digitizer_and_readout_parameters-label`),
- Combine the signals coming from different volumes with, for example, the readout module for the signals summation of a volume, or the crosstalk and/or the coincidence between signals and coincidence.

中文：
- 重新组合不同级别的探测器电子元件。
- 列出用于结果组的信号处理（参见`digitizer_and_readout_parameters-label`中的*加法器*、*读数*、*死区时间*），
- 将来自不同volumes的信号与例如volume的信号求和的读出模块组合，或者串扰和/或信号与重合之间的重合。

NOTE : One or several crosstalk processing can be applied to components of different levels, for instance crosstalk between crystals, followed by crosstalk between modules. Such processing involves components at the same level. For PET scanners, coincidences are validated by testing the number difference in the uppermost level (as defined as depth = 1 in table ). This test can reject accidental coincidence between adjacent logic structures. When the user builds a geometry, this logic organisation should correspond to the fisrt level of a system to use this coincidence sorting (see `digitizer_and_readout_parameters-label`).

> 中文：NOTE：不同级别的器件可以进行一种或多种串扰处理，例如晶体之间的串扰，然后是模块之间的串扰。这种处理涉及同一级别的组件。对于PET扫描仪，通过测试最上层的数字差异（如表中定义为深度= 1）来验证重合。该测试可以拒绝相邻逻辑结构之间的偶然重合。当用户构建几何图形时，此逻辑组织应对应于使用此重合排序的系统的第一级（参见`digitizer_and_readout_parameters-label`）。

<a id="how-to-connect-the-geometry-to-a-system-如何将几何图形连接到系统"></a>
## How to connect the geometry to a system

**中文：如何将几何图形连接到系统**

The connection between the geometry and a system is performed in several steps:

> 中文：几何体和系统之间的连接分以下几个步骤进行：

- The geometrical structure needs first to be defined, keeping in mind that it must fulfill some constraints, as described before.

- The system geometry has then to be introduced, or *attached*, in the simulation process with the "attach" command and a specific *keyword* argument corresponding to one level of the geometrical structure. The general macro line for this attachment is:

中文：
- 首先需要定义几何结构，记住它必须满足一些约束，如前面所述。

- 然后，必须在simulation过程中使用“附加”命令和对应于一级几何结构的特定*关键字*参数来引入或“附加”系统几何形状。该附件的通用宏行是：

      systems/SystemName/Level/attach UserVolumeName

where :

> 中文：在哪里：

> - *SystemName* is the specific name of the system (one of the entry in column 1),
> - *Level* is the specific name of the level (see column 2),
> - *UserVolumeName* is the name the user gave to a volume, according to the conventions of `defining_a_geometry-label`.

> - *SystemName* 是系统的具体名称（第 1 列中的条目之一），
> - *Level* 是级别的具体名称（参见第 2 列），
> - *UserVolumeName* 是用户根据`defining_a_geometry-label` 的约定为volume 指定的名称。

- Finally, the specific output corresponding to the system has to be defined for further data analysis (see `data_output-label`).

中文：
- 最后，必须定义与系统相对应的具体输出以进行进一步的数据分析（参见`data_output-label`）。

<table>
<caption>Different systems available in GATE and their characteristics. In the second column are listed some of the keyword that are also used at in the macro (see also table 2 for a complete list). The shape in the third column describe the mother volume, composed of “daughter” volumes as described in Chap. 3 : a box means a box shaped mother volume containing an array of daughter boxes, a cylinder mother volumes will contains cylinders. Cylinders are understood here as tube sectors defined by an inner and outer radius.</caption>
<thead>
<tr>
<th>System</th>
<th colspan="2">Components and Shape</th>
<th>Available Outputs</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="5">scanner or PETscanner</td>
<td>level1</td>
<td rowspan="5">geometry not fixed</td>
<td rowspan="5"><p>Basic output: ASCII or ROOT. Coincidences are only available for the "PETscanner" system</p>
<p>The "level5" key was introduced after Gate v8.2. For Gate v8.2, the key layer0 and layer1 were used</p></td>
</tr>
<tr>
<td>level2</td>
</tr>
<tr>
<td>level3</td>
</tr>
<tr>
<td>level4</td>
</tr>
<tr>
<td>level5</td>
</tr>
<tr>
<td rowspan="3">CTscanner</td>
<td>module</td>
<td>box</td>
<td rowspan="3">Raw Data, ASCII, ROOT</td>
</tr>
<tr>
<td>cluster</td>
<td>box</td>
</tr>
<tr>
<td>pixel</td>
<td>box</td>
</tr>
<tr>
<td rowspan="5">CPET</td>
<td>sector</td>
<td>cylinder</td>
<td rowspan="5">Basic Output: ASCII, ROOT</td>
</tr>
<tr>
<td>cassette</td>
<td>cylinder</td>
</tr>
<tr>
<td>module</td>
<td>box</td>
</tr>
<tr>
<td>crystal</td>
<td>box</td>
</tr>
<tr>
<td>layer</td>
<td>box</td>
</tr>
<tr>
<td rowspan="5">cylindricalPET</td>
<td>rsector</td>
<td>box</td>
<td rowspan="5">Basic Output: ASCII, ROOT and Raw. Specific: LMF</td>
</tr>
<tr>
<td>module</td>
<td>box</td>
</tr>
<tr>
<td>submodule</td>
<td>box</td>
</tr>
<tr>
<td>crystal</td>
<td>box</td>
</tr>
<tr>
<td>layer</td>
<td>box</td>
</tr>
<tr>
<td rowspan="2">SPECThead</td>
<td>crystal</td>
<td rowspan="2">geometry not fixed</td>
<td rowspan="2"><p>Basic Output: ASCII, ROOT and Raw. Specific:</p>
<p>PROJECTIONSET or INTEFILE, no coincidences</p></td>
</tr>
<tr>
<td>pixel</td>
</tr>
<tr>
<td rowspan="2">ecat</td>
<td>block</td>
<td rowspan="2">box</td>
<td rowspan="2">Basic Output: ASCII, ROOT and Raw. Specific: SINOGRAM or ECAT7</td>
</tr>
<tr>
<td>crystal</td>
</tr>
<tr>
<td rowspan="2">ecatAccel</td>
<td>block</td>
<td rowspan="2">box</td>
<td rowspan="2">Basic Output: ASCII, ROOT and Raw. Specific: SINOGRAM or ECAT7</td>
</tr>
<tr>
<td>crystal</td>
</tr>
<tr>
<td rowspan="5">OPET</td>
<td>rsector</td>
<td>box</td>
<td rowspan="5">Basic Output: ASCII, ROOT and Raw. Specific: LMF</td>
</tr>
<tr>
<td>module</td>
<td>box</td>
</tr>
<tr>
<td>submodule</td>
<td>box</td>
</tr>
<tr>
<td>crystal</td>
<td>box</td>
</tr>
<tr>
<td>layer</td>
<td>wedge</td>
</tr>
<tr>
<td rowspan="2">OpticalSystem</td>
<td>crystal</td>
<td rowspan="2">geometry not fixed</td>
<td rowspan="2">Basic Output: ROOT and Raw. Specific: PROJECTIONSET</td>
</tr>
<tr>
<td>pixel</td>
</tr>
</tbody>
</table>

> 中文：<table> <caption>GATE 中提供的不同系统及其特性。第二列列出了宏中也使用的一些关键字（完整列表另请参见表 2）。第三列中的形状描述了母亲volume，由“女儿”volumes组成，如第1章中所述。 3：盒子意味着盒子形状的母体volume包含一系列子盒子，圆柱体母体volumes将包含圆柱体。圆柱体在这里被理解为由内半径和外半径定义的管扇区。</caption> <thead> <tr> <th>系统</th> <th colspan="2">组件和形状</th> <th>可用输出</th> </tr> </thead> <tbody> <tr> <td rowspan="5">扫描仪或PETscanner</td> <td>level1</td> <td rowspan="5">几何形状不固定</td> <td rowspan="5"><p>基本输出：ASCII或ROOT。巧合仅适用于“PETscanner”系统</p> <p>“level5”密钥是在 Gate v8.2 之后引入的。对于Gate v8.2，使用了关键层0和层1</p></td> </tr> <tr> <td>level2</td> </tr> <tr> <td>level3</td> </tr> <tr> <td>level4</td> </tr> <tr> <td>level5</td> </tr> <tr> <td rowspan="3">CTscanner</td> <td>模块</td> <td>框</td> <td rowspan="3">原始数据，ASCII、ROOT</td> </tr> <tr> <td>集群</td> <td>框</td> </tr> <tr> <td>像素</td> <td>框</td> </tr> <tr> <td rowspan="5">CPET</td> <td>扇区</td> <td>圆柱体</td> <td rowspan="5">基本输出：ASCII、ROOT</td> </tr> <tr> <td>盒式磁带</td> <td>圆柱体</td> </tr> <tr> <td>模块</td> <td>盒子</td> </tr> <tr> <td>水晶</td> <td>盒子</td> </tr> <tr> <td>层</td> <td>盒子</td> </tr> <tr> <td rowspan="5">圆柱形PET</td> <td>rsector</td> <td>盒子</td> <td rowspan="5">基本输出：ASCII， ROOT 和原始。具体：LMF</td> </tr> <tr> <td>模块</td> <td>盒子</td> </tr> <tr> <td>子模块</td> <td>盒子</td> </tr> <tr> <td>水晶</td> <td>盒子</td> </tr> <tr> <td>层</td> <td>盒子</td> </tr> <tr> <td rowspan="2">SPECThead</td> <td>水晶</td> <td rowspan="2">几何形状不固定</td> <td rowspan="2"><p>基本输出：ASCII、ROOT和原始数据。具体：</p> <p>PROJECTIONSET或INTEFILE，没有巧合</p></td> </tr> <tr> <td>像素</td> </tr> <tr> <td rowspan="2">ecat</td> <td>block</td> <td rowspan="2">box</td> <td rowspan="2">基本输出：ASCII， ROOT 和原始。具体：SINOGRAM或ECAT7</td> </tr> <tr> <td>crystal</td> </tr> <tr> <td rowspan="2">ecatAccel</td> <td>block</td> <td rowspan="2">box</td> <td rowspan="2">基本输出：ASCII、ROOT和原始。具体：SINOGRAM或ECAT7</td> </tr> <tr> <td>crystal</td> </tr> <tr> <td rowspan="5">OPET</td> <td>rsector</td> <td>box</td> <td rowspan="5">基本输出：ASCII、ROOT和原始。具体：LMF</td> </tr> <tr> <td>模块</td> <td>盒子</td> </tr> <tr> <td>子模块</td> <td>盒子</td> </tr> <tr> <td>水晶</td> <td>盒子</td> </tr> <tr> <td>层</td> <td>楔形</td> </tr> <tr> <td rowspan="2">OpticalSystem</td> <td>水晶</td> <td rowspan="2">几何形状不固定</td> <td rowspan="2">基本输出：ROOT和原始。具体：PROJECTIONSET</td> </tr> <tr> <td>像素</td> </tr> </tbody> </table>

<table>
<caption>Keywords corresponding to system components definition to be used with an “attach” command. At least one level has to be attached to the system. If necessary, these level’s names can be possibly used as input to digitizers modules: for example, different electronic dead times for each level’s electronics can be modelised. The two last lines, listed here for information, are related to “hits” which apply only for “sensitive” volume. Please refer to Chap. 5 for more details on this topic.</caption>
<thead>
<tr>
<th>System</th>
<th>Attach Keyword Argument</th>
<th>Depth for readout segmentation</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="5">scanner</td>
<td>"level1"</td>
<td>1</td>
</tr>
<tr>
<td>"level2"</td>
<td>2</td>
</tr>
<tr>
<td>"level3"</td>
<td>3</td>
</tr>
<tr>
<td>"level4"</td>
<td>4</td>
</tr>
<tr>
<td>"level5"</td>
<td>5</td>
</tr>
<tr>
<td rowspan="3">CTscanner</td>
<td>"module"</td>
<td>1</td>
</tr>
<tr>
<td>"cluster_0...2"</td>
<td>2</td>
</tr>
<tr>
<td>"pixel_0...2"</td>
<td>3</td>
</tr>
<tr>
<td rowspan="5">cylindricalPET</td>
<td>"rsector"</td>
<td>1</td>
</tr>
<tr>
<td>"module"</td>
<td>2</td>
</tr>
<tr>
<td>"submodule"</td>
<td>3</td>
</tr>
<tr>
<td>"crystal"</td>
<td>4</td>
</tr>
<tr>
<td>"layer[i], i=0,3"</td>
<td>5</td>
</tr>
<tr>
<td rowspan="5">CPET</td>
<td>"sector"</td>
<td>1</td>
</tr>
<tr>
<td>"cassette"</td>
<td>2</td>
</tr>
<tr>
<td>"module"</td>
<td>3</td>
</tr>
<tr>
<td>"crystal"</td>
<td>4</td>
</tr>
<tr>
<td>"layer[i], i=0,3"</td>
<td>5</td>
</tr>
<tr>
<td rowspan="2">SPECThead</td>
<td>"crystal"</td>
<td>1</td>
</tr>
<tr>
<td>"pixel"</td>
<td>2</td>
</tr>
<tr>
<td rowspan="2">ecat</td>
<td>"block"</td>
<td>1</td>
</tr>
<tr>
<td>"crystal"</td>
<td>2</td>
</tr>
<tr>
<td rowspan="2">ecatAccel</td>
<td>"block"</td>
<td>1</td>
</tr>
<tr>
<td>"crystal"</td>
<td>2</td>
</tr>
<tr>
<td rowspan="5">OPET</td>
<td>"rsector"</td>
<td>1</td>
</tr>
<tr>
<td>"module"</td>
<td>2</td>
</tr>
<tr>
<td>"submodule"</td>
<td>3</td>
</tr>
<tr>
<td>"crystal"</td>
<td>4</td>
</tr>
<tr>
<td>"layer[i], i=0,7"</td>
<td>5</td>
</tr>
<tr>
<td rowspan="2">OpticalSystem</td>
<td>"crystal"</td>
<td>1</td>
</tr>
<tr>
<td>"pixel"</td>
<td>2</td>
</tr>
</tbody>
</table>

> 中文：<table> <caption>与“attach”命令一起使用的系统组件定义相对应的关键字。至少必须将一个级别附加到系统。如有必要，这些级别的名称可以用作数字化仪模块的输入：例如，可以对每个级别的电子设备的不同电子死区时间进行建模。此处列出的最后两行仅供参考，与“点击”相关，仅适用于“敏感”volume。请参阅第 1 章。 5 有关此主题的更多详细信息。</caption> <thead> <tr> <th>系统</th> <th>附加关键字参数</th> <th>读出分段深度</th> </tr> </thead> <tbody> <tr> <td rowspan="5">扫描仪</td> <td>"level1"</td> <td>1</td> </tr> <tr> <td>“level2”</td> <td>2</td> </tr> <tr> <td>“level3”</td> <td>3</td> </tr> <tr> <td>“level4”</td> <td>4</td> </tr> <tr> <td>“level5”</td> <td>5</td> </tr> <tr> <td rowspan="3">CTscanner</td> <td>“模块”</td> <td>1</td> </tr> <tr> <td>“cluster_0...2”</td> <td>2</td> </tr> <tr> <td>“pixel_0...2”</td> <td>3</td> </tr> <tr> <td rowspan="5">cylindricalPET</td> <td>“rsector”</td> <td>1</td> </tr> <tr> <td>“模块”</td> <td>2</td> </tr> <tr> <td>“子模块”</td> <td>3</td> </tr> <tr> <td>“水晶”</td> <td>4</td> </tr> <tr> <td>“层[i]，i=0,3”</td> <td>5</td> </tr> <tr> <td rowspan="5">CPET</td> <td>“扇区”</td> <td>1</td> </tr> <tr> <td>“磁带”</td> <td>2</td> </tr> <tr> <td>“模块”</td> <td>3</td> </tr> <tr> <td>“水晶”</td> <td>4</td> </tr> <tr> <td>“层[i]，i=0,3”</td> <td>5</td> </tr> <tr> <td rowspan="2">SPECThead</td> <td>“水晶”</td> <td>1</td> </tr> <tr> <td>“像素”</td> <td>2</td> </tr> <tr> <td rowspan="2">ecat</td> <td>“块”</td> <td>1</td> </tr> <tr> <td>“水晶”</td> <td>2</td> </tr> <tr> <td rowspan="2">ecatAccel</td> <td>“块”</td> <td>1</td> </tr> <tr> <td>“水晶”</td> <td>2</td> </tr> <tr> <td rowspan="5">OPET</td> <td>“rsector”</td> <td>1</td> </tr> <tr> <td>“模块”</td> <td>2</td> </tr> <tr> <td>“子模块”</td> <td>3</td> </tr> <tr> <td>“水晶”</td> <td>4</td> </tr> <tr> <td>“层[i]，i=0,7”</td> <td>5</td> </tr> <tr> <td rowspan="2">OpticalSystem</td> <td>“水晶”</td> <td>1</td> </tr> <tr> <td>“像素”</td> <td>2</td> </tr> </tbody> </table>

<a id="different-types-of-systems-不同类型的系统"></a>
## Different types of systems

**中文：不同类型的系统**

![Figure 2: Scanner system](../figures/Scanner_system.jpg)

*Illustration of the scanner system. The different volumes, in particular the sensitive ones, can be of any shape, here cylindrical sector crystals, instead of boxes in other systems. The scanner cylinder is drawn in magenta, whereas one of the sector components : Level1, Level2, Level3, Level4 is shown in yellow, blue, green, red, respectively. The “Detector” volumes of cylindrical sector shapes are shown in plain red.*

> 中文：*扫描仪系统插图。不同的volumes，特别是敏感的，可以是任何形状，这里是圆柱形扇形晶体，而不是其他系统中的盒子。扫描仪圆柱体以洋红色绘制，而扇区组件之一：Level1、Level2、Level3、Level4 分别以黄色、蓝色、绿色、红色显示。圆柱形扇形形状的“探测器”volumes以纯红色显示。*

<a id="scanner-扫描器"></a>
### Scanner

**中文：扫描器**

<a id="description-描述"></a>
#### Description

**中文：描述**

The *scanner* system is the most generic system in Gate. There is no geometrical constraints on the five different components.

> 中文：*扫描仪*系统是 Gate 中最通用的系统。五个不同的组件没有几何约束。

<a id="use-使用-2"></a>
#### Use

**中文：使用**

Different shapes of the volumes inside the tree level can be choosen, among those listed in `shape_tab`

> 中文：可以选择树级别内volumes的不同形状，在`shape_tab`中列出的形状中

`onesectorCPET` illustrates the kind of detector that can be simulated with this system without any geometry constraint. On the other hand, there is no specific output format associated with this system and information regarding the hits are only available in ROOT or ASCII format.

> 中文：`onesectorCPET` 说明了可以使用该系统进行模拟而没有任何几何约束的探测器类型。另一方面，没有与该系统相关的特定输出格式，并且有关点击的信息仅以ROOT或ASCII格式提供。

<a id="ctscanner-ctscanner"></a>
### CTscanner

**中文：CTscanner**

The CTscanner system allows you to simulate a simple CT scanner. It has three possible levels:

> 中文：CTscanner系统允许您模拟简单的CT扫描仪。它具有三个可能的级别：

- **module** component, that can be linearly repeated along the Y axis.
- **cluster** component, repeated inside the module, allowing you to simulate many kind of pixels
- **pixel** component, repeated inside the cluster. Raw data are the standard imageCT output to store the simulated CT projections and to produce it at each time slice. The image type is a float matrix (32-bits) of dimension given by the product of the number of pixels in X and Y, the content corresponds to the number of counts per pixel per acquisition (time slice).

中文：
- **模块**组件，可以沿Y轴线性重复。
- **簇**组件，在模块内重复，允许您模拟多种像素
- **像素**组件，在簇内重复。原始数据是标准 imageCT 输出，用于存储模拟的 CT 投影并在每个时间切片生成它。图像类型是一个浮点矩阵（32 位），其尺寸由 X 和 Y 中像素数的乘积给出，内容对应于每次采集（时间片）每个像素的计数数。

Three types of simulations are proposed to the user:

> 中文：向用户建议三种类型的模拟：

- **Complete simulation:** The modules, the clusters, and the pixels are user defined. All volumes are created by Geant4 and the digitalization can be made at the pixel level (level 3).
- **Fast simulation:** Only the module level is defined. Geant4 creates one volume corresponding to the CT module (only one block possible) and the digitalization is made by the output module. The number of pixels per module are given through the output module messenger. This mode is faster since only one Geant4 volume is simulated, but obviously, only a rather approximated scanner response can be garanteed.
- **Complete simulation with a Variance Reduction Technique (VRT):** In the same way as the complete simulation, the components (pixels, clusters, and modules) are user defined. Unlike the complete simulation, using Geant4 in the detector, the user handles the particle on the surface of the CT scanner. For more informations see the part below.

中文：
- **完成simulation:** 模块、簇和像素是用户定义的。所有volumes均由Geant4创建，并且可以在像素级（级别3）进行数字化。
- **快速simulation:** 仅定义了模块级别。 Geant4创建一个对应于CT模块的volume（仅可能是一个块）并且由输出模块进行数字化。每个模块的像素数通过输出模块信使给出。这种模式速度更快，因为仅模拟一个Geant4volume，但显然，只能保证相当近似的扫描仪响应。
- **使用方差减少技术 (VRT) 完成simulation：** 与完整simulation相同，组件（像素、簇和模块）是用户定义的。与完整的simulation不同，在探测器中使用Geant4，用户处理CT扫描仪表面上的粒子。有关更多信息，请参阅下面的部分。

This variance reduction technique (VRT) has been developped with the aim to making the simulation time faster. Here are the successive steps of the implementation:

> 中文：这种方差减少技术 (VRT) 的开发目的是使 simulation 时间更快。以下是实施的连续步骤：

- **Generation and Propagation** of the particles through the World, then detection of those on the surface of the detector. The propagation of the particles through the detector are 'killed', in order to handle ourself the detection and not by Geant4.
- **Computation of the mean free path** (MFP) of the particle through the detector with the standard model (the compatibility with the low energy model being not implemented yet)
- **Computation of the path** of the particle in the detector:

中文：
- **粒子在世界中的产生和传播**，然后检测探测器表面上的粒子。粒子通过检测器的传播被“杀死”，以便我们自己进行检测，而不是通过Geant4。
- **使用标准模型计算粒子通过探测器的平均自由程** (MFP)（尚未实现与低能模型的兼容性）
- **计算探测器中粒子的路径**：

$`PATH = MFP * - log( 1 - R )`$

> 中文：$`PATH = MFP * - log( 1 - R )`$

R being a distribution uniformly random number between 0 and 1

> 中文：R 是 0 到 1 之间均匀分布的随机数

The user may perform this last step for each particle K times, in order to decrease the simulation time by avoiding a new generation and propagation of the particle. However it has an influence on the variance of the output data. The following scheme shows the differences with a simulation with a without VRT:

> 中文：用户可以对每个粒子执行最后一步 K 次，以便通过避免粒子的新生成和传播来减少simulation时间。然而，它对输出数据的方差有影响。以下方案显示了带有 simulation 和不带有 VRT 的差异：

![Figure 3: VRTscheme](../figures/VRTscheme.png)

*VRT sheme*

> 中文：*VRT方案*

N: mean of the generated particles, and $`\sqrt{N}`$ its standard deviation.

> 中文：N：生成粒子的平均值，$`\sqrt{N}`$其标准差。

p: binomial probability of detection of the particle.

> 中文：p：粒子检测的二项式概率。

n = Np: mean of the number of detected particles, and $`\sqrt{n} = \sqrt{Np}`$ its standard deviation.

> 中文：n = Np：检测到的粒子数的平均值，$`\sqrt{n} = \sqrt{Np}`$其标准差。

The simulation time decreases linearly with K. But K$`\geqslant 10`$, because of the reduction of the variance should be avoided. For deeper insight, see the following table and graph.

> 中文：simulation时间随着K线性减小。但是K$`\geqslant 10`$，因为方差的减小应该避免。如需更深入的了解，请参阅下表和图表。

![Figure 4: TableVRT](../figures/TableVRT.png)

*VRT table*

> 中文：*VRT表*

The simulation corresponding to the table is:

> 中文：表中对应的simulation为：

- A detector with 10,000 pixels (0.5x0.5x0.5 mm3) in Silicon (Si)
- A monochromatic source (17.6 keV)
- A time of exposition of 1 second

中文：
- 硅 (Si) 材质的 10,000 像素 (0.5x0.5x0.5 mm3) 探测器
- 单色source (17.6 keV)
- 曝光时间1秒

![Figure 5: GraphVRT](../figures/GraphVRT.png)

*VRT graph*

> 中文：*VRT图表*

<a id="use-使用-3"></a>
#### Use

**中文：使用**

**example 1: complete CT simulation**:

> 中文：**示例 1：完成 CT simulation**：

    ##############
    # CT SCANNER #
    ############## 
    /gate/world/daughters/name CTscanner
    /gate/world/daughters/insert box
    /gate/CTscanner/placement/setTranslation 0.00 0.00 100 mm
    /gate/CTscanner/geometry/setXLength 100 mm
    /gate/CTscanner/geometry/setYLength 100 mm
    /gate/CTscanner/geometry/setZLength 0.5 mm
    /gate/CTscanner/setMaterial Air
    /gate/CTscanner/vis/forceWireframe
    /gate/CTscanner/vis/setColor white

    #############           ############
    # CTSCANNER #   ---->   #  MODULE  #
    #############           ############
    /gate/CTscanner/daughters/name module
    /gate/CTscanner/daughters/insert box
    /gate/module/geometry/setXLength 100 mm
    /gate/module/geometry/setYLength 100 mm
    /gate/module/geometry/setZLength 0.5 mm
    /gate/module/setMaterial Air
    /gate/module/vis/forceWireframe
    /gate/module/vis/setColor white

    ############           #############
    #  MODULE  #   ---->   # CLUSTER_0 #
    ############           #############
    /gate/module/daughters/name cluster
    /gate/module/daughters/insert box
    /gate/cluster/geometry/setXLength 100 mm
    /gate/cluster/geometry/setYLength 100 mm
    /gate/cluster/geometry/setZLength 0.5 mm
    /gate/cluster/setMaterial Air
    /gate/cluster/vis/forceWireframe
    /gate/cluster/vis/setColor white

    ############             #############           ###########
    #  MODULE  #   ---->     # CLUSTER_0 #   ---->   # PIXEL_0 #
    ############             #############           ###########
    /gate/cluster/daughters/name pixel
    /gate/cluster/daughters/insert box
    /gate/pixel/geometry/setXLength 1 mm
    /gate/pixel/geometry/setYLength 1 mm
    /gate/pixel/geometry/setZLength 1 mm
    /gate/pixel/setMaterial Silicon
    /gate/pixel/vis/setColor red

    # REPEAT PIXEl_0
    /gate/pixel/repeaters/insert cubicArray
    /gate/pixel/cubicArray/setRepeatNumberX 100
    /gate/pixel/cubicArray/setRepeatNumberY 100
    /gate/pixel/cubicArray/setRepeatNumberZ   1
    /gate/pixel/cubicArray/setRepeatVector 1 1 0.0 mm
    /gate/pixel/cubicArray/autoCenter true

    # ATTACH SYSTEM
    /gate/systems/CTscanner/module/attach module
    /gate/systems/CTscanner/cluster_0/attach cluster
    /gate/systems/CTscanner/pixel_0/attach pixel

    # ATTACH LAYER
    /gate/pixel/attachCrystalSD

**example 2: complete CT simulation with VRT**

> 中文：**示例 2：用 VRT** 完成 CT simulation

In the same way as the complete simulation, the difference is the output (K = 5):

> 中文：与完整的simulation相同，不同之处在于输出（K = 5）：

    /gate/output/imageCT/vrtFactor 5

**Exemple 3 : Fast CT simulation**:

> 中文：**示例 3：快速CTsimulation**：

    ##############
    # CT SCANNER #
    ############## 
    /gate/world/daughters/name CTscanner
    /gate/world/daughters/insert box
    /gate/CTscanner/placement/setTranslation 0.00 0.00 100 mm
    /gate/CTscanner/geometry/setXLength 1.00 mm
    /gate/CTscanner/geometry/setYLength 1.00 mm
    /gate/CTscanner/geometry/setZLength 0.50 mm
    /gate/CTscanner/setMaterial Air
    /gate/CTscanner/vis/forceWireframe
    /gate/CTscanner/vis/setColor white

    #############           ############
    # CTSCANNER #   ---->   #  MODULE  #
    #############           ############
    /gate/CTscanner/daughters/name module
    /gate/CTscanner/daughters/insert box
    /gate/module/geometry/setXLength 1. mm
    /gate/module/geometry/setYLength 1. mm
    /gate/module/geometry/setZLength 0.50 mm
    /gate/module/setMaterial Air
    /gate/module/vis/forceWireframe
    /gate/module/vis/setColor white

    ############           #############
    #  MODULE  #   ---->   # CLUSTER_0 #
    ############           #############
    /gate/module/daughters/name cluster
    /gate/module/daughters/insert box
    /gate/cluster/geometry/setXLength 1. mm
    /gate/cluster/geometry/setYLength 1. mm
    /gate/cluster/geometry/setZLength 0.50 mm
    /gate/cluster/setMaterial Air
    /gate/cluster/vis/forceWireframe
    /gate/cluster/vis/setColor white

    ############             #############           ###########
    #  MODULE  #   ---->     # CLUSTER_0 #   ---->   # PIXEL_0 #
    ############             #############           ###########
    /gate/cluster/daughters/name pixel
    /gate/cluster/daughters/insert box
    /gate/pixel/geometry/setXLength 1. mm
    /gate/pixel/geometry/setYLength 1. mm
    /gate/pixel/geometry/setZLength 0.5 mm
    /gate/pixel/setMaterial Silicon
    /gate/pixel/vis/setColor red

    # ATTACH SYSTEM                     
    /gate/systems/CTscanner/module/attach module
    /gate/systems/CTscanner/cluster_0/attach cluster
    /gate/systems/CTscanner/pixel_0/attach pixel

    # ATTACH LAYER
    /gate/pixel/attachCrystalSD

    /gate/output/imageCT/numFastPixelX 100
    /gate/output/imageCT/numFastPixelY 100
    /gate/output/imageCT/numFastPixelZ 1

<a id="cylindricalpet-cylindricalpet"></a>
### CylindricalPET

**中文：CylindricalPET**

<a id="description-描述-2"></a>
#### Description

**中文：描述**

**CylindricalPET** is a PET system that can describe most of the small animal PET scanners. The main specificity of *cylindricalPET* is the possibility to record output data in the List Mode Format (LMF) developed by the Crystal Clear Collaboration. A complete description of LMF is can be found in `lmf_output-label`.

> 中文：**CylindricalPET**是PET系统，可以描述大多数小动物PET扫描仪。 *cylindricalPET* 的主要特点是能够以 Crystal Clear Collaboration 开发的列表模式格式 (LMF) 记录输出数据。 LMF 的完整描述可在`lmf_output-label` 中找到。

A CylindricalPET is based on a cylindrical geometry, and consists of 5 hierarchic levels, from mother to daughter, as defined below:

> 中文：CylindricalPET 基于圆柱形几何形状，由从母亲到女儿的 5 个层次结构组成，定义如下：

- **world** **cylindricalPET** is defined as a cylinder in the world, with a non zero inner radius.

- **rsector** (depth=1) is defined as a box, and repeated with a *ring repeater* in cylindricalPET.

- **module** (depth=2) is a box inside *rsector*. It is repeated by a *cubicarray repeater* with no X repetition (*repeatNumberX = 1*). This level is optional.

- **submodule** (depth=3) is a box inside *module*. It is repeated by a *cubicarray repeater* with no X repetition (*repeatNumberX = 1*). This level is optional.

- **crystal** (depth=4) is a box inside *submodule*. It is repeated by a *cubicarray repeater* with no X repetition (*repeatNumberX = 1*).

- **layer** (depth=5) is a (or several, in the case of a phoswich system) radially arranged box(es) inside *crystal*. A repeater should not be used for layers, but the should be build them one by one in the macro. *layer* must be set as a sensible detector with the macro command:

中文：
- **世界** **cylindricalPET** 被定义为世界中的圆柱体，具有非零内半径。

- **rsector**（深度=1）被定义为一个盒子，并用圆柱形PET中的*环形中继器*重复。

- **模块**（深度=2）是*rsector*内的一个盒子。它由 *cubicarray 中继器* 重复，没有 X 次重复 (*repeatNumberX = 1*)。该级别是可选的。

- **子模块**（深度=3）是*模块*内的一个盒子。它由 *cubicarray 中继器* 重复，没有 X 次重复 (*repeatNumberX = 1*)。该级别是可选的。

- **水晶**（深度=4）是*子模块*内的一个盒子。它由 *cubicarray 中继器* 重复，没有 X 次重复 (*repeatNumberX = 1*)。

- **层**（深度=5）是*晶体*内的一个（或多个，在福斯维奇系统的情况下）径向排列的盒子。中继器不应该用于层，但应该在宏中一层一层地构建它们。 *layer* 必须使用宏命令设置为敏感检测器：

      /attachCrystalSD

The words in bold characters are dedicated. See also keywords in `keywords_tab`.

> 中文：粗体字是专用的。另请参阅`keywords_tab`中的关键字。

Material of *layer* (s) must be the material of the detector, for instance LSO or BGO + GSO for a double layer phoswich system. Materials of other levels (crystals, submodules, modules, rsectors, cylindricalPET) can be anything else.

> 中文：*层*的材料必须是探测器的材料，例如双层 phoswich 系统的 LSO 或 BGO + GSO。其他级别的材料（晶体、子模块、模块、扇区、圆柱PET）可以是任何其他材料。

**IMPORTANT :** Visualization should help you build this geometry with no overlap. GATE performs a test for detecting volume overlap, but with a limited precision. This test is performed at the end of the initialization of Gate (see `getting_started-label`):

> 中文：**IMPORTANT :** 可视化应该可以帮助您构建没有重叠的几何图形。 GATE执行检测volume重叠的测试，但精度有限。该测试在 Gate 初始化结束时执行（参见`getting_started-label`）：

    /run/initialize
    /geometry/test/recursive_test 

Users should carefully check that volumes are not bigger than the mother volume they are included in.

> 中文：用户应仔细检查volumes是否不大于它们所包含的母volume。

<a id="use-使用-4"></a>
#### Use

**中文：使用**

An example of definition of a PET scanner following the CylindricalPET system structure is given below. The definition of the scanner should be performed at the beginning of the macro, before initializations:

> 中文：下面给出了遵循CylindricalPET系统结构的PET扫描仪的定义示例。扫描仪的定义应在宏的开头、初始化之前执行：

    # W O R L D 
    /gate/world/geometry/setXLength 40 cm 
    /gate/world/geometry/setYLength 40. cm 
    /gate/world/geometry/setZLength 40. cm

    # M O U S E 
    /gate/world/daughters/name mouse 
    /gate/world/daughters/insert cylinder 
    /gate/mouse/setMaterial Water 
    /gate/mouse/vis/setColor red 
    /gate/mouse/geometry/setRmax 18.5 mm 
    /gate/mouse/geometry/setRmin 0. mm 
    /gate/mouse/geometry/setHeight 68. mm

    # C Y L I N D R I C A L 
    /gate/world/daughters/name cylindricalPET 
    /gate/world/daughters/insert cylinder 
    /gate/cylindricalPET/setMaterial Water 
    /gate/cylindricalPET/geometry/setRmax 145 mm 
    /gate/cylindricalPET/geometry/setRmin 130 mm 
    /gate/cylindricalPET/geometry/setHeight 80 mm 
    /gate/cylindricalPET/vis/forceWireframe

    # R S E C T O R 
    /gate/cylindricalPET/daughters/name rsector 
    /gate/cylindricalPET/daughters/insert box 
    /gate/rsector/placement/setTranslation 135 0 0 mm 
    /gate/rsector/geometry/setXLength 10. mm 
    /gate/rsector/geometry/setYLength 19. mm 
    /gate/rsector/geometry/setZLength 76.6 mm 
    /gate/rsector/setMaterial Water 
    /gate/rsector/vis/forceWireframe

    # M O D U L E 
    /gate/rsector/daughters/name module 
    /gate/rsector/daughters/insert box 
    /gate/module/geometry/setXLength 10. mm 
    /gate/module/geometry/setYLength 19. mm 
    /gate/module/geometry/setZLength 19. mm 
    /gate/module/setMaterial Water 
    /gate/module/vis/forceWireframe 
    /gate/module/vis/setColor gray

    # C R Y S T A L 
    /gate/module/daughters/name crystal 
    /gate/module/daughters/insert box 
    /gate/crystal/geometry/setXLength 10. mm 
    /gate/crystal/geometry/setYLength 2.2 mm 
    /gate/crystal/geometry/setZLength 2.2 mm 
    /gate/crystal/setMaterial Water 
    /gate/crystal/vis/forceWireframe 
    /gate/crystal/vis/setColor magenta

    # L A Y E R 
    /gate/crystal/daughters/name LSO 
    /gate/crystal/daughters/insert box 
    /gate/LSO/geometry/setXLength 10. mm 
    /gate/LSO/geometry/setYLength 2.2 mm 
    /gate/LSO/geometry/setZLength 2.2 mm 
    /gate/LSO/placement/setTranslation 0 0 0 mm 
    /gate/LSO/setMaterial LSO 
    /gate/LSO/vis/setColor yellow

    # R E P E A T C R Y S T A L 
    /gate/crystal/repeaters/insert cubicArray 
    /gate/crystal/cubicArray/setRepeatNumberX 1 
    /gate/crystal/cubicArray/setRepeatNumberY 8 
    /gate/crystal/cubicArray/setRepeatNumberZ 8 
    /gate/crystal/cubicArray/setRepeatVector 10. 2.4 2.4 mm

    # R E P E A T M O D U L E 
    /gate/module/repeaters/insert cubicArray 
    /gate/module/cubicArray/setRepeatNumberZ 4 
    /gate/module/cubicArray/setRepeatVector 0. 0. 19.2 mm

    # R E P E A T R S E C T O R 
    /gate/rsector/repeaters/insert ring 
    /gate/rsector/ring/setRepeatNumber 42

    # A T T A C H S Y S T E M 
    /gate/systems/cylindricalPET/rsector/attach rsector 
    /gate/systems/cylindricalPET/module/attach module 
    /gate/systems/cylindricalPET/crystal/attach crystal 
    /gate/systems/cylindricalPET/layer0/attach LSO

    # A T T A C H L A Y E R SD 
    /gate/LSO/attachCrystalSD 
    /gate/mouse/attachPhantomSD

<a id="cpet-cpet"></a>
### CPET

**中文：CPET**

This system was defined for the simulation of a CPET-like scanner (C-PET Plus, Philips Medical Systems, the Netherlands), with one ring of NaI crystal with a curved shape. For this scanner, a single level in addition to the system level is enough to describe the volume hierarchy.

> 中文：该系统是针对 CPET 类扫描仪（C-PET Plus，飞利浦医疗系统公司，荷兰）的simulation 定义的，具有一圈NaI 晶体，具有弯曲形状。对于此扫描仪，除了系统级别之外的单个级别足以描述volume层次结构。

<a id="description-描述-3"></a>
#### Description

**中文：描述**

This system has the particularity to have cylindrical shaped sector components, based on the *cylinder* shape (see `pie_sector` and `defining_a_geometry-label` for definitions), whereas these components are generally boxes in other systems.

> 中文：该系统的特殊之处在于具有基于*圆柱*形状的圆柱形扇形组件（定义参见`pie_sector`和`defining_a_geometry-label`），而这些组件在其他系统中通常是盒子。

![Figure 6: pie_sector](../figures/Pie_sector.jpg)

*Definition of a CPET sector volume. This system allows one to define sectors with a cylindrical shape instead of sectors with a box shape,like in other PET systems*

> 中文：*CPET扇区volume的定义。该系统允许定义圆柱形扇区，而不是像其他PET系统*中那样定义盒子形状的扇区

<a id="use-使用-5"></a>
#### Use

**中文：使用**

![Figure 7: onesectorCPET](../figures/OnesectorCPET.jpg)

*One NaI crystal with a curved shape*

> 中文：*一颗NaI弯曲形状的水晶*

![Figure 8: fullsectorCPET](../figures/FullsectorCPET.jpg)

*After the ring repeater, the scanner consists of 6 NaI crystals*

> 中文：*在环形中继器之后，扫描仪由 6 个 NaI 晶体组成*

Described below is an example of code appropriate for modeling a one ring scanner of NaI crystal with a curved shape:

> 中文：下面描述的是适用于对具有弯曲形状的 NaI 晶体的单环扫描仪进行建模的代码示例：

    # BASE = CPET SYSTEM 
    /gate/world/daughters/name CPET 
    /gate/world/daughters/insert cylinder 
    /gate/CPET/setMaterial Air 
    /gate/CPET/geometry/setRmax 60 cm 
    /gate/CPET/geometry/setRmin 0.0 cm 
    /gate/CPET/geometry/setHeight 35.0 cm 
    /gate/CPET/vis/forceWireframe

    # FIRST LEVEL = CRYSTAL 
    /gate/CPET/daughters/name crystal 
    /gate/CPET/daughters/insert cylinder 
    /gate/crystal/geometry/setRmax 47.5 cm 
    /gate/crystal/geometry/setRmin 45.0 cm 
    /gate/crystal/geometry/setHeight 25.6 cm 
    /gate/crystal/geometry/setPhiStart 0 deg 
    /gate/crystal/geometry/setDeltaPhi 60 deg

    # REPEAT THE CURVE SECTOR INTO THE WHOLE RING 
    /gate/crystal/repeaters/insert ring 
    /gate/crystal/ring/setRepeatNumber 6

    # CRYSTAL VOLUME IS MADE OF NAI 
    /gate/crystal/setMaterial NaI 
    /gate/crystal/vis/setColor green 

The object *crystal* is then attached to its corresponding component in the CPET system (level 1 : the sector level for CPET system - see previous section for details):

> 中文：然后，对象 *crystal* 被附加到 CPET 系统中的相应组件（级别 1：CPET 系统的扇区级别 - 有关详细信息，请参阅上一节）：

    /gate/systems/CPET/sector/attach crystal 

The crystals are set as sensitive detectors (see `the_crystalsd-label`):

> 中文：晶体被设置为敏感探测器（参见`the_crystalsd-label`）：

    /gate/crystal/attachCrystalSD 

The digitizer part (see `digitizer_modules-label`) is made of the *adder* module and some blurring module (see `digitizer_and_readout_parameters-label`).

> 中文：数字化仪部分（参见`digitizer_modules-label`）由*加法器*模块和一些模糊模块（参见`digitizer_and_readout_parameters-label`）组成。

<a id="ecat-埃卡特"></a>
### Ecat

**中文：埃卡特**

<a id="description-描述-4"></a>
#### Description

**中文：描述**

The ecat system is a simplified version of *cylindricalPET* and was named *ecat* because it is appropriate for modelling PET scanners from the **ECAT** family, from CPS Innovations (Knoxville, TN, U.S.A.). Such scanners are based on the block detector principle, consisting in an array of crystals, typically 8 x 8 read by few photomultipliers, typically 4. The blocks are organized along an annular geometry to yield multi-ring detectors.

> 中文：ecat 系统是 *cylindricalPET* 的简化版本，之所以命名为 *ecat*，是因为它适合对来自 CPS Innovations（诺克斯维尔、TN、U.S.A.）的 **ECAT** 系列的 PET 扫描仪进行建模。此类扫描仪基于块检测器原理，由晶体阵列组成，通常为 8 x 8，由几个光电倍增器（通常为 4 个）读取。这些块沿着环形几何形状组织，以产生多环检测器。

An example of macro with an ecat definition is provided in:

> 中文：具有 ecat 定义的宏示例如下：

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/PET/PET_Ecat_System.mac>

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/PET/PET_Ecat_System.mac>

The ecat system has only three hierarchical levels: one is for the entire detector (*base*), one for the block (*block*), and one for the crystals within the block (*crystal*).

> 中文：ecat 系统只有三个层级：一层用于整个探测器 (*base*)，一层用于块 (*block*)，一层用于块内的晶体 (*crystal*)。

In addition to the standard output modules (*ASCII* and *root*), two additional output modules are specifically associated to the *ecat* system, and correspond to sinogram formats. These are the *sinogram* and the *ecat7* output modules and are discussed in `sinogram_output-label` and `ecat7_output-label`.

> 中文：除了标准输出模块（*ASCII* 和 *root*）之外，还有两个附加输出模块专门与 *ecat* 系统关联，并且对应于正弦图格式。这些是 *sinogram* 和 *ecat7* 输出模块，在`sinogram_output-label`和`ecat7_output-label`中讨论。

<a id="use-使用-6"></a>
#### Use

**中文：使用**

Described below is an example of code for modeling a four block-ring scanner.

> 中文：下面描述的是用于对四块环扫描仪进行建模的代码示例。

It has to be named after the selected system (*ecat* here) and is defined as a volume daughter of the *world*. It has a ring shape and should include all detectors (see `EcatBase`):

> 中文：它必须以所选系统命名（此处为 *ecat*），并被定义为 *world* 的 volume 子系统。它具有环形形状，应包含所有探测器（参见`EcatBase`）：

    /gate/world/daughters/name ecat 
    /gate/world/daughters/insert cylinder 
    /gate/ecat/setMaterial Air 
    /gate/ecat/geometry/setRmax 442.0 mm 
    /gate/ecat/geometry/setRmin 412.0 mm 
    /gate/ecat/geometry/setHeight 155.2 mm 
    /gate/ecat/setTranslation 0.0 0.0 0.0 mm 

![Figure 9: EcatBase](../figures/EcatBase.jpg)

*Definition of the base*

> 中文：*基础的定义*

![Figure 10: EcatBlock](../figures/EcatBlock.jpg)

*Definition of the block*

> 中文：*块的定义*

The following commands set the size and the position of the first block within the base *ecat*. It is a rectangular parallelepiped and should include all crystals within a block. For a multiple block-ring system centered axially on the base *ecat*, the axial position of this first block should be set to zero (see `EcatBase`):

> 中文：以下命令设置基本 *ecat* 中第一个块的大小和位置。它是一个长方体，应包含一个块内的所有晶体。对于在底座 *ecat* 上轴向居中的多块环系统，第一个块的轴向位置应设置为零（参见`EcatBase`）：

    /gate/ecat/daughters/name block 
    /gate/ecat/daughters/insert box 
    /gate/block/placement/setTranslation 427.0 0.0 0.0 mm 
    /gate/block/geometry/setXLength 30.0 mm 
    /gate/block/geometry/setYLength 35.8 mm 
    /gate/block/geometry/setZLength 38.7 mm 
    /gate/block/setMaterial Air 

![Figure 11: EcatCrystal](../figures/EcatCrystal.jpg)

*Definition of the crystal*

> 中文：*晶体的定义*

The next commands set the size and the position of the first crystal within the *block*. For a crystal array centered on the *block*, the position of this first crystal should be at the center of the block (see `EcatCrystal`):

> 中文：接下来的命令设置*块*内第一个晶体的大小和位置。对于以*块*为中心的晶体阵列，第一个晶体的位置应位于块的中心（参见`EcatCrystal`）：

    /gate/block/daughters/name crystal 
    /gate/block/daughters/insert box 
    /gate/crystal/placement/setTranslation 0.0 0.0 0.0 mm 
    /gate/crystal/geometry/setXLength 30.0 mm 
    /gate/crystal/geometry/setYLength 4.4 mm 
    /gate/crystal/geometry/setZLength 4.75 mm 
    /gate/crystal/setMaterial BGO 

Finally, the crystal array is described. The sampling of the crystals within a block is defined, together with the size and the sampling of the crystal array within one block. The crystal array is centered on the position of the original crystal:

> 中文：最后，描述了晶体阵列。定义块内晶体的采样，以及块内晶体阵列的大小和采样。晶体阵列以原晶体的位置为中心：

    /gate/crystal/repeaters/insert cubicArray 
    /gate/crystal/cubicArray/setRepeatNumberX 1 
    /gate/crystal/cubicArray/setRepeatNumberY 8 
    /gate/crystal/cubicArray/setRepeatNumberZ 8 
    /gate/crystal/cubicArray/setRepeatVector 0. 4.45 4.80 mm 

To create the full scanner, the rings have then to be defined. The following commands set the number of blocks per block-ring and the number of block-rings. Multiple block-ring systems will be centered axially on the axial position of the original block:

> 中文：要创建完整的扫描仪，必须定义环。以下命令设置每个块环的块数和块环数。多个块环系统将在原始块的轴向位置上轴向居中：

    /gate/block/repeaters/insert linear 
    /gate/block/linear/setRepeatNumber 4 
    /gate/block/linear/setRepeatVector 0. 0. 38.8 mm 
    /gate/block/repeaters/insert ring 
    /gate/block/ring/setRepeatNumber 72 

This description results in a 4 block-ring scanner, *i.e.* a 32 crystal-ring scanner, with 576 crystals per crystal-ring.

> 中文：此描述导致 4 块环扫描仪，*i.e.* 32 晶体环扫描仪，每个晶体环有 576 个晶体。

Command lines are then used to attach the objects *block* and *crystal* to their corresponding components in the ecat system:

> 中文：然后使用命令行将对象 *block* 和 *crystal* 连接到 ecat 系统中相应的组件：

    systems/ecat/block/attach block 
    systems/ecat/crystal/attach crystal 

To detect events, the crystals are finally set as sensitive detectors (see `the_crystalsd-label`):

> 中文：为了检测事件，晶体最终被设置为敏感检测器（参见`the_crystalsd-label`）：

    /gate/crystal/attachCrystalSD 

The digitizer part (see `digitizer_modules-label`) can be the same as for the cylindricalPET system.

> 中文：数字化仪部分（参见`digitizer_modules-label`）可以与圆柱形PET系统相同。

<a id="ecataccel-ecat加速器"></a>
### ecatAccel

**中文：ecat加速器**

<a id="description-描述-5"></a>
#### Description

**中文：描述**

The ecatAccel system was introduced to model a new PET scanner family ECAT ACCEL (from CPS Innovations, Knoxville, TN, U.S.A.). The ecatAccel system differs from the ecat system by its geometrical shape : the detection blocks are arranged along a spherical ring whereas they are arranged along annular rings for the ecat system. As data processing and output format are highly dependent on the scanner geometry, it was necessary to introduce a new system even though it has many common features with the ecat system. The same hierarchical levels (base, block and crystal) as for the ecat system are used to describe the geometry of the ecatAccel system, and the same standard output modules (ASCII and root) and specific outputs (sinogram and ecat7) are also available. Please refer to `sinogram_output-label` and `ecat7_output-label` for further information on sinogram and ecat7 outputs for the ecatAccel system.

> 中文：引入 ecatAccel 系统是为了对新的 PET 扫描仪系列 ECAT ACCEL 进行建模（来自诺克斯维尔的CPS Innovations、TN、U.S.A.）。 ecatAccel 系统与 ecat 系统的几何形状不同：检测块沿球环排列，而 ecat 系统则沿圆环排列。由于数据处理和输出格式高度依赖于扫描仪的几何形状，因此有必要引入一个新系统，尽管它与 ecat 系统具有许多共同特征。与 ecat 系统相同的层次级别（基础、块和晶体）用于描述 ecatAccel 系统的几何形状，并且还提供相同的标准输出模块（ASCII和根）和特定输出（sinogram 和 ecat7）。有关 ecatAccel 系统的正弦图和 ecat7 输出的更多信息，请参阅`sinogram_output-label`和`ecat7_output-label`。

<a id="use-使用-7"></a>
#### Use

**中文：使用**

Described below is an example of code for modeling the ACCEL PET scanner of the BIOGRAPH-LSO (SIEMENS - CTI) PET-CT scanner.

> 中文：下面描述的是用于对BIOGRAPH-LSO(SIEMENS-CTI)PET-CT扫描仪的ACCELPET扫描仪建模的代码示例。

The scanner is named after the selected system (ecatAccel here) and is defined as a volume daughter of the world. As for the ecat system, it has a ring shape and should include all detectors (see `EcatBase`). For the BIOGRAPH, it can be described as follows:

> 中文：扫描仪以所选系统命名（此处为 ecatAccel），并被定义为世界的 volume 女儿。至于 ecat 系统，它具有环形形状并且应包括所有探测器（参见`EcatBase`）。对于BIOGRAPH，可以描述如下：

The base is described:

> 中文：底座描述为：

    /gate/world/daughters/name ecatAccel 
    /gate/world/daughters/insert cylinder 
    /gate/ecatAccel/setMaterial Air 
    /gate/ecatAccel/geometry/setRmax 437.0 mm 
    /gate/ecatAccel/geometry/setRmin 412.0 mm 
    /gate/ecatAccel/geometry/setHeight 162. mm 
    /gate/ecatAccel/setTranslation 0.0 0.0 0.0 mm

The block is then described: the size and the position of the first block are set within the base ecatAccel. As for the ecat system, it is a rectangular parallelepiped and should include all crystals within a block. For a multiple block-ring system centered axially on the base ecatAccel, the axial position of this first block should be set to zero:

> 中文：然后描述该块：第一个块的大小和位置在基本 ecatAccel 内设置。至于ecat系统，它是一个长方体，并且应该包括一个块内的所有晶体。对于在底座 ecatAccel 上轴向居中的多块环系统，第一个块的轴向位置应设置为零：

    /gate/ecatAccel/daughters/name block 
    /gate/ecatAccel/daughters/insert box 
    /gate/block/geometry/setXLength 51.6 mm 
    /gate/block/geometry/setYLength 25.0 mm 
    /gate/block/geometry/setZLength 51.6 mm 
    /gate/block/setMaterial Air 

The crystal geometry and settings are then specified. The following commands set the size and the position of the first crystal within the block. For a crystal array centered on the block, the position of this first crystal should be at the center of the block:

> 中文：然后指定晶体的几何形状和设置。以下命令设置块内第一个晶体的大小和位置。对于以块为中心的晶体阵列，第一个晶体的位置应位于块的中心：

    /gate/block/daughters/name crystal 
    /gate/block/daughters/insert box 
    /gate/crystal/placement/setTranslation 0.0 0.0 0.0 mm 
    /gate/crystal/geometry/setXLength 6.45 mm 
    /gate/crystal/geometry/setYLength 25.0 mm 
    /gate/crystal/geometry/setZLength 6.45 mm 
    /gate/crystal/setMaterial LSO 

Then the crystal array is described within a block. The crystal array will be centered on the position of the original crystal:

> 中文：然后在块内描述晶体阵列。晶体阵列将以原始晶体的位置为中心：

    /gate/crystal/repeaters/insert cubicArray 
    /gate/crystal/cubicArray/setRepeatNumberX 8 
    /gate/crystal/cubicArray/setRepeatNumberY 1 
    /gate/crystal/cubicArray/setRepeatNumberZ 8 
    /gate/crystal/cubicArray/setRepeatVector 6.45 0.0 6.45 mm 

Finally, the different rings of the scanner are described. The number of blocks per block-ring (command setRepeatNumberWithTheta) is indicated as well as the number of block-rings (command setRepeatNumberWithPhi). The angle between two adjacent blocks in a block-ring is set with the command setThetaAngle and the angle between two adjacent blocks belonging to two neighbouring rings in the axial direction is set with the command setPhiAngle. Multiple block-ring will be centered axially on the axial position of the original block:

> 中文：最后，描述了扫描仪的不同环。指示每个块环的块数（命令 setRepeatNumberWithTheta）以及块环的数量（命令 setRepeatNumberWithPhi）。块环中两个相邻块之间的角度用命令 setThetaAngle 设置，属于轴向方向上两个相邻环的两个相邻块之间的角度用命令 setPhiAngle 设置。多个挡块环将在原始挡块的轴向位置上轴向居中：

    /gate/block/repeaters/insert sphere 
    /gate/block/sphere/setRadius 424.5 mm 
    /gate/block/sphere/setRepeatNumberWithTheta 3ionSource 
    /gate/block/sphere/setRepeatNumberWithPhi 48 
    /gate/block/setThetaAngle 7.5 deg 
    /gate/block/setPhiAngle 7.5 deg 

This description results in a 3 block-ring scanner, i.e. a 24 crystal-ring scanner, with 384 crystals per crystal-ring.

> 中文：该描述产生了 3 块环扫描仪，i.e。 24个水晶环扫描仪，每个水晶环有384个水晶。

The objects block and crystal are attached to their corresponding components in the ecatAccel system:

> 中文：对象块和水晶附加到 ecatAccel 系统中相应的组件上：

    /gate/systems/ecatAccel/block/attach block 
    /gate/systems/ecatAccel/crystal/attach crystal 

The sensitive detector is set to the crystals as for the ecat system and the digitizer part remains the same as for the cylindricalPET system.

> 中文：对于 ecat 系统，敏感探测器设置在晶体上，数字转换器部分与圆柱形 PET 系统相同。

<a id="opet-opet"></a>
### OPET

**中文：OPET**

<a id="description-描述-6"></a>
#### Description

**中文：描述**

The OPET system was introduced to model a new PET prototype.

> 中文：引入OPET系统来模拟新的PET原型。

<a id="use-使用-8"></a>
#### Use

**中文：使用**

Described below is an example of code for modeling the OPET PET scanner:

> 中文：下面描述的是用于对 OPET PET 扫描仪进行建模的代码示例：

    # R S E C T O R (Create a box to put the crystals in: one PMT) 
    /gate/OPET/daughters/name rsector 
    /gate/OPET/daughters/insert box 
    /gate/rsector/placement/setTranslation 20.4955 0 0 mm 
    /gate/rsector/geometry/setXLength 10 mm 
    /gate/rsector/geometry/setYLength 17.765 mm 
    /gate/rsector/geometry/setZLength 17.765 mm 
    /gate/rsector/setMaterial Air 
    /gate/rsector/vis/setVisible False 
    /gate/rsector/vis/forceWireframe 
    /gate/rsector/vis/setColor yellow

    # M O D U L E (Make a box for one row of 8 crystals) 
    /gate/rsector/daughters/name module 
    /gate/rsector/daughters/insert box 
    /gate/module/geometry/setXLength 10 mm 
    /gate/module/geometry/setYLength 17.765 mm 
    /gate/module/geometry/setZLength 2.162 mm 
    /gate/module/setMaterial Air 
    /gate/module/vis/setVisible False 
    /gate/module/vis/forceWireframe 
    /gate/module/vis/setColor black

    # Daughter crystal inside mother crystal 
    /gate/module/daughters/name crystal0 
    /gate/module/daughters/insert box 
    /gate/crystal0/geometry/setXLength 10 mm 
    /gate/crystal0/geometry/setYLength 2.1620 mm 
    /gate/crystal0/geometry/setZLength 2.1620 mm 
    /gate/crystal0/placement/setTranslation 0. -7.8015 0. mm 
    /gate/crystal0/setMaterial Air 
    /gate/crystal0/vis/setColor black 
    /gate/crystal0/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal0/daughters/name LSO0 
    /gate/crystal0/daughters/insert wedge 
    /gate/LSO0/geometry/setXLength 10 mm 
    /gate/LSO0/geometry/setNarrowerXLength 8.921 mm 
    /gate/LSO0/geometry/setYLength 2.1620 mm 
    /gate/LSO0/geometry/setZLength 2.1620 mm 
    /gate/LSO0/placement/setRotationAxis 0 1 0 
    /gate/LSO0/placement/setRotationAngle 180 deg 
    /gate/LSO0/placement/setTranslation 0.2698 0. 0. mm 
    /gate/LSO0/setMaterial BGO 
    /gate/LSO0/vis/setColor yellow

    # Daughter crystal inside mom crystal 
    /gate/module/daughters/name crystal1 
    /gate/module/daughters/insert box 
    /gate/crystal1/geometry/setXLength 10 mm 
    /gate/crystal1/geometry/setYLength 2.1620 mm 
    /gate/crystal1/geometry/setZLength 2.1620 mm 
    /gate/crystal1/placement/setTranslation 0. -5.5725 0. mm 
    /gate/crystal1/setMaterial Air 
    /gate/crystal1/vis/setColor magenta 
    /gate/crystal1/vis/forceWireframe 
    /gate/crystal1/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal1/daughters/name LSO1 
    /gate/crystal1/daughters/insert wedge 
    /gate/LSO1/geometry/setXLength 8.921 mm 
    /gate/LSO1/geometry/setNarrowerXLength 8.193 mm 
    /gate/LSO1/geometry/setYLength 2.1620 mm 
    /gate/LSO1/geometry/setZLength 2.1620 mm 
    /gate/LSO1/placement/setRotationAxis 0 1 0 
    /gate/LSO1/placement/setRotationAngle 180 deg 
    /gate/LSO1/placement/setTranslation 0.7215 0. 0. mm 
    /gate/LSO1/setMaterial BGO 
    /gate/LSO1/vis/setColor red

    # Daughter crystal inside mom crystal 
    /gate/module/daughters/name crystal2 
    /gate/module/daughters/insert box 
    /gate/crystal2/geometry/setXLength 10 mm 
    /gate/crystal2/geometry/setYLength 2.1620 mm 
    /gate/crystal2/geometry/setZLength 2.1620 mm 
    /gate/crystal2/placement/setTranslation 0. -3.3435 0. mm 
    /gate/crystal2/setMaterial Air 
    /gate/crystal2/vis/setColor black 
    /gate/crystal2/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal2/daughters/name LSO2 
    /gate/crystal2/daughters/insert wedge 
    /gate/LSO2/geometry/setXLength 8.193 mm 
    /gate/LSO2/geometry/setNarrowerXLength 7.773 mm 
    /gate/LSO2/geometry/setYLength 2.1620 mm 
    /gate/LSO2/geometry/setZLength 2.1620 mm 
    /gate/LSO2/placement/setRotationAxis 0 1 0 
    /gate/LSO2/placement/setRotationAngle 180 deg 
    /gate/LSO2/placement/setTranslation 1.0085 0. 0. mm 
    /gate/LSO2/setMaterial BGO 
    /gate/LSO2/vis/setColor green

    # Daughter crystal inside mom crystal 
    /gate/module/daughters/name crystal3 
    /gate/module/daughters/insert box 
    /gate/crystal3/geometry/setXLength 10 mm 
    /gate/crystal3/geometry/setYLength 2.1620 mm 
    /gate/crystal3/geometry/setZLength 2.1620 mm 
    /gate/crystal3/placement/setTranslation 0. -1.1145 0. mm 
    /gate/crystal3/setMaterial Air #
    /gate/crystal3/vis/forceWireframe 
    /gate/crystal3/vis/setColor black 
    /gate/crystal3/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal3/daughters/name LSO3 
    /gate/crystal3/daughters/insert wedge 
    /gate/LSO3/geometry/setXLength 7.773 mm 
    /gate/LSO3/geometry/setNarrowerXLength 7.637 mm 
    /gate/LSO3/geometry/setYLength 2.1620 mm 
    /gate/LSO3/geometry/setZLength 2.1620 mm 
    /gate/LSO3/placement/setRotationAxis 0 1 0 
    /gate/LSO3/placement/setRotationAngle 180 deg 
    /gate/LSO3/placement/setTranslation 1.1475 0. 0. mm 
    /gate/LSO3/setMaterial BGO 
    /gate/LSO3/vis/setColor blue

    # Daughter crystal inside mom crystal 
    /gate/module/daughters/name /gate/crystal4/ 
    /gate/module/daughters/insert box 
    /gate/crystal4//geometry/setXLength 10 mm 
    /gate/crystal4//geometry/setYLength 2.1620 mm 
    /gate/crystal4//geometry/setZLength 2.1620 mm 
    /gate/crystal4//placement/setTranslation 0. 1.1145 0. mm 
    /gate/crystal4//setMaterial Air 
    /gate/crystal4//vis/setColor black 
    /gate/crystal4//vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal4//daughters/name /gate/LSO4 
    /gate/crystal4//daughters/insert wedge 
    /gate/LSO4/geometry/setXLength 7.773 mm 
    /gate/LSO4/geometry/setNarrowerXLength 7.637 mm 
    /gate/LSO4/geometry/setYLength 2.1620 mm 
    /gate/LSO4/geometry/setZLength 2.1620 mm 
    /gate/LSO4/placement/setRotationAxis 0 0 1 
    /gate/LSO4/placement/setRotationAngle 180 deg 
    /gate/LSO4/placement/setTranslation 1.1475 0. 0. mm 
    /gate/LSO4/setMaterial BGO 
    /gate/LSO4/vis/setColor blue

    # Daughter crystal1 inside mom crystal 
    /gate/module/daughters/name crystal5 
    /gate/module/daughters/insert box 
    /gate/crystal5/geometry/setXLength 10 mm 
    /gate/crystal5/geometry/setYLength 2.1620 mm 
    /gate/crystal5/geometry/setZLength 2.1620 mm 
    /gate/crystal5/placement/setTranslation 0. 3.3435 0. mm 
    /gate/crystal5/setMaterial Air 
    /gate/crystal5/vis/setColor black 
    /gate/crystal5/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal5/daughters/name LSO5 
    /gate/crystal5/daughters/insert wedge 
    /gate/LSO5/geometry/setXLength 8.193 mm 
    /gate/LSO5/geometry/setNarrowerXLength 7.773 mm 
    /gate/LSO5/geometry/setYLength 2.1620 mm 
    /gate/LSO5/geometry/setZLength 2.1620 mm 
    /gate/LSO5/placement/setRotationAxis 0 0 1 
    /gate/LSO5/placement/setRotationAngle 180 deg 
    /gate/LSO5/placement/setTranslation 1.0085 0. 0. mm 
    /gate/LSO5/setMaterial BGO 
    /gate/LSO5/vis/setColor green

    # Daughter crystal1 inside mom crystal 
    /gate/module/daughters/name /gate/crystal6 
    /gate/module/daughters/insert box 
    /gate/crystal6/geometry/setXLength 10 mm 
    /gate/crystal6/geometry/setYLength 2.1620 mm 
    /gate/crystal6/geometry/setZLength 2.1620 mm 
    /gate/crystal6/placement/setTranslation 0. 5.5725 0. mm 
    /gate/crystal6/setMaterial Air 
    /gate/crystal6/vis/forceWireframe 
    /gate/crystal6/vis/setColor black 
    /gate/crystal6/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal6/daughters/name /gate/LSO6 
    /gate/crystal6/daughters/insert wedge 
    /gate/LSO6/geometry/setXLength 8.921 mm 
    /gate/LSO6/geometry/setNarrowerXLength 8.193 mm 
    /gate/LSO6/geometry/setYLength 2.1620 mm 
    /gate/LSO6/geometry/setZLength 2.1620 mm 
    /gate/LSO6/placement/setRotationAxis 0 0 1 
    /gate/LSO6/placement/setRotationAngle 180 deg 
    /gate/LSO6/placement/setTranslation 0.7215 0. 0. mm 
    /gate/LSO6/setMaterial BGO 
    /gate/LSO6/vis/setColor red

    # Daughter crystal1 inside mom crystal 
    /gate/module/daughters/name /gate/crystal7 
    /gate/module/daughters/insert box 
    /gate/crystal7/geometry/setXLength 10 mm 
    /gate/crystal7/geometry/setYLength 2.1620 mm 
    /gate/crystal7/geometry/setZLength 2.1620 mm 
    /gate/crystal7/placement/setTranslation 0. 7.8015 0. mm 
    /gate/crystal7/setMaterial Air 
    /gate/crystal7/vis/forceWireframe 
    /gate/crystal7/vis/setColor black 
    /gate/crystal7/vis/setVisible false

    # L A Y E R (Put the LSO in the small box) 
    /gate/crystal7/daughters/name /gate/LSO7 
    /gate/crystal7/daughters/insert wedge 
    /gate/LSO7/geometry/setXLength 10 mm 
    /gate/LSO7/geometry/setNarrowerXLength 9.07 mm 
    /gate/LSO7/geometry/setYLength 2.1620 mm 
    /gate/LSO7/geometry/setZLength 2.1620 mm 
    /gate/LSO7/placement/setTranslation 0.2698 0. 0. mm 
    /gate/LSO7/placement/setRotationAxis 0 0 1 
    /gate/LSO7/placement/setRotationAngle 180 deg 
    /gate/LSO7/setMaterial BGO 
    /gate/LSO7/vis/setColor yellow

    # Repeat 8 time the level2 to get 8 rings (Z direction) 
    /gate/module/repeaters/insert linear 
    /gate/module/linear/setRepeatNumber 8 
    /gate/module/linear/setRepeatVector 0. 0. 2.2275 mm

    /gate/rsector/repeaters/insert ring 
    /gate/rsector/ring/setRepeatNumber 6

    /gate/OPET/placement/setRotationAxis 0 0 1 #
    /gate/OPET/placement/setRotationAngle 30 deg

    # A T T A C H S Y S T E M
    /gate/systems/OPET/rsector/attach rsector 
    /gate/systems/OPET/module/attach module 
    /gate/systems/OPET/layer0/attach LSO0 
    /gate/systems/OPET/layer1/attach LSO1 
    /gate/systems/OPET/layer2/attach LSO2 
    /gate/systems/OPET/layer3/attach LSO3 
    /gate/systems/OPET/layer4/attach /gate/LSO4 
    /gate/systems/OPET/layer5/attach LSO5 
    /gate/systems/OPET/layer6/attach /gate/LSO6 
    /gate/systems/OPET/layer7/attach /gate/LSO7

    #A T T A C H L A Y E R SD : definition of your sensitive detector 
    /gate/LSO0/attachCrystalSD 
    /gate/LSO1/attachCrystalSD 
    /gate/LSO2/attachCrystalSD 
    /gate/LSO3/attachCrystalSD 
    /gate/LSO4/attachCrystalSD 
    /gate/LSO5/attachCrystalSD 
    /gate/LSO6/attachCrystalSD 
    /gate/LSO7/attachCrystalSD

`OPET2-1` shows the final OPET scanner.

> 中文：`OPET2-1` 显示最终的OPET 扫描仪。

![Figure 12: OPET2-1](../figures/OPET2.jpg)

*The OPET scanner*

> 中文：*OPET扫描仪*

<a id="specthead-specthead"></a>
### SPECTHead

**中文：SPECTHead**

<a id="description-描述-7"></a>
#### Description

**中文：描述**

*SPECTHead* is a SPECT system appropriate to model SPECT dedicated scanners within GATE. The main reason for specifying SPECThead is that it can be coupled to the InterFile output which is discussed in `interfile_output_of_projection_set-label`. An example macro defining a typical SPECT scanner can be found in:

> 中文：*SPECTHead* 是SPECT系统，适用于GATE内的SPECT专用扫描仪模型。指定SPECThead的主要原因是它可以耦合到InterFile输出，这在`interfile_output_of_projection_set-label`中讨论。定义典型SPECT扫描仪的示例宏可以在以下位置找到：

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/SPECT/SPECT.mac>

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/SPECT/SPECT.mac>

wherein the specific Interfile output module is called.

> 中文：其中调用特定的Interfile输出模块。

A SPECThead system is a box-shaped geometry element and consists of three hierarchic levels:

> 中文：SPECThead系统是一个盒形几何元素，由三个层次结构级别组成：

- **base** which is always attached to the volume SPECThead, which is a dedicated word.
- **crystal** which is coupled to the main detector block.
- **pixel** which can be used for modeling a pixelated detector.

中文：
- **base** 始终附加在 volume SPECThead 后面，这是一个专用词。
- **晶体**，耦合到主探测器块。
- **像素** 可用于对像素化探测器进行建模。

If a uniform detector block is being used, then the *crystal* material should be that of the detector. If the detector is pixelated, then the *pixel* material definition should correspond to the detector material, while the crystal material can be anything non-specific.

> 中文：如果使用统一的探测器模块，则“晶体”材料应为探测器的材料。如果探测器是像素化的，则*像素*材料定义应对应于探测器材料，而晶体材料可以是任何非特定的材料。

<a id="use-使用-9"></a>
#### Use

**中文：使用**

Below is part of the SPECT benchmark macro, which is distributed with the GATE software, and which involves the SPECTHead system:

> 中文：以下是SPECT基准宏的一部分，它与GATE软件一起分发，并且涉及SPECTHead系统：

    # World
    # Define the world dimensions
    /gate/world/ dimensions 
    /gate/world/geometry/setXLength 100 cm 
    /gate/world/geometry/setYLength 100 cm 
    /gate/world/geometry/setZLength 100 cm

    # SPECThead is the name of the predefined SPECT system 

    # Create the SPECT system, which will yield 
    # an Interfile output of the projection data 
    /gate/world/daughters/name /gate/SPECThead 
    /gate/world/daughters/insert box

    # Define the dimensions 
    /gate/SPECThead/geometry/setXLength 7. cm 
    /gate/SPECThead/geometry/setYLength 21. cm 
    /gate/SPECThead/geometry/setZLength 30. cm

    # Define the position 
    /gate/SPECThead/placement/setTranslation 20.0 0. 0. cm

    # Set the material associated with the main volume 
    /gate/SPECThead/setMaterial Air

    # Replicate the head (around the Z axis by default)
    # to get a hypothetical four-headed system 
    /gate/SPECThead/repeaters/insert ring 
    /gate/SPECThead/ring/setRepeatNumber 4 
    /gate/SPECThead/ring/setAngularPitch 90. deg

    #  Define the rotation speed of the head 
    #  Define the orbiting around the Z axis 
    /gate/SPECThead/moves/insert orbiting 
    /gate/SPECThead/orbiting/setSpeed 0.15 deg/s 
    /gate/SPECThead/orbiting/setPoint1 0 0 0 cm 
    /gate/SPECThead/orbiting/setPoint2 0 0 1 cm

    # Define visualisation options 
    /gate/SPECThead/vis/forceWireframe

    # Collimator
    # Create a full volume defining the shape of
    # the collimator (typical for SPECT) 
    /gate/SPECThead/daughters/name /gate/collimator 
    /gate/SPECThead/daughters/insert box

    # Define the dimensions of the collimator volume 
    /gate/collimator/geometry/setXLength 3. cm 
    /gate/collimator/geometry/setYLength 19. cm 
    /gate/collimator/geometry/setZLength 28. cm

    # Define the position of the collimator volume 
    /gate/collimator/placement/setTranslation -2. 0. 0. cm

    # Set the material of the collimator volume 
    /gate/collimator/setMaterial Lead

    # Define some visualisation options 
    /gate/collimator/vis/setColor red 
    /gate/collimator/vis/forceWireframe

    # Insert the first hole of air in the collimator 
    /gate/collimator/daughters/name /gate/hole 
    /gate/collimator/daughters/insert hexagone 
    /gate/hole/geometry/setHeight 3. cm 
    /gate/hole/geometry/setRadius .15 cm 
    /gate/hole/placement/setRotationAxis 0 1 0 
    /gate/hole/placement/setRotationAngle 90 deg 
    /gate/hole/setMaterial Air

    # Repeat the hole in an array 
    /gate/hole/repeaters/insert cubicArray 
    /gate/hole/cubicArray/setRepeatNumberX 1 
    /gate/hole/cubicArray/setRepeatNumberY 52 
    /gate/hole/cubicArray/setRepeatNumberZ 44 
    /gate/hole/cubicArray/setRepeatVector 0. 0.36 0.624 cm 

    # Repeat linearly these holes 
    /gate/hole/repeaters/insert linear 
    /gate/hole/linear/setRepeatNumber 2 
    /gate/hole/linear/setRepeatVector 0. 0.18 0.312 cm 
    /gate/hole/attachPhantomSD

    # Crystal 
    # Create the crystal volume 
    /gate/SPECThead/daughters/name crystal 
    /gate/SPECThead/daughters/insert box

    # Define the dimensions of the crystal volume 
    /gate/crystal/geometry/setXLength 1. cm 
    /gate/crystal/geometry/setYLength 19. cm 
    /gate/crystal/geometry/setZLength 28. cm

    # Define the position of the crystal volume 
    /gate/crystal/placement/setTranslation 0. 0. 0. cm

    # Set the material associated with the crystal volume 
    /gate/crystal/setMaterial NaI 
    /gate/crystal/attachCrystalSD

    # The SPECThead system is made of three levels: base (for the head), 
    #crystal (for the crystal and crystal matrix) and pixel 
    #(for individual crystals for pixelated gamma camera)

    /gate/systems/SPECThead/crystal/attach crystal

    # Look at the system 
    /gate/systems/SPECThead/describe

![Figure 13: bench3](../figures/Bench3.jpg)

*Example of a hypothetical four-headed SPECThead system. The detectors are not pixelated in this example*

> 中文：*假设的四头SPECThead系统示例。本例中探测器未像素化*

<a id="modelling-the-collimator-准直器建模"></a>
#### Modelling the collimator

**中文：准直器建模**

SPECT systems need collimator. A parameterized collimator setup was developed for both parallel hole collimators and fan beam collimators. It is based on the GEANT4 replica system in which a single volume represents multiple copies of a volume (the air holes) within its mother volume (the collimator itself). SPECT collimator geometries are built using this approach in less than a second.

> 中文：SPECT系统需要准直器。为平行孔准直器和扇形光束准直器开发了参数化准直器设置。它基于GEANT4复制系统，其中单个volume代表其母volume（准直器本身）内的volume（气孔）的多个副本。 SPECT 使用这种方法可以在不到一秒的时间内构建准直器几何形状。

Example for parallel hole collimators:

> 中文：平行孔准直器示例：

    /gate/SPECThead/daughters/name colli 

    #specify that the parallel beam collimator setup must be used
    /gate/SPECThead/daughters/insert parallelbeam 

    #set the collimator material
    /gate/colli/setMaterialName Lead

    #set the collimator dimensions
    /gate/colli/geometry/setDimensionX 70 cm
    /gate/colli/geometry/setDimensionY 80 cm

    #set the thickness of the collimator
    /gate/colli/geometry/setHeight 3 cm

    #specify the hole radius
    /gate/colli/geometry/setInnerRadius 0.5 cm

    #set the septal thickness to the required distance between the holes
    /gate/colli/geometry/setSeptalThickness 0.2 cm 
    /gate/colli/placement/alignToX
    /gate/colli/placement/setRotationAxis 0 0 1
    /gate/colli/placement/setRotationAngle -90 deg

**! Fan Beam option is out of order - Should be debug ASAP !**

> 中文：**！扇形光束选项发生故障 - 应该进行调试 ASAP !**

Example of code for modelling fanbeam collimators:

> 中文：扇形束准直器建模的代码示例：

    /gate/SPECThead/daughters/name fanbeam
    /gate/SPECThead/daughters/insert collimator

    #set the material for the collimator
    /gate/fanbeam/setMaterial Lead #define the X and Y size of the collimator
    /gate/fanbeam/geometry/setDimensionY 53.5 cm
    /gate/fanbeam/geometry/setDimensionX 25.0 cm

    #specify the focal length
    /gate/fanbeam/geometry/setFocalDistanceY 0.0 cm
    /gate/fanbeam/geometry/setFocalDistanceX 35.0 cm

    #specify the thickness of the collimator
    /gate/fanbeam/geometry/setHeight 5.8 cm

    #set the septal thickness to the required distance between the holes
    /gate/fanbeam/geometry/setSeptalThickness 0.8 cm

    #specify the hole radius
    /gate/fanbeam/geometry/setInnerRadius 1.70 cm
    /gate/fanbeam/placement/setRotationAxis 0 0 1 
    /gate/fanbeam/placement/setRotationAngle -90 deg 
    /gate/fanbeam/vis/setColor blue
    /gate/fanbeam/vis/forceWireframe

<a id="modelling-a-parametrized-pinhole-collimator-参数化针孔准直器建模"></a>
#### Modelling a parametrized pinhole collimator

**中文：参数化针孔准直器建模**

Since Gate9.2 it is possible to define a parameterized pinhole collimator with the class GateParameterisedPinholeCollimator. The description of calculations and some additional information of the class can be found here:

> 中文：从 Gate9.2 开始，可以定义 GateParameterisedPinholeCollimator 类的参数化针孔准直器。计算的描述和该类的一些附加信息可以在这里找到：

<https://github.com/kochebina/ParametrisedPinholeCollimator/blob/main/PinholeCollimatorClass/GATE_PinholeCollimatorClass.pdf>

> 中文：<https://github.com/kochebina/ParametrisedPinholeCollimator/blob/main/PinholeCollimatorClass/GATE_PinholeCollimatorClass.pdf>

Example of GATE macros for a preclinical SPECT scanner with four heads and mutlipihole collimators is also here:

> 中文：用于具有四个头和多孔准直器的临床前 SPECT 扫描仪的 GATE 宏示例也位于此处：

<https://github.com/kochebina/ParametrisedPinholeCollimator/tree/main/macros>

> 中文：<https://github.com/kochebina/ParametrisedPinholeCollimator/tree/main/macros>

![Figure 14:nanoSPECT_pinhole](../figures/nanoSPECT_pinhole.png)

Example of nanoSPECT camera with four heads and pinhole collimators.

> 中文：具有四个头和针孔准直器的 nanoSPECT 相机示例。

In order to use pinhole collimator one should do:

> 中文：为了使用针孔准直器，应该这样做：

    /gate/SPECThead/daughters/name colli
    /gate/SPECThead/daughters/insert pinhole_collimator

The geometry of a pinhole collimator is defined as a G4-pyramid with two subtracted cones to form one pinhole. Each pinhole is a superposition of two cones drilled from each side of a collimator. The pyramid is defied with mac options:

> 中文：针孔准直器的几何形状被定义为一个 G4 金字塔，其中两个减锥体形成一个针孔。每个针孔都是从准直器两侧钻出的两个锥体的叠加。金字塔是用 mac 选项来反抗的：

    /gate/colli/geometry/setDimensionX1 80 mm
    /gate/colli/geometry/setDimensionY1 84 mm
    /gate/colli/geometry/setDimensionX2 80 mm
    /gate/colli/geometry/setDimensionY2 84 mm
    /gate/colli/geometry/setHeight 10 mm

The collimator rotation radius, i.e. distance from the center of field of view to the pinholes center is defined as:

> 中文：准直器旋转半径，i.e。视场中心到针孔中心的距离定义为：

    /gate/colli/geometry/setRotRadius 45 mm

![Figure 15:pinhole_rot_radius](../figures/pinhole_rot_radius.png)

The pinholes are defined with an option file:

> 中文：针孔是用选项文件定义的：

    /gate/colli/geometry/input mac/APT2.pin

The structure of the option file, APT2.pin, is the following (an example could be found in Table below):

> 中文：选项文件APT2.pin的结构如下（示例见下表）：

    [NAME OF COLLIMATOR]
    Number of pinholes
    x y diameter cone_angle/alpha x_focal y_focal

where x and y are the coordinates of a pinhole center, diameter is the size of the pinhole (also at the center position), cone_angle is an opening or apex angle of the cones, focal point x and y are illustrated in the figure below.

> 中文：其中x和y是针孔中心的坐标，直径是针孔的尺寸（也在中心位置），cone_angle是锥体的开口角或顶角，焦点x和y如下图所示。

![Figure 16: pinhole_for_option_file](../figures/pinhole_for_option_file.png)

Example of .pin file:

> 中文：.pin 文件示例：

    # x     y   dia angle x_focal y_focal
    [APT2]
    9
    28.898  11.949  2.5 7.5 20.0002  0
    25.19   0       2.5 7.5 15.0274  0
    21.464  -11.949 2.5 7.5 10.0315  0
    3.743   11.949  2.5 7.5 5.01876  0
    0       0       2.5 7.5 0        0
    -3.743  -11.949 2.5 7.5 -5.01876 0
    -21.464 11.949  2.5 7.5 -10.0315 0
    -25.19  0       2.5 7.5 -15.0274 0
    -28.898 -11.949 2.5 7.5 -20.0002 0

In this Table one can find a description of an APT2 collimator with 9 holes. The diameter of pinholes (at the center) is 2.5 mm, the opening cone angle is 7.5 degree. The x and y coordinates are the centers of the pinholes. The focal coordinates are illustrated in figure above.

> 中文：在此表中可以找到对 9 孔 APT2 准直器的描述。针孔（中心）直径为2.5毫米，开口锥角为7.5度。 x 和 y 坐标是针孔的中心。焦点坐标如上图所示。

The most tricky part is to obtain the .pin file. An example of how it could be done can also be found in this document:

> 中文：最棘手的部分是获取 .pin 文件。还可以在本文档中找到如何完成此操作的示例：

<https://github.com/kochebina/ParametrisedPinholeCollimator/blob/main/PinholeCollimatorClass/GATE_PinholeCollimatorClass.pdf>

> 中文：<https://github.com/kochebina/ParametrisedPinholeCollimator/blob/main/PinholeCollimatorClass/GATE_PinholeCollimatorClass.pdf>

<a id="septal-penetration-隔膜穿透"></a>
#### Septal Penetration

**中文：隔膜穿透**

If one wants to record, for every photon detected, how many times they crossed the collimator septa, the command recordSeptalPenetration must be turned on (default value is false) and the septal volume name must be attached to a PhantomSD:

> 中文：如果想要记录检测到的每个光子穿过准直器隔片的次数，则必须打开命令 recordSeptalPenetration（默认值为 false），并且隔片 volume 名称必须附加到 PhantomSD：

    /gate/output/analysis/recordSeptalPenetration true
    /gate/output/analysis/setSeptalVolumeName collimator

If the septal volume name does not exist, the simulation is aborted.

> 中文：如果间隔 volume 名称不存在，则 simulation 将中止。

<a id="opticalsystem-opticalsystem"></a>
### OpticalSystem

**中文：OpticalSystem**

<a id="description-描述-8"></a>
#### Description

**中文：描述**

*OpticalSystem* is appropriate to model Optical Imaging within GATE. An example macro defining a typical Optical Imaging system can be found in:

> 中文：*OpticalSystem* 适用于 GATE 内的光学成像建模。定义典型光学成像系统的示例宏可以在以下位置找到：

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/Optical/Optical_System.mac>

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/Optical/Optical_System.mac>

An OpticalSystem is a box-shaped geometry element and consists of three hierarchic levels:

> 中文：OpticalSystem 是一个盒形几何元素，由三个层次结构级别组成：

- **base** which is always attached to the volume OpticalSystem.
- **crystal** which is coupled to the main detector block.
- **pixel** which can be used for modeling a pixelated detector.

中文：
- **底座** 始终连接到 volume OpticalSystem。
- **晶体**，耦合到主探测器块。
- **像素** 可用于对像素化探测器进行建模。

![Figure 14: OpticalImaging](../figures/OpticalImaging.jpg)

*Example of a hypothetical OpticalImaging pixelated system. A pixelated camera is simulated in red. The additional volume in yellow could represent some electronic board.*

> 中文：*假设的OpticalImaging像素化系统的示例。像素化相机以红色模拟。黄色的附加volume可以代表一些电子板。*

<a id="use-使用-10"></a>
#### Use

**中文：使用**

Below is part of the Optical Imaging benchmark macro, which is distributed with the GATE softwar:

> 中文：以下是光学成像基准宏的一部分，随GATE软件一起分发：

    # World
    # Define the world dimensions
    /gate/world/geometry/setXLength       100. cm
    /gate/world/geometry/setYLength       100. cm
    /gate/world/geometry/setZLength       100. cm
    /gate/world/setMaterial               Air

    # Create the Optical Imaging system, which will yield 
    # a binary output of the projection data 
    /gate/world/daughters/name                      OpticalSystem
    /gate/world/daughters/insert                    box

    # Define the dimensions, position and material 
    /gate/OpticalSystem/geometry/setXLength         10.5 cm
    /gate/OpticalSystem/geometry/setYLength         10.5 cm
    /gate/OpticalSystem/geometry/setZLength         2.0 cm
    /gate/OpticalSystem/placement/setTranslation    0 0 0 cm
    /gate/OpticalSystem/setMaterial                 Air

    # Define pixelated detector: 
    /gate/OpticalSystem/daughters/name              crystal
    /gate/OpticalSystem/daughters/insert            box
    /gate/crystal/geometry/setXLength               10.5 cm
    /gate/crystal/geometry/setYLength               10.5 cm
    /gate/crystal/geometry/setZLength               1.0 cm
    /gate/crystal/placement/setTranslation          0 0 -0.5 cm
    /gate/crystal/setMaterial                       Air
    /gate/crystal/vis/forceWireframe                1
    /gate/systems/OpticalSystem/crystal/attach      crystal

    /gate/crystal/daughters/name                    pixel
    /gate/crystal/daughters/insert                  box
    /gate/pixel/geometry/setXLength                 2.0  cm
    /gate/pixel/geometry/setYLength                 2.0  cm
    /gate/pixel/geometry/setZLength                 1.0 cm
    /gate/pixel/setMaterial                         Air
    /gate/pixel/placement/setTranslation            0 0 0 cm
    /gate/pixel/vis/setColor                        red
    /gate/pixel/repeaters/insert                    cubicArray
    /gate/pixel/cubicArray/setRepeatNumberX         5
    /gate/pixel/cubicArray/setRepeatNumberY         5
    /gate/pixel/cubicArray/setRepeatNumberZ         1
    /gate/pixel/cubicArray/setRepeatVector          2.1 2.1 0 cm
    /gate/pixel/vis/forceSolid           
    /gate/pixel/attachCrystalSD
    /gate/systems/OpticalSystem/pixel/attach        pixel

    # Define an additional volume behind the pixels
    /gate/OpticalSystem/daughters/name              Electronics
    /gate/OpticalSystem/daughters/insert            box
    /gate/Electronics/geometry/setXLength           10.5  cm
    /gate/Electronics/geometry/setYLength           10.5  cm
    /gate/Electronics/geometry/setZLength           1.0 cm
    /gate/Electronics/setMaterial                   Air                  
    /gate/Electronics/placement/setTranslation      0 0 0.5 cm
    /gate/Electronics/vis/setColor                  yellow
    /gate/Electronics/vis/forceSolid

<a id="how-to-define-a-multi-system-detector-如何定义多系统探测器"></a>
## How to define a multi-system detector

**中文：如何定义多系统探测器**

To simulate a multi-system device consisting of several detectors (PET,SPECT,CT,..) you need to add in your macro special commands as explained below. This will allow you to simultaneously register Hits inside every detector.

> 中文：要模拟由多个探测器（PET、SPECT、CT、..）组成的多系统设备，您需要在宏中添加特殊命令，如下所述。这将允许您同时注册每个检测器内的命中。

<a id="defining-the-systems-定义系统"></a>
### Defining the systems

**中文：定义系统**

The standard definition of a GATE system is done according to the command:

> 中文：GATE系统的标准定义是根据以下命令完成的：

    /gate/world/daughters/name  SystemName

Where SystemName must be one of available system names in GATE (see `system_tab`). Unfortunately, defining a system with this command prevent you to insert more than one system of the same type. Another method has been inserted in GATE to define more than one system at a time. Using this more general method, users can simulate several systems simultaneously. A system is now defined by its own name and its type according to the next two command lines:

> 中文：其中SystemName必须是GATE中的可用系统名称之一（参见`system_tab`）。不幸的是，使用此命令定义系统会阻止您插入多个相同类型的系统。 GATE 中插入了另一种方法来一次定义多个系统。使用这种更通用的方法，用户可以同时模拟多个系统。现在，系统根据接下来的两个命令行由其自己的名称和类型定义：

    /gate/world/daughters/name AnyName
    /gate/world/daughters/systemType SystemType

Where AnyName can be any name as for any Geant4 volume name and SystemType must be one the names of GATE systems mentioned in `system_tab`.

> 中文：其中，AnyName 可以是任何 Geant4 volume 名称，而 SystemType 必须是 `system_tab` 中提到的 GATE 系统的名称之一。

<a id="how-to-connect-the-geometry-to-the-systems-如何将几何图形连接到系统"></a>
### How to connect the geometry to the systems

**中文：如何将几何图形连接到系统**

By using more than one system, we have to change the attachment commands to connect the geometrical elements of every system with its defined components, to do that we use the next command:

> 中文：通过使用多个系统，我们必须更改附件命令以将每个系统的几何元素与其定义的组件连接起来，为此，我们使用下一个命令：

    /gate/systems/SystemName/Level/attach UserVolumeName

This command has the same form as for one system, but the essential difference is that SystemName here can be any name gave by the user to the system.

> 中文：该命令与一个系统的形式相同，但本质区别在于，此处的SystemName可以是用户为系统指定的任何名称。

<a id="example-of-multi-system-多系统示例"></a>
### Example of multi-system

**中文：多系统示例**

An example for the creation of three systems, one system of type “cylindricalPET” and two systems of type “scanner” is explained below. Note that it is not necessary to use the “ systemType” command for cylindricalPET system because there is only one system of this type:

> 中文：下面解释了创建三个系统的示例，一个系统类型为“cylindricalPET”，两个系统类型为“scanner”。请注意，对于圆柱形PET系统，没有必要使用“systemType”命令，因为这种类型的系统只有一个：

    # W O R L D 
    /gate/world/geometry/setXLength 40. cm 
    /gate/world/geometry/setYLength 40. cm 
    /gate/world/geometry/setZLength 60. cm 

    # M O U S E 
    /gate/world/daughters/name mouse 
    /gate/world/daughters/insert cylinder 
    /gate/mouse/setMaterial Water 
    /gate/mouse/vis/setColor red 
    /gate/mouse/geometry/setRmax 18.5 mm 
    /gate/mouse/geometry/setRmin 0. mm 
    /gate/mouse/geometry/setHeight 68. mm 

    # SYSTEM 1: cylindricalPET 
    /gate/world/daughters/name cylindricalPET   # standard definition
    /gate/world/daughters/insert cylinder 
    /gate/cylindricalPET/setMaterial Water 
    /gate/cylindricalPET/geometry/setRmax 145 mm 
    /gate/cylindricalPET/geometry/setRmin 130 mm 
    /gate/cylindricalPET/geometry/setHeight 80 mm 
    /gate/cylindricalPET/vis/forceWireframe 

    #cylindricalPET => rsector 
    /gate/cylindricalPET/daughters/name rsector 
    /gate/cylindricalPET/daughters/insert box 
    /gate/rsector/placement/setTranslation 135 0 0 mm 
    /gate/rsector/geometry/setXLength 10. mm 
    /gate/rsector/geometry/setYLength 19. mm 
    /gate/rsector/geometry/setZLength 76.6 mm 
    /gate/rsector/setMaterial Water 
    /gate/rsector/vis/forceWireframe 

    #cylindricalPET => module 
    /gate/rsector/daughters/name module 
    /gate/rsector/daughters/insert box 
    /gate/module/geometry/setXLength 10. mm 
    /gate/module/geometry/setYLength 19. mm 
    /gate/module/geometry/setZLength 19. mm 
    /gate/module/setMaterial Water 
    /gate/module/vis/forceWireframe 
    /gate/module/vis/setColor gray 

    #cylindricalPET => crystal 
    /gate/module/daughters/name crystal 
    /gate/module/daughters/insert box 
    /gate/crystal/geometry/setXLength 10. mm 
    /gate/crystal/geometry/setYLength 2.2 mm 
    /gate/crystal/geometry/setZLength 2.2 mm 
    /gate/crystal/setMaterial Water 
    /gate/crystal/vis/forceWireframe 
    /gate/crystal/vis/setColor magenta 

    #cylindricalPET => LSO 
    /gate/crystal/daughters/name LSO 
    /gate/crystal/daughters/insert box 
    /gate/LSO/geometry/setXLength 10. mm 
    /gate/LSO/geometry/setYLength 2.2 mm 
    /gate/LSO/geometry/setZLength 2.2 mm 
    /gate/LSO/placement/setTranslation 0 0 0 mm 
    /gate/LSO/setMaterial LSO 
    /gate/LSO/vis/setColor yellow 

    # R E P E A T C R Y S T A L 
    /gate/crystal/repeaters/insert cubicArray 
    /gate/crystal/cubicArray/setRepeatNumberX 1 
    /gate/crystal/cubicArray/setRepeatNumberY 8 
    /gate/crystal/cubicArray/setRepeatNumberZ 8 
    /gate/crystal/cubicArray/setRepeatVector 10. 2.4 2.4 mm 

    # R E P E A T M O D U L E 
    /gate/module/repeaters/insert cubicArray 
    /gate/module/cubicArray/setRepeatNumberZ 4 
    /gate/module/cubicArray/setRepeatVector 0. 0. 19.2 mm 

    # R E P E A T R S E C T O R 
    /gate/rsector/repeaters/insert ring 
    /gate/rsector/ring/setRepeatNumber 42 

    # SYSTEM 2: Scanner_1 
    /gate/world/daughters/name Scanner_1       #  System name  definition for scanner 1
    /gate/world/daughters/systemType scanner   #  System type  definition for scanner 1
    /gate/world/daughters/insert box 
    /gate/Scanner_1/setMaterial Air 
    /gate/Scanner_1/geometry/setXLength 20  cm 
    /gate/Scanner_1/geometry/setYLength 20 cm 
    /gate/Scanner_1/geometry/setZLength 10 cm 
    /gate/Scanner_1/placement/setTranslation  0 0 -18 cm 
    /gate/Scanner_1/vis/forceWireframe 
    /gate/Scanner_1/vis/setVisible 1 

    # Scanner_1 => Cryostat_1 
    /gate/Scanner_1/daughters/name Cryostat_1 
    /gate/Scanner_1/daughters/insert box 
    /gate/Cryostat_1/placement/setTranslation  0 0 0 cm 
    /gate/Cryostat_1/geometry/setXLength 19  cm 
    /gate/Cryostat_1/geometry/setYLength 19  cm 
    /gate/Cryostat_1/geometry/setZLength 9   cm 
    /gate/Cryostat_1/setMaterial Stainless 
    /gate/Cryostat_1/vis/setColor yellow 
    /gate/Cryostat_1/vis/forceWireframe 

    # Scanner_1 => ActiveZone_1 
    /gate/Cryostat_1/daughters/name ActiveZone_1 
    /gate/Cryostat_1/daughters/insert box 
    /gate/ActiveZone_1/placement/setTranslation 0 0 0 cm 
    /gate/ActiveZone_1/geometry/setXLength 18   cm 
    /gate/ActiveZone_1/geometry/setYLength 18   cm 
    /gate/ActiveZone_1/geometry/setZLength 8    cm 
    /gate/ActiveZone_1/setMaterial LXenon 
    /gate/ActiveZone_1/vis/setColor white 

    # SYSTEM 3: Scanner_2 
    /gate/world/daughters/name Scanner_2      #  System name  definition for scanner 2
    /gate/world/daughters/systemType scanner  #  System Type  definition for scanner 2

    /gate/world/daughters/insert box 
    /gate/Scanner_2/setMaterial Air 
    /gate/Scanner_2/geometry/setXLength 20  cm 
    /gate/Scanner_2/geometry/setYLength 20 cm 
    /gate/Scanner_2/geometry/setZLength 10 cm 
    /gate/Scanner_2/placement/setTranslation  0 0 18 cm 
    /gate/Scanner_2/vis/forceWireframe 
    /gate/Scanner_2/vis/setVisible 1 

    # Scanner_2 => Cryostat_2 
    /gate/Scanner_2/daughters/name Cryostat_2 
    /gate/Scanner_2/daughters/insert box 
    /gate/Cryostat_2/placement/setTranslation  0 0 0 cm 
    /gate/Cryostat_2/geometry/setXLength 19  cm 
    /gate/Cryostat_2/geometry/setYLength 19  cm 
    /gate/Cryostat_2/geometry/setZLength 9   cm 
    /gate/Cryostat_2/setMaterial Stainless 
    /gate/Cryostat_2/vis/setColor yellow 
    /gate/Cryostat_2/vis/forceWireframe 

    # Scanner_2 => ActiveZone_2 
    /gate/Cryostat_2/daughters/name ActiveZone_2 
    /gate/Cryostat_2/daughters/insert box 
    /gate/ActiveZone_2/placement/setTranslation 0 0 0 cm 
    /gate/ActiveZone_2/geometry/setXLength 18   cm 
    /gate/ActiveZone_2/geometry/setYLength 18   cm 
    /gate/ActiveZone_2/geometry/setZLength 8    cm 
    /gate/ActiveZone_2/setMaterial LXenon 
    /gate/ActiveZone_2/vis/setColor white 

    # A T T A C H S Y S T E M S 
    /gate/systems/cylindricalPET/rsector/attach rsector 
    /gate/systems/cylindricalPET/module/attach module 
    /gate/systems/cylindricalPET/crystal/attach crystal 
    /gate/systems/cylindricalPET/layer0/attach LSO 

    # New attachment commands
    /gate/systems/Scanner_1/level1/attach Cryostat_1    
    /gate/systems/Scanner_1/level2/attach ActiveZone_1 

    /gate/systems/Scanner_2/level1/attach Cryostat_2    
    /gate/systems/Scanner_2/level2/attach ActiveZone_2 

    # A T T A C H L A Y E R SD 
    /gate/LSO/attachCrystalSD 
    /gate/mouse/attachPhantomSD 

    /gate/ActiveZone_1/attachCrystalSD 

    /gate/ActiveZone_2/attachCrystalSD

<a id="notes-笔记"></a>
### Notes

**中文：笔记**

1)  The command “systemType” is optional in case of using only one system, but the system name must be one GATE systems (first column in `system_tab`) as for standard definition
2)  Same remark, in the case where all systems have different types.
3)  In general, one has to use the “systemType” command only for simulating more than one system of the same type.

> 中文：1) 仅使用一个系统时，命令“systemType”是可选的，但系统名称必须是标准定义中的GATE系统（`system_tab`中的第一列）。 2) 同理，所有系统都有不同类型的情况。 3) 一般来说，只有在模拟多个相同类型的系统时才必须使用“systemType”命令。

<!-- Source: sensitive_detector_concept.rst -->

<a id="attaching-the-sensitive-detectors-连接敏感探测器"></a>
# Attaching the sensitive detectors

**中文：连接敏感探测器**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="general-purpose-通用"></a>
## General purpose

**中文：通用**

Once a model has been defined for the scanner through the construction of a system (see `defining_a_system-label`), the next step is to attach a **sensitive detector** (SD) to some volumes of the geometry. As in any Geant4 simulation, these sensitive detectors are used to store information regarding interactions of a particle in the matter (*hits*) using information from the steps occuring along the particle track. A hit is a snapshot of a physical interaction of a track in a sensitive region of the detector. `Sensitive_detector` illustrates these notions. Hits contain various pieces of information associated to a step object, such as the energy deposition of a step, geometrical information, position and time of a step, etc.

> 中文：通过构建系统为扫描仪定义模型后（参见`defining_a_system-label`），下一步是将**敏感探测器**（SD）连接到几何体的某些volumes上。与任何Geant4simulation中一样，这些敏感探测器用于使用沿粒子轨迹发生的步骤的信息来存储有关物质中粒子相互作用的信息（*点击*）。命中是探测器敏感区域中轨道物理交互的快照。 `Sensitive_detector` 说明了这些概念。命中包含与脚步对象相关的各种信息，例如脚步的能量沉积、几何信息、脚步的位置和时间等。

![Figure 1: Sensitive_detector](../figures/Sensitive_detector.jpg)

*Particle interactions in a sensitive detector*

> 中文：*灵敏探测器中的粒子相互作用*

GATE records and stores information related to the hits only for those volumes that are attached to a sensitive detector. All information regarding the interactions occuring in *non-sensitive* volumes is lost.

> 中文：GATE仅记录和存储与连接到敏感探测器的volumes的命中相关的信息。有关*非敏感* volumes 中发生的交互的所有信息都会丢失。

<a id="the-crystalsd-水晶sd"></a>
### The crystalSD

**中文：水晶SD**

The *crystalSD* is used to record information regarding interactions taking place inside the volumes belonging to a scanner for instance (crystals or collimators) : energy deposition, positions of interaction, origin of the particle (emission vertex), type of interaction (name of the physical processes involved), etc.

> 中文：*crystalSD* 用于记录有关扫描仪（晶体或准直器）的 volumes 内发生的相互作用的信息：能量沉积、相互作用的位置、粒子的起源（发射顶点）、相互作用的类型（所涉及的物理过程的名称）等。

A *crystalSD* can be attached only to those volumes that belong to a given system. Once a *crystalSD* has been attached, it is considered as attached to this system. This sensitive detector can be attached using the command **attachCrystalSD**. These volumes are essentially meant to be scintillating elements (crystals) but can also be attached to non-scintillating elements such as collimators, shields or septa.

> 中文：*crystalSD* 只能附加到属于给定系统的volumes。一旦连接*crystalSD*，它就被视为连接到该系统。可以使用命令 **attachCrystalSD** 连接此敏感探测器。这些volumes本质上是闪烁元件（晶体），但也可以连接到非闪烁元件，例如准直器、护罩或隔片。

Below is an example of command lines that should be included in a macro using the *crystalSD*. These command lines must be inserted after the description of the attachment to the system:

> 中文：以下是应包含在使用 *crystalSD* 的宏中的命令行示例。这些命令行必须插入到系统附件的描述之后：

The first command is used to attach the scintillation crystal to the detection level *crystal* of the SPECThead system:

> 中文：第一个命令用于将闪烁晶体连接到SPECThead系统的检测级*晶体*：

    /systems/SPECThead/crystal/attach crystal 

Then, the second command attaches the crystalSD to the volume representing the scintillation crystal in the geometry:

> 中文：然后，第二个命令将 crystalSD 连接到代表几何结构中的闪烁晶体的 volume：

    /gate/crystal/attachCrystalSD

Sinse Gate9.3 it is possible to attach a Sensitive Detector without system defined:

> 中文：Sinse Gate9.3 可以在没有系统定义的情况下连接敏感探测器：

    /gate/box2/attachCrystalSDnoSystem

<a id="the-phantomsd-幻影sd"></a>
### The phantomSD

**中文：幻影SD**

The *phantomSD* plays a crucial role in GATE simulations, as it is used to record information regarding Compton and Rayleigh interactions taking place in the volumes before the detection in the scanner system (e.g., for a SPECT camera, these volumes can be the table, phantom, and collimator, in which it can be relevant to retrieve information about Compton and Rayleigh interactions). These data can then be used to estimate whether a photon reaching a detector is a direct or a Compton-scattered photon. Thus, in PET, the *phantomSD* is currently the only way to discriminate scattered from true coincidences. To simulate low energy X-ray acquisitions (for example mammography acquisitions from 7 to 28 keV), information concerning Rayleigh interactions is significant.

> 中文：*phantomSD* 在GATE模拟中起着至关重要的作用，因为它用于记录在扫描仪系统检测之前在volumes中发生的康普顿和瑞利相互作用的信息（e.g.，对于SPECT相机，这些volumes可以是工作台、模型和准直器，其中它可以与检索有关康普顿和瑞利相互作用的信息相关）。然后，这些数据可用于估计到达探测器的光子是直接光子还是康普顿散射光子。因此，在PET中，*phantomSD*是目前区分分散与真实巧合的唯一方法。为了模拟低能量 X 射线采集（例如 7 至 28 keV 的乳房 X 射线摄影采集），有关瑞利相互作用的信息非常重要。

Using this type of sensitive detector, it is possible to retrieve two pieces of information related to the hits:

> 中文：使用这种类型的敏感探测器，可以检索与命中相关的两条信息：

- The number of Compton and Rayleigh interactions occuring in all the volumes attached to the *phantomSD* : **nPhantomCompton** and **nPhantomRayleigh**. These pieces of information are also available for the *crystalSD* with the variables **nCrystalCompton** and **nCrystalRayleigh**. It is impossible to attach both sensitive detectors to the same volume.
- The last volume attached to the *phantomSD* in which a Compton or a Rayleigh interaction occured: **compVolName** and **RayleighVolName**.

中文：
- 在附加到 *phantomSD* 的所有 volumes 中发生的康普顿和瑞利相互作用的数量：**nPhantomCompton** 和 **nPhantomRayleigh**。这些信息也可用于具有变量 **nCrystalCompton** 和 **nCrystalRayleigh** 的 *crystalSD*。不可能将两个敏感探测器连接到同一个volume。
- 最后一个volume附加到*phantomSD*，其中发生康普顿或瑞利相互作用：**compVolName**和**RayleighVolName**。

**IMPORTANT:** To retrieve data output information regarding hits occuring in the *phantomSD* (nPhantomCompton and compVolName), a *crystalSD* has to be defined in the simulation. Otherwise, data output variables will be created but will be empty. When all these conditions are satisfied, any interaction taking place within the field of view (FOV) of the scanner is automatically recorded by the *phantomSD*, so that the number of Compton interactions for each photon can be accurately computed.

> 中文：**IMPORTANT:** 要检索有关 *phantomSD*（nPhantomCompton 和 compVolName）中发生的命中的数据输出信息，必须在 simulation 中定义 *crystalSD*。否则，将创建数据输出变量，但该变量将为空。当满足所有这些条件时，扫描仪视场（FOV）内发生的任何相互作用都会被*phantomSD*自动记录，以便可以准确计算每个光子的康普顿相互作用的数量。

This procedure does not take into account Compton interactions taking place within the detectors, so that inter-crystal cross-talk via Compton interactions is not detected. Here is an example of command-lines that should be included within the macro in order to use the *phantomSD*. These command lines must be inserted after the description of the attachment to the system. First, commands are used to attach the scattering volumes to the detection level *base* of the SPECThead system:

> 中文：该过程没有考虑检测器内发生的康普顿相互作用，因此不会检测到通过康普顿相互作用产生的晶体间串扰。以下是应包含在宏中以便使用 *phantomSD* 的命令行示例。这些命令行必须插入到系统附件的描述之后。首先，使用命令将散射volumes附加到SPECThead系统的检测水平*基础*：

    /systems/SPECThead/base/attach FOV 
    /systems/SPECThead/base/attach head 
    /systems/SPECThead/base/attach body 

Then, we can attach the phantomSD to the volumes representing the scattering volumes in the geometry:

> 中文：然后，我们可以将 phantomSD 附加到代表几何中的散射 volumes 的 volumes 上：

    /FOV/attachPhantomSD 
    /head/attachPhantomSD 
    /body/attachPhantomSD 

Finally, the last commands are used to attach the scintillation crystal to the detection level *crystal* of the SPECThead system and to attach the crystalSD to the volume representing the scintillation crystal in the geometry:

> 中文：最后，最后的命令用于将闪烁晶体附加到SPECThead系统的检测级*晶体*，并将crystalSD附加到代表几何结构中闪烁晶体的volume：

    /systems/SPECThead/crystal/attachCrystalSD 
    /gate/crystal/attachCrystalSD 

**In the case of a voxellized matrix:** Previous commands to attach sensitive detectors are used for the volumes created using the geometry commands of GATE (see `defining_a_geometry-label`). In order to record the same information concerning the interactions occuring in a voxellized matrix, see `voxelized_source_and_phantom-label`.

> 中文：**在体素化矩阵的情况下：** 先前附加敏感探测器的命令用于使用 GATE 的几何命令创建的 volumes（参见`defining_a_geometry-label`）。为了记录有关体素化矩阵中发生的相互作用的相同信息，请参阅`voxelized_source_and_phantom-label`。

<!-- Source: digitizer_and_detector_modeling.rst -->

<a id="digitizer-and-readout-parameters-数字化仪和读出参数"></a>
# Digitizer and readout parameters

**中文：数字化仪和读出参数**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="general-purpose-通用型-2"></a>
## General Purpose

**中文：通用型**

The purpose of the digitizer module is to simulate the behaviour of the scanner detectors and signal processing chain.

> 中文：数字化仪模块的目的是模拟扫描仪探测器和信号处理链的行为。

New version of Digitizer was proposed since Gate 9.3.

> 中文：自 Gate 9.3 起就提出了新版本的数字化仪。

General architerure and main commends were changed.

> 中文：总体架构和主要建议发生了变化。

**Please, do not hesitate to use a helping script to convert your old digitizer macros to new ones:**`_digi_mac-convertor-label`.

> 中文：**请随时使用帮助脚本将旧的数字转换器宏转换为新的：**`_digi_mac-convertor-label`。

<a id="from-particle-detection-to-coincidences-in-gate-从粒子检测到gate中的巧合"></a>
### From particle detection to coincidences in GATE

**中文：从粒子检测到GATE中的巧合**

GATE uses Geant4 to generate particles and transport them through the materials. This mimics *physical* interactions between particles and matter. The information generated during this process is used by GATE to simulate the detector pulses (*digits*), which correspond to the *observed data*. The digitizer represents the series of steps and filters that make up this process.

> 中文：GATE 使用Geant4 生成粒子并通过材料传输它们。这模仿了粒子和物质之间的“物理”相互作用。 GATE 使用此过程中生成的信息来模拟探测器脉冲（*数字*），该脉冲对应于*观察到的数据*。数字化仪代表构成此过程的一系列步骤和filters。

The typical data-flow for an event is as follows:

> 中文：事件的典型数据流如下：

- A particle is generated, with its parameters, such as initial type, time, momentum, and energy.
- An elementary trajectory step is applied. A step corresponds to the trajectory of a particle between discrete interactions (i.e. photoelectric, Compton, pair production, etc). During a step, the changes to a particle's energy and momentum are calculated. The length of a step depends upon the nature of the interaction, the type of particle and material, etc. The calculation of the step length is complex and is mentioned here only briefly. For more details, please refer to the Geant4 documentation.
- If a step occurs within a volume corresponding to a *sensitive* detector, the interaction information between the particle and the material is stored. For example, this information may include the deposited energy, the momentum before and after the interaction, the name of the volume where the interaction occurred, etc. This set of information is referred to as a *Hit*.
- Steps 2 and 3 are repeated until the energy of the particle becomes lower than a predefined value, or the particle position goes outside the predefined limits. The entire series of steps form a simulated trajectory of a particle, that is called a *Track* in Geant4.
- The amount of energy deposited in a crystal is filtered by the digitizer module. The output from the digitizer corresponds to the signal after it has been processed by the Front End Electronics (FEE). Generally, the FEE is made of several processing units, working in a serial and/or in parallel. This process of transforming the energy of a *Hit* into the final digital value is called *Digitization* and is performed by the GATE digitizer. Each processing unit in the FEE is represented in GATE by a corresponding digitizer module. The final value obtained after filtering by a set of these modules is called a *Single*. *Singles* can be saved as output. Each transient value, between two modules, is called a *Digi*.

中文：
- 生成粒子及其参数，例如初始类型、时间、动量和能量。
- 应用基本轨迹步骤。一个步骤对应于离散相互作用之间的粒子轨迹（i.e.光电、康普顿、对产生等）。在一个步骤中，计算粒子能量和动量的变化。步长的长度取决于相互作用的性质、颗粒和材料的类型等。步长的计算很复杂，这里仅简单提及。有关更多详细信息，请参阅Geant4文档。
- 如果一个步骤发生在对应于“敏感”探测器的volume内，则粒子和材料之间的相互作用信息将被存储。例如，该信息可以包括沉积的能量、相互作用之前和之后的动量、发生相互作用的volume的名称等。这组信息被称为*命中*。
- 重复步骤2和3，直到粒子的能量变得低于预定义值，或者粒子位置超出预定义限制。整个系列的步骤形成了粒子的模拟轨迹，在Geant4中被称为*轨迹*。
- 沉积在晶体中的能量由数字转换器模块过滤。数字化仪的输出对应于前端电子器件 (FEE) 处理后的信号。一般来说，FEE由多个处理单元组成，串行和/或并行工作。将*命中*的能量转换为最终数字值的过程称为*数字化*，由GATE数字转换器执行。 FEE中的每个处理单元在GATE中由相应的数字转换器模块表示。经过一组这些模块过滤后获得的最终值称为*Single*。 *单曲*可以保存为输出。两个模块之间的每个瞬态值称为*Digi*。

This process is repeated for each event in the simulation in order to produce one or more sets of Singles. These *Singles* can be stored into an output file (as a ROOT tree, for example).

> 中文：对simulation中的每个项目重复此过程，以产生一组或多组单打。这些*单曲*可以存储到输出文件中（例如，作为ROOT树）。

In case of PET systems, a second processing stage can be inserted to sort the *Singles* list for coincidences. To do this, the algorithm searches in this list for a set of *Singles* that are detected within a given time interval (the so called 'coincident events').

> 中文：对于 PET 系统，可以插入第二个处理阶段来对 *Singles* 列表进行排序以查找重合情况。为此，算法在此列表中搜索在给定时间间隔内检测到的一组“单一事件”（所谓的“重合事件”）。

Finally, the coincidence data may be filtered-out to mimic any possible data loss which could occur in the coincidence logical circuit or during the data transportation. As for the *Singles*, the processing is performed by specifying a list of generic modules to apply to the coincidence data flow.

> 中文：最后，可以滤除符合数据以模拟在符合逻辑电路中或在数据传输期间可能发生的任何可能的数据丢失。对于*Singles*，通过指定应用于符合数据流的通用模块列表来执行处理。

<a id="definition-of-a-hit-in-geant4-geant4-中的命中定义"></a>
#### Definition of a hit in Geant4

**中文：Geant4 中的命中定义**

A hit is a snapshot of the physical interaction of a track within a sensitive region of a detector. The information given by a hit is

> 中文：命中是探测器敏感区域内轨道物理相互作用的快照。命中给出的信息是

- Position and time of the step
- Momentum and energy of the track
- Energy deposition of the step
- Interaction type of the hit
- Volume name containing the hit

中文：
- 步骤的位置和时间
- 赛道的动量和能量
- 台阶的能量沉积
- 命中的交互类型
- Volume 包含命中的名称

As a result, the history of a particle is saved as a series of *hits* generated along the particles trajectory. In addition to the physical hits, Geant4 saves a special *hit*. This *hit* takes place when a particle moves from one volume to another (this type of *hit* deposits zero energy). The *hit* data represents the basic information that a user has with which to construct the physically observable behaviour of a scanner. To see the information stored in a *hit*, see the file *GateHit.hh*.

> 中文：因此，粒子的历史记录被保存为沿粒子轨迹生成的一系列“命中”。除了物理打击之外，Geant4还保存了特殊的*打击*。当粒子从一个volume移动到另一个volume时，就会发生这种“撞击”（这种类型的“撞击”能量为零）。 *命中*数据代表用户用来构建扫描仪的物理可观察行为的基本信息。要查看存储在 *hit* 中的信息，请参阅文件 *GateHit.hh*。

A *Hits Collection* is automatically stored by Geant4 for each event. Hits must be stored in a collection of hits, *GateHitsCollection* (instantiated from G4THitsCollection template class). The name of hits collection is declared in SensitiveDetector constructor. A SD can declare more than one hits collection per event.

> 中文：Geant4 自动为每个事件存储*点击集合*。命中必须存储在命中集合*GateHitsCollection*（从G4THitsCollection模板类实例化）中。命中集合的名称在SensitiveDetector构造函数中声明。 SD 可以为每个事件声明多个点击集合。

Definition of a digi in Geant4 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

> 中文：Geant4 中数字的定义 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

*Digis* in Geant4 are intended to be used to simulate the process of reading-out of the signal: for example “true” energy could be transformed into collected charge and electronic noise can be applied. In the case of Gate, it mainly applies distortion due to instrumental effects (detection, readout of electronics, signal processing chain, the response of the photodetection components etc.).

> 中文：Geant4中的*数字*旨在用于模拟信号读出的过程：例如，“真实”能量可以转化为收集的电荷，并且可以应用电子噪声。就门而言，它主要应用由于仪器效应（检测、电子设备读出、信号处理链、光电检测组件的响应等）而产生的失真。

*Digis* are described by class *GateDigi* inherited from G4VDigi. Digis are stored in a container, an instance of *GateDigiCollection* (from G4TDigiCollection) class which is very similar to hits mechanism.

> 中文：*Digis* 由继承自 G4VDigi 的类 *GateDigi* 描述。数字存储在一个容器中，它是 *GateDigiCollection*（来自G4TDigiCollection）类的实例，与点击机制非常相似。

Digitizer Manager ---------------

> 中文：数字化仪管理器----------------

The general operation of conversion of *Hits* into *Digis*, that are saved as *Singles*, is managed by Digitizer Manager, *GateDigitizerMgr*, inherited from G4DigiManager. It manages several functionalities needed for imaging applications (see Figure below):

> 中文：将 *Hits* 转换为 *Digis*（另存为 *Singles*）的一般操作由继承自 G4DigiManager 的数字化仪管理器 *GateDigitizerMgr* 管理。它管理成像应用程序所需的多项功能（见下图）：

- Construction of *Singles* made by **Singles Digitizers** that in their turn manage sequences of *Digitizer Modules* set by the user.
- Construction of *Coincidences* made by **Coincidence Sorters**
- (to be added) Combination of *Coincidences* from different Coincidence Sorters made by **Coincidence Digitizers**
- (to be added) Generation of waveforms corresponding to electronic pulse

中文：
- 由 **Singles 数字化仪** 构建 *Singles*，而这些数字化仪又管理用户设置的 *Digitizer Modules* 序列。
- 由**巧合分类器**构建的*巧合*
- （待添加）来自**巧合数字化仪**制作的不同巧合分类器的*巧合*的组合
- （待补充）电子脉冲对应波形的生成

![Figure 0: Digitizer Manager](../figures/DigitizerMgr.jpg)

![Figure 1: Class diagram for Gate Digitizer Unit. Inherited Geant4 classes are represent by blue color. Messenger Classes are presented in grey.](../figures/DigitizerClasses.jpeg)

It also manages *GateDigiCollections* created in a simulation, output flags for writing down for Singles and Coincidences, different collections of Singles Digitizers, Coincidence Sorters, Coincidence Digitizers (to be added) and Waveform generators (to be added).

> 中文：它还管理在simulation中创建的*GateDigiCollections*、用于记录单数和巧合的输出标志、单数数字转换器、巧合排序器、巧合数字转换器（待添加）和波形发生器（待添加）的不同集合。

It also runs all Singles Digitizers, Coincidence Sorters, Coincidence Digitizers and Waveform generators.

> 中文：它还运行所有单数数字化仪、重合分类器、重合数字化仪和波形发生器。

<a id="commands-for-gate-new-digitizer-since-gate-9-3-gate-new-数字化仪的命令-自-gate-9-3-起"></a>
### Commands for Gate New Digitizer (since Gate 9.3)

**中文：Gate New 数字化仪的命令（自 Gate 9.3 起）**

One of the changes for Gate New Digitizer was making more explicit the macro command lines.

> 中文：Gate New Digitizer 的更改之一是使宏命令行更加明确。

Instead of:

> 中文：而不是：

    /gate/digitizer/Singles/

where *Singles* is the name of Singles collection to which user would like to attach a Digitizer Module (name "Singles" is default value)

> 中文：其中 *Singles* 是用户想要附加数字化仪模块的 Singles 集合的名称（名称“Singles”是默认值）

Now the command like looks like:

> 中文：现在命令如下所示：

    /gate/digitizerMgr/<sensitive_detector_name>/SinglesDigitizer/<singles_digitizer_name>/setInputCollection Singles

where *\<sensitive_detector_name\>* is a name of a sensitive detector from which user would like to analyse Hits with a digitizer (it is the same name that is set in command /gate/\<sensitive_detector_name\>/attachCrystalSD), *SinglesDigitizer* is a type of functionalities available in the Digitizer Manager (ex, "SinglesDigitizer", "CoincidenceSorter", "CoincidencesDigitizer", "WaveformGenerator"), *\<singles_digitizer_name\>* is a name of chosen, for example, SinglesDigitizer, it is the same name as the output singles collection (name "Singles" is default value).

> 中文：其中 *\<sensitive_detector_name\>* 是用户想要使用数字化仪分析命中的敏感探测器的名称（与命令 /gate/\<sensitive_detector_name\>/attachCrystalSD 中设置的名称相同），*SinglesDigitizer* 是数字化仪管理器中可用的一种功能类型（例如“SinglesDigitizer”、“CoincidenceSorter”、 "CoincidencesDigitizer", "WaveformGenerator"), *\<singles_digitizer_name\>* 是选择的名称，例如SinglesDigitizer，它与输出单曲集合的名称相同（名称“Singles”为默认值）。

Separate digitizers for multiple sensitive detectors (since Gate 9.3) \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

> 中文：用于多个灵敏探测器的独立数字化仪（自 Gate 9.3 起） \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

Since Gate 9.3 it is possible to apply different Singles Digitizers to different sensitive detectors' hits. In case if your have only one sensitive detector attached with a command:

> 中文：从 Gate 9.3 开始，可以将不同的单数数字化仪应用于不同敏感探测器的命中。如果您只有一个敏感探测器并附有命令：

    /gate/<sensitive_detector_name>/attachCrystalSD

in the digitizer the commands will look like:

> 中文：在数字化仪中，命令将如下所示：

    /gate/digitizerMgr/<sensitive_detector_name>/SinglesDigitizer/<singles_digitizer_name>/....

and in output file you will have the output as before (ex., Root output):

> 中文：在输出文件中，您将获得像以前一样的输出（例如，根输出）：

    Hits
    Singles

In case if your have only several sensitive detector attached with a command:

> 中文：如果您只有几个带有命令的敏感探测器：

    /gate/<sensitive_detector_name1>/attachCrystalSD
    /gate/<sensitive_detector_name2>/attachCrystalSD

in the digitizer the commands will look like:

> 中文：在数字化仪中，命令将如下所示：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/....
    /gate/digitizerMgr/<sensitive_detector_name2>/SinglesDigitizer/<singles_digitizer_name>/....

and in output file you will have the output as before (ex., Root output):

> 中文：在输出文件中，您将获得像以前一样的输出（例如，根输出）：

    Hits_<sensitive_detector_name1>
    Hits_<sensitive_detector_name2>
    Singles_<sensitive_detector_name1>
    Singles_<sensitive_detector_name2>

In case if you want to merge at some point the Singles in Detector1 and in Detector2 you can use merger `_merger-label`.

> 中文：如果您想在某个时刻合并 Detector1 和 Detector2 中的 Singles，您可以使用合并`_merger-label`。

It also means that in case of multiple sensitive detectors one should pay attention which one should be used as input for CoincidenceSorter (if used):

> 中文：这还意味着，如果有多个敏感探测器，应注意哪一个应用作 CoincidenceSorter（如果使用）的输入：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name1>
    or
    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name2>

<a id="disabling-the-digitizer-禁用数字化仪"></a>
### Disabling the digitizer

**中文：禁用数字化仪**

If you want to disable the digitizer process and all output (that are already disabled by default), you can use the following commands:

> 中文：如果要禁用数字化仪进程和所有输出（默认情况下已禁用），可以使用以下命令：

    /gate/digitizerMgr/disable

Note for developers (if you want to develop something in digitizer) ------------------------------------

> 中文：开发人员注意事项（如果您想在数字化仪中开发一些东西）------------------------------------

If you want to develop something in digitizer, here is some important information that would help:

> 中文：如果您想在数字化仪中开发一些东西，这里有一些有用的重要信息：

**Singles Digitizers**

> 中文：**单曲数字转换器**

Singles Digitizers(*GateSinglesDigitizer* class) manage Digitizer Modules. However, it is important to note that DigitizerMgr starts all digitization with *GateDigitizerInitializationModule* that converts *GateHit* into *GateDigi* and *GateHitsCollecion* into *GateDigiCollection*. It also removes hits with zero energy.

> 中文：单数数字化仪（*GateSinglesDigitizer* 级）管理数字化仪模块。然而，值得注意的是，DigitizerMgr以*GateDigitizerInitializationModule*开始所有数字化，将*GateHit*转换为*GateDigi*，将*GateHitsCollecion*转换为*GateDigiCollection*。它还消除了零能量的撞击。

A *GateSinglesDigitizer* uses several names:

> 中文：*GateSinglesDigitizer* 使用多个名称：

- m_digitizerName = users' defined name for a SinglesDigitizer (the default one is "Sinlges", or it is set by /gate/digitizerMgr/name \<singles_digitizer_name\>)
- m_outputName = \<singles_digitizer_name\>\_\<sensitive_detector_name\>
- m_inputName = \<input_singles_digitizer_name\>\_\<sensitive_detector_name\>, where \<input_singles_digitizer_name\>=\<singles_digitizer_name\> by default or can be changed by user with /gate/digitizerMgr/\<sensitive_detector_name\>/SinglesDigitizer/\<singles_digitizer_name\>/setInputCollection \<input_singles_digitizer_name\>.

中文：
- m_digitizerName = 用户为SinglesDigitizer定义的名称（默认为“Sinlges”，或者通过 /gate/digitizerMgr/name \<singles_digitizer_name\> 设置）
- m_outputName = \<singles_digitizer_name\>\_\<sensitive_detector_name\>
- m_inputName = \<input_singles_digitizer_name\>\_\<sensitive_detector_name\>，其中 \<input_singles_digitizer_name\>=\<singles_digitizer_name\> 默认情况下或可由用户使用 /gate/digitizerMgr/\<sensitive_detector_name\>/SinglesDigitizer/\<singles_digitizer_name\>/setInputCollection \<input_singles_digitizer_name\> 进行更改。

**Digitizer Modules**

> 中文：**数字化仪模块**

If you would like to create a new Digitizer Module, you can use example classes: *GateDummyDigitizerModule* and *GateDummyDigitizerModuleMessenger*. Some development advices also could be found there. Your Digitizer Module should be inherited from *GateVDigitizerModule*. In the method *Digitize()* put the action of your Digitizer Module.

> 中文：如果您想创建新的数字化仪模块，可以使用示例类：*GateDummyDigitizerModule* 和 *GateDummyDigitizerModuleMessenger*。那里还可以找到一些开发建议。您的数字化仪模块应继承自*GateVDigitizerModule*。在方法 *Digitize()* 中输入数字化仪模块的操作。

It is also important to add your Digitizer Module in *GateSinglesDigitizerMessenger*, method *DoInsertion(const G4String&)*.

> 中文：在 *GateSinglesDigitizerMessenger* 方法 *DoInsertion(const G4String&)* 中添加数字化仪模块也很重要。

**Coincidence Sorter**

> 中文：**巧合排序器**

If you would like to create a new Coincidence Sorter, as a Digitizer Module, it should be inherited from *GateVDigitizerModule*. In the method *Digitize()* put the action of your Coincidence Sorter. It will operate with *GateCoincidenceDigi* and *GateCoincidenceDigiCollection*.

> 中文：如果您想创建一个新的重合排序器作为数字化仪模块，则应从 *GateVDigitizerModule* 继承。在 *Digitize()* 方法中放入巧合排序器的操作。它将与 *GateCoincidenceDigi* 和 *GateCoincidenceDigiCollection* 一起运行。

<a id="tools-工具"></a>
## Tools

**中文：工具**

<div id="digi_mac-convertor-label">

> 中文：<div id="digi_mac-转换器标签">

Digitizer Macro converter (9.2 and before to 9.3 and after) \~\~\~\~\~\~\~\~\~\~\~\~~ Since version 9.3 Gate digitizer had a big upgrade, thus, some of macro commands had changed. However, the collaboration provide a tool to convert your old macros to new macros which work quite direct in case of a simulation with pone sensitive detector. In case of multiple sensitive detectors the converter also can be used but special care should be taken in order to obtain correct result (Digitizer Module `_merger-label` could also be useful for you).

> 中文：数字化仪宏转换器（9.2及之前到9.3及之后） \~\~\~\~\~\~\~\~\~\~\~\~~ 由于版本9.3 Gate数字化仪进行了重大升级，因此，一些宏命令发生了变化。然而，合作提供了一个工具，可以将旧宏转换为新宏，在带有电话敏感探测器的simulation的情况下，该工具可以直接工作。如果有多个灵敏探测器，也可以使用转换器，但应特别小心以获得正确的结果（数字化仪模块`_merger-label`也可能对您有用）。

</div>

> 中文：</div>

To use the macro convert, the following commands to be done:

> 中文：要使用宏转换，需要执行以下命令：

    pip install gatetools
    git clone --recursive https://github.com/OpenGATE/GateTools.git
    cd GateTools
    pip install -e .

Example of usage:

> 中文：使用示例：

    gt_digi_mac_converter -i digitizer_old.mac -o digitizer_new.mac -sd <SDname> -multi SinglesDigitizer

where *-i* defines input old digitizer macro, *-o* defines output new digitizer macro, *-sd* defines the sensitive detector name (the same as in /gate/\<SDname\>/attachCrystalSD), *-multi \<mode\>* is the option if you have several SinglesDigitizers or CoincidenceSorters, where \<mode\> = *SinglesDigitizer* or *CoincidenceSorter*.

> 中文：其中 *-i* 定义输入旧数字化仪宏，*-o* 定义输出新数字化仪宏，*-sd* 定义敏感探测器名称（与 /gate/\<SDname\>/attachCrystalSD 中的相同），*-multi \<mode\>* 是如果您有多个 SinglesDigitizers 或 CoincidenceSorters 的选项，其中 \<mode\> = *SinglesDigitizer* 或*CoincidenceSorter*。

<a id="distributions-发行版"></a>
### Distributions

**中文：发行版**

Since many of the modules presented below have to deal with functions or probability density, a generic tool is provided to describe such mathematical objects in GATE. Basically, a distribution in GATE is defined by its name, its type (Gaussian, Exponential, etc...) and the parameters specifics to each distribution type (such as the mean and the standard deviation of a Gaussian function). Depending on the context, these objects are used directly as functions, or as probability densities into which a variable is randomly chosen. In the following, the generic term of distribution will be used to describe both of these objects, since their declaration is unified under this term into GATE.

> 中文：由于下面介绍的许多模块必须处理函数或概率密度，因此在GATE中提供了一个通用工具来描述此类数学对象。基本上，GATE 中的分布由其名称、类型（高斯、指数等）以及每种分布类型的具体参数（例如高斯函数的平均值和标准差）来定义。根据上下文，这些对象直接用作函数，或用作随机选择变量的概率密度。在下文中，通用术语“分发”将用于描述这两个对象，因为它们的声明在该术语下统一到GATE中。

Five types of distribution are available in GATE, namely:

> 中文：GATE 中提供了五种分配类型，即：

- Flat distributions, defined by the range into which the function is not null, and the value taken within this range.
- Gaussian distributions, defined by a mean value and a standard deviation.
- Exponential distributions, defined by its power.
- Manual distributions, defined by a discrete set of points specified in the GATE macro file. The data are linearly interpolated to define the function in a continuous range.
- File distribution, acting as the manual distribution, but where the points are defined in a separate ASCII file, whose name is given as a parameter. This method is appropriate for large numbers of points and allows to describe any distribution in a totally generic way. Now, GATE supports reading 2D distributions from ASCII files where values are organized in matrices.

中文：
- 平坦分布，由函数不为空的范围以及在此范围内取的值定义。
- 高斯分布，由平均值和标准差定义。
- 指数分布，由其幂定义。
- 手动分布，由GATE宏文件中指定的一组离散点定义。对数据进行线性插值以定义连续范围内的函数。
- 文件分发，充当手动分发，但点在单独的ASCII文件中定义，其名称作为参数给出。该方法适用于大量点，并允许以完全通用的方式描述任何分布。现在，GATE 支持从 ASCII 文件读取 2D 分布，其中值以矩阵形式组织。

A distribution is declared by specifying its name then by creating a new instance, with its type name:

> 中文：分配是通过指定其名称然后创建一个新实例及其类型名称来声明的：

    /gate/distributions/name my_distrib 
    /gate/distributions/insert Gaussian 

The possible type name available corresponds to the five distributions described above, that is *Flat*, *Gaussian*, *Exponential*, *Manual* or *File*. Once the distribution is created (for example a Gaussian), the related parameters can be set:

> 中文：可用的可能类型名称对应于上述五种分布，即*Flat*、*Gaussian*、*Exponential*、*Manual* 或*File*。创建分布（例如高斯分布）后，可以设置相关参数：

    /gate/distributions/my_distrib/setMean 350 keV 
    /gate/distributions/my_distrib/setSigma 30 keV 

<table>
<caption>Summary of the parameters for each distribution type</caption>
<thead>
<tr>
<th>Parameter name</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="2">FLAT DISTRIBUTION</td>
</tr>
<tr>
<td>setMin</td>
<td>set the low edge of the range where the function is not null (default is 0)</td>
</tr>
<tr>
<td>setMax</td>
<td>set the high edge of the range where the function is not null (default is 1)</td>
</tr>
<tr>
<td>setAmplitude</td>
<td>set the value taken by the function within the non null range (default is 1)</td>
</tr>
<tr>
<td colspan="2">GAUSSIAN DISTRIBUTION</td>
</tr>
<tr>
<td>setMean</td>
<td>set the mean value of the distribution (default is 0)</td>
</tr>
<tr>
<td>setSigma</td>
<td>set the standard deviation of the distribution (default is 1)</td>
</tr>
<tr>
<td>setAmplitude</td>
<td>set the amplitude of the distribution (default is 1)</td>
</tr>
<tr>
<td colspan="2">EXPONENTIAL DISTRIBUTION</td>
</tr>
<tr>
<td>setLambda</td>
<td>set the power of the distribution (default is 1)</td>
</tr>
<tr>
<td>setAmplitude</td>
<td>set the amplitude of the distribution (default is 1)</td>
</tr>
<tr>
<td colspan="2">MANUAL DISTRIBUTION</td>
</tr>
<tr>
<td>setUnitX</td>
<td>set the unit for the x axis</td>
</tr>
<tr>
<td>setUnitY</td>
<td>set the unit for the y axis</td>
</tr>
<tr>
<td>insertPoint</td>
<td>insert a new point, giving a pair of (x,y) values</td>
</tr>
<tr>
<td>addPoint</td>
<td>add a new point, giving its y value, and auto incrementing the x value</td>
</tr>
<tr>
<td>autoXstart</td>
<td>in case of auto incremental x value, set the first x value to use</td>
</tr>
<tr>
<td colspan="2">FILE DISTRIBUTION</td>
</tr>
<tr>
<td>setUnitX</td>
<td>set the unit for the x axis</td>
</tr>
<tr>
<td>setUnitY</td>
<td>set the unit for the y axis</td>
</tr>
<tr>
<td>autoX</td>
<td>specify if the x values are read from file or if they are auto-incremented</td>
</tr>
<tr>
<td>autoXstart</td>
<td>in case of auto incremental x value, set the first x value to use</td>
</tr>
<tr>
<td>setFileName</td>
<td>the name of the ASCII file where the data have to be read</td>
</tr>
<tr>
<td>setColumnX</td>
<td>which column of the ASCII file contains the x axis data</td>
</tr>
<tr>
<td>setColumnY</td>
<td>which column of the ASCII file contains the y axis data</td>
</tr>
<tr>
<td>read</td>
<td>do read the file (should be called after specifying all the other parameters)</td>
</tr>
<tr>
<td>ReadMatrix2d</td>
<td>do read a data file that organizes its contents in a 2D matrix format</td>
</tr>
</tbody>
</table>

> 中文：<table> <caption>每种分布类型的参数摘要</caption> <thead> <tr> <th>参数名称</th> <th>描述</th> </tr> </thead> <tbody> <tr> <td colspan="2">FLAT DISTRIBUTION</td> </tr> <tr> <td>setMin</td> <td>设置函数所在范围的下限is not null（默认为0）</td> </tr> <tr> <td>setMax</td> <td>设置函数不为null的范围的高边（默认为1）</td> </tr> <tr> <td>setAmplitude</td> <td>设置函数在非空范围内取的值（默认为1）</td> </tr> <tr> <td colspan="2">GAUSSIANDISTRIBUTION</td> </tr> <tr> <td>setMean</td> <td>设置分布的平均值（默认为0）</td> </tr> <tr> <td>setSigma</td> <td>设置分布的标准差（默认为1）</td> </tr> <tr> <td>setAmplitude</td> <td>设置分布的幅度（默认为1）</td> </tr> <tr> <td colspan="2">EXPONENTIAL DISTRIBUTION</td> </tr> <tr> <td>setLambda</td> <td>设置分布的幂（默认为1）</td> </tr> <tr> <td>setAmplitude</td> <td>设置分布的幅度（默认为1）</td> </tr> <tr> <td colspan="2">MANUAL DISTRIBUTION</td> </tr> <tr> <td>setUnitX</td> <td>设置x轴的单位</td> </tr> <tr> <td>setUnitY</td> <td>设置 y 轴的单位</td> </tr> <tr> <td>insertPoint</td> <td>插入一个新点，给出一对 (x,y) 值</td> </tr> <tr> <td>addPoint</td> <td>添加一个新点，给出其 y 值，并自动递增 x 值</td> </tr> <tr> <td>autoXstart</td> <td>如果是自动增量 x 值，请设置要使用的第一个 x 值</td> </tr> <tr> <td colspan="2">FILE DISTRIBUTION</td> </tr> <tr> <td>setUnitX</td> <td>设置 x 轴的单位</td> </tr> <tr> <td>setUnitY</td> <td>设置 y 轴的单位</td> </tr> <tr> <td>autoX</td> <td>指定 x 值是从文件读取还是自动递增</td> </tr> <tr> <td>autoXstart</td> <td>如果是自动递增 x 值，则设置要使用的第一个 x 值</td> </tr> <tr> <td>setFileName</td> <td>要读取数据的ASCII文件的名称</td> </tr> <tr> <td>setColumnX</td> <td>ASCII文件的哪一列包含x轴数据</td> </tr> <tr> <td>setColumnY</td> <td>ASCII文件的哪一列包含y 轴数据</td> </tr> <tr> <td>读取</td> <td>读取文件（应在指定所有其他参数后调用）</td> </tr> <tr> <td>ReadMatrix2d</td> <td>读取以二维矩阵格式组织内容的数据文件</td> </tr> </tbody> </table>

<a id="singles-digitizers-单打数字转换器"></a>
## Singles Digitizers

**中文：单打数字转换器**

As mentioned above, the information contained in the *hit* does not correspond to what is provided by a real detector. To simulate the digital values (*digis*) that result from the output of the Front End Electronics, the sampling methods of the signal must be specified. To do this, a number of digitizer modules are available and are described below.

> 中文：如上所述，*命中*中包含的信息与真实检测器提供的信息并不对应。要模拟前端电子设备输出产生的数字值 (*digis*)，必须指定信号的采样方法。为此，可以使用多种数字化仪模块，如下所述。

The role of *singles digitizer* is to build, from the *hit* information, the physical observables, which include energy, position, and time of detection for each particle. In addition, the digitizer must implement the required logic to simulate coincidences during PET simulations. Typical usage of digitizer module includes the following actions:

> 中文：*单数数字化仪*的作用是根据*命中*信息构建物理可观测值，其中包括每个粒子的能量、位置和检测时间。此外，数字化仪必须实现所需的逻辑，以在PET模拟期间模拟巧合。数字化仪模块的典型用法包括以下操作：

- simulate detector response
- simulate readout scheme
- simulate trigger logic

中文：
- 模拟探测器响应
- 模拟读出方案
- 模拟触发逻辑

The Singles Digitizer is organized as a chain of digitizer modules that begins with the hit and ends with the single which represents the physical observable seen from the detector.

> 中文：Singles 数字化仪被组织为一系列数字化仪模块，从命中开始，以代表从探测器看到的物理可观测值的单曲结束。

As the user creates a GATE simulation with enabled option to save *Singles* and at least one digitizer module, a default *Single Digitizer* named *Singles\_\<SDname\>* is created automatically.

> 中文：当用户创建一个 GATE simulation 并启用保存 *Singles* 和至少一个数字化仪模块的选项时，会自动创建一个名为 *Singles\_\<SDname\>* 的默认 *Single Digitizer*。

If one more, new Singles Digitizer is needed, the following command template should be used:

> 中文：如果还需要一台新的单数数字化仪，则应使用以下命令模板：

    /gate/digitizerMgr/name <singles_digitizer_name>
    /gate/digitizerMgr/chooseSD <sensitive_detector_name>
    /gate/digitizerMgr/insert SinglesDigitizer 

It is also possible to define input Singles Collection if needed::  
/gate/digitizerMgr/\<sensitive_detector_name\>/SinglesDigitizer/\<singles_digitizer_name\>/setInputCollection Singles

> 中文：如果需要，还可以定义输入 Singles 集合：: /gate/digitizerMgr/\<sensitive_detector_name\>/SinglesDigitizer/\<singles_digitizer_name\>/setInputCollection Singles

The digitization consists of a series of signal processors, *digitizer modules* in GATE. The output at each step along the series is defined as a *digi* and can be saved at each step (see Output section !!!). These *digis* or\*Singles\* realistically simulate the physical observables of a detector response to a particle interacting with it. An example is shown in `Digitizer`.

> 中文：数字化由一系列信号处理器组成，*数字化模块*位于GATE中。该系列中每个步骤的输出被定义为*digi*，并且可以在每个步骤中保存（请参阅输出部分!!!）。这些 *digis* 或 \*Singles\* 真实地模拟了探测器对其相互作用的粒子响应的物理可观测值。 `Digitizer` 中显示了一个示例。

![Figure 1: Digitizer](../figures/Digitizer.jpg)

*It is important to notice that the order of the digitizer module declaration should make sense. The data flow follows the same order as the module declaration in the macro. In a typical scanner, the following sequence works well, although it is not mandatory (the module names will be explained in the rest of the section):*

> 中文：*值得注意的是，数字化仪模块声明的顺序应该有意义。数据流遵循与宏中的模块声明相同的顺序。在典型的扫描仪中，以下顺序运行良好，尽管它不是强制性的（模块名称将在本节的其余部分中解释）：*

- insert adder before readout
- insert readout before energy framing
- insert resolution before energy framing

中文：
- 在读出之前插入加法器
- 在能量框架之前插入读数
- 在能量框架之前插入分辨率

<a id="digitizer-modules-数字化仪模块"></a>
### Digitizer modules

**中文：数字化仪模块**

The *Digitizer module* (electronic read-out simulator) can be used to transform *Hits* to *Digis*.

> 中文：*数字化仪模块*（电子读出模拟器）可用于将*Hits* 转换为*Digis*。

The output from a digitizer module corresponds to the signal after it has been processed by the Front End Electronics (FEE).

> 中文：数字化仪模块的输出对应于前端电子器件 (FEE) 处理后的信号。

In order to reproduce in a simulation all distortion effects, generaly, one should use a sequence of Digitizer Modules. Each of them represents a corresponding analytical model.

> 中文：为了在simulation中再现所有失真效果，通常应该使用一系列数字化仪模块。它们中的每一个都代表一个相应的分析模型。

<a id="adder-加法器"></a>
#### Adder

**中文：加法器**

One particle often creates multiple interactions, and consequently multiple *hits*, within a crystal. The first step of the digitizer is to sum all the *hits* that occur within the same crystal (i.e. the same volume). This is due to the fact that the electronics always measure an integrated signal, and do not have the time or energy resolution necessary to distinguish between the individual interactions of the particle within a crystal. This digitizer action is completed by a module called the adder. The adder should be the first module of a digitizer chain. It acts on the lowest level in the system hierarchy, as explained in `defining_a_system-label`:

> 中文：一个粒子通常会在晶体内产生多种相互作用，从而产生多次“撞击”。数字化仪的第一步是对同一晶体内发生的所有*命中*求和（i.e.相同的volume）。这是因为电子设备总是测量积分信号，并且不具备区分晶体内粒子的各个相互作用所需的时间或能量分辨率。该数字化仪操作由称为加法器的模块完成。加法器应该是数字化仪链的第一个模块。它作用于系统层次结构的最低级别，如`defining_a_system-label`中所述：

- A system must be used to describe the geometry (also the mother volume name must corresponds to a system name)
- The lowest level of this system must be attached to the detector volume and must be declared as a *sensitive detector*

中文：
- 必须使用系统来描述几何形状（母volume名称也必须对应于系统名称）
- 该系统的最低级别必须连接到探测器volume，并且必须声明为*敏感探测器*

If one particle that enters a detector makes multiple *hits* within two different crystal volumes before being stopped, the output of the adder module will consist of two *Singles*. Each *Single* is computed as follows : the energy is taken to be the total of energies in each volume, the position is obtained with an energy-weighted centroid of the different *hit* positions. The time is equal to the time at which the first *hit* occured.

> 中文：如果进入探测器的一个粒子在停止之前在两个不同的晶体volumes内进行多次*命中*，则加法器模块的输出将由两个*单粒子*组成。每个*单*的计算如下：能量被视为每个volume中的能量总和，位置是通过不同*命中*位置的能量加权质心获得的。该时间等于第一次“命中”发生的时间。

The command to use the adder module is:

> 中文：使用加法器模块的命令是：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert    adder

Default energy policy is EnergyCentroid. The following commands can be used to select users energy policy:

> 中文：默认能源政策为EnergyCentroid。以下命令可用于选择用户能源策略：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/adder/positionPolicy energyWeightedCentroid
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/adder/positionPolicy takeEnergyWinner

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert    adder 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/adder/positionPolicy energyWeightedCentroid

<a id="adder-compton-阿德-康普顿"></a>
#### Adder Compton

**中文：阿德·康普顿**

The adderCompton module has a different behavior than the classic adder, which performs an energy-weighted centroid addition of all electronic and photonic hits. Instead, for each electronic energy deposition, the energy is added to the previous photonic hit in the same volume ID (or discarded if none), but the localization remains that of the photonic interaction. That way, the Compton kinematics becomes exact for photonic interations, enabling further studies. The user must use the classic adder afterwards, to handle multiple photonic interactions in the same crystal. The commands to use the adder module are:

> 中文：adderCompton 模块的行为与经典加法器不同，后者对所有电子和光子命中执行能量加权质心加法。相反，对于每个电子能量沉积，能量都会添加到相同volumeID中的先前光子撞击中（如果没有则丢弃），但局部化仍然是光子相互作用的局部化。这样，康普顿运动学对于光子相互作用就变得精确，从而能够进行进一步的研究。之后用户必须使用经典的加法器来处理同一晶体中的多个光子相互作用。使用加法器模块的命令是：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert adderCompton
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert adder

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert    adderCompton 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert    adder 

<a id="readout-读出"></a>
#### Readout

**中文：读出**

With the exception of a detector system where each crystal is read by an individual photo-detector, the readout segmentation is often different from the basic geometrical structures of the detector. The readout geometry is an artificial geometry that is usually associated with a group of sensitive detectors. There are two ways of modelling this readout process : either a winner-takes-all approach that will somewhat model APD-like readout, or an energy-centroid approach that will be closer to the block-PMT readout. Using the winner-takes-all policy, the grouping has to be determined by the user through a variable named *depth* corresponding to the component in the volume hierarchy at which pulses are summed together. There is also the *setReadoutVolume* option to choose the level of readout by the name of your system element. Using this variable, the *digis* are summed if their volume ID's are identical to this level of depth. Using the energy-centroid policy, the depth of the grouping is forced to occur at the 'crystal' level whatever the system used, so the depth variable is ignored. This means that the pulses in the same level just above the crystal level are summed together.

> 中文：除了每个晶体由单独的光电探测器读取的探测器系统之外，读出分段通常与探测器的基本几何结构不同。读出几何结构是一种人工几何结构，通常与一组敏感探测器相关联。对该读出过程进行建模的方法有两种：要么是赢家通吃的方法，在某种程度上模拟类似于APD的读出，要么是更接近块PMT读出的能量质心方法。使用赢者通吃的策略，分组必须由用户通过名为“深度”的变量来确定，该变量对应于volume层次结构中脉冲相加在一起的组件。还有 *setReadoutVolume* 选项可根据系统元素的名称选择读出级别。使用此变量，如果 *digits* 的 volume ID 与该深度级别相同，则对它们进行求和。使用能量质心策略，无论使用什么系统，分组的深度都被迫发生在“晶体”级别，因此深度变量被忽略。这意味着位于晶体能级之上的相同能级的脉冲被加在一起。

The readout module regroups pulses per block (group of *sensitive detectors*). For both policy, the resulting pulse in the block has the total energy of all pulses summed together. For the winner-takes-all policy, the position of the pulse is the one with the maximum energy. For the energy-centroid policy, the position is determined by weighting the crystal indices of each pulse by the deposited energy in order to get the energy centroid position. In this case, only the crystal index is determined, and the actual cartesian coordinates of the resulting pulse are reset to the center of this crystal. If a sub-level of the crystal is used (different layers), then the final sub-level is determined by the one having the maximum energy deposited (so a winner-takes-all approach for these sublevels of the crystal is used):

> 中文：读出模块重新组合每个块的脉冲（*敏感探测器*组）。对于这两种策略，块中产生的脉冲具有所有脉冲总能量的总和。对于赢家通吃的政策，脉冲的位置是能量最大的位置。对于能量质心策略，通过用沉积能量对每个脉冲的晶体指数进行加权来确定位置，以获得能量质心位置。在这种情况下，仅确定晶体索引，并将所得脉冲的实际笛卡尔坐标重置为该晶体的中心。如果使用晶体的子级别（不同的层），则最终的子级别由沉积能量最大的子级别决定（因此对晶体的这些子级别使用赢者通吃的方法）：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert readout
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/readout/setPolicy myPolicy
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/readout/setDepth X
    or equivalent to setDepth command
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/setReadoutVolume <YourVolumeName>

The parameter *myPolicy* can be *TakeEnergyWinner* for the winner-takes-all policy or *TakeEnergyCentroid* for the energy centroid policy. If the energy centroid policy is used, the depth is forced to be at the level just above the crystal level, whatever the system used. To set/force your own depth for centroid policy, one can use:

> 中文：参数 *myPolicy* 可以是 *TakeEnergyWinner* （赢者通吃策略）或 *TakeEnergyCentroid* （能量质心策略）。如果使用能量质心策略，则无论使用什么系统，深度都被迫处于晶体水平之上的水平。要设置/强制您自己的质心策略深度，可以使用：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/readout/forceReadoutVolumeForEnergyCentroid true 

If the winner-takes-all policy is used, then the user must choose the *depth* or *Volume* at which the readout process takes place. If the *setPolicy* command is not set, then the winner-takes-all policy is chosen by default in order to be back-compatible with previous Gate releases.

> 中文：如果使用赢者通吃的策略，则用户必须选择进行读出过程的*深度*或*Volume*。如果未设置 *setPolicy* 命令，则默认选择赢家通吃策略，以便与以前的 Gate 版本向后兼容。

`Hittosingle` illustrates the actions of both the *adder* and *readout* modules. The *adder* module transforms the *hits* into a *pulse* in each individual volume and then the *readout* module sums a group of these *pulses* into a single *pulse* at the level of depth as defined by the user for the winner-takes-all policy.

> 中文：`Hittosingle` 说明了*加法器* 和*读出* 模块的操作。 The *adder* module transforms the *hits* into a *pulse* in each individual volume and then the *readout* module sums a group of these *pulses* into a single *pulse* at the level of depth as defined by the user for the winner-takes-all policy.

![Figure 2: Hittosingle](../figures/Hittosingle.jpg)

*Actions of the <em>it adder</em> and <em>it readout</em> modules*

> 中文：*<em>it adder</em> 和 <em>it readout</em> 模块的操作*

The importance of the *setDepth* command line when using the winner-takes-all policy is illustrated through the following example from a PET system (see `defining_a_system-label`). In a *cylindricalPET* system, where the first volume level is *rsector*, and the second volume level is *module*, as shown in `Depth-p4`, the *readout* *depth* depends upon how the electronic readout functions.

> 中文：通过以下来自PET系统的示例（参见`defining_a_system-label`）说明了使用赢家通吃策略时*setDepth*命令行的重要性。在 *cylindricalPET* 系统中，第一个 volume 级别是 *rsector*，第二个 volume 级别是 *module*，如 `Depth-p4` 所示，*读数* *深度* 取决于电子读数的功能。

If one PMT reads the four modules in the axial direction, the *depth* should be set with the command:

> 中文：如果PMT读取轴向方向上的四个模块，则应使用以下命令设置*深度*：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 1 

The energy of this *single* event is the sum of the energy of the pulses inside the white rectangle (*rsector*) of `Depth-p4`. However, if individual PMTs read each module (group of crystals), the *depth* should be set with the command:

> 中文：此*单个*事件的能量是`Depth-p4`白色矩形（*rsector*）内脉冲能量的总和。但是，如果单独的PMTs读取每个模块（晶体组），则应使用以下命令设置*深度*：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 2 

In this case, the energy of the *single* event is the sum of the energies of the pulses inside the red box (*module*) of `Depth-p4`.

> 中文：在这种情况下，*单个*事件的能量是`Depth-p4`红色框（*模块*）内脉冲能量的总和。

![Figure 3: Depth-p4](../figures/Depth-p4.jpg)

*Setting the <em>readout depth</em> in a CylindricalPET system*

> 中文：*在CylindricalPET系统中设置<em>读出深度</em>*

The next task is to transform this output *pulse* from the readout module into a *single* which is the physical observable of the experiment. This transformation is the result of the detector response and should mimic the behaviors of the photo-detector, electronics, and acquisition system.

> 中文：下一个任务是将读出模块的输出*脉冲*转换为*单个*，这是实验的物理可观测值。这种转换是探测器响应的结果，并且应该模仿光电探测器、电子设备和采集系统的行为。

<a id="energy-resolution-能量分辨率"></a>
#### Energy resolution

**中文：能量分辨率**

*(Previously blurring, crystal blurring, local energy blurring, Crystal Blurring(partially))*

> 中文：*(先前模糊、水晶模糊、局部能量模糊、水晶模糊(部分))*

The *energy resolution* digitizer module simulates Gaussian blurring of the energy spectrum of a pulse after the *readout* module. This is accomplished by introducing a resolution, $`R_0`$ (FWHM), at a given energy, $`E_0`$. To enable module:

> 中文：*能量分辨率*数字化仪模块模拟*读出*模块后脉冲能谱的高斯模糊。这是通过在给定能量 $`E_0`$ 下引入分辨率 $`R_0`$ (FWHM) 来实现的。启用模块：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert   energyResolution
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/fwhm 0.15
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/energyOfReference 511. keV

In the case of a scanner where all the detectors are made of the same type of crystal, it is often useful to assign a different energy resolution for each crystal in the detector block, between a minimum and a maximum value. To model the efficiency of the system, a coefficient (between 0 and 1) can also be set. As an example, a random blurring of all the crystals between 15% and 35% at a reference energy of 511 keV, and with a quantum efficiency of 90% can be modelled using the following commands:

> 中文：在所有探测器均由相同类型的晶体制成的扫描仪的情况下，为探测器块中的每个晶体分配在最小值和最大值之间的不同能量分辨率通常是有用的。为了对系统效率进行建模，还可以设置一个系数（0 到 1 之间）。例如，在 511 keV 的参考能量和 90% 的量子效率下，所有晶体的随机模糊在 15% 到 35% 之间，可以使用以下命令进行建模：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert   energyResolution
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/fwhmMin 0.15
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/fwhmMax 0.35
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/energyOfReference 511. keV

According to the camera, the energy resolution may follow different laws, such as an inverse square law or a linear law.

> 中文：根据相机，能量分辨率可以遵循不同的定律，例如平方反比定律或线性定律。

The inverse square law ($`R=R_0\frac{\sqrt{E_0}}{\sqrt{E}}`$), is used by default.

> 中文：默认情况下使用平方反比定律 ($`R=R_0\frac{\sqrt{E_0}}{\sqrt{E}}`$)。

For linear law, one must specify the linear law and fix the attributes like the energy of reference, the resolution and the slope:

> 中文：对于线性定律，必须指定线性定律并固定参考能量、分辨率和斜率等属性：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/slope -0.055 1/MeV

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert   energyResolution
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/fwhm 0.15
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/energyOfReference 511. keV
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/slope -0.055 1/MeV

<a id="time-resolution-时间分辨率"></a>
#### Time resolution

**中文：时间分辨率**

The *time resolution* module introduces a Gaussian blurring in the detection time. It works in the same manner as the *energy resolution* module, but with time instead of energy. To set a Gaussian temporal resolution (FWHM) of 1.4 ns, use the following commands:

> 中文：*时间分辨率*模块在检测时间中引入高斯模糊。它的工作方式与*能量分辨率*模块相同，但使用的是时间而不是能量。要将高斯时间分辨率 (FWHM) 设置为 1.4 ns，请使用以下命令：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert timeResolution 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/timeResolution/fwhm 1.4 ns

It is possible to set Coincidecne Time Resolution (CTR) directly if you work with a PET system. To calculate the equivalent of *fwhm* the used formula is: $`CTR=\sqrt{2*STR^2+S^2}`$, where STR = single time resolution or *fwhm*, S = time spread due to geometry dimensions of the detector/DOI (in this approximation), i. e. $`S=\frac{DOIdimention}{c_{light}}`$. This is why it is important to set correct value for the geometry dimensions of the detector:

> 中文：如果您使用PET系统，则可以直接设置重合时间分辨率(CTR)。要计算 *fwhm* 的等效值，使用的公式为：$`CTR=\sqrt{2*STR^2+S^2}`$，其中 STR = 单时间分辨率或 *fwhm*，S = 由于探测器几何尺寸而产生的时间扩展/DOI（在此近似值中），i。 e. $`S=\frac{DOIdimention}{c_{light}}`$。这就是为什么为探测器的几何尺寸设置正确的值很重要：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/timeResolution/CTR 300 ps
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/timeResolution/DOIdimention4CTR 25 mm

**Important note**: This is an approximation for inorganic scintillators of typical length. However, one needs to be careful with other scintillators or short crystals, because in this approximation of the DOI contribution to CTR. It is assumed that the exponential attenuation is sufficiently truncated, whereas in fact it is not normally distributed (10.1186/s40658-020-00309-8).

> 中文：**重要说明**：这是典型长度的无机闪烁体的近似值。然而，需要小心其他闪烁体或短晶体，因为在这种近似中，DOI对CTR的贡献。假设指数衰减被充分截断，但实际上它不是正态分布的 (10.1186/s40658-020-00309-8)。

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert   timeResolution
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/timeResolution/fwhm 1.4 ns

or:

> 中文：或者：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/timeResolution/CTR 300 ps
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/timeResolution/DOIdimention4CTR 25 mm

<a id="spatial-resolution-空间分辨率"></a>
#### Spatial resolution

**中文：空间分辨率**

*(Previously spatial blurring)*

> 中文：*（之前的空间模糊）*

The spatial resolution is assumed to follow a Gaussian distribution defined by its width:

> 中文：假设空间分辨率遵循由其宽度定义的高斯分布：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert spatialResolution 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhm 2.0 mm 

or if resolution is varying for X, Y and Z:

> 中文：或者如果 X、Y 和 Z 的分辨率不同：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhmX 2.0 mm  
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhmY 3.0 mm 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhmZ 1.0 mm 

In case if the position obtained after applying a Gaussian blurring exceeds the limits of the original volume, it is set to the surface of that volume (ex, crystal) or surface of a group of volumes (ex, block of crystals). For example, in SPECT the final position should be located within the original detector volume (smallest volume), in this case one should apply the following command:

> 中文：如果应用高斯模糊后获得的位置超出原始volume的限制，则将其设置为volume（例如，晶体）的表面或一组volumes（例如，晶体块）的表面。例如，在SPECT中，最终位置应位于原始检测器volume（最小的volume）内，在这种情况下，应应用以下命令：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/confineInsideOfSmallestElement true

BEWARE: This relocation procedure is validated only for the first group level of crystals.

> 中文：BEWARE：此重定位过程仅对第一组晶体级别有效。

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert   spatialResolution
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/spatialResolution/fwhm 1.0 mm
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/spatialResolution/confineInsideOfSmallestElement true 

The option for a Gaussian distribution truncated at the crystal's edge has been introduced to preserve the standard deviation of the hits positioned close to the edge of the crystal. This option is particularly useful to confine elements in large crystals without compromising the standard deviation (and FWHM) of the spatial blurring.

> 中文：引入了在晶体边缘截断高斯分布的选项，以保留靠近晶体边缘的命中的标准偏差。此选项对于将元素限制在大晶体中特别有用，而不会影响空间模糊的标准偏差（和FWHM）。

BEWARE: The confined and the use of the truncated Gaussian are default options. Use the following commands to activate or deactivate both options:

> 中文：BEWARE：限制和使用截断高斯是默认选项。使用以下命令激活或停用这两个选项：

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/spatialResolution/confineInsideOfSmallestElement true 
    /gate/digitizerMgr/pseudoCrystal/SinglesDigitizer/Singles/spatialResolution/useTruncatedGaussian        true

**Configuring Spatial Resolution with 1D and 2D Distributions**:

> 中文：**使用 1D 和 2D 分布配置空间分辨率**：

This approach is particularly essential for monolithic crystal detectors, where factors such as edge effects and interaction positions may significantly influence spatial resolution.

> 中文：这种方法对于单片晶体探测器尤其重要，其中边缘效应和相互作用位置等因素可能会显着影响空间分辨率。

In order to map the 2D distribution with the crystal, the command "nameAxis" is used. The value of the axis provided will be the ones attributed to the 2 dimensions (columns and rows) of the distribution file. Assuming the crystal will be placed along the Z direction the options are "XZ" for a ring starting on top, and "YZ" for a ring starting on the sides. The default value for "nameAxis" is "YZ".

> 中文：为了用晶体绘制二维分布图，使用命令“nameAxis”。提供的轴的值将是分配文件的 2 个维度（列和行）的值。假设晶体将沿 Z 方向放置，对于从顶部开始的环，选项为“XZ”，对于从侧面开始的环，选项为“YZ”。 “nameAxis”的默认值为“YZ”。

Here is an example of how to configure this in a macro file:

> 中文：以下是如何在宏文件中进行配置的示例：

**Example for 2D distribution**:

> 中文：**二维分布示例**：

    /gate/distributions/name    my_distrib2D
    /gate/distributions/insert   File
    /gate/distributions/my_distrib2D/setFileName    Lut_XY.txt
    /gate/distributions/my_distrib2D/readMatrix2d
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/insert spatialResolution
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/nameAxis       YZ
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/fwhmYdistrib2D my_distrib2D
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/fwhmZdistrib2D my_distrib2D

**Example for 1D distribution**:

> 中文：**一维分布示例**：

    /gate/distributions/name   my_distrib1D
    /gate/distributions/insert  File
    /gate/distributions/my_distrib1D/setFileName  macros/Lut_Y.txt
    /gate/distributions/my_distrib1D/read
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/insert spatialResolution
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/fwhmYdistrib my_distrib1D

These commands allow for more precise control over the spatial resolution by using predefined distributions for the X and Y axes.

> 中文：这些命令允许通过使用 X 轴和 Y 轴的预定义分布来更精确地控制空间分辨率。

BEWARE : The file for 2D Distribution should be structured such that:

> 中文：BEWARE：2D 分布文件的结构应如下：

-The first line contains the x values.

> 中文：- 第一行包含 x 值。

-Each subsequent line begins with a y value followed by the standard deviation (stddev) values corresponding to each x value and y value pair.

> 中文：- 每个后续行以 y 值开始，后跟与每个 x 值和 y 值对对应的标准偏差 (stddev) 值。

**Example**:

> 中文：**例子**：

    -30 -15 0 15 30
    -15 9.31 7.25 6.22 7.31 9.73
    0 9.42 6.25 3.25 6.22 9.72
    15 9.42 6.53 3.15 6.32 9.71
    30 9.42 7.45 6.25 7.32 9.74

**IMPORTANT!** It is possible to keep the history of the spatial resolution for each Singles and Coincidences. It is availble for the moment only in ROOT output (`data_output_management.html#root-output`) with a command:

> 中文：**IMPORTANT!** 可以保留每个单一事件和巧合事件的空间分辨率历史记录。目前仅在 ROOT 输出 (`data_output_management.html#root-output`) 中使用以下命令可用：

    /gate/output/root/SpRes2DStdDevOutput 1

<a id="energy-framing-能量框架"></a>
#### Energy Framing

**中文：能量框架**

*Previously Thresholder and Upholder*

> 中文：*以前的门槛者和支持者*

The *Energy Framing* module allows the user to select an energy window to discard low and high energy events. The low energy cut, supplied by the user, represents a threshold response, below which the detector remains inactive. The user-supplied high energy cut is the maximum energy the detector will register. In both PET and SPECT analysis, the proper setting of these windows is crucial to mimic the behavior of real scanners, in terms of scatter fractions and count rate performances for instance. The energy selection for the photo-peak is performed using the following commands:

> 中文：*能量框架*模块允许用户选择一个能量窗口来丢弃低能量和高能量事件。由用户提供的低能量切断代表阈值响应，低于该阈值探测器保持不活动状态。用户提供的高能量截断是探测器将记录的最大能量。在PET和SPECT分析中，这些窗口的正确设置对于模拟真实扫描仪的行为至关重要，例如在散射分数和计数率性能方面。使用以下命令执行光峰值的能量选择：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert    energyFraming
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/setMin 400. keV
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/setMax 600. keV

**Example**:

> 中文：**例子**：

In SPECT analysis, subtractive scatter correction methods such as the dual-energy-window or the triple-energy-window method may be performed in post processing on images obtained from several energy windows. If one needs multiple energy windows, several digitizer branches will be created. Furthermore, the projections associated with each energy window can be recorded into one interfile output. In the following example, 3 energy windows are defined separately with their names and energy frames:

> 中文：在SPECT分析中，可以在对从多个能量窗口获得的图像进行后处理时执行减色散射校正方法，例如双能量窗口或三能量窗口方法。如果需要多个能量窗口，将创建多个数字化仪分支。此外，与每个能量窗口相关的投影可以记录到一个文件间输出中。在以下示例中，分别定义了 3 个能量窗口及其名称和能量框架：

    /gate/digitizerMgr/name Window1
    /gate/digitizerMgr/chooseSD crystal
    /gate/digitizerMgr/insert SinglesDigitizer
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window1/setInputCollection Singles
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window1/insert energyFraming
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window1/energyFraming/setMin 315 keV
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window1/energyFraming/setMax 328 keV

    /gate/digitizerMgr/name Window2
    /gate/digitizerMgr/chooseSD crystal
    /gate/digitizerMgr/insert SinglesDigitizer
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window2/setInputCollection Singles
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window2/insert energyFraming
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window2/energyFraming/setMin 328 keV
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window2/energyFraming/setMax 400 keV

    /gate/digitizerMgr/name Window3
    /gate/digitizerMgr/chooseSD crystal
    /gate/digitizerMgr/insert SinglesDigitizer
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window3/setInputCollection Singles
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window3/insert energyFraming
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window3/energyFraming/setMin 328 keV
    /gate/digitizerMgr/crystal/SinglesDigitizer/Window3/energyFraming/setMax 400 keV 

    When specifying the interfile output (see :ref:`interfile_output_of_projection_set-label`), the different window names must be added with the following commands::

    /gate/output/projection/setInputDataName Window1
    /gate/output/projection/addInputDataName Window2
    /gate/output/projection/addInputDataName Window3

For the solid angle weighted energy policy, the effective energy for each pulse is calculated multiplying the deposited energy by a factor that represents the fraction of the solid angle from the pulse position subtended by a virtual pixel centered in the X-Y pulse position at the detector layer readout surface. To this end, the size of the pixel and detector readout surface must be specified. Those characteristics are included using the following commands:

> 中文：对于立体角加权能量策略，每个脉冲的有效能量是通过将沉积能量乘以一个系数来计算的，该系数表示相对于以探测器层读出表面的 X-Y 脉冲位置为中心的虚拟像素所对的脉冲位置的立体角的分数。为此，必须指定像素和探测器读出表面的尺寸。使用以下命令包含这些特征：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert energyFraming
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/setLaw/ solidAngleWeighted
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/solidAngleWeighted/setRentangleLengthX [szX]
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/solidAngleWeighted/setRentangleLengthY [szY]
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/solidAngleWeighted/setZSense4Readout   [1/-1]

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert energyFraming
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/setLaw solidAngleWeighted
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/setMin 250 keV
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/solidAngleWeighted/setRentangleLengthX 2 mm  
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/solidAngleWeighted/setRentangleLengthY 6 mm
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/solidAngleWeighted/setZSense4Readout 1 mm

<a id="clustering-聚类"></a>
#### Clustering

**中文：聚类**

This module has been designed with monolithic crystals read-out by segmented photodetectors in mind. The global module has been developed as follow:

> 中文：该模块在设计时考虑了分段光电探测器的单片晶体读出功能。全局模块的开发如下：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert clustering

If a detected hit is closer than a specified accepted distance to one of the clusters, it is added to the closest one; otherwise, it generates a new cluster. The hits are added summing their deposited energies and computing the energy-weighted centroid position. If two clusters are closer than the accepted distance they are merged following the same criteria. If requested, events with multiple clusters in the same volume can be rejected:

> 中文：如果检测到的命中距离其中一个簇的距离小于指定的接受距离，则将其添加到最近的簇中；否则，它会生成一个新的簇。将命中相加，将其沉积的能量相加并计算能量加权质心位置。如果两个簇比可接受的距离更近，它们将按照相同的标准进行合并。如果需要，可以拒绝在同一 volume 中具有多个集群的事件：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/clustering/setAcceptedDistance [distance plus units]
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/clustering/setRejectionMultipleClusters [0/1]

**Example**:

> 中文：**例子**：

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert  clustering
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/clustering/setAcceptedDistance  5 mm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/clustering/setRejectionMultipleClusters     1

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert     clustering
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/clustering/setAcceptedDistance 10 mm
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/clustering/setRejectionMultipleClusters    0

<a id="efficiency-效率"></a>
#### Efficiency

**中文：效率**

*(Previously Energy Efficiency, Local efficiency, Crystal Blurring(partially))* The efficiency of an imaging system is an important parameter, as it defines its sensitivity: photoelectron conversion probability, transport efficiency inside of a crystal and on its border on the way toward photocathode, quantum efficiency of the photocathode and other types of efficiencies.

> 中文：*（以前的能源效率、局部效率、晶体模糊（部分））* 成像系统的效率是一个重要参数，因为它定义了其灵敏度：光电子转换概率、晶体内部及其边界到光电阴极的传输效率、光电阴极的量子效率和其他类型的效率。

GATE proposes an efficiency digitizer module to take into account such kind of effects:

> 中文：GATE 提出了一种效率数字化仪模块来考虑此类影响：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert    efficiency

Simplest way is to define efficiency independently of energy and same for all crystals:

> 中文：最简单的方法是独立于能量定义效率，并且对于所有晶体都相同：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setUniqueEfficiency <value between 0 and 1>

<a id="energy-mode-能量模式"></a>
##### Energy mode

**中文：能量模式**

To assign efficiency as a function of energy with a help of GATE Distribution `Distributions-label`, use:

> 中文：要借助GATE分布`Distributions-label`将效率分配为能量的函数，请使用：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setMode energy
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setEfficiency <User_Distribution>

**Example**:: /gate/distributions/name energy_eff_distrib /gate/distributions/insert Exponential /gate/distributions/energy_eff_distrib/setLambda 1 keV /gate/distributions/energy_eff_distrib/setAmplitude 100 keV

> 中文：**示例**:: /gate/distributions/name energy_eff_distrib /gate/distributions/insert 指数 /gate/distributions/energy_eff_distrib/setLambda 1 keV /gate/distributions/energy_eff_distrib/setAmplitude 100 keV

and after:

> 中文：以及之后：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setMode energy
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency energy_eff_distrib

Or read efficiencies from a file:

> 中文：或者从文件中读取效率：

**Example**:

> 中文：**例子**：

    /gate/distributions/name energy_eff_distrib
    /gate/distributions/insert File
    /gate/distributions/energy_eff_distrib_file/autoX false
    /gate/distributions/energy_eff_distrib_file/setUnitX keV
    /gate/distributions/energy_eff_distrib_file/setColumnX 0
    /gate/distributions/energy_eff_distrib_file/setColumnY 1
    /gate/distributions/energy_eff_distrib_file/setFileName energy_efficiency.dat
    /gate/distributions/energy_eff_distrib_file/read

where *energy_efficiency.dat* has structure \<energy in keV or MeV specified with `/setUnitX` above\> and \<efficiency\> (do not forget to end the last line with a return) :

> 中文：其中 *energy_efficiency.dat* 具有结构 \<energy in keV or MeV，上面用 `/setUnitX` 指定\> 和 \<efficiency\> （不要忘记以回车结束最后一行）：

    100 0.01
    200 0.12
    511 0.43

<a id="crystal-mode-晶体模式"></a>
##### Crystal mode

**中文：晶体模式**

The different crystals, or groups of crystals, composing a PET/SPECT system can be characterized by their own efficiency. GATE offers a method to describe such efficiency per crystal or volume. To define the efficiency distribution in the scanner, one can specify which level of the volume hierarchy of the system are differentiated (see the examples in `command_line-label`). Then the distribution of efficiency, for each differentiated volume, is specified via a generic distribution, as described in `Distributions-label`:

> 中文：组成PET/SPECT系统的不同晶体或晶体组可以通过其自身的效率来表征。 GATE提供了一种描述每个晶体的效率的方法或volume。为了定义扫描仪中的效率分布，可以指定系统的volume层次结构的哪一级是不同的（参见`command_line-label`中的示例）。然后，对于每个微分volume，效率的分布通过通用分布指定，如`Distributions-label`中所述：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setMode crystal
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setEfficiency <User_Distribution>

**Example**

> 中文：**例子**

In the following examples, one assumes that the system is composed of 8 blocks (level1) of 64 crystals (level2). The first example shows how to specify one efficiency per block, defined in a file named **eff_per_block.dat**, containing 8 values (one per block, one per line in the file, do not forget to end the last line with a return):

> 中文：在以下示例中，假设系统由 8 个块（level1）和 64 个晶体（level2）组成。第一个示例显示如何指定每个块的一个效率，在名为 **eff_per_block.dat** 的文件中定义，包含 8 个值（每个块一个，文件中的每行一个，不要忘记以回车结束最后一行）：

    /gate/distributions/name block_eff_distrib 
    /gate/distributions/insert File 
    /gate/distributions/block_eff_distrib/autoX true 
    /gate/distributions/block_eff_distrib/setFileName eff_per_block.dat 
    /gate/distributions/block_eff_distrib/read

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert efficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/disableLevel 2 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency block_eff_distrib 

In the second example, one specifies a different efficiency for each crystal inside a block, but the scheme is repeated from one block to another. So a pattern of 64 efficiency values is defined in the file **eff_within_block.dat**:

> 中文：在第二个示例中，为块内的每个晶体指定不同的效率，但该方案从一个块到另一个块重复。因此，文件 **eff_within_block.dat** 中定义了 64 个效率值的模式：

    /gate/distributions/name within_block_eff_distrib 
    /gate/distributions/insert File 
    /gate/distributions/within_block_eff_distrib/autoX true 
    /gate/distributions/within_block_eff_distrib/setFileName eff_within_block.dat 
    /gate/distributions/within_block_eff_distrib/read

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert efficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/disableLevel 1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 2 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency within_block_eff_distrib 

Finally, in the next example, each crystal has its own efficiency, described in the file **eff_per_crystal.dat** containing 8 x 64 elements:

> 中文：最后，在下一个示例中，每个晶体都有自己的效率，如包含 8 x 64 元素的文件 **eff_per_crystal.dat** 中所述：

    /gate/distributions/name crystal_eff_distrib 
    /gate/distributions/insert File 
    /gate/distributions/crystal_eff_distrib/autoX true 
    /gate/distributions/crystal_eff_distrib/setFileName eff_per_crystal.dat 
    /gate/distributions/crystal_eff_distrib/read

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert efficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 2 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency crystal_eff_distrib

<a id="pile-up-堆积"></a>
#### Pile-up

**中文：堆积**

An important characteristic of a detector is its response time, which is the time that the detector takes to form the signal after the arrival of the radiation. The duration of the signal is also important. During this period, if a second event can be accepted, this second signal will *pile up* on the first. The resulting digi is a combinaison in terms of time and energy, of the two signals. If N pulses enter in the time window of the same sensitive volume (set by the depth of the system level), the output digi of the pile-up module will be a digi with an output energy defined by the sum of the energies $`( E_{out}= \sum_{i=0}^{N} E_{i} )`$ and a time set to the last time of the last digi participating to the pile-up $`t_{out}=t_{N}`$. Since multiple events are grouped into a unique event with the pile-up effect, one can consider this as a loss of events occuring during a given time length, which can be seen as a dead time effect. Moreover, since the pile-up end time is always updated with the last single occuring, the effect is more or less represented by a paralysable dead-time. To insert a pile-up corresponding to a signal formation time of 100 ns in a module corresponding to the crystal group as described by the 4th level of the system or by its volume_name (which has to be previously attached to a level of the system), one should use:

> 中文：探测器的一个重要特性是其响应时间，即辐射到达后探测器形成信号所需的时间。信号的持续时间也很重要。在此期间，如果可以接受第二个事件，则第二个信号将“堆积”在第一个信号上。由此产生的数字是两个信号在时间和能量方面的组合。如果 N 个脉冲进入同一敏感volume的时间窗口（由系统电平深度设置），则堆积模块的输出数字将是输出能量由$`( E_{out}= \sum_{i=0}^{N} E_{i} )`$能量之和定义的数字，时间设置为最后一个参与堆积$`t_{out}=t_{N}`$的数字的最后时间。由于多个事件被分组为具有堆积效应的唯一事件，因此可以将其视为在给定时间长度内发生的事件丢失，这可以被视为死区时间效应。此外，由于堆积结束时间总是随着最后一次发生而更新，因此效果或多或少由可瘫痪的死区时间来表示。要在与系统第 4 级或其volume_name（必须事先附加到系统的一级）所描述的晶体组相对应的模块中插入与 100 ns 信号形成时间相对应的堆积，应使用：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert pileup 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/pileup/setDepth 4 # to set depth 
    or
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/pileup/setPileupVolume your_volume_name # to set volume name
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/pileup/setPileup 100 ns

<a id="dead-time-死区时间"></a>
#### Dead time

**中文：死区时间**

Due to the shaping time of signals or for any other reason, each detection of a single event can hide the subsequent single detected on the same electronic module. This loss lasts a certain amount of time, depending on the characteristics of the detectors used as well as of the readout electronics. The dead time can be modelled in GATE as shown below. Two models of the dead-time have been implemented in the digitizer: *paralysable* and *nonparalysable* response. These models can be implemented *event by event* during a simulation. The detailed method underlying these models can be found in Knoll 1979 (Radiation detection and measurement, John Wiley & Sons, New York). The fundamental assumptions made by these two models are illustrated in `Like_knoll`.

> 中文：由于信号的整形时间或任何其他原因，单个事件的每次检测都可以隐藏在同一电子模块上检测到的后续单个事件。这种损失会持续一定的时间，具体取决于所使用的探测器以及读出电子设备的特性。死区时间可以在GATE中建模，如下所示。数字化仪中实现了两种死区时间模型：*可瘫痪*和*不可瘫痪*响应。这些模型可以在simulation期间*逐个事件*实施。这些模型背后的详细方法可以在 Knoll 1979（辐射检测和测量，John Wiley & Sons，纽约）中找到。这两个模型所做的基本假设如`Like_knoll`所示。

![Figure 4: Like_knoll](../figures/Like_knoll.jpg)

*For 7 incoming particles and a fixed dead-time <span class="math inline"><em>τ</em></span>, the <em>nonparalysable</em> electronic readout will accept 3 particles, and the <em>paralysable</em> will accept only 1 particle (the dashed arrows represents the removed events, while the solid arrows are the accepted singles)*

> 中文：*对于 7 个传入粒子和固定死区时间 <span class="math inline"><em>τ</em></span>，<em>不可瘫痪</em> 电子读数器将接受 3 个粒子，而<em>可瘫痪</em> 电子读数器将仅接受 1 个粒子（虚线箭头表示已删除的事件，而实线箭头表示接受的单个事件）*

The dead time module is applied to a specific volume within the Sensitive Detector system hierarchy. All events taking place within this volume level will trigger a dead-time detector response. This action of the digitizer simulates the time during which this detector, busy at processing a particle, will not be able to process the next one. Moreover, one can simulate the case where data are accumulated into a buffer, which is written to a mass storage having a time access, during which no other data can be processed. In such a case, the dead time is not started after the first data, but once the buffer is full. This case can also be simulated in GATE.

> 中文：死区时间模块应用于灵敏检测器系统层次结构中的特定volume。在此volume级别内发生的所有事件都将触发死区时间检测器响应。数字化仪的这一动作模拟了探测器忙于处理一个粒子而无法处理下一个粒子的时间。此外，可以模拟这样一种情况：数据累积到缓冲器中，该缓冲器被写入具有时间访问的大容量存储器，在此期间不能处理其他数据。在这种情况下，死区时间不是在第一个数据之后开始，而是在缓冲区满后开始。这种情况也可以在GATE中模拟。

To apply a dead-time to the volume_name (which has to be previously attached to a level of the system), the following commands can be used:

> 中文：要将死区时间应用于volume_name（必须事先附加到系统的某个级别），可以使用以下命令：

    # ATTACHEMENT TO THE SYSTEM 
    /gate/systems/system_name/system_level_name/attach volume_name 
    ..
    ..
    # DEADTIME 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert deadtime 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setDeadTime 100000. ns 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setMode paralysable 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/chooseDTVolume volume_name 

The name *system_name* and its corresponding *system_level_name* do not exist and have to be chosen in the tables given in `defining_a_system-label`.

> 中文：名称*system_name*及其对应的*system_level_name*不存在，必须在`defining_a_system-label`中给出的表中选择。

In the second example, a dead time corresponding to a disk access of 1 µs for a memory buffer of 1 Mbyte is given. The *setMode* command specifies the behavior of the dead time during the disk access. If this mode is set to 0, the memory buffer is assumed to be a shared resource for the computer, and thus is not available during the disk writing. So, no data can fill the buffer during the disk access. On the other hand, in case of model 1, the buffer is immediately freed after being sent to the disk controller. Data are thus not rejected, unless the buffer is filled up again, before the disk access is finished. In such a case, the dead time module will be totally transparent (ie. will not reject any data), unless the counting rate is high enough to fill the buffer in a time lower than the disk access dead time:

> 中文：在第二个示例中，给出了与 1 MB 内存缓冲区的 1 µs 磁盘访问相对应的死区时间。 *setMode* 命令指定磁盘访问期间死区时间的行为。如果该模式设置为0，则内存缓冲区被假定为计算机的共享资源，因此在磁盘写入期间不可用。因此，在磁盘访问期间没有数据可以填充缓冲区。另一方面，在模型 1 的情况下，缓冲区在发送到磁盘控制器后立即释放。因此，数据不会被拒绝，除非在磁盘访问完成之前缓冲区再次被填满。在这种情况下，死区时间模块将是完全透明的（即不会拒绝任何数据），除非计数率足够高以在低于磁盘访问死区时间的时间内填充缓冲区：

    # ATTACHEMENT TO THE SYSTEM 
    /gate/systems/system_name/system_level_name/attach volume_name
    ..
    ..
    # DEADTIME 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert deadtime 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/deadtime/setDeadTime 1 mus 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/deadtime/setMode nonparalysable 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/deadtime/chooseDTVolume volume_name 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/deadtime/setBufferSize 1 MB 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/deadtime/setBufferMode 0

    or in case of sensitive detector with a name "crystal":
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert deadtime 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setDeadTime 1 mus 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setMode nonparalysable 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/chooseDTVolume volume_name 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setBufferSize 1 MB 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setBufferMode 0

<a id="noise-噪音"></a>
#### Noise

**中文：噪音**

Different sources of background noise exist in a PET/SPECT architecture. For example, the electronics can introduce its own noise, or some crystals used for the detection, such as LSO, contains radioactive nucleus, which can contribute to the background detection count rate. Within GATE, the *noise* module adds such background events, in a totally generic way, so that any kind of source of noise can be simulated. To do so, the energy and the inter-event time interval are chosen randomly, for each event, into user defined distributions, by using the mechanism described in `Distributions-label`.

> 中文：PET/SPECT架构中存在不同的sources背景噪声。例如，电子设备可能会引入其自身的噪声，或者某些用于检测的晶体（例如LSO）包含放射性核，这可能会影响背景检测计数率。在GATE内，*噪声*模块以完全通用的方式添加此类背景事件，以便可以模拟任何类型的source噪声。为此，通过使用`Distributions-label`中描述的机制，将每个事件的能量和事件间时间间隔随机选择为用户定义的分布。

In the following example, a noise source is introduced, whose energy is distributed according to a Gaussian law, and whose time distribution follows a Poisson process. To do this, one first defines the two necessary distributions. Since the noise description uses the distribution of the time interval between consecutive events, one has to define an exponential distribution. Indeed, if the probability of detecting k events in a time interval of t is distributed along a Poisson law $`P_1(k,t) = e^{-\lambda t }\frac{(\lambda t)^k}{k!}`$, then the probability density of having a time interval in the range $`[t;t+dt]`$ between two consecutive events is given by $`dP_2(t) = \lambda e^{-\lambda t}dt`$:

> 中文：In the following example, a noise source is introduced, whose energy is distributed according to a Gaussian law, and whose time distribution follows a Poisson process.为此，首先定义两个必要的分布。 Since the noise description uses the distribution of the time interval between consecutive events, one has to define an exponential distribution. Indeed, if the probability of detecting k events in a time interval of t is distributed along a Poisson law $`P_1(k,t) = e^{-\lambda t }\frac{(\lambda t)^k}{k!}`$, then the probability density of having a time interval in the range $`[t;t+dt]`$ between two consecutive events is given by $`dP_2(t) = \lambda e^{-\lambda t}dt`$:

    /gate/distributions/name energy_distrib 
    /gate/distributions/insert Gaussian 
    /gate/distributions/energy_distrib/setMean 450 keV 
    /gate/distributions/energy_distrib/setSigma 1 keV

    /gate/distributions/name dt_distrib 
    /gate/distributions/insert Exponential 
    /gate/distributions/dt_distrib/setLambda 7.57 mus

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert noise
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/noise/setDeltaTDistribution dt_distrib 
    /gate/digitizer/Mgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/noise/setEnergyDistribution energy_distrib

    or in case of sensitive detector with a name "crystal":

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert noise 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/noise/setDeltaTDistribution dt_distrib 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/noise/setEnergyDistribution energy_distrib

The special event ID, **event_ID=-2**, is assigned to these noise events.

> 中文：特殊事件ID、**event_ID=-2** 被分配给这些噪声事件。

<div id="merger-label">

> 中文：<div id="合并标签">

Merger (for multiple sensitive detectors) ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ In case of multiple sensitive detectors:

> 中文：合并（对于多个敏感检测器） ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 如果是多个敏感检测器：

    /gate/<detector1>/attachCrystalSD
    /gate/<detector2>/attachCrystalSD
    /gate/<detector3>/attachCrystalSD

</div>

> 中文：</div>

it is possible at some point of your simulation to merge Singles from these different sensitive detectora by doing :

> 中文：在您的simulation的某个点上，可以通过执行以下操作来合并来自这些不同敏感探测器的单身人士：

    /gate/digitizerMgr/<detector2>/SinglesDigitizer/<singles_digitizer_name>/insert merger
    /gate/digitizerMgr/<detector2>/SinglesDigitizer/<singles_digitizer_name>/addInput <singles_digitizer_name>_<detector1>

It is easy to see the correct use of the module on the exemple:

> 中文：在示例中很容易看出模块的正确使用：

    # ATTACH SD
    /gate/crystal1/attachCrystalSD
    /gate/crystal2/attachCrystalSD
    /gate/crystal3/attachCrystalSD
    ...
    # DIGITIZER
    /gate/digitizerMgr/crystal1/SinglesDigitizer/Singles/insert adder
    /gate/digitizerMgr/crystal2/SinglesDigitizer/Singles/insert adder
    /gate/digitizerMgr/crystal3/SinglesDigitizer/Singles/insert adder

    /gate/digitizerMgr/crystal3/SinglesDigitizer/Singles/insert       merger
    /gate/digitizerMgr/crystal3/SinglesDigitizer/Singles/addInput     Singles_crystal1
    /gate/digitizerMgr/crystal3/SinglesDigitizer/Singles/addInput     Singles_crystal2

**Important note:** merger must be inserted for the last attached sensitive detector otherwise it will not work.

> 中文：**重要提示：** 必须为最后连接的敏感探测器插入合并，否则它将无法工作。

In the output you will have Singles collections stored for both sensitive detectors, however only for the last attached you will have the result corresponding to merged output(ex., in Root):

> 中文：在输出中，您将为两个敏感检测器存储 Singles 集合，但是仅对于最后一个连接，您才会获得与合并输出相对应的结果（例如，在根中）：

    Singles_crystal1 #(contains the outpout of last digitizer module used for crystal1 in this ex.) 
    Singles_crystal2 #(contains the outpout of last digitizer module used for crystal2 in this ex.)  
    Singles_crystal3 #(contains the outpout of last digitizer module used for crystal1+crystal2+crystal3 in this ex.) 

Thus, the output of *Singles_crystal3* should be used in the following analysis or be inserted for CoincideneSorter:

> 中文：因此，*Singles_crystal3* 的输出应用于以下分析或插入CoincideneSorter：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_crystal3

<a id="intrinsic-resolution-固有分辨率"></a>
#### Intrinsic resolution

**中文：固有分辨率**

*(Previously blurring with crystals of different compositions, now includes GateLightYield, GateTransferEfficiency, and GateQuantumEfficiency)*

> 中文：*（之前使用不同成分的晶体进行模糊处理，现在包括GateLightYield、GateTransferEfficiency和GateQuantumEfficiency）*

This resolution simulates a Gaussian blurring of the energy spectrum based on the following model:

> 中文：该分辨率基于以下模型模拟能谱的高斯模糊：

$`R=\sqrt{{2.35}^2\cdot\frac{1+\bar{\nu}}{{\bar{N}}_{ph}\cdot \bar{\epsilon} \cdot \bar{p}} +{R_i}^2}`$

> 中文：$`R=\sqrt{{2.35}^2\cdot\frac{1+\bar{\nu}}{{\bar{N}}_{ph}\cdot \bar{\epsilon} \cdot \bar{p}} +{R_i}^2}`$

where $`N_{ph}=LY\cdot E`$ and $`LY`$, $`\bar p`$ and $`\bar \epsilon`$, are the Light Yield, Transfer, and Quantum Efficiency for each crystal.

> 中文：其中 $`N_{ph}=LY\cdot E`$ 和 $`LY`$、$`\bar p`$ 和 $`\bar \epsilon`$ 是每个晶体的光产量、传输效率和量子效率。

$`\bar{\nu}`$ is the relative variance of the gain of a Photo Multiplier Tube (PMT) or of an Avalanche Photo Diode (APD). It is hard-codded and set to 0.1.

> 中文：$`\bar{\nu}`$ 是光电倍增管 (PMT) 或雪崩光电二极管 (APD) 增益的相对方差。它是硬编码的并设置为 0.1。

If the intrinsic resolutions, $`( R_i )`$, of the individual crystals are not defined, then they are set to one.

> 中文：如果单个晶体的固有分辨率 $`( R_i )`$ 未定义，则它们设置为 1。

LightYield: It converts the *digi* energy into the number of scintillation photons emitted, $`N_{ph}`$.

> 中文：LightYield：它将*digi*能量转换为发射的闪烁光子的数量，$`N_{ph}`$。

TransferEfficiency: the transfer efficiencies of the light photons in each crystal. It reduces the "pulse" energy (by reducing the number of scintillation photons) by a transfer efficiency coefficient which must be a number between 0 and 1.

> 中文：TransferEfficiency：每个晶体中光子的传输效率。它通过传输效率系数来减少“脉冲”能量（通过减少闪烁光子的数量），该系数必须是 0 到 1 之间的数字。

QuantumEfficiency: simulates the quantum efficiency for each channel of a photo-detector, which can be a Photo Multiplier Tube (PMT) or an Avalanche Photo Diode (APD).

> 中文：QuantumEfficiency：模拟光电探测器每个通道的量子效率，光电探测器可以是光电倍增管（PMT）或雪崩光电二极管（APD）。

It is possible also take into account the crosstalk of the scintillation light between neighboring crystals. The percentage of energy that is given to the neighboring crystals is determined by the user. To insert a crosstalk module for corners and for egdes, please use *setXtalkEdgesFraction* and *setXtalkCornersFraction*.

> 中文：还可以考虑相邻晶体之间的闪烁光的串扰。给予邻近晶体的能量百分比由用户决定。要插入角点和边缘的串扰模块，请使用 *setXtalkEdgesFraction* 和 *setXtalkCornersFraction*。

The command lines are illustrated using an example of a phoswich module made of two layers of different crystals. One crystal has a light yield of 27000 photons per MeV (LSO crystal), a transfer efficiency of 28%, and an intrinsic resolution of 8.8%. The other crystal has a light yield of 8500 photons per MeV (LuYAP crystal), a transfer efficiency of 24% and an intrinsic resolution of 5.3%

> 中文：使用由两层不同晶体制成的 phoswich 模块的示例来说明命令行。一颗晶体的光产量为每MeV（LSO晶体）27000个光子，传输效率为28%，固有分辨率为8.8%。另一种晶体的光产量为每MeV（LuYAP晶体）8500个光子，传输效率为24%，固有分辨率为5.3%

In the case of a *cylindricalPET* system, the construction of the crystal geometry is truncated for clarity (the truncation is denoted by ...). The *digitizer* command lines are:

> 中文：在 *cylindricalPET* 系统的情况下，为了清晰起见，晶体几何结构被截断（截断用...表示）。 *数字转换器*命令行是：

    # LSO layer 
    /gate/crystal/daughters/name LSOlayer .... 

    # BGO layer 
    /gate/crystal/daughters/name LuYAPlayer .... 

    # A T T A C H S Y S T E M .... 
    /gate/systems/cylindricalPET/crystal/attach crystal 
    /gate/systems/cylindricalPET/layer0/attach LSOlayer 
    /gate/systems/cylindricalPET/layer1/attach LuYAPlayer 

    # A T T A C H C R Y S T A L S D 
    /gate/LSOlayer/attachCrystalSD 
    /gate/LuYAPlayer/attachCrystalSD 

    # In this example the phoswich module is represented by the *crystal* volume and is made of two different material layers. 
    # To apply the resolution blurring of equation , the parameters discussed above must be defined for each layer 
    #(i.e. Light Yield, Transfer, Intrinsic Resolution, and the Quantum Efficiency).
    # DEFINE INTRINSIC RESOLUTION 
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/insert intrinsicResolution
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setIntrinsicResolution 0.088 
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setEnergyOfReference 511 keV
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setTECoef 0.28 
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setLightOutput 27000 
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setUniqueQE 0.1
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setXtalkEdgesFraction 0.1
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setXtalkCornersFraction 0.05

    /gate/digitizerMgr/LuYAPlayer/SinglesDigitizer/Singles/insert intrinsicResolution
    /gate/digitizerMgr/LuYAPlayer/SinglesDigitizer/Singles/intrinsicResolution/setIntrinsicResolution 0.088 
    /gate/digitizerMgr/LuYAPlayer/SinglesDigitizer/Singles/intrinsicResolution/setEnergyOfReference 511 keV
    /gate/digitizerMgr/LuYAPlayer/SinglesDigitizer/Singles/intrinsicResolution/setTECoef 0.24
    /gate/digitizerMgr/LuYAPlayer/SinglesDigitizer/Singles/intrinsicResolution/setLightOutput 8500 
    /gate/digitizerMgr/LuYAPlayer/SinglesDigitizer/Singles/intrinsicResolution/setUniqueQE 0.1
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setXtalkEdgesFraction 0.15
    /gate/digitizerMgr/LSOlayer/SinglesDigitizer/Singles/intrinsicResolution/setXtalkCornersFraction 0.1

Note: A complete example of a phoswich module can be in the PET benchmark.

> 中文：注意： phoswich 模块的完整示例可以在PET 基准测试中找到。

**Note for Quantum Efficiency**

> 中文：**量子效率注释**

With the previous commands, the same quantum efficiency will be applied to all the detector channels. The user can also provide lookup tables for each detector module. These lookup tables are built from the user files.

> 中文：使用前面的命令，相同的量子效率将应用于所有探测器通道。用户还可以为每个检测器模块提供查找表。这些查找表是根据用户文件构建的。

To set multiple quantum efficiencies using files (*fileName1*, *fileName2*, ... for each of the different modules), the following commands can be used:

> 中文：要使用文件（*fileName1*、*fileName2*，...对于每个不同的模块）设置多个量子效率，可以使用以下命令：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert quantumEfficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/intrinsicResolution/useFileDataForQE fileName1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/intrinsicResolution/useFileDataForQE fileName2  

If the *crystal* volume is a daughter of a *module* volume which is an array of 8 x 8 crystals, the file *fileName1* will contain 64 values of quantum efficiency. If several files are given (in this example two files), the program will choose randomly between theses files for each *module*.

> 中文：如果 *crystal* volume 是 *module* volume（8 x 8 晶体阵列）的子级，则文件 *fileName1* 将包含 64 个量子效率值。如果给定了多个文件（在本例中为两个文件），程序将为每个*模块*在这些文件之间随机选择。

<a id="crosstalk-相声"></a>
#### Crosstalk

**中文：相声**

The crosstalk module simulates the optical and/or electronic crosstalk of the scintillation light between neighboring crystals. Thus, if the input pulse arrives in a crystal array, this module creates pulses around it (in the edge and corner neighbor crystals). The percentage of energy that is given to the neighboring crystals is determined by the user. To insert a crosstalk module that distributes 10% of input pulse energy to the adjacent crystals and 5% to the corner crystals, the following commands can be used:

> 中文：串扰模块模拟相邻晶体之间闪烁光的光学和/或电子串扰。因此，如果输入脉冲到达晶体阵列，该模块会在其周围（在边缘和角落的相邻晶体中）创建脉冲。给予邻近晶体的能量百分比由用户决定。要插入一个串扰模块，将 10% 的输入脉冲能量分配到相邻晶体，将 5% 分配到角晶体，可以使用以下命令：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert crosstalk 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/crosstalk/setEdgesFraction 0.1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/crosstalk/setCornersFraction 0.05 

In this example, a pulse is created in each neighbor of the crystal that received the initial pulse. These secondary pulses have 10% (5% for each corner crystals) of the initial energy of the pulse.

> 中文：在此示例中，在接收初始脉冲的晶体的每个相邻晶体中都会创建一个脉冲。这些次级脉冲具有脉冲初始能量的 10%（每个角晶体 5%）。

**BEWARE:** this module works only for a chosen volume that is an array repeater!!!

> 中文：**BEWARE:** 该模块仅适用于所选的volume，即阵列中继器！！！

<a id="memory-buffers-and-bandwidth-内存缓冲区和带宽"></a>
#### Memory buffers and bandwidth

**中文：内存缓冲区和带宽**

To mimic the effect of limited transfer rate, a module models the data loss due to an overflow of a memory buffer, read periodically, following a given reading frequency. This module uses two parameters, the reading frequency $`\nu`$ and the memory depth $`D`$ . Moreover, two reading methods can be modelled, that is, in an event per event basis (an event is read at each reading clock tick), or in a full buffer reading basic (at each reading clock tick, the whole buffer is emptied out). In the first reading method, the data rate is then limited to $`\nu`$ , while in the second method, the data rate is limited to $`D\cdot\nu`$. When the size limit is reached, any new pulse is rejected, until the next reading clock tick arrival which frees a part of the buffer. In such a case, a non null buffer depth allows to manage a local rise of the input data flow. To specify a buffer, read at 10 MHz, with a buffer depth of 64 events, in a mode where the whole buffer is read in one clock tick, one can use:

> 中文：为了模拟有限传输速率的影响，模块对由于内存缓冲区溢出而导致的数据丢失进行建模，并按照给定的读取频率定期读取。该模块使用两个参数，读取频率$`\nu`$和存储深度$`D`$。此外，可以对两种读取方法进行建模，即，在每个事件的基础上（在每个读取时钟滴答处读取一个事件），或在全缓冲区读取基础上（在每个读取时钟滴答处，整个缓冲区被清空）。在第一种读取方法中，数据速率被限制为$`\nu`$，而在第二种方法中，数据速率被限制为$`D\cdot\nu`$。当达到大小限制时，任何新脉冲都会被拒绝，直到下一个读取时钟节拍到达，这会释放一部分缓冲区。在这种情况下，非空缓冲区深度允许管理输入数据流的局部上升。要指定一个缓冲区，在 10 MHz 处读取，缓冲区深度为 64 个事件，在一个时钟周期内读取整个缓冲区的模式下，可以使用：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert buffer 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/buffer/setBufferSize 64 B 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/buffer/setReadFrequency 10 MHz 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/buffer/setMode 1 

The size of the buffer represents the number of elements, 64 Singles in this example, that the user can store in a buffer. To read the buffer in an event by event basis, one should replace the last line by **setMode = 0.**

> 中文：缓冲区的大小表示用户可以在缓冲区中存储的元素数量，在此示例中为 64 个 Singles。要按事件读取缓冲区，应将最后一行替换为 **setMode = 0。**

<a id="grid-discretization-module-网格离散化模块"></a>
#### Grid discretization module

**中文：网格离散化模块**

This module allows to simulate the readout of strip and pixelated detectors. Since it is a local module, the first thing is to attach it to a specific volume that must be acting as a SD:

> 中文：该模块允许模拟条形和像素化探测器的读数。由于它是本地模块，因此第一件事是将其附加到特定的volume，该volume必须充当SD：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/insert gridDiscretizator

The number of the strips/pixels must be specified in X and Y directions. In addition, the width of the strips/pixel and an offset can be specified to take into account the insensitive material in the detector layer:

> 中文：必须在 X 和 Y 方向指定条带/像素的数量。此外，可以指定条带/像素的宽度和偏移量，以考虑探测器层中的不敏感材料：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberStripsX [Nx]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberStripsY [Ny]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripOffsetX  [offSet_x]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripOffsetY  [offSet_y]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripOffsetZ  [offSet_z]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripWidthX   [size_x]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripWidthY   [size_y]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripWidthZ   [size_z]

The *hits* detected in the strips/pixels are merged at the center of the strip/pixel in each spatial direction. When strips are defined in both spatial directions, only the hits in the volume defined by the intersection of two strips are stored; thus, generating pixels.

> 中文：在条带/像素中检测到的“命中”在每个空间方向上的条带/像素的中心处合并。当在两个空间方向上定义条带时，仅存储由两个条带相交定义的volume中的命中；从而生成像素。

When the grid discretization module is employed to reproduce the response of strip detectors, it should be generally applied followed by a strip activation energy threshold and a multiple single rejection module to avoid ambiguous strip-intersection identification.

> 中文：当采用网格离散化模块来再现带状探测器的响应时，通常应应用带状激活能量阈值和多重单拒绝模块，以避免模糊的带状交叉点识别。

On the other hand, when pixelated crystals are simulated, it can be of interest to apply the readout at the level of blocks composed of several pixels. The number of readout blocks can be set individually in each direction using the following commands:

> 中文：另一方面，当模拟像素化晶体时，在由多个像素组成的块级别应用读出可能会很有趣。可以使用以下命令在每个方向上单独设置读出块的数量：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberReadOutBlocksX [NBx]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberReadOutBlocksY [NBy]

The energy in the block corresponds to the sum of the deposited energy and the position to the energy weighted centroid position in the pixels that composed the block.

> 中文：块中的能量对应于沉积能量和组成该块的像素中的能量加权质心位置的总和。

Example:

> 中文：例子：

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert gridDiscretizator
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setNumberStripsX 1
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setNumberStripsY 1
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setStripOffsetX 0.2 cm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setStripOffsetY 0.2 cm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setStripOffsetZ 0.2 cm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setStripWidthX 0.3 cm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setStripWidthY 0.3 cm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setStripWidthZ 0.3 cm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setNumberReadOutBlocksX 1
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/gridDiscretizator/setNumberReadOutBlocksY 1

<a id="ideal-adder-module-理想加法器模块"></a>
#### Ideal adder module

**中文：理想加法器模块**

This module has been designed with the aim of recovering the exact Compton kinematics to enable further studies.

> 中文：该模块的设计目的是恢复精确的康普顿运动学，以便进一步研究。

The adderCompton module was designed with the same aim. However, it does not work properly when there are several photonic hits with secondary electronic hit associated in the same volume since the module only distinguish between photonic and electronic hits. The adderCompton module is designed so that the energy of the electronic *hits* is added to the last photonic hit in the same volume. Therefore, when there are two photonic hits in the same volume, the energy of all the electronic hits is added to the second photonic hit leaving the first hit in general with an incorrect null energy deposition associated.

> 中文：adderCompton 模块的设计也是出于同样的目的。然而，当同一volume中存在多个光子命中和二次电子命中时，它无法正常工作，因为该模块仅区分光子和电子命中。 adderCompton 模块的设计使得电子*命中*的能量被添加到同一volume中的最后一个光子命中。因此，当同一volume中有两个光子撞击时，所有电子撞击的能量都会添加到第二个光子撞击中，从而使第一次撞击通常与相关的不正确的零能量沉积有关。

In order to develop an adder that allows us to recover the exact Compton kinematics also when several primary photonic hits occur in the same volume, extra information such as post-step process, creator process, initial energy of the track, final energy, trackID and parentID was added to the pulses. This module creates a *single* from each primary photon *hit* that undergoes a Compton, Photoelectric or Pair Creation interaction. Additional information, such as the energy of the photon that generates the pulse before (*energyIni*) and after (*energyFinal*) the primary interaction is included to be able to recover the ideal Compton kinematics, hence its name. These attributes have invalid values (-1) when this module is not applied. The deposited energy value (*energy*) of each pulse should correspond to the sum of the deposited energy of the primary hit and all the secondary hits produced by it. The deposited energy was validated using livermore physics list. Note that the method applied to obtained the deposited energy (\*energy attribute) is not robust and may lead to incorrect values for other physics list.

> 中文：为了开发一个加法器，使我们能够在同一volume中发生多个初级光子命中时恢复精确的康普顿运动学，额外的信息（例如后步过程、创建者过程、轨道的初始能量、最终能量、trackID和parentID）被添加到脉冲中。该模块从经历康普顿、光电或配对创建相互作用的每个主光子“命中”创建“单个”。其他信息，例如在主相互作用之前 (*energyIni*) 和之后 (*energyFinal*) 生成脉冲的光子能量，都包含在内，以便能够恢复理想的康普顿运动学，因此得名。当未应用此模块时，这些属性具有无效值 (-1)。每个脉冲的沉积能量值（*能量*）应对应于初级撞击和其产生的所有次级撞击的沉积能量之和。使用利弗莫尔物理列表验证沉积的能量。请注意，用于获取沉积能量（\*能量属性）的方法并不稳健，可能会导致其他物理列表的值不正确。

It can be employed using the following command:

> 中文：可以使用以下命令来使用它：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/insert    adderComptPhotIdeal

The option to reject those events in which the primary photon undergoes at least one interaction different from Compton or Photoelectric is included in the global module using the following command::

> 中文：使用以下命令，可以在全局模块中包含拒绝主光子经历至少一种与康普顿或光电不同的相互作用的事件的选项：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/adderComptPhotIdeal/rejectEvtOtherProcesses [1/0]

In order to get one *single* per volume, the user can apply another module afterwards such as the standard adder to handle multiple interactions.

> 中文：为了每volume获得一个*单个*，用户可以随后应用另一个模块（例如标准加法器）来处理多个交互。

Example:

> 中文：例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert    adderComptPhotIdeal
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/adderComptPhotIdeal/rejectEvtOtherProcesses 0

<a id="doi-modeling-doi建模"></a>
#### DoI modeling

**中文：DoI建模**

The DoI modeling digitizer is applied using the following command.:

> 中文：使用以下命令应用DoI建模数字转换器：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/insert    doIModel

Example:

> 中文：例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert    doIModel

The different considered DoI models can be applied to two readout geometries (Schaart et al. 2009): front surface (entrance surface) readout, in which the photodetector is placed on the crystal surface facing the radiation source, and conventional back-surface (exit surface) readout. To this end, the growth-direction of the DoI must be specified using the command.:

> 中文：所考虑的不同DoI模型可应用于两种读出几何结构（Schaart et al. 2009）：前表面（入口表面）读出，其中光电探测器放置在面向辐射source的晶体表面上，以及传统的背表面（出口表面）读出。为此，必须使用以下命令指定DoI的生长方向：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/setAxis      0 0 1

Example:

> 中文：例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/setAxis     0 0 1    

In the above example the growth-direction of the DoI is set to the growth direction of the Z-axis. The criterion for the DoI growth is set towards the readout surface and thereby the DoI value in that surface corresponds to the thickness of the crystal. The opposite surface of the readout surface is referred to as exterior surface. Therefore, the different uncertainty models implemented can be applied to the different readout configurations.

> 中文：在上面的示例中，DoI的生长方向设置为Z轴的生长方向。 DoI生长的标准设置为朝向读出表面，因此该表面中的DoI值对应于晶体的厚度。读出表面的相对表面被称为外表面。因此，所实现的不同不确定性模型可以应用于不同的读出配置。

Two options are available for the DoI modelling: dual layer structure and exponential function for the DoI uncertainty. The dual layer model discretizes the ground-truth DoI into two positions in the crystal. If the position of the pulse is recorded in the half of the crystal closer to the readout surface, the DoI is set to the central section, otherwise it is set to the exterior surface. This model can be selected using the following command:

> 中文：DoI 建模有两个选项：双层结构和DoI 不确定性的指数函数。双层模型将真实值DoI离散到晶体中的两个位置。如果脉冲的位置记录在靠近读出表面的晶体的一半中，则DoI设置为中心部分，否则设置为外表面。可以使用以下命令选择该模型：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/setDoIModel      dualLayer

Example:

> 中文：例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/setDoIModel      dualLayer   

The DoI exponential uncertainty is modeled as a negative exponential function in the DoI growth-direction. FWHM value at the exterior surface (maximum uncertainty) and the exponential decay constant must be set as input parameters. This uncertainty model and the necessary parameters can be loaded using the following commands.:

> 中文：DoI指数不确定性被建模为DoI增长方向上的负指数函数。 FWHM 外表面值（最大不确定性）和指数衰减常数必须设置为输入参数。可以使用以下命令加载该不确定性模型和必要的参数：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/setDoIModel              DoIBlurrNegExp
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/DoIBlurrNegExp/setExpInvDecayConst       [length]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/DoIBlurrNegExp/setCrysEntranceFWHM       [length]

Example:

> 中文：例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/setDoIModel              DoIBlurrNegExp
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/DoIBlurrNegExp/setExpInvDecayConst   1.4 nm
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/DoIBlurrNegExp/setCrysEntranceFWHM   1.4 nm

<a id="time-delay-延时"></a>
#### Time delay

**中文：延时**

This module delays the time value of the detected pulses in a specified *Sensitive Detector* volume. It can be useful in a Compton camera system, for instance, to delay the *singles* in the scatterer detector when the absorber gives the coincidence trigger:

> 中文：该模块延迟指定*灵敏检测器* volume 中检测到的脉冲的时间值。例如，它在康普顿相机系统中很有用，当吸收体发出重合触发时，可以延迟散射体探测器中的*单光*：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/insert  timeDelay
    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/timeDelay/setTimeDelay [time value]

    /gate/digitizerMgr/<sensitive_detector_name2>/SinglesDigitizer/<singles_digitizer_name>/insert  timeDelay
    /gate/digitizerMgr/<sensitive_detector_name2>/SinglesDigitizer/<singles_digitizer_name>/timeDelay/setTimeDelay [time value]

Example:

> 中文：例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert    timeDelay
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/timeDelay/setTimeDelay 12 ns

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert     timeDelay
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/timeDelay/setTimeDelaY  14 ns

<a id="multiple-rejection-module-多重剔除模块"></a>
#### Multiple rejection module

**中文：多重剔除模块**

This is a module that allows you to discard multiple digis on the level of Singles construction. It can be inserted using the following commands.:

> 中文：该模块允许您在单打构建级别上丢弃多个数字。可以使用以下命令插入它：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/insert  multipleRejection

The definition of what is considered multiple pulses must be set. Two options are available: more than one pulse in the same volume name or more than one pulses in the same volumeID. When several identical volumes are needed, for example for several scatterer layers, they are usually created as copies using a repeater. In that case, all volumes share the same name but they have different volumeID. The difference between the rejection based on volume name and volumeID is important in those cases. These options are selected using the following command line.:

> 中文：必须设置多脉冲的定义。有两种选择：同一volume名称中的多个脉冲或同一VolumeID中的多个脉冲。当需要多个相同的volumes时，例如对于多个散射体层，通常使用中继器将它们创建为副本。在这种情况下，所有volumes共享相同的名称，但它们具有不同的VolumeID。在这些情况下，基于volume名称和VolumeID的拒绝之间的区别很重要。使用以下命令行选择这些选项：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/multipleRejection/setMultipleDefinition [volumeID/volumeName]

Then, the rejection can be set to the whole event or only to those pulses within the same volume name or volumeID where the multiplicity happened.:

> 中文：然后，可以将拒绝设置为整个事件或仅设置为发生多重性的相同volume名称或VolumeID内的那些脉冲。：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/multipleRejection//setEventRejection [1/0]

Example:

> 中文：例子：

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert                        multipleRejection
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/multipleRejection/setMultipleDefinition volumeID
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/multipleRejection/setEventRejection 1

<a id="virtual-segmentation-虚拟分割"></a>
#### Virtual segmentation

**中文：虚拟分割**

In traditional PET image reconstruction, software like CASToR utilizes crystal IDs instead of the position of the interaction. This approach has sufficed because the small crystals' size inherently defines the spatial resolution. However, new PET scanner systems are exploring the use of monolithic crystals, which can reconstruct interaction positions within the crystal with a specific resolution.

> 中文：在传统的PET图像重建中，CASToR等软件使用晶体IDs而不是交互的位置。这种方法已经足够了，因为小晶体的尺寸本质上决定了空间分辨率。然而，新的PET扫描仪系统正在探索使用单片晶体，它可以以特定的分辨率重建晶体内的相互作用位置。

The Virtual Segmentation Digitizer module provides a mechanism to generate an ID based on a virtual segmentation of the monolithic crystal, aligned with its spatial resolution. Ideally, the pitch size should be at least half of the position resolution. This virtual segmentation occurs post-simulation, ensuring that the simulation speed remains uncompromised even when dealing with large systems and numerous crystals such as total-body PET scans.

> 中文：虚拟分段数字转换器模块提供了一种机制，可根据单片晶体的虚拟分段生成ID，并与其空间分辨率对齐。理想情况下，节距大小应至少是位置分辨率的一半。这种虚拟分割发生在simulation之后，确保即使在处理大型系统和大量晶体（例如全身PET扫描）时，simulation的速度也不会受到影响。

A GateTool associated with this digitizer allows users to create a new geometry macro with the segmented geometry, suitable for use in image reconstruction software.

> 中文：与该数字化仪关联的GateTool允许用户使用分段几何创建新的几何宏，适合在图像重建软件中使用。

**Geometry Requirements:**

> 中文：**几何要求：**

To utilize this digitizer, the cylindricalPET geometry must be configured as follows: The size of the crystal should be defined at the Submodule level using Air as the material. The crystal and layer0 levels should both reflect the crystal size and use the crystal's material. This setup allows new virtual IDs for the XYZ axes to be assigned at the Layer, Crystal, and Submodule levels, respectively.

> 中文：要利用此数字化仪，必须按如下方式配置圆柱形 PET 几何形状： 晶体的尺寸应使用空气作为材料在子模块级别定义。晶体和 Layer0 级别都应反映晶体大小并使用晶体的材料。此设置允许分别在层、晶体和子模块级别为 XYZ 轴分配新的虚拟IDs。

Example:

> 中文：例子：

    # CRYSTAL
    /gate/rsector/daughters/name crystal
    /gate/rsector/daughters/insert box
    /gate/crystal/geometry/setXLength 10. mm
    /gate/crystal/geometry/setYLength 59. mm
    /gate/crystal/geometry/setZLength 59. mm
    /gate/crystal/setMaterial Air

    # Level saved for the virtual COLUMN
    /gate/crystal/daughters/name column
    /gate/crystal/daughters/insert box
    /gate/column/geometry/setXLength 10. mm
    /gate/column/geometry/setYLength 59. mm
    /gate/column/geometry/setZLength 59. mm
    /gate/column/setMaterial Air

    #Level saved for the virtual ROW
    /gate/column/daughters/name row
    /gate/column/daughters/insert box
    /gate/row/geometry/setXLength 10. mm
    /gate/row/geometry/setYLength 59. mm
    /gate/row/geometry/setZLength 59. mm
    /gate/row/setMaterial Air

    #Level saved for the virtual Pseudo-Crystal (now the real material needs to be used)
    /gate/row/daughters/name pseudo-crystal
    /gate/row/daughters/insert box
    /gate/pseudo-crystal/geometry/setXLength 10. mm
    /gate/pseudo-crystal/geometry/setYLength 59. mm
    /gate/pseudo-crystal/geometry/setZLength 59. mm
    /gate/pseudo-crystal/setMaterial PWO

**Commands**

> 中文：**命令**

*"nameAxis"* Enable users to specify which axes require discretization. The axis selected can be any combination of "XYZ", "XY", "XZ" or "YZ", "X", "Y" or "Z".

> 中文：*“nameAxis”* 使用户能够指定哪些轴需要离散化。所选轴可以是“XYZ”、“XY”、“XZ”或“YZ”、“X”、“Y”或“Z”的任意组合。

*"pitch, pitchX, pitchY, pitchZ"* allow users to specify the desired pitch size for all axis, or specific values for X,Y and Z axis. If no pitch size is provided, the digitizer will use the spatial resolution value to compute the optimal pitch size ensuring that the number of bins, defined as (crystal size)/(pitch), is integer. Note that the spatial resolution must be a single value for each axis; if a the spatial resolution is defined with a distribution and no pitch value is provided, the digitizer will not function correctly.

> 中文：*“节距、节距X、节距Y、节距Z”*允许用户指定所有轴所需的节距大小，或X、Y和Z轴的特定值。如果未提供间距尺寸，数字化仪将使用空间分辨率值来计算最佳间距尺寸，确保定义为（晶体尺寸）/（间距）的箱数为整数。请注意，每个轴的空间分辨率必须是单个值；如果空间分辨率是用分布定义的并且未提供音高值，则数字化仪将无法正常工作。

*"useMacroGenerator"* boolean flag that determines if the user wants to generate the new geometry macro with the segmentation.

> 中文：*“useMacroGenerator”*布尔标志，确定用户是否想要通过分段生成新的几何宏。

Example providing spatial resolution:

> 中文：提供空间分辨率的示例：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/insert                             spatialResolution
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/spatialResolution/fwhm         2. mm

/gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/insert virtualSegmentation /gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/virtualSegmentation/nameAxis XYZ /gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/virtualSegmentation/useMacroGenerator true

> 中文：/gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/插入 virtualSegmentation /gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/virtualSegmentation/nameAxis XYZ /gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/virtualSegmentation/useMacroGenerator true

In this case, a value for the FWHM for the spatial resolution was provided but no pitch size was given to the virtual segmentation. The module will read the value of spatial resolution and will generate a pitch size that is, at least, half of the value of the FWHM in spatial resolution.

> 中文：在这种情况下，提供了空间分辨率的FWHM值，但没有为虚拟分割提供节距大小。该模块将读取空间分辨率的值，并生成一个节距大小，该节距大小至少是空间分辨率FWHM值的一半。

Example providing the pitch:

> 中文：提供音调的示例：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/insert                       virtualSegmentation
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/virtualSegmentation/nameAxis XYZ
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/virtualSegmentation/pitch 1.0 mm
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/virtualSegmentation/useMacroGenerator true

In this case, the pitch size is provided by the user and it will be used regardless of any values of FWHM provided in the spatial resolution module.

> 中文：在这种情况下，节距大小由用户提供，并且无论空间分辨率模块中提供的FWHM的任何值如何，都将使用它。

<a id="examples-of-multiple-single-digitizers-多个单一数字化仪的示例"></a>
### Examples of multiple Single Digitizers

**中文：多个单一数字化仪的示例**

The following sequence of commands will generate three outputs:

> 中文：以下命令序列将生成三个输出：

- *Singles* with no energy cut
- *LESingles* with a low-energy window
- *HESingles* with a high-energy window

中文：
- *单打*，无能量削减
- *LESingles* 具有低能量窗口
- *HESingles* 具有高能窗口

For a standard PET (with BGO crystals), the components of the standard processor chain will consist in the following commands:

> 中文：对于标准PET（带有BGO晶体），标准处理器链的组件将包含以下命令：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert adder 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert readout 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 1 

To add the energy resolution to the "Single" branch:

> 中文：要将能量分辨率添加到“单一”分支：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert energyResolution 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/fwhm 0.26 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/energyOfReference 511. keV 

The following commands create a low-energy chain branching from the output of "Singles" chain:

> 中文：以下命令从“Singles”链的输出创建一个低能链分支：

    /gate/digitizerMgr/name LESingles 
    /gate/digitizerMgr/chooseSD crystal 
    /gate/digitizerMgr/insert SinglesDigitizer 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/setInputCollection Singles 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/insert energyFraming 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/energyFraming/setMin 50. keV 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/energyFraming/setMax 350. keV 

These next commands create a high-energy chain branching from the output of the "Singles" chain:

> 中文：接下来的命令从“Singles”链的输出创建一个高能链分支：

    /gate/digitizerMgr/name HESingles 
    /gate/digitizerMgr/chooseSD crystal 
    /gate/digitizerMgr/insert SinglesDigitizer 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/setInputCollection Singles 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/insert energyFraming 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/energyFraming/setMin 350. keV 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/energyFraming/setMax 650. keV

<a id="coincidence-sorter-巧合排序器"></a>
## Coincidence sorter

**中文：巧合排序器**

The coincidence sorter searches, into the singles list, for pairs of coincident singles. Whenever two or more *singles* are found within a coincidence window, these *singles* are grouped to form a *Coincidence* event. Two methods are possible to find coincident singles within GATE. In the first method, when a single is detected, it opens a new coincidence window, and search for a second single occurring during the length of the window. In this method, as long as the window opened by the first single is not closed, no other single can open its own coincidence window. In the second method, all singles open their own coincidence window, and a logical OR is made between all the individual signals to find coincidences. The two methods are available in GATE, and can lead to slightly different results, for a given window width. A comparison of the difference of these two behaviors in a real case is sketched in `Comp_allOpen_or_not`.

> 中文：重合排序器在单曲列表中搜索重合单曲对。每当在重合窗口内发现两个或多个*单个*时，这些*单个*就会被分组以形成*重合*事件。有两种方法可以在GATE内找到重合的单点。在第一种方法中，当检测到单个信号时，它打开一个新的重合窗口，并搜索在窗口长度期间出现的第二个单个信号。在这种方法中，只要第一个单机打开的窗口没有关闭，其他单机就不能打开自己的重合窗口。在第二种方法中，所有单个信号打开自己的重合窗口，并在所有单个信号之间进行逻辑OR以寻找重合。这两种方法在GATE中可用，对于给定的窗口宽度，可能会导致略有不同的结果。 `Comp_allOpen_or_not` 中概述了真实案例中这两种行为差异的比较。

![Figure 4: Comp_allOpen_or_not](../figures/Comp_allOpen_or_not.jpg)

*Comparison between the two methods of coincidence sorting, for a given succession of singles. In the first one (top), the S2 single does not open its own window since its arrival time is within the window opened by S1. With this method, only one coincidence is created, between S1 and S2. With the second method (bottom), where all singles open their own coincidence window, 2 different coincidences are identified.*

> 中文：*对于给定的单打序列，两种重合排序方法之间的比较。在第一个（顶部）中，S2 单条不打开自己的窗口，因为它的到达时间在 S1 打开的窗口内。使用此方法，仅在 S1 和 S2 之间创建一个重合。使用第二种方法（底部），所有单身人士打开自己的巧合窗口，识别出 2 个不同的巧合。*

To exclude coincidence coming from the same particle that scattered from a block to an adjacent block, the proximity of the two blocks forming the coincidence event is tested. By default, the coincidence is valid only if the difference in the block numbers is greater or equal to two, but this value can be changed in GATE if needed.

> 中文：为了排除来自从一个块散射到相邻块的同一粒子的重合，测试形成重合事件的两个块的接近度。默认情况下，仅当块编号的差异大于或等于 2 时，重合才有效，但如果需要，可以在GATE中更改该值。

<a id="delayed-coincidences-延迟的巧合"></a>
### Delayed coincidences

**中文：延迟的巧合**

Each *Single* emitted from a given source particle is stored with an event ID number, which uniquely identifies the decay from which the single is coming from. If two event ID numbers are not identical in a coincidence event, the event is defined as a *Random* coincidence.

> 中文：从给定的source粒子发射的每个*单粒子*都与事件ID编号一起存储，该编号唯一地标识单粒子来自的衰变。如果巧合事件中的两个事件ID编号不相同，则该事件被定义为*随机*巧合。

An experimental method used to estimate the number of random coincidences consists of using a delayed coincidence window. By default, the coincidence window is opened when a particle is detected (i.e. when a *Single* is created). In this method, a second coincidence window is created in parallel to the normal coincidence window (which in this case is referred to as the prompt window). The second window (usually with the same width) is open, but is shifted in time. This shift should be long enough to ensure that two particles detected within it are coming from different decays. The resulting number of coincidences detected in this delayed window approximates the number of random events counted in the prompt window. GATE offers the possibility to specify an offset value, for the coincidence sorter, so that prompts and/or delayed coincidence lines can be simulated.

> 中文：用于估计随机巧合数量的实验方法包括使用延迟巧合窗口。默认情况下，当检测到粒子时（i.e.创建 *Single* 时），重合窗口将打开。在此方法中，与正常符合窗口（在这种情况下称为提示窗口）并行地创建第二个符合窗口。第二个窗口（通常具有相同的宽度）打开，但时间发生了变化。这种转变应该足够长，以确保其中检测到的两个粒子来自不同的衰变。在此延迟窗口中检测到的重合结果数量近似于提示窗口中计数的随机事件数量。 GATE 提供了为重合分类器指定偏移值的可能性，以便可以模拟提示和/或延迟重合线。

<a id="multiple-coincidences-多重巧合"></a>
### Multiple coincidences

**中文：多重巧合**

When more than two *singles* are found in coincidence, several type of behavior could be implemented. GATE allows to model 9 different rules that can be used in such a case. The list of rules along with their explanation are given in `policy_tab`, and a comparison of the effects of each processing rule for various cases of multiple coincidences is shown in `MultipleCases`. If no policy is specified, the default one used is: takeWinnerIfAllAreGoods.

> 中文：当发现两个以上“单身”同时发生时，可以实施多种类型的行为。 GATE 允许对可在这种情况下使用的 9 种不同规则进行建模。 `policy_tab` 中给出了规则列表及其解释，`MultipleCases` 中显示了每个处理规则对于多种重合的各种情况的效果的比较。如果未指定策略，则使用默认策略：takeWinnerIfAllAreGoods。

| Policy name | Description |
|----|----|
| takeAllGoods | Each good pairs are considered |
| takeWinnerOfGoods | Only the good pair with the highest energy is considered |
| takeWinnerIfIsGood | If the pair with the highest energy is good, take it, otherwise, kill the event |
| takeWinnerIfAllAreGoods | If all pairs are goods, take the one with the highest energy |
| takeWinnerIfOnlyOneGood | If exactly one pair is good \| |
| killAllIfMultipleGoods | If more than one pairs is good, the event is seen as a real "multiple" and thus, all events are killed |
| killAll | No multiple coincidences are accepted, no matter how many good pairs are present |

中文：
| 保单名称 | 描述 |
|----|----|
| 通吃 | 每个好对都被考虑 |
| 取得货物优胜者 | 仅考虑能量最高的好对 |
| 如果是好就取胜者 | 如果能量最高的对是好的，则接受它，否则，终止该事件 |
| 取胜者如果全部都是商品 | 如果所有对都是商品，则取能量最高的一对 |
| 取胜者如果只有一个好 | 如果恰好一对是好的\ |  |
| 杀死所有如果多个商品 | 如果不止一对是好的，则该事件被视为真正的“多对”，因此所有事件都会被杀死 |
| 全部杀死 | 无论有多少对好配对，都不接受多重巧合 |

Available multiple policy and associated meaning. When a multiple coincidence involving n *singles* is peocessed, it is first decomposed into a list of n·(n−1) pairs which are analyzed individually. In this table, the term "good" means that a pair of singles are in coincidence and that the 2 singles are separated by a number of blocks greater than or equal to the **minSectorDifference** parameter of the coincidence sorter. The prefix "take" means that 1 or more pairs of coincidences will be stored. The user may clear the multicoincidence at any desired step of the acquisition, by using the multipleKiller module (described in \#Multiple coincidence removal). The "kill" prefix means that all events will be discarded and will not produce any coincidence.

> 中文：Available multiple policy and associated meaning.当处理涉及 n *单个* 的多重巧合时，首先将其分解为 n·(n−1) 对的列表，并单独进行分析。在此表中，术语“良好”意味着一对单打重合，并且这 2 个单打之间的块数大于或等于重合排序器的 **minSectorDifference** 参数。 The prefix "take" means that 1 or more pairs of coincidences will be stored.用户可以通过使用 multipleKiller 模块（在#多重重合去除中描述）在任何所需的采集步骤中清除多重重合。 The "kill" prefix means that all events will be discarded and will not produce any coincidence.

![Figure 5: MultipleCases](../figures/MultipleCases.jpg)

*Comparison of the behavior of the available multiple processing policies, for various multiple coincidence situations. The stars represent the detected singles. The size of the star, as well as the number next to it, indicate the energy level of the single (ie. single no 1 has more energy than single no 2, which has itself more energy than the single no 3). The lines represent the possible good coincidences (ie. with a sector difference higher than or equal to the minSectorDifference of the coincidence sorter). In the table, a minus(-) sign indicates that the event is killed (ie. no coincidence is formed).*

> 中文：*Comparison of the behavior of the available multiple processing policies, for various multiple coincidence situations.星星代表检测到的单身人士。星星的大小以及它旁边的数字表示单个 1 号星的能量水平（即，单个 1 号星的能量比单个 2 号星的能量多，而单个 2 号星的能量又比单个 3 号星的能量高）。这些线代表可能的良好重合（即，扇区差异高于或等于重合排序器的 minSectorDifference）。 In the table, a minus(-) sign indicates that the event is killed (ie. no coincidence is formed).*

| Policy name             | Case 1 | Case 2              | Case 3       | Case 4       |
|-------------------------|--------|---------------------|--------------|--------------|
| takeAllGoods            | (1,2)  | (1,2); (1,3); (2,3) | (1,2); (2,3) | (1,3); (2,3) |
| takeWinnerOfGoods       | (1,2)  | (1,2)               | (1,2)        | (1,3)        |
| takeWinnerIfIsGood      | (1,2)  | (1,2)               | (1,2)        | \-           |
| takeWinnerIfAllAreGoods | \-     | (1,2)               | \-           | \-           |
| takeWinnerIfOnlyOneGood | (1,2)  | \-                  | \-           | \-           |
| killAllIfMultipleGoods  | (1,2)  | \-                  | \-           | \-           |
| killAll                 | \-     | \-                  | \-           | \-           |

中文：
| 保单名称 | 案例1 | 案例2 | 案例3 | 案例4 |
|-------------------------|--------|---------------------|--------------|--------------|
| 通吃 | (1,2) | (1,2); (1,3); (2,3) | (1,2); (2,3) | (1,3); (2,3) |
| 取得货物优胜者 | (1,2) | (1,2) | (1,2) | (1,3) |
| 如果是好就取胜者 | (1,2) | (1,2) | (1,2) | \- |
| 取胜者如果全部都是商品 | \- | (1,2) | \- | \- |
| 取胜者如果只有一个好 | (1,2) | \- | \- | \- |
| 杀死所有如果多个商品 | (1,2) | \- | \- | \- |
| 全部杀死 | \- | \- | \- | \- |

Table associated with `MultipleCases`

> 中文：与`MultipleCases`相关的表

**NOTE: In the previous versions (before 9.4) there were outdated policies with prefix "keep". Please, use keepIfOnlyOneGood=takeWinnerIfOnlyOneGood, keepIfAnyIsGood = takeWinnerOfGoods, keepIfAllAreGoods = takeWinnerIfAllAreGoods.**

> 中文：**NOTE：在以前的版本（9.4 之前）中，存在带有前缀“keep”的过时策略。请使用 keepIfOnlyOneGood=takeWinnerIfOnlyOneGood、keepIfAnyIsGood = takeWinnerOfGoods、keepIfAllAreGoods = takeWinnerIfAllAreGoods。**

<a id="command-line-命令行"></a>
### Command line

**中文：命令行**

To set up a coincidence window of 10 ns, the user should specify:

> 中文：要设置 10 ns 的重合窗口，用户应指定：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setWindow 10. ns 

To change the default value of the minimum sector difference for valid coincidences (the default value is 2), the command line should be used:

> 中文：要更改有效重合的最小扇区差异的默认值（默认值为 2），应使用命令行：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/minSectorDifference <number> 

To change the default value of the maximum allowable difference in the z positions of two events (disabled by default), the command line should be used:

> 中文：要更改两个事件 z 位置的最大允许差异的默认值（默认情况下禁用），应使用命令行：

    /gate/digitizer/Coincidences/setDeltaZMax <value_in_mm>

For non-standard scanners, such as square-shaped ones, you can set the minimum allowable sector distance s between two events. This option provides more flexibility than the default minimum sector difference:

> 中文：对于非标准扫描仪，例如方形扫描仪，您可以设置两个事件之间允许的最小扇区距离 s。此选项比默认的最小扇区差异提供了更大的灵活性：

    /gate/digitizer/Coincidences/setSMin <value_in_mm>

This command is particularly useful for defining the minimum spatial separation required between two events in non-circular or irregular scanner geometries. The setMinS command allows users to control this parameter directly.

> 中文：此命令对于定义非圆形或不规则扫描仪几何形状的两个事件之间所需的最小空间间隔特别有用。 setMinS 命令允许用户直接控制该参数。

By default, the offset value is equal to 0, which corresponds to a prompt coincidence sorter. If a delayed coincidence sorter is to be simulated, with a 100 ns time shift for instance, the offset value should be set using the command:

> 中文：默认情况下，偏移值等于0，对应于提示重合排序器。如果要模拟延迟符合分拣机，例如具有 100 ns 时移，则应使用以下命令设置偏移值：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setOffset 100. ns 

To change the size of Presort Buffer (min 32, default 256), the following command should be used:

> 中文：要更改预排序缓冲区的大小（最小 32，默认 256），应使用以下命令：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setPresortBufferSize 512

To specify the depth of the system hierarchy for which the coincidences have to be sorted, the following command should be used:

> 中文：要指定必须对重合进行排序的系统层次结构的深度，应使用以下命令：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setDepth <system's depth (1 by default)> 

As explained in `Comp_allOpen_or_not`, there are two methods for building coincidences. The default one is the method 1. To switch to method 2, one should use:

> 中文：正如`Comp_allOpen_or_not`中所解释的，有两种构建巧合的方法。默认是方法 1。要切换到方法 2，应该使用：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/allDigiOpenCoincGate true

So when set to false (by default) the method 1 is chosen, and when set to true, this is the method 2. **Be aware that the method 2 is experimental and not validated at all, so potentially containing non-reported bugs.**

> 中文：因此，当设置为 false（默认情况下）时，将选择方法 1，而当设置为 true 时，将选择方法 2。 **请注意，方法 2 是实验性的，根本未经验证，因此可能包含未报告的错误。**

Finally, the rule to apply in case of multiple coincidences is specified as follows:

> 中文：最后，在多次重合的情况下应用的规则指定如下：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/MultiplesPolicy <policyName>

The default multiple policy is keepIfAllAreGoods.

> 中文：默认多重策略是 keepIfAllAreGoods。

Multiple coincidence sorters \~\~\~\~\~\~\~\~\~\~\~~

> 中文：多个重合排序器\~\~\~\~\~\~\~\~\~\~\~~

Multiple coincidence sorters can be used in GATE. To create a coincidence sorter, the sorter must be named and a location specified for the input data. In the example below, three new coincidence sorters are created:

> 中文：GATE中可以使用多个重合分拣机。要创建符合排序器，必须命名排序器并为输入数据指定位置。在下面的示例中，创建了三个新的重合排序器：

- One with a very long coincidence window:

中文：
- 具有很长重合窗口的一个：

      /gate/digitizerMgr/name LongCoincidences 
      /gate/digitizerMgr/insert CoincidenceSorter 
      /gate/digitizerMgr/CoincidenceSorter/LongCoincidences/setInputName Singles 
      /gate/digitizerMgr/CoincidenceSorter/LongCoincidences/setWindow 1000. ns 

- One for low-energy singles:

中文：
- 适合低能量单身人士的一种：

      /gate/digitizerMgr/name LECoincidences 
      /gate/digitizerMgr/insert CoincidenceSorter 
      /gate/digitizerMgr/CoincidenceSorter/LECoincidences/setWindow 10. ns 
      /gate/digitizerMgr/CoincidenceSorter/LECoincidences/setInputName LESingles 

- One for high-energy-singles:

中文：
- 适合高能量单身人士的一种：

      /gate/digitizerMgr/name HECoincidences 
      /gate/digitizerMgr/insert coincidenceSorter 
      /gate/digitizerMgr/CoincidenceSorter/HECoincidences/setWindow 10. ns 
      /gate/digitizerMgr/CoincidenceSorter/HECoincidences/setInputName HESingles 

A schematic view corresponding to this example is shown in `Readout_scheme1`.

> 中文：本例对应的示意图如`Readout_scheme1`所示。

![Figure 6: Readout_scheme1](../figures/Readout_scheme1.jpg)

*Readout scheme produced by the listing from the sections*

> 中文：*由各部分列表生成的读出方案*

Coincidence sorters in case of multiple sensitive detectors \~\~\~\~\~\~\~\~\~\~\~~ In case of multiple sensitive detectors one should pay attention which one should be used as input for CoincidenceSorter (if used):

> 中文：重合排序器在多个敏感检测器的情况下 \~\~\~\~\~\~\~\~\~\~\~~ 如果有多个敏感检测器，应注意哪一个应用作 CoincidenceSorter 的输入（如果使用）：

    # ATTACH SD
    /gate/crystal1/attachCrystalSD
    /gate/crystal2/attachCrystalSD
    ...
    #CHOOSE INPUT FOR COINCIDENCE SORTER
    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name1>
    or
    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name2>

<a id="coincidence-processing-and-filtering-重合处理和过滤"></a>
## Coincidence processing and filtering

**中文：重合处理和过滤**

Coincidence pulse processors (NOT YET IN GATE NEW DIGITIZER) \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

> 中文：重合脉冲处理器 (NOT YET IN GATE NEW DIGITIZER) \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

Once the coincidences are identified, further processing can be applied to mimic count losses that may occur because of the acquisition limitations, such as dead time. Count loss may also be due to the limited bandwidth of wires or buffer capacities of the I/O interface. The modelling of such effects within GATE is explained below. Moreover, for PET scanners using a delayed coincidence line, data coming from the two types of coincidences (ie. prompts and delayed) can be processed by a unique coincidence sorter. If so, the rate of a coincidence type can affect the rate of the other. For instance, a prompt coincidence can produce dead time which will hide a delayed coincidence. The prompt coincidence events can also saturate the bandwidth, so that the random events are partially hidden.

> 中文：一旦识别出一致性，就可以应用进一步的处理来模拟由于采集限制（例如死区时间）而可能发生的计数损失。计数丢失也可能是由于线路带宽有限或 I/O 接口的缓冲区容量造成的。下面解释了 GATE 内此类效应的建模。此外，对于使用延迟重合线的PET扫描仪，来自两种重合类型（即提示和延迟）的数据可以由独特的重合分类器处理。如果是这样，一种重合类型的比率可能会影响另一种重合类型的比率。例如，即时重合可能会产生死区时间，从而隐藏延迟重合。即时巧合事件也会使带宽饱和，从而使随机事件被部分隐藏。

The modelling of such effects consists in grouping the two different coincidence types into a unique one, which is then processed by a unique filter.

> 中文：此类效应的建模包括将两种不同的巧合类型分组为一种独特的巧合类型，然后由独特的filter进行处理。

A coincidence pulse processor is a structure that contains the list of coincidence sources onto which a set of filters will be applied, along with the list of filters themselves. The order of the list of coincidence may impact the repartition of the data loss between the prompt and the delay lines. For example, if the line of prompt coincidences has priority over the line of delayed coincidences, then the events of the latter have more risk to be rejected by a possible buffer overflow than those of the former. This kind of effects can be suppressed by specifying that, inside an event, all the coincidences arriving with the same time flag are merged in a random order.

> 中文：重合脉冲处理器是一种结构，其中包含将应用一组filters的重合sources列表以及filters本身的列表。重合列表的顺序可能会影响提示线和延迟线之间的数据丢失的重新分配。例如，如果即时重合行的优先级高于延迟重合行，则后者的事件比前者的事件有更大的风险被可能的缓冲区溢出拒绝。可以通过指定在事件内部以随机顺序合并具有相同时间标志的所有巧合来抑制这种影响。

To implement a coincidence pulse processor merging two coincidence lines into one, and apply an XXX module followed by another YYY module on the total data flow, one should use the following commands, assuming that the two coincidence lines named *prompts* and *delayed* are already defined:

> 中文：要实现将两条重合线合并为一条的重合脉冲处理器，并在总数据流上应用 XXX 模块，后跟另一个 YYY 模块，应使用以下命令，假设名为 *prompts* 和 *delayed* 的两条重合线已定义：

    /gate/digitizer/name myCoincChain 
    /gate/digitizer/insert coincidenceChain 
    /gate/digitizer/myCoincChain/addInputName prompts 
    /gate/digitizer/myCoincChain/addInputName delayed 
    /gate/digitizer/myCoincChain/insert XXX
    # set parameter of XXX.... 
    /gate/digitizer/myCoincChain/insert YYY
    # set parameter of YYY.... 

To specify that two coincidences arriving with the same time flag have to be processed in random order, one should use the command:

> 中文：要指定必须以随机顺序处理具有相同时间标志的两个巧合，应使用以下命令：

    /gate/digitizer/myCoincChain/usePriority false

<a id="coincidence-dead-time-重合死区时间"></a>
### Coincidence dead time

**中文：重合死区时间**

The dead time for coincidences works in the same way as that acting on the *singles* data flow. The only difference is that, for the *single* dead time, one can specify the hierarchical level to which the dead time is applied on (corresponding to the separation of detectors and electronic modules), while in the coincidence dead time, the possibility to simulate separate coincidence units (which may exist) is not implemented. Apart from this limitation, the command lines for coincidence dead time are identical to the ones for *singles* dead time, as described in `pile-up-label`. When more than one coincidence can occur for a unique GEANT4 event (if more than one coincidence line are added to the coincidence pulse processor, or if multiple coincidences are processed as many coincidences pairs), then the user can specify that the whole event is kept or rejected, depending on the arrival time of the first coincidence. To do so, one should use the command line: :

> 中文：巧合的停滞时间的工作方式与作用于*单次*数据流的方式相同。唯一的区别是，对于“单个”死区时间，可以指定死区时间应用的层次级别（对应于探测器和电子模块的分离），而在重合死区时间中，没有实现模拟单独的重合单元（可能存在）的可能性。除此限制外，重合死区时间的命令行与*单次*死区时间的命令行相同，如`pile-up-label`中所述。当单个GEANT4事件可能发生多个重合时（如果将多个重合线添加到重合脉冲处理器，或者如果多个重合被处理为多个重合对），则用户可以指定保留或拒绝整个事件，具体取决于第一个重合的到达时间。为此，应该使用命令行：：

> /gate/digitizer/myCoincChain/deadtime/conserveAllEvent true

> /gate/digitizer/myCoincChain/deadtime/conserveAllEvent true

<a id="coincidence-buffers-重合缓冲区"></a>
### Coincidence buffers

**中文：重合缓冲区**

It simulates the operation of a detector by modeling coincidences, transfer speed limits, and data loss due to buffer capacity overflows. It manages a memory buffer for coincidence events, allowing for the modeling of data loss due to buffer overflow. It uses a read frequency and allows defining the buffer size and read mode, influencing how events are processed. There are two buffer operation modes. Mode 1 empties the entire buffer at each read clock tick, while Mode 0 reads events one by one. Here is an example of how to configure this in a macro file:

> 中文：它通过对巧合、传输速度限制和由于缓冲区容量溢出导致的数据丢失进行建模来模拟检测器的操作。它管理重合事件的内存缓冲区，允许对由于缓冲区溢出而导致的数据丢失进行建模。它使用读取频率并允许定义缓冲区大小和读取模式，从而影响事件的处理方式。有两种缓冲区操作模式。模式 1 在每个读取时钟周期清空整个缓冲区，而模式 0 则一个接一个地读取事件。以下是如何在宏文件中进行配置的示例：

**Example** :

> 中文：**例子**：

    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert buffer
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setBufferSize 64 B
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setReadFrequency 10 MHz
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setMode 1

For a coincidence sorter user can chose a presort buffer with a following command:

> 中文：对于重合排序器，用户可以使用以下命令选择预排序缓冲区：

> /gate/digitizer/Coincidences/setPresortBufferSize 256

> /gate/digitizer/Coincidences/setPresortBufferSize 256

A presort buffer contains singles that have not yet been checked for coincidence with the already open coincidence windows. The default value is 256, the minimum value is 32. For more details, check <https://iopscience.iop.org/article/10.1088/0031-9155/61/18/N522>

> 中文：预排序缓冲区包含尚未检查与已打开的符合窗口是否一致的单项。默认值为 256，最小值为 32。更多详细信息，请查看<https://iopscience.iop.org/article/10.1088/0031-9155/61/18/N522>

<a id="multiple-coincidence-removal-多重重合去除"></a>
### Multiple coincidence removal

**中文：多重重合去除**

If the multiple coincidences are kept and not split into pairs (i.e., if any of the **keepXXX** multiple coincidence policies are used), the multicoincidences could contribute to dataflow occupancy but cannot be written to the disk. Unless otherwise specified, any multicoincidence is then cleared from data just before the disk writing. If needed, this clearing could be performed at any earlier coincidence processing step by inserting the **multiplesKiller** module at the required level. This module has no parameters and simply removes the multicoincidence events. Multiple coincidences split into many pairs are not affected by this module and cannot be distinguished from normal "simple" coincidences. To insert a multipleKiller, use the syntax :

> 中文：如果保留多个重合且不分成对（i.e.，如果使用任何 **keepXXX** 多个重合策略），则多重重合可能会导致数据流占用，但无法写入磁盘。除非另有说明，否则在磁盘写入之前，所有多重重合都会从数据中清除。如果需要，可以通过在所需级别插入 **multiplesKiller** 模块，在任何早期的重合处理步骤中执行此清除。该模块没有参数，只是删除多重巧合事件。分成许多对的多重巧合不受此模块的影响，并且无法与正常的“简单”巧合区分开来。要插入 multipleKiller，请使用以下语法：

    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert multiplesKiller

Coincidence Time Difference Selector \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

> 中文：重合时差选择器 \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

This module reprocesses the list of coincidences and applies a cut on the time difference between two Singles forming the coincidence, i. e. appalling a cut tighter than coincidence time window selected by coincidence sorter.

> 中文：该模块重新处理巧合列表，并对形成巧合的两个 Singles 之间的时间差进行剪切，即。 e.比重合分类器选择的重合时间窗口更严格的切割令人震惊。

**Example** :

> 中文：**例子**：

    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert timeDiffSelector
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/timeDiffSelector/setMin 1 ns
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/timeDiffSelector/setMax 100 ns

These commands configure the <span class="title-ref">Coincidence Time Difference Selector</span> to keep only the events where the time difference is between 1 nanosecond and 100 nanoseconds. Events outside this range will be ignored.

> 中文：这些命令将 <span class="title-ref">Coincidence Time Difference Selector</span> 配置为仅保留时间差在 1 纳秒到 100 纳秒之间的事件。超出此范围的事件将被忽略。

<a id="example-of-a-digitizer-setting-数字化仪设置示例"></a>
## Example of a digitizer setting

**中文：数字化仪设置示例**

Here, the digitizer section of a GATE macro file is analyzed line by line. The readout scheme produced by this macro, which is commented on below, is illustrated in `Schema_listing`.

> 中文：此处，逐行分析GATE宏文件的数字化仪部分。该宏产生的读出方案（下面对此进行了评论）在`Schema_listing`中进行了说明。

![Figure 6: Schema_listing](../figures/Schema_listing.jpg)

*Readout scheme produced by the listing below. The disk icons represent the data written to the GATE output files*

> 中文：*读出方案由下面的列表生成。 The disk icons represent the data written to the GATE output files*

Example:

> 中文：例子：

    1 # A D D E R  
    2 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert adder 
    3 
    4 # R E A D O U T  
    5 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert readout  
    6 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 
    7
    8 # E N E R G Y B L U R R I N G  
    9 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert energyResolution  
    10 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/fwhm 0.26  
    11 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/energyOfReference 511. keV 
    12 
    13 # L O W E N E R G Y C U T
    14 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert energyFraming
    15 /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyFraming/setMin 50. keV
    16
    17 /gate/digitizerMgr/name cutLowSingles
    18 /gate/digitizerMgr/insert SinglesDigitizer
    19 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/setInputCollection Singles
    20 
    21 # N O I S E
    22 
    23 /gate/distributions/name energy_distrib
    24 /gate/distributions/insert Gaussian 
    25 /gate/distributions/energy_distrib/setMean 450 keV  
    26 /gate/distributions/energy_distrib/setSigma 30 keV  
    27 
    28 /gate/distributions/name dt_distrib  
    29 /gate/distributions/insert Exponential  
    30 /gate/distributions/dt_distrib/setLambda 7.57 mus  
    31 
    32 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/insert noise (NOT YET IMPLEMENTED)
    33 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/noise/setDeltaTDistributions dt_distrib  
    34 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/noise/setEnergyDistributions energy_distrib
    35
    36  # D E A D T I M E  
    37 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/insert deadtime  
    38 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/deadtime/setDeadTime 2.2 mus  
    39 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/deadtime/setMode paralysable  
    40 /gate/digitizerMgr/crystal/SinglesDigitizer/cutLowSingles/deadtime/chooseDTVolume module 
    41
    42 # H I G H E N E R G Y C U T  
    43 /gate/digitizerMgr/name cutSingles  
    44 /gate/digitizerMgr/insert SinglesDigitizer  
       /gate/digitizerMgr/chooseSD crystal 
    45 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/setInputCollection cutLowSingles  
    46
    47 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/insert energyFraming  
    48 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/energyFraming/setMin 350. keV  
    49 
    50 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/energyFraming/setMax 700. keV 
    51 
    52 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/name deadtime_cassette 
    53 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/insert deadtime 
    54 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/deadtime_cassette/setDeadTime 0.55 mus  
    55 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/deadtime_cassette/setMode nonparalysable  
    56 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/deadtime_cassette/chooseDTVolume cassette  
    57 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/name deadtime_group  
    58 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/insert deadtime 
    59 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/deadtime_group/setDeadTime 0.250 mus  
    60 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/deadtime_group/setMode nonparalysable  
    61 /gate/digitizerMgr/crystal/SinglesDigitizer/cutSingles/deadtime_group/chooseDTVolume group
    62
    63 
    64 # C O I N C I S O R T E R 65 
    65 /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection cutSingles 
    66 /gate/digitizerMgr/CoincidenceSorter/Coincidences/setOffset 0. ns 
    67 /gate/digitizerMgr/CoincidenceSorter/Coincidences/setWindow 24. ns 
    68 /gate/digitizerMgr/CoincidenceSorter/Coincidences/minSectorDifference 3  
    69 /gate/digitizerMgr/CoincidenceSorter/Coincidences/setSMax 1 mm
    70 /gate/digitizerMgr/CoincidenceSorter/Coincidences/setDeltaZMax 10 mm
    71
    72 /gate/digitizerMgr/name delayedCoincidences  
    73 /gate/digitizerMgr/insert coincidenceSorter  
    74 /gate/digitizerMgr/CoincidenceSorter/delayedCoincidences/setInputCollection cutSingles  
    75 /gate/digitizerMgr/CoincidenceSorter/delayedCoincidences/setOffset 100. ns  
    76 /gate/digitizerMgr/CoincidenceSorter/delayedCoincidences/setWindow 24. ns  
    77 /gate/digitizerMgr/CoincidenceSorter/delayedCoincidences/minSectorDifference 3  
    78 
    79 /gate/digitizerMgr/name finalCoinc 
    80 /gate/digitizerMgr/insert CoincidenceDigitizer
    81 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/addInputCollection Delay
    82 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/addInputCollection Coincidences
    83 #/gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/usePriority false
    84 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/describe
    85
    86 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert deadtime
    87 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/deadtime/setDeadTime 60 ns
    88 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/deadtime/setMode paralysable
    89 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/deadtime/conserveAllEvent false #true
    90 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/deadtime/verbose  6
    91
    92 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert buffer
    93 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setBufferSize 64 B
    94 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setReadFrequency 0.1 MHz
    95 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setMode 0
    96 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/describe
    97
    98 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert multiplesKiller
    99  
    100 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert timeDiffSelector
    101 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/timeDiffSelector/setMin 1 ns
    102 /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/timeDiffSelector/setMax 500 ns

Lines 1 to 15: The branch named "Singles" contains the result of applying the adder, readout, blurring, and threshold (50 keV) modules.

> 中文：第 1 行到第 15 行：名为“Singles”的分支包含应用加法器、读出、模糊和阈值 (50 keV) 模块的结果。

Lines 17 to 20: A new branch (line 18) is defined, named "cutLowSingles" (line 17), which follows the "Singles" branch in terms of data flow (line 19).

> 中文：第 17 至 20 行：定义了一个新分支（第 18 行），名为“cutLowSingles”（第 17 行），它在数据流方面遵循“Singles”分支（第 19 行）。

Lines 21 to 35: Two distributions are created, which will be used for defining a background noise. The first distributions, named energy_distribution (line 23) is a Gaussian centered on 450 keV and of 30 keV standard deviation, while the second one is an exponential distribution with a power of 7.57 mu s. These two distributions are used to add noise. The energy distribution of this source of noise is Gaussian, whileThe exponential distribution represents the distribution of time interval between two consecutive noise events (lines 32-34).

> 中文：第 21 至 35 行：创建两个分布，用于定义背景噪声。第一个分布名为energy_distribution（第 23 行），是一个以 450 keV 为中心、标准差为 30 keV 的高斯分布，而第二个分布是幂为 7.57 mu s 的指数分布。这两个分布用于添加噪声。这source噪声的能量分布是高斯分布，而指数分布表示两个连续噪声事件之间的时间间隔分布（第32-34行）。

Lines 37 to 40: A paralysable (line 39) dead time of 2.2 mu s is applied on the resulting signal+noise events.

> 中文：第 37 行到第 40 行：对生成的信号+噪声事件应用 2.2 μs 的可瘫痪（第 39 行）死区时间。

Lines 43 to 62: Another branch (line 44) named "cutSingles" (line 43) is defined. This branch contains a subset of the "cutLowSingles" branch (line 45) (after dead-time has been applied), composed of those events which pass through the 350 keV/700 keV threshold/uphold window (lines 46-50). In addition, the events tallied in this branch must pass the two dead-time cuts (lines 52 to 61) after the energy window cut.

> 中文：第 43 至 62 行：定义了名为“cutSingles”（第 43 行）的另一个分支（第 44 行）。该分支包含“cutLowSingles”分支（第 45 行）（应用死区时间后）的子集，由通过 350 keV/700 keV 阈值/维持窗口的那些事件组成（第 46-50 行）。此外，该分支中统计的事件必须在能量窗口切割后通过两次死区时间切割（第 52 至 61 行）。

Lines 65 to 68: The "default" coincidence branch consists of data taken from the output of the high threshold and two dead-time cuts ("cutSingles") (line 65). At this point, a 24 ns window with no delay is defined for this coincidence sorter.

> 中文：第 65 至 68 行：“默认”重合分支由取自高阈值输出和两个死区时间切割（“cutSingles”）的数据组成（第 65 行）。此时，为该重合分类器定义了一个无延迟的 24 ns 窗口。

Lines 70 to 75: A second coincidence branch is defined (line 71), which is named "delayedCoincidences". This branch takes its data from the same output ("cutSingles"), but is defined by a delayed coincidence window of 24 ns, and a 100 ns delay (line 73).

> 中文：第 70 到 75 行：定义了第二个重合分支（第 71 行），其名称为“delayedCoincidences”。该分支从相同的输出（“cutSingles”）获取数据，但由 24 ns 的延迟符合窗口和 100 ns 的延迟定义（第 73 行）。

Lines 80 to 102: The delayed and prompt coincidence collections are grouped (lines 81-82). The priority is not set between coincidences from these collections, as the priority option is commented out (line 83). A paralysable dead time of 60 ns is applied to the combined delayed and prompt coincidences (lines 87-90). If more than one coincidence occurs within a given event, the dead time may eliminate all or none of them, depending on the arrival time of the first coincidence. As a result, if a delayed coincidence is immediately followed by a prompt coincidence from the same photon, the delayed one may suppress the prompt one (line 89). Finally, a memory buffer of 64 coincidences, read at a frequency of 0.1 MHz, on an event-by-event basis (line 94), is applied to the combined delayed and prompt coincidences (lines 92-96). Additional modules, including a multiples killer and a time difference selector, are inserted. The time difference selector sets a coincidence window ranging from 1 ns to 500 ns (lines 98-102).

> 中文：第 80 至 102 行：对延迟和即时重合集合进行分组（第 81-82 行）。未在这些集合的重合之间设置优先级，因为优先级选项已被注释掉（第 83 行）。 60 ns 的可瘫痪死区时间应用于组合的延迟和即时重合（第 87-90 行）。如果在给定事件内发生多个巧合，则死区时间可能会消除所有巧合或不消除其中任何一个，具体取决于第一个巧合的到达时间。结果，如果延迟的重合紧接着来自同一光子的即时重合，则延迟的重合可能会抑制即时的重合（第 89 行）。最后，以 0.1MHz 的频率读取的 64 个重合的内存缓冲区，逐个事件地读取（第 94 行），应用于合并的延迟和即时重合（第 92-96 行）。插入了附加模块，包括倍数抑制器和时差选择器。时间差选择器设置范围从 1 ns 到 500 ns 的重合窗口（第 98-102 行）。

------------------------------------------------------------------------

> 中文：------------------------------------------------------------------------------------

In GATE standard operation mode, primary particles are generated by the source manager, and then propagated through the attenuating geometry before generating *hits* in the detectors, which feed into the digitizer chain. While this operation mode is suited for conventional simulations, it is inefficient when trying to optimize the parameters of the digitizer chain. In this case, the user needs to compare the results obtained for different sets of digitizer parameters that are based upon the same series of hits. Thus, repeating the particle generation and propagation stages of a simulation is unnecessary for tuning the digitizer setting.

> 中文：在GATE标准操作模式下，初级粒子由source管理器生成，然后通过衰减几何体传播，然后在探测器中生成“命中”，馈入数字化仪链。虽然这种操作模式适用于传统模拟，但在尝试优化数字化仪链的参数时效率低下。在这种情况下，用户需要比较基于相同系列点击的不同数字化仪参数集获得的结果。因此，调整数字化仪设置不需要重复simulation的粒子生成和传播阶段。

For this specific situation, GATE offers an operation mode dedicated to digitizer optimization, known as *DigiGATE*. In this mode, *hits* are no longer generated: instead, they are read from a hit data-file (obtained from an initial GATE run) and are fed directly into the digitizer chain. By bypassing the generation and propagation stages, the computation speed is significantly reduced, thus allowing the user to compare various sets of digitizer parameters quickly, and optimize the model of the detection electronics. *DigiGATE* is further explained in chapter 13.

> 中文：针对这种特定情况，GATE 提供了一种专用于数字化仪优化的操作模式，称为 *DigiGATE*。在这种模式下，不再生成*命中*：相反，它们是从命中数据文件（从初始GATE运行中获得）中读取的，并直接输入到数字化仪链中。通过绕过生成和传播阶段，计算速度显着降低，从而允许用户快速比较各种数字化仪参数，并优化检测电子设备的模型。 *DigiGATE* 在第 13 章中有进一步解释。

<a id="angular-response-functions-to-speed-up-planar-or-spect-simulations-角度响应函数可加速平面或spect模拟"></a>
## Angular Response Functions to speed-up planar or SPECT simulations

**中文：角度响应函数可加速平面或SPECT模拟**

The ARF is a function of the incident photon direction and energy and represents the probability that a photon will either interact with or pass through the collimator, and be detected at the intersection of the photon direction vector and the detection plane in an energy window of interest. The use of ARF can significantly speed up planar or SPECT simulations. The use of this functionality involves 3 steps.

> 中文：ARF 是入射光子方向和能量的函数，表示光子与准直器相互作用或穿过准直器，并在感兴趣的能量窗口中的光子方向矢量和检测平面的交点处被检测到的概率。使用ARF可以显着加速平面或SPECT模拟。使用此功能涉及 3 个步骤。

<a id="calculation-of-the-data-needed-to-derive-the-arf-tables-计算导出-arf-表所需的数据"></a>
### Calculation of the data needed to derive the ARF tables

**中文：计算导出 ARF 表所需的数据**

In this step, the data needed to generate the ARF tables are computed from a rectangular source located at the center of FOV. The SPECT head is duplicated twice and located at roughly 30 cm from the axial axis.

> 中文：在此步骤中，生成ARF表所需的数据是根据位于FOV中心的矩形source计算的。 SPECT 头部被复制两次，位于距轴线约 30 厘米处。

The command needed to compute the ARF data is:

> 中文：计算ARF数据所需的命令是：

    /gate/systems/SPECThead/arf/setARFStage generateData

The ARF data are stored in ROOT format as specified by the GATE command output:

> 中文：ARF 数据以 ROOT 格式存储，如 GATE 命令输出所指定：

    /gate/output/arf/setFileName testARFdata

By default the maximum size of a ROOT file is 1.8 Gbytes. Once the file has reached this size, ROOT automatically closes it and opens a new file name testARFdata_1.root. When this file reaches 1.8 Gb, it is closed and a new file testARFdata_2.root is created etc. A template macro file is provided in <https://github.com/OpenGATE/GateContrib/blob/master/imaging/ARF/generateARFdata.mac> which illustrates the use of the commands listed before.

> 中文：默认情况下，ROOT 文件的最大大小为 1.8 GB。一旦文件达到此大小，ROOT 将自动关闭它并打开一个新文件名testARFdata_1.root。当此文件达到 1.8 Gb 时，它会被关闭并创建一个新文件testARFdata_2.root等。<https://github.com/OpenGATE/GateContrib/blob/master/imaging/ARF/generateARFdata.mac> 中提供了一个模板宏文件，它说明了前面列出的命令的用法。

<a id="computation-of-the-arf-tables-from-the-simulated-data-根据模拟数据计算arf表"></a>
### Computation of the ARF tables from the simulated data

**中文：根据模拟数据计算ARF表**

Once the required data are stored in ROOT files, the ARF tables can be calculated and stored in a binary file:

> 中文：一旦所需的数据存储在ROOT文件中，就可以计算ARF表并将其存储在二进制文件中：

    /gate/systems/SPECThead/arf/setARFStage computeTables

The digitizer parameters needed for the computation of the ARF table are defined by:

> 中文：计算 ARF 表所需的数字化仪参数定义如下：

    /gate/systems/SPECThead/ARFTables/setEnergyDepositionThreshHold 328. keV
    /gate/systems/SPECThead/ARFTables/setEnergyDepositionUpHold 400. keV
    /gate/systems/SPECThead/ARFTables/setEnergyResolution 0.10
    /gate/systems/SPECThead/ARFTables/setEnergyOfReference 140. keV

In this example, we shot photons with 364.5 keV as kinetic energy. We chose an energy resolution of 10% @ 140 keV and the energy window was set to \[328-400\] keV. The simulated energy resolution at an energy Edep will be calculated by:

> 中文：在此示例中，我们发射动能为 364.5 keV 的光子。我们选择能量分辨率为 10% @ 140 keV，能量窗口设置为“328-400”keV。能量 Edep 处的模拟能量分辨率将通过以下方式计算：

$`FWHM = 0.10 * \sqrt{140 * Edep}`$ where Edep is the photon deposited energy.

> 中文：$`FWHM = 0.10 * \sqrt{140 * Edep}`$ 其中 Edep 是光子沉积能量。

If we want to discard photons which deposit less than 130 keV, we may use:

> 中文：如果我们想丢弃沉积小于 130 keV 的光子，我们可以使用：

    /gate/systems/SPECThead/setEnergyDepositionThreshHold 130. keV

The ARF tables depend strongly on the distance from the detector to the source used in the previous step. The detector plane is set to be the half-middle plan of the detector part of the SPECT head. In our example, the translation of the SPECT head was 34.5 cm along the X direction (radial axis), the detector was 2 cm wide along X and its center was located at x = 1.5 cm with respect to the SPECThead frame. This is what we call the detector plane (x = 1.5 cm) so the distance from the source to the detector plane is 34.5 + 1.5 = 36 cm:

> 中文：ARF 表很大程度上取决于检测器到上一步中使用的 source 的距离。检测器平面设置为SPECT头的检测器部分的半中间平面。在我们的示例中，SPECT 头部沿 X 方向（径向轴）的平移为 34.5 厘米，探测器沿 X 方向宽 2 厘米，其中心位于相对于SPECThead 框架的 x = 1.5 厘米处。这就是我们所说的探测器平面 (x = 1.5 cm)，因此从 source 到探测器平面的距离为 34.5 + 1.5 = 36 cm：

    # DISTANCE FROM SOURCE TO DETECTOR PLANE TAKEN TO BE THE PLANE HALF-WAY THROUGH THE CRYSTAL RESPECTIVELY TO THE SPECTHEAD FRAME : here it is 34.5 cm + 1.5 cm
    /gate/systems/SPECThead/ARFTables/setDistanceFromSourceToDetector 36 cm

The tables are then computed from a text file which contains information regarding the incident photons called ARFData.txt which is provided in <https://github.com/OpenGATE/GateContrib/tree/master/imaging/ARF> :

> 中文：然后根据一个文本文件计算表格，该文本文件包含有关名为 ARFData.txt 的入射光子的信息，该信息在 <https://github.com/OpenGATE/GateContrib/tree/master/imaging/ARF> 中提供：

    # NOW WE ARE  READY TO COMPUTE THE ARF TABLES
    /gate/systems/SPECThead/ARFTables/ComputeTablesFromEnergyWindows ARFData.txt

The text file reads like this:

> 中文：文本文件如下所示：

    #   this file contains all the energy windows computed during first step
    #   with their associated root files
    #   it has to be formatted the following way
    # [Emin,Emax] is the energy window of the incident photons
    # the Base FileName is the the name of the root files name.root, name_1.root name_2.root ...
    # the number of these files has to be given as the last parameter
    #
    # enter the data for each energy window
    # Incident Energy Window: Emin - Emax (keV) | Root FileName | total file number
                            0.     365.         test1head            20

Here we have only one incident energy window for which we want to compute the corresponding ARF tables. The data for this window are stored inside 20 files whose base file name is test1head. These ARF data files were generated from the first step and were stored under the names of test1head.root, test1head_1.root ... test1head_19.root.

> 中文：这里我们只有一个入射能量窗口，我们要为其计算相应的ARF表。该窗口的数据存储在 20 个文件中，其基本文件名为 test1head。这些ARF数据文件是从第一步生成的，并以test1head.root、test1head_1.root...test1head_19.root的名称存储。

Finally the computed tables are stored to a binary file:

> 中文：最后，计算表存储到二进制文件中：

    /gate/systems/SPECThead/ARFTables/list
    # SAVE ARF TABLES TO A BINARY FILE FOR PRODUCTION USE
    /gate/systems/SPECThead/ARFTables/saveARFTablesToBinaryFile ARFSPECTBench.bin

<a id="use-of-the-arf-tables-arf-表的使用"></a>
### Use of the ARF tables

**中文：ARF 表的使用**

The command to tell GATE to use ARF tables is:

> 中文：告诉GATE使用ARF表的命令是：

    /gate/systems/SPECThead/arf/setARFStage useTables

The ARF sensitive detector is attached to the SPECThead:

> 中文：ARF 灵敏探测器连接到 SPECThead：

    /gate/SPECThead/attachARFSD

These tables are loaded from binary files with:

> 中文：这些表是从二进制文件加载的：

    /gate/systems/SPECThead/ARFTables/loadARFTablesFromBinaryFile ARFTables.bin

<a id="multi-system-approaches-how-to-use-more-than-one-system-in-one-simuation-set-up-多系统方法-如何在一个模拟设置中使用多个系统"></a>
## Multi-system approaches: how to use more than one system in one simuation set-up ?

**中文：多系统方法：如何在一个模拟设置中使用多个系统？**

Singles arriving from different systems request different treatment in the digitizer. So we have to use multiple digitizer chains and to separate between theses singles according to their systems.

> 中文：来自不同系统的单身人士要求在数字化仪中进行不同的处理。因此，我们必须使用多个数字化仪链，并根据它们的系统在这些单个数字化仪之间进行区分。

SystemFilter (NOT YET IMPLEMENTED) \~\~\~\~\~\~\~\~\~\~\~~ The systemFilter module separates between the singles coming from systems. This module have one parameter which is the name of the system:

> 中文：SystemFilter (NOT YET IMPLEMENTED) \~\~\~\~\~\~\~\~\~\~\~~ systemFilter 模块分离来自系统的单信号。该模块有一个参数，即系统名称：

    /gate/digitizer/SingleChain/insert systemFilter 
    /gate/digitizer/SingleChain/systemFilter/selectSystem SystemName

SingleChain is the singles chain, Singles by default, and SystemName is the name of the selected system.

> 中文：SingleChain是单打链，默认为单打，SystemName是所选系统的名称。

Suppose that we have two systems with the names “cylindricalPET” and “Scanner_1”, so to select singles in cylindricalPET system we use:

> 中文：假设我们有两个名为“cylindricalPET”和“Scanner_1”的系统，因此要在圆柱PET系统中选择单项，我们使用：

    /gate/digitizer/Singles/insert systemFilter 
    /gate/digitizer/Singles/systemFilter/selectSystem cylindricalPET

Note we didn't insert a singles chain because we have the default chain “Singles”, on the other side for “Scanner_1” we to insert a new singles chain “Singles_S1”:

> 中文：请注意，我们没有插入单链，因为我们有默认链“Singles”，在“Scanner_1”的另一侧，我们插入一个新的单链“Singles_S1”：

    /gate/digitizer/name Singles_S1 
    /gate/digitizer/insert singleChain 

Then we insert the system filter:

> 中文：然后我们插入系统filter：

    /gate/digitizer/Singles_S1/insert systemFilter 
    /gate/digitizer/Singles_S1/systemFilter/selectSystem Scanner_1

<a id="how-to-manage-the-coincidence-sorter-with-more-than-one-system-the-tri-coincidence-sorter-approach-如何使用多个系统管理符合排序机-三重符合排序机方法"></a>
### How to manage the coincidence sorter with more than one system: the Tri Coincidence Sorter approach

**中文：如何使用多个系统管理符合排序机：三重符合排序机方法**

The aim of this module is to obtain the coincidence between coincidence pulses and singles of another singles chain (between TEP camera and scanner for example). In this module we search the singles, of the concerned singles chain, which are in coincidence with the coincidence pulses according to a time window. In fact, this module, from the point of view of the code, is coincidence pulses processor. So we have a coincidence chain as input with a singles chain. We have also to define a time window to search the coincident coincidence-singles within this window. We test the time difference between the average time of the tow singles of the coincidence pulse and the time of every single of the singles chain in question. We have as output of this module two trees of ROOT: one tree contain the coincidences which have at first one coincident single with every one of them. The second tree contain the coincident singles and it is generated automatically with name of coincidence tree+”CSingles”. For example if we call the coincidence “triCoinc”, so the name of the singles tree will be “ triCoincCSingles”. This singles tree contain the same branches as any singles tree with an additional branch named “triCID” from (tri coincidence ID) and it has the same value for all singles which are in coincidence with one coincidence pulse.

> 中文：该模块的目的是获得重合脉冲与另一个单链（例如TEP相机和扫描仪之间）的单链之间的重合。在此模块中，我们根据时间窗口搜索相关单链的单链，这些单链与符合脉冲一致。事实上，这个模块从代码的角度来看，就是重合脉冲处理器。所以我们有一个重合链作为单链的输入。我们还必须定义一个时间窗口来搜索该窗口内的重合重合单点。我们测试重合脉冲的两个单脉冲的平均时间与相关单脉冲链中每个单脉冲的时间之间的时间差。作为该模块的输出，我们有两棵 ROOT 树：一棵树包含巧合，这些巧合首先与其中的每一个都有一个重合。第二棵树包含重合单打，它是自动生成的，名称为重合树+“CSingles”。例如，如果我们将巧合称为“triCoinc”，那么单打树的名称将为“triCoincCSingles”。该单数树包含与任何单数树相同的分支，并具有来自（三重合ID）的名为“triCID”的附加分支，并且对于与一个重合脉冲重合的所有单数具有相同的值。

In this module we store the singles event by event in a singles buffer that have a semi-constant size that the user can adjust. When we have a coincidence pulse we compare between the average time of this coincidence pulse and the time of each single pulse in the buffer. When we have coincident singles with the coincidence pulse, we store them in two trees as mentioned above.

> 中文：在此模块中，我们将单打事件逐个存储在单打缓冲区中，该缓冲区具有用户可以调整的半恒定大小。当我们有一个重合脉冲时，我们会比较该重合脉冲的平均时间和缓冲区中每个单个脉冲的时间。当我们有符合重合脉冲的重合单数时，我们将它们存储在如上所述的两棵树中。

Define the classical coincidence sorter applied on the cylindrical PET system:

> 中文：定义应用于圆柱PET系统的经典重合排序器：

    /gate/digitizer/Coincidences/setWindow 30. ns

Define now a "coincidenceChain" where you will plug the first coincidence sorter (named 'Coincidences' in that case):

> 中文：现在定义一个“coincidenceChain”，您将在其中插入第一个巧合排序器（在这种情况下名为“Coincidences”）：

    /gate/digitizer/name TriCoinc
    /gate/digitizer/insert coincidenceChain
    /gate/digitizer/TriCoinc/addInputName Coincidences

Finally, we call the 'triCoincProcessor' module and we plug on it the second system which define in that case by the 'Singles_S1' chain:

> 中文：最后，我们调用“triCoincProcessor”模块，并在其上插入第二个系统，在这种情况下由“Singles_S1”链定义：

    /gate/digitizer/TriCoinc/insert triCoincProcessor
    /gate/digitizer/TriCoinc/triCoincProcessor/setSinglesPulseListName Singles_S1
    /gate/digitizer/TriCoinc/triCoincProcessor/setWindow 15 ns
    /gate/digitizer/TriCoinc/triCoincProcessor/setSinglesBufferSize 40

<!-- Source: data_output_management.rst -->

<a id="data-output-数据输出"></a>
# Data output

**中文：数据输出**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

In GATE, there are several types of output format, which can be enabled. By default all outputs are disabled and moreover there is no default output file name. You **must** give a file name, otherwise the output module will be automatically disabled.

> 中文：在GATE中，有多种类型的输出格式可以启用。默认情况下，所有输出均被禁用，而且没有默认的输出文件名。您**必须**给出一个文件名，否则输出模块将被自动禁用。

All the output commands must always be written after the initialization line:

> 中文：所有输出命令必须始终写在初始化行之后：

    /gate/output/...

<a id="ascii-and-binary-outputs-ascii-和-二进制-输出"></a>
## ASCII and **binary** outputs

**中文：ASCII 和 **二进制** 输出**

The GateToASCII/GateToBinary classes enable the ASCII/\*\*binary\*\* file output. It allows you to process your raw data with your own tools. On the other hand, this output is not compressed and the output files are very large. If the ASCII/\*\*binary\*\* files are not needed for analysis, it is strongly recommended not using this output to speed up the simulation and save space:

> 中文：GateToASCII/GateToBinary类启用ASCII/\*\*二进制\*\*文件输出。它允许您使用自己的工具处理原始数据。另一方面，此输出未压缩，并且输出文件非常大。如果分析不需要ASCII/\*\*二进制\*\*文件，强烈建议不要使用此输出来加速simulation并节省空间：

    /gate/output/ascii(**binary**)/enable
    /gate/output/ascii/setFileName   test

    # enable ascii(**binary**) output for hits
    /gate/output/ascii(**binary**)/setOutFileHitsFlag   1

    # enable ascii(**binary**) output for Singles (end of digitizer chain)
    /gate/output/ascii(**binary**)/setOutFileSinglesFlag   1

    # enable ascii(**binary**) output for coincidences
    /gate/output/ascii(**binary**)/setOutFileCoincidencesFlag   1

    # enable ascii(**binary**) output for singles (after a digitizer module)
    /gate/output/ascii(**binary**)/setOutFileSingles< name of the digitizer module >Flag   1

The names of the digitizer module are : *Adder*, *Readout*, *Spblurring*, *Blurring*, *Thresholder*, *Upholder*. Their actions are explained in `digitizer_and_readout_parameters-label`.

> 中文：数字化仪模块的名称为：*Adder*、*Readout*、*Spblurring*、*Blurring*、*Thresholder*、*Upholder*。他们的行为在`digitizer_and_readout_parameters-label`中进行了解释。

To disable these ASCII(**binary**) files which can be large, the macro should contain the following lines:

> 中文：要禁用这些可能很大的 ASCII(**binary**) 文件，宏应包含以下行：

    /gate/output/ascii(**binary**)/setOutFileHitsFlag            0
    /gate/output/ascii(**binary**)/setOutFileSinglesFlag         0
    /gate/output/ascii(**binary**)/setOutFileCoincidencesFlag    0

Only the file *gateRun.dat* which contain the number of decay per run will then be created.

> 中文：然后将仅创建包含每次运行的衰减数的文件 *gateRun.dat*。

<a id="description-of-the-ascii-binary-file-content-ascii-二进制-文件内容的描述"></a>
### Description of the ASCII(**binary**) file content

**中文：ASCII(**二进制**)文件内容的描述**

The units are :

> 中文：单位是：

- MeV (energy)
- mm (position)
- s (time)
- deg (angle)

中文：
- MeV（能量）
- 毫米（位置）
- s（时间）
- 度（角度）

<a id="hits-file-gatehits-dat-bin-点击文件-gatehits-dat-bin"></a>
#### Hits file : gateHits.dat(**.bin**)

**中文：点击文件：gateHits.dat(**.bin**)**

Each line is a hit and the columns represent :

> 中文：每一行都是一个命中，各列代表：

- Column 1 : ID of the run (i.e. time-slice) **(4-bytes, G4int)**
- Column 2 : ID of the event **(4-bytes, G4int)**
- Column 3 : ID of the primary particle whose descendant generated this hit **(4-bytes, G4int)**
- Column 4 : ID of the source which emitted the primary particle **(4-bytes, G4int)**
- Columns 5 to N+4 : Volume IDs at each level of the hierarchy of a system, so the number of columns depends on the system used.

中文：
- 第 1 列：运行的 ID（i.e.时间片）**（4 字节，G4int）**
- 第 2 列：事件的ID **（4 字节，G4int）**
- 第 3 列：其后代产生此命中的初级粒子的ID **（4 字节，G4int）**
- 第 4 列：发射初级粒子的 source 的 ID **（4 字节，G4int）**
- 第 5 列到第 N+4 列：VolumeIDs位于系统层次结构的每个级别，因此列数取决于所使用的系统。

Example : cylindricalPET system N=6

> 中文：示例：圆柱形PET系统N=6

- Column 5 : ID of volume attached to the "base" level of the system **(4-bytes, G4int)**
- Column 6 : ID of volume attached to the "rsector" level of the system **(4-bytes, G4int)**
- Column 7 : ID of volume attached to the "module" level of the system **(4-bytes, G4int)**
- Column 8 : ID of volume attached to the "submodule" level of the system **(4-bytes, G4int)**
- Column 9 : ID of volume attached to the "crystal" level of the system **(4-bytes, G4int)**
- Column 10 : ID of volume attached to the "layer" level of the system **(4-bytes, G4int)**

中文：
- 第 5 列：volume 的 ID 附加到系统的“基本”级别 **（4 字节，G4int）**
- 第 6 列：volume 的 ID 附加到系统的“rsector”级别 **（4 字节，G4int）**
- 第 7 列：volume 的ID 附加到系统的“模块”级别 **（4 字节，G4int）**
- 第 8 列：volume 的 ID 附加到系统的“子模块”级别 **（4 字节，G4int）**
- 第 9 列：ID 的 volume 附加到系统的“水晶”级别 **（4 字节，G4int）**
- 第 10 列：volume 的ID 附加到系统的“层”级别 **（4 字节，G4int）**

Example : SPECTHead system N=3

> 中文：示例：SPECTHead系统 N=3

- Column 5 : ID of volume attached to the "base" level of the system **(4-bytes, G4int)**
- Column 6 : ID of volume attached to the "crystal" level of the system **(4-bytes, G4int)**
- Column 7 : ID of volume attached to the "pixel" level of the system **(4-bytes, G4int)**
- Column N+5 : Time stamp of the hit **(8-bytes, G4double)**
- Column N+6 : Energy deposited by the hit **(8-bytes, G4double)**
- Column N+7 : Range of particle which has generated the hit **(8-bytes, G4double)**
- Column N+8, N+9 ,N+10 : XYZ position of the hit in the world referential **(8-bytes, G4double)**
- Column N+11 : Geant4 code of the particle which has generated the hit (11 for Electrons & 22 for Photons) **(4-bytes, G4int)**
- Column N+12 : ID of the particle which has generated the hit **(4-bytes, G4int)**
- Column N+13 : ID of the mother of the particle which has generated the hit **(4-bytes, G4int)**
- Column N+14 : ID of the photon giving the particle which has generated the hit **(4-bytes, G4int)**
- Column N+15 : Number of Compton interactions in phantoms before reaching the detector **(4-bytes, G4int)**
- Column N+16 : Number of Rayleigh interactions in phantoms before reaching the detector **(4-bytes, G4int)**
- Column N+17 : Name of the process which has generated the hit **(8-bytes, G4string)**
- Column N+18 : Name of the last volume where a Compton effect occurred **(8-bytes, G4string)**
- Column N+19 : Name of the last volume where a Rayleigh effect occurred **(8-bytes, G4string)**

中文：
- 第 5 列：volume 的 ID 附加到系统的“基本”级别 **（4 字节，G4int）**
- 第 6 列：ID 的 volume 附加到系统的“水晶”级别 **（4 字节，G4int）**
- 第 7 列：ID 的 volume 附加到系统的“像素”级别 **（4 字节，G4int）**
- N+5 列：命中的时间戳 **（8 字节，G4double）**
- N+6 列：命中所沉积的能量 **（8 字节，G4double）**
- N+7 列：生成命中的粒子范围 **（8 字节，G4double）**
- N+8、N+9、N+10 列：XYZ 命中在世界参考中的位置 **（8 字节，G4double）**
- N+11 列：生成命中的粒子的Geant4代码（电子为 11，光子为 22）**（4 字节，G4int）**
- N+12 列：生成命中的粒子的ID **（4 字节，G4int）**
- N+13 列：生成命中的粒子母体的ID **（4 字节，G4int）**
- N+14 列：给出生成命中的粒子的光子的ID **（4 字节，G4int）**
- N+15 列：到达检测器之前体模中康普顿相互作用的数量 **（4 字节，G4int）**
- N+16 列：到达检测器之前体模中瑞利相互作用的数量 **（4 字节，G4int）**
- N+17 列：生成命中的进程名称 **（8 字节，G4string）**
- N+18 列：发生康普顿效应的最后一个volume的名称**（8字节，G4字符串）**
- N+19 列：发生瑞利效应的最后一个volume的名称**（8字节，G4字符串）**

<a id="singles-files-gatesingles-dat-bin-单打文件-gatesingles-dat-bin"></a>
#### Singles files : gateSingles.dat(**.bin**)

**中文：单打文件：gateSingles.dat(**.bin**)**

The system is set as a cylindricalPET system. Each line is a single and the columns are :

> 中文：该系统被设置为圆柱形PET系统。每一行都是单独的，列是：

- Column 1 : ID of the run (i.e. time-slice) **(4-bytes, G4int)**
- Column 2 : ID of the event **(4-bytes, G4int)**
- Column 3 : ID of the source **(4-bytes, G4int)**
- Column 4, 5, 6 : XYZ position of the source in world referential **(8-bytes, G4double)**
- Column 7 to 12 : Volume IDs\*(cf. columns 5-10 of sec 11.) **(4-bytes, G4int)**
- Column 13 : Time stamp of the single **(8-bytes, G4double)**
- Column 14 : Energy deposited by the single **(8-bytes, G4double)**
- Column 15 to 17 : XYZ position of the single in the world referential **(8-bytes, G4double)**
- Column 18 : Number of Compton interactions in phantoms before reaching the detector **(4-bytes, G4int)**
- Column 19 : Number of Compton interactions in detectors before reaching the detector **(4-bytes, G4int)**
- Column 20 : Number of Rayleigh interactions in phantoms before reaching the detector **(4-bytes, G4int)**
- Column 21 : Number of Rayleigh interactions in detectors before reaching the detector **(4-bytes, G4int)**
- Column 22 : Name of the phantom where a Compton effect occured **(8-bytes, G4string)**
- Column 23 : Name of the phantom where a Rayleigh effect occured **(8-bytes, G4string)**

中文：
- 第 1 列：运行的 ID（i.e.时间片）**（4 字节，G4int）**
- 第 2 列：事件的ID **（4 字节，G4int）**
- 第 3 列：ID 的 source **（4 字节，G4int）**
- 第 4、5、6 列：XYZ source 在世界参考中的位置 **（8 字节，G4double）**
- 第 7 至 12 列：Volume IDs\*（参见第 11 节第 5-10 列。）**（4 字节，G4int）**
- 第 13 列：单个 **（8 字节，G4double）** 的时间戳
- 第 14 列：单个 **（8 字节，G4double）** 存储的能量
- 第 15 至 17 列：XYZ 单曲在世界参考中的位置 **（8 字节，G4double）**
- 第 18 列：到达检测器之前体模中康普顿相互作用的数量 **（4 字节，G4int）**
- 第 19 列：到达检测器之前检测器中康普顿相互作用的数量 **（4 字节，G4int）**
- 第 20 列：到达检测器之前模型中瑞利相互作用的数量 **（4 字节，G4int）**
- 第 21 列：到达检测器之前检测器中瑞利相互作用的数量 **（4 字节，G4int）**
- 第 22 列：发生康普顿效应的模型名称 **（8 字节，G4string）**
- 第 23 列：发生瑞利效应的模型名称 **（8 字节，G4string）**

<a id="coincidences-files-gatecoincidences-dat-bin-巧合文件-gatecoincidences-dat-bin"></a>
#### Coincidences files : gateCoincidences.dat(**.bin**)

**中文：巧合文件：gateCoincidences.dat(**.bin**)**

The system is set as a cylindricalPET system. Each line is a coincidence created with two singles and the columns are :

> 中文：该系统被设置为圆柱形PET系统。每行都是由两个单打创建的巧合，列是：

- Column 1 : ID of the run (i.e. time-slice) (first single) **(4-bytes, G4int)**
- Column 2 : ID of the event (first single) **(4-bytes, G4int)**
- Column 3 : ID of the source (first single) **(4-bytes, G4int)**
- Column 4 to 6 : XYZ position of the source in world referential (first single) **(8-bytes, G4double)**
- Column 7 : Time stamp (first single) (8-bytes, G4double) **(8-bytes, G4double)**
- Column 8 : Deposited energy (first single) (8-bytes, G4double) **(8-bytes, G4double)**
- Column 9 to 11 : XYZ position in the world referential (first single) **(8-bytes, G4double)**
- Column 12 to 17 : volume IDs\* (first single)
- For binary : Column 12 and 13 **(4-bytes, G4int)**
- For binary : Column 14 **(4-bytes, G4int)**
- For binary : Column 15 to 17 **(4-bytes, G4int)**
- Column 18 : Number of Compton interactions in phantoms before reaching the detector (first single) **(4-bytes, G4int)**
- Column 19 : Number of Compton interactions in detectors before reaching the detector (first single) **(4-bytes, G4int)**
- Column 20 : Number of Rayleigh interactions in phantoms before reaching the detector (first single) **(4-bytes, G4int)**
- Column 21 : Number of Rayleigh interactions in detectors before reaching the detector (first single) **(4-bytes, G4int)**
- Column 22 : Scanner axial position (first single) **(8-bytes, G4double)**
- Column 23 : Scanner angular position (first single) **(8-bytes, G4double)**
- Column 24 : ID of the run (i.e. time-slice) (second single) **(4-bytes, G4int)**
- Column 25 : ID of the event (second single) **(4-bytes, G4int)**
- Column 26 : ID of the source (second single) **(4-bytes, G4int)**
- Column 27 to 29 : XYZ position of the source in world referential (second single) **(8-bytes, G4double)**
- Column 30 : Time stamp (second single) **(8-bytes, G4double)**
- Column 31 : Energy deposited (second single) **(8-bytes, G4double)**
- Column 32 to 34 : XYZ position in the world referential (second single) **(8-bytes, G4double)**
- Column 35 to 40 : volume IDs
- For binary : Column 35 and 36 **(4-bytes, G4int)**
- For binary : Column 37 **(4-bytes, G4int)**
- For binary : Column 38 to 40 **(4-bytes, G4int)**

中文：
- 第 1 列：运行的 ID（i.e.时间片）（第一个单曲）**（4 字节，G4int）**
- 第 2 列：事件的ID（第一首单曲）**（4 字节，G4int）**
- 第 3 列：source 的ID（第一首单曲）**（4 字节，G4int）**
- 第 4 至 6 列：世界参考中 source 的 XYZ 位置（第一张单曲）**（8 字节，G4double）**
- 第 7 列：时间戳（第一个单字节）（8 字节，G4double）**（8 字节，G4double）**
- 第 8 列：沉积能量（第一个单字节）（8 字节，G4double）**（8 字节，G4double）**
- 第 9 至 11 列：XYZ 世界参考位置（第一张单曲）**（8 字节，G4double）**
- 第 12 至 17 栏：volume IDs\*（第一首单曲）
- 对于二进制：第 12 列和第 13 列 **（4 字节，G4int）**
- 对于二进制：第 14 列 **（4 字节，G4int）**
- 对于二进制：第 15 至 17 列 **（4 字节，G4int）**
- 第 18 列：到达检测器之前体模中康普顿相互作用的数量（第一个单个）**（4 字节，G4int）**
- 第 19 列：到达检测器之前检测器中康普顿相互作用的数量（第一个单个）**（4 字节，G4int）**
- 第 20 列：到达检测器之前体模中瑞利相互作用的数量（第一个单个）**（4 字节，G4int）**
- 第 21 列：到达检测器之前检测器中瑞利相互作用的数量（第一个单个）**（4 字节，G4int）**
- 第 22 列：扫描仪轴向位置（第一个单字节）**（8 字节，G4double）**
- 第 23 列：扫描仪角度位置（第一个单）**（8 字节，G4double）**
- 第 24 列：运行的 ID（i.e.时间片）（第二个单曲）**（4 字节，G4int）**
- 第 25 列：事件的ID（第二张单曲）**（4 字节，G4int）**
- 第 26 列：source 的ID（第二个单曲）**（4 字节，G4int）**
- 第 27 至 29 列：XYZ source 在世界参考中的位置（第二单）**（8 字节，G4double）**
- 第 30 列：时间戳（第二个单）**（8 字节，G4double）**
- 第 31 列：存储的能量（第二个单）**（8 字节，G4double）**
- 第 32 至 34 列：XYZ 世界参考位置（第二个单曲）**（8 字节，G4double）**
- 第 35 至 40 栏：volumeIDs
- 对于二进制：第 35 和 36 列 **（4 字节，G4int）**
- 对于二进制：第 37 列 **（4 字节，G4int）**
- 对于二进制：第 38 至 40 列 **（4 字节，G4int）**

The number of different volumeIDs depends on the complexity of the system geometry (6 IDs for cylindricalPET system, 3 for ECAT system, ...). Then, the number of column of your ASCII file is not constant, but system-dependent.

> 中文：不同volumeID的数量取决于系统几何形状的复杂性（圆柱形PET系统为6IDs，ECAT系统为3ECAT系统，...）。那么，ASCII 文件的列数不是恒定的，而是取决于系统。

- Column 41 : Number of Compton interactions in phantoms before reaching the detector (second single) **(4-bytes, G4int)**
- Column 42 : Number of Compton interactions in detectors before reaching the detector (second single) **(4-bytes, G4int)**
- Column 41 : Number of Rayleigh interactions in phantoms before reaching the detector (second single) **(4-bytes, G4int)**
- Column 42 : Number of Rayleigh interactions in detectors before reaching the detector (second single) **(4-bytes, G4int)**
- Column 45 : Scanner axial position (second single) **(8-bytes, G4double)**
- Column 46 : Scanner angular position (second single) **(8-bytes, G4double)**

中文：
- 第 41 列：到达检测器之前体模中康普顿相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 42 列：到达检测器之前检测器中康普顿相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 41 列：到达检测器之前体模中瑞利相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 42 列：到达检测器之前检测器中瑞利相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 45 列：扫描仪轴向位置（第二个单）**（8 字节，G4double）**
- 第 46 列：扫描仪角度位置（第二个单）**（8 字节，G4double）**

<a id="selection-of-the-variables-in-singles-coincidences-ascii-and-binary-outputs-选择-singles-coincidences-ascii-中的变量和二进制输出"></a>
### Selection of the variables in Singles/Coincidences ASCII and binary outputs

**中文：选择 Singles/Coincidences ASCII 中的变量和二进制输出**

The user can select which variables he/she wants in the ASCII(**binary**) file. The mechanism is based on a series of 0/1, one for each variable. By default all variables are enabled, but one can choose to enable only some of the variables listed in 10.4.1:

> 中文：用户可以在 ASCII(**binary**) 文件中选择他/她想要的变量。该机制基于一系列 0/1，每个变量对应一个。默认情况下，所有变量均已启用，但可以选择仅启用 10.4.1 中列出的部分变量：

    /gate/output/ascii(**binary**)/setCoincidenceMask      1 0 1 0 1 1
    /gate/output/ascii(**binary**)/setSingleMask           0 0 1 1

**Note**: the VolumeID variables are enabled/disabled together, as a group. The component of the 3D vectors, instead, like the positions (components x,y,z), are enabled/disabled one by one.

> 中文：**注意**：VolumeID 变量作为一个组一起启用/禁用。相反，3D 矢量的分量与位置（分量 x、y、z）一样，是一一启用/禁用的。

<a id="large-files-automatic-file-swap-大文件-自动文件交换"></a>
### Large files: automatic file swap

**中文：大文件：自动文件交换**

When a user defined limit is reached by the Coincidence or Single ASCII(**binary**) output file, by default Gate closes the file and opens another one with the same name but a suffix 1 (and then 2, and so on). By default the file limit is set to 2000000000 bytes. One can change the number of bytes with a command like:

> 中文：当重合或单个 ASCII(**二进制**) 输出文件达到用户定义的限制时，默认情况下 Gate 会关闭该文件并打开另一个同名但后缀为 1（然后是 2，依此类推）的文件。默认情况下，文件限制设置为 2000000000 字节。可以使用如下命令更改字节数：

    /gate/output/ascii(**binary**)/setOutFileSizeLimit 30000

If the value is \< 10000, no file swapping is made (to avoid creating thousands of files by mistake).

> 中文：如果该值为 \< 10000，则不会进行文件交换（以避免错误创建数千个文件）。

For example, if one does not have any limit in the Operating System, one can put the number to 0, and there will be only one large (large) file at the end.

> 中文：例如，如果操作系统没有任何限制，则可以将数字设置为0，那么最后就只有一个大（大）文件。

In case of high statistics applications, one might consider enabling only the ROOT output (see `root_output-label`), which contains the same information as the binary one, but automatically compressed and ready for analysis.

> 中文：在高统计应用程序的情况下，可以考虑仅启用ROOT输出（参见`root_output-label`），它包含与二进制输出相同的信息，但自动压缩并准备分析。

<a id="what-is-the-file-gaterun-dat-bin-文件gaterun-dat-bin-是什么"></a>
### What is the file gateRun.dat(**.bin**)?

**中文：文件gateRun.dat(**.bin**)是什么？**

This file is the list of the number of decays generated by the source for each run (one by line). The Output manager is called for each event, even if the particle(s) of the decay do not reach the detector. Note that the number of processed decays can be slighly different from the expected number $`\rm N=A \times \Delta t`$ where $`\rm A`$ is the activity and $`\rm \Delta t`$ is the time of the acquisition, due to the random character of the decay which governs the event generation (Poisson law). Gate generates the time delay from the previous event, if it is out of the time slice it stops the event processing for the current time slice and if needed it starts a new time slice.

> 中文：该文件是每次运行由 source 生成的衰减数列表（逐行）。即使衰变的粒子没有到达检测器，每个事件都会调用输出管理器。请注意，由于控制事件生成的衰变的随机特征（泊松定律），处理的衰变数量可能与预期数量 $`\rm N=A \times \Delta t`$ 略有不同，其中 $`\rm A`$ 是活动，$`\rm \Delta t`$ 是采集时间。 Gate 生成前一个事件的时间延迟，如果超出时间片，则停止当前时间片的事件处理，如果需要，则启动新的时间片。

<a id="root-output-根输出"></a>
## Root output

**中文：根输出**

Please, consider to use `new_unified_tree_output_general_set-label`.

> 中文：请考虑使用`new_unified_tree_output_general_set-label`。

Example:

> 中文：例子：

    /gate/output/root/enable
    /gate/output/root/setFileName FILE_NAME

which will provide you with a FILE_NAME.root file. By default, this root file will contain: 2 Trees for SPECT systems (Hits and Singles) or 3 Trees for PET systems (Coincidences, Hits and Singles) in which several variables are stored.

> 中文：这将为您提供一个 FILE_NAME.root 文件。默认情况下，此根文件将包含：SPECT系统（命中和单打）的2棵树或PET系统（巧合、命中和单打）的3棵树，其中存储了多个变量。

If needed, and for a matter of file size, you could choose not to generate all trees. In this case, just add the following lines in your macro:

> 中文：如果需要，并且考虑到文件大小的问题，您可以选择不生成所有树。在这种情况下，只需在宏中添加以下行：

    /gate/output/root/setRootHitFlag            0
    /gate/output/root/setRootSinglesFlag        0
    /gate/output/root/setRootCoincidencesFlag   0
    /gate/output/root/setRootNtupleFlag         0

By turning to 1 (or 0) one of this tree flag, you will fill (or not) the given tree.

> 中文：通过将此树标志之一设为 1（或 0），您将填充（或不填充）给定的树。

In a debug mode, it can be useful to store in a Tree the informations after the action of one particular module of the digitizer chain. The following flags exist to turn on or off these intermediate trees:

> 中文：在调试模式下，将数字化仪链的一个特定模块执行操作后的信息存储在树中可能会很有用。存在以下标志来打开或关闭这些中间树：

    /gate/output/root/setOutFileSinglesAdderFlag         0
    /gate/output/root/setOutFileSinglesReadoutFlag       0
    /gate/output/root/setOutFileSinglesSpblurringFlag    0
    /gate/output/root/setOutFileSinglesBlurringFlag      0
    /gate/output/root/setOutFileSinglesThresholderFlag   0
    /gate/output/root/setOutFileSinglesUpholderFlag      0

If you want to disable the whole ROOT output, just do not call it, or use the following command:

> 中文：如果您想禁用整个ROOT输出，只需不要调用它，或使用以下命令：

    /gate/output/root/disable

<a id="using-tbrowser-to-browse-root-objects-使用tbrowser浏览root对象"></a>
### Using TBrowser To Browse ROOT Objects

**中文：使用TBrowser浏览ROOT对象**

The ROOT graphical user interface TBrowser is a useful tool to interactively inspect and visualize produced simulation data.

> 中文：ROOT图形用户界面TBrowser是一个有用的工具，用于交互式检查和可视化生成的simulation数据。

Since Gate 8.0 new branches are included in the ROOT Hits Tree: trackLength, trackLocalTime, momDirX, momDirY and momDirZ. The additional information that is now available can be used for applications like timing resolution and surface treatment studies of scintillation crystals when surfaces are defined (see `defining_surfaces-label`).

> 中文：自 Gate 8.0 起，ROOT 命中树中包含新分支：trackLength、trackLocalTime、momDirX、momDirY 和 momDirZ。现在可用的附加信息可用于在定义表面时闪烁晶体的定时分辨率和表面处理研究等应用（参见`defining_surfaces-label`）。

When launching ROOT with the command in a terminal:

> 中文：在终端中使用命令启动 ROOT 时：

    root FILE_NAME.root
    root [1] TBrowser t

you can easily see the content of your ROOT data file.

> 中文：您可以轻松查看ROOT数据文件的内容。

Select desired outputfile (.root).

> 中文：选择所需的输出文件 (.root)。

The trees (Hits, Singles etc.) will be filled according to the flags set to 1 in your .mac-file:

> 中文：树（点击数、单打数等）将根据 .mac 文件中设置为 1 的标志来填充：

    /gate/output/root/setRootHitFlag            1

![Figure 1: RootTree](../figures/RootTree.png)

*Root file test.root in the TBrowser.*

> 中文：*根文件test.root在TBrowser.*

The Hits tree is opened and shows many branches. Select a tree. Either double click on each branch to see histogrammed/plotted data or use root commands like:

> 中文：Hits 树打开并显示许多分支。选择一棵树。双击每个分支以查看直方图/绘制的数据或使用根命令，例如：

    Hits->Draw( “posX:posY:posZ”) 

This command plots the position of Hits in 3D.

> 中文：此命令以 3D 形式绘制命中的位置。

![Figure 2: Posxposyposz](../figures/Posxposyposz.png)

*Position of Hits in 3D*

> 中文：*点击的 3D 位置*

Add conditions to specify your histogram e.g:

> 中文：添加条件以指定您的直方图e.g：

    Hits->Draw(“posX:posY:posZ”,”PDGEncoding==0”)

This command plots the position of Hits that are optical photons(PDGEncoding=0) in 3D:

> 中文：此命令绘制 3D 中光学光子 (PDGEncoding=0) 的命中位置：

    Hits->Draw(“posX:posY:posZ”,”PDGEncoding==0 && time<=1 ”)

Multiple conditions can be added e.g.: 3D position of optical photons in the first second of the simulation.

> 中文：可以添加多个条件e.g.：simulation第一秒内光学光子的3D位置。

- PDGEncoding (Particle Data Group): The type of particle can be obtained (e.g.: “0” optical photon; “22” gamma particle; for a complete list visit: <http://pdg.lbl.gov/2007/reviews/montecarlorpp.pdf>).
- trackLocalTime\[s\]: (available starting Gate 8.0) The time that it takes a particle to complete a track.

中文：
- PDGEncoding（粒子数据组）：可以获得粒子类型（e.g.：“0”光学光子；“22”伽马粒子；完整列表访问：<http://pdg.lbl.gov/2007/reviews/montecarlorpp.pdf>）。
- trackLocalTime\[s\]：（从 Gate 8.0 开始可用）粒子完成一个轨迹所需的时间。

$`t_0 =\text{start of particles path }`$

> 中文：$`t_0 =\text{start of particles path }`$

$`t_{max} =\text{end  of  path}`$

> 中文：$`t_{max} =\text{end  of  path}`$

It correlates directly to the trackLength according to the following formula:

> 中文：根据以下公式，它与 trackLength 直接相关：

$`trackLocalTime[s] = \frac{trackLength[mm]*10^{-3} *n}{ c}`$

> 中文：$`trackLocalTime[s] = \frac{trackLength[mm]*10^{-3} *n}{ c}`$

$`n =\text{refractive index of medium }`$

> 中文：$`n =\text{refractive index of medium }`$

$`c =\text{speed of light} =2.99792458 * 10^8  m`$

> 中文：$`c =\text{speed of light} =2.99792458 * 10^8  m`$

- time\[s\]: The absolute time of a hit in the sensitive detector.

中文：
- time\[s\]: 敏感探测器命中的绝对时间。

$`t_0 =\text{start of particles path }`$

> 中文：$`t_0 =\text{start of particles path }`$

$`t_{max} =\text{end  of  path}`$

> 中文：$`t_{max} =\text{end  of  path}`$

- stepLength\[mm\]: The distance between two interactions of a particle (e.g.: distance between a gamma particle entering a sensitive volume and being scattered)
- trackLength\[mm\]: (available starting Gate 8.0) The total distance of one particle often including multiple steps. Can also be derived by the trackLocalTime.

中文：
- stepLength\[mm\]：粒子两次相互作用之间的距离（e.g.：伽马粒子进入敏感volume和被散射之间的距离）
- trackLength\[mm\]：（从 Gate 8.0 开始可用）一个粒子的总距离，通常包括多个步骤。也可以通过trackLocalTime得出。

![Figure 3: TrackLength](../figures/TrackLength.png)

*trackLength*

> 中文：*轨道长度*

- momDirX,Y,Z: (available starting Gate 8.0) The momentum direction of a detected/absorbed particle in the sensitive detector consisting of three components that make a 3D vector.

中文：
- momDirX,Y,Z：（从 Gate 8.0 开始可用）敏感探测器中检测到/吸收的粒子的动量方向，由构成 3D 矢量的三个分量组成。

Use:

> 中文：使用：

    Hits->Draw(“momDirX: momDirY: momDirZ”) 

to look at vectors in 3D.

> 中文：查看 3D 向量。

![Figure 4: MomDirPlot](../figures/MomDirPlot.png)

*Momentum direction of particles.*

> 中文：*粒子的动量方向。*

- processName: The process by which the particle ended its path in the sensitive detector (e.g.: Transportation (“T”), Optical Absorption(“O”), Comptonscatter(”C”), PhotoElectric(“P”), RaleighScattering(“R”)). You might be interested in distinguishing between particles that are detected at the detector(“T”) and those that were absorbed(“O”). A particle that undergoes Comptonscatter(“C”) is counted as two hits when it splits up.

中文：
- processName：粒子在敏感探测器中结束其路径的过程（e.g.：传输（“T”）、光学吸收（“O”）、康普顿散射（“C”）、PhotoElectric（“P”）、RaleighScattering（“R”））。您可能有兴趣区分探测器检测到的粒子（“T”）和被吸收的粒子（“O”）。经历康普顿散射（“C”）的粒子在分裂时被计为两次命中。

(for more information see <https://usermanual.wiki/Document/ROOTmanualforGATEusers.1287112941/view> or <http://www-root.fnal.gov/root/GettingStarted/GettingStarted.htm>)

> 中文：（有关更多信息，请参阅<https://usermanual.wiki/Document/ROOTmanualforGATEusers.1287112941/view>或<http://www-root.fnal.gov/root/GettingStarted/GettingStarted.htm>）

<a id="how-to-merge-root-files-如何合并根文件"></a>
### How to merge Root files?

**中文：如何合并根文件？**

Two or more Root files can be merged into one single file by using the **hadd** utility on the command line:

> 中文：通过在命令行上使用 **hadd** 实用程序，可以将两个或多个根文件合并为一个文件：

    hadd MergedFile.root file1.root file2.root ... fileN.root

<a id="how-to-analyze-the-root-output-如何分析-root-输出"></a>
### How to analyze the Root output

**中文：如何分析 Root 输出**

You can either plot the variables directly from the browser, or through a macro file (e.g. called PET_Analyse.C). Analysis macros are available in <https://github.com/OpenGATE/GateContrib/tree/master/imaging/ROOT_Analyse>

> 中文：您可以直接从浏览器绘制变量，也可以通过宏文件（e.g.称为PET_Analyse.C）绘制变量。分析宏可在 <https://github.com/OpenGATE/GateContrib/tree/master/imaging/ROOT_Analyse> 中使用

In this case, after launching ROOT:

> 中文：在这种情况下，启动ROOT后：

    root [0] .x PET_Analyse.C

You may also use the root class called **MakeClass** (<http://root.cern.ch/download/doc/ROOTUsersGuideHTML/ch12s21.html>) which generates a skeleton class designed to **loop over the entries of a tree** from your root file. Please consult the ROOT Homepage: <http://root.cern.ch/> for more details. In the location of your output.root file, launch root and do the following:

> 中文：您还可以使用名为 **MakeClass** (<http://root.cern.ch/download/doc/ROOTUsersGuideHTML/ch12s21.html>) 的根类，它生成一个骨架类，旨在**从根文件中遍历树的条目**。请参阅ROOT主页：<http://root.cern.ch/>了解更多详情。在 output.root 文件的位置，启动 root 并执行以下操作：

    root [0] TChain chain(“Hits”);          <<<=== name of the tree of interest : Hits
    root [1] chain.Add(“output1.root”);
    root [1] chain.Add(“output2.root”);
    root [2] chain.MakeClass(“MyAnalysis”); <<<==== name of your macro : MyAnalysis.C

MakeClass() will automatically create 2 files : **MyAnalysis.h** (a header file) and **MyAnalysis.C** (template to loop over your events). You can run this code in ROOT by doing:

> 中文：MakeClass() 将自动创建 2 个文件：**MyAnalysis.h**（头文件）和 **MyAnalysis.C**（循环事件的模板）。您可以通过执行以下操作在ROOT中运行此代码：

    Root >  .L MyAnalysis.C
    Root >  MyAnalysis t
    Root >  t.Loop();

<a id="writing-a-counter-in-root-在root中写入一个计数器"></a>
### Writing a counter in ROOT

**中文：在ROOT中写入一个计数器**

You can modify/improve the MyAnalysis.C macro by adding a counter as shown below:

> 中文：您可以通过添加计数器来修改/改进MyAnalysis.C宏，如下所示：

    void MyAnalysis::Loop()
    {
    if (fChain == 0) return;
    Long64_t nentries = fChain->GetEntriesFast();
    Long64_t nbytes = 0, nb = 0;
    Int_t num_INITIAL = 0;
    Int_t num_DETECTED = 0;

    // Loop over photons
    for (Long64_t jentry=0; jentry Long64_t ientry = LoadTree(jentry);
    if (ientry < 0) break;
    nb = fChain->GetEntry(jentry); nbytes += nb;
    num_INITIAL++; // number of photons in the tree
    if(HitPos_Y == 0.3)       <== here you could apply some cuts which are analysis dependent
    num_DETECTED++;
    }
    }// End Loop over the entries.

    // You can print some results on the screen :
    std::cout<<"***************************** Results *****************************" << std::endl;
    std::cout<<"Number of Generated Photons: " << num_INITIAL << std::endl;
    std::cout<<"Number of Detected Photons: " << num_DETECTED << std::endl;

<a id="draw-all-root-tree-branches-in-a-postscript-file-在-postscript-文件中绘制所有-root-树枝"></a>
### Draw all ROOT tree branches in a postscript file

**中文：在 postscript 文件中绘制所有 ROOT 树枝**

If you look at the GATE code optical example directory (<https://github.com/OpenGATE/GateContrib/tree/master/imaging/Optical>), you will see a macro named **DrawBranches.C**. If you modify it so it points to your root file and execute it in root:

> 中文：如果您查看GATE代码光学示例目录（<https://github.com/OpenGATE/GateContrib/tree/master/imaging/Optical>），您将看到一个名为**DrawBranches.C**的宏。如果您修改它，使其指向您的根文件并在根中执行它：

    root> .x DrawBranches.C

This will draw/plot all the branches of your tree into a postscript file. That might be helpful.

> 中文：这会将树的所有分支绘制/绘制到后记文件中。这可能会有帮助。

<a id="convert-a-root-file-to-a-text-file-将-root-文件转换为文本文件"></a>
### Convert a ROOT file to a text file

**中文：将 ROOT 文件转换为文本文件**

This link shows how to convert the data in a root file to a text file for further analysis: <http://root.cern.ch/phpBB3/viewtopic.php?f=3&t=16590> :

> 中文：此链接显示如何将根文件中的数据转换为文本文件以供进一步分析：<http://root.cern.ch/phpBB3/viewtopic.php?f=3&t=16590>：

    // Name this file "dump.cxx" and use as:
    // root [0] .x dump.cxx(); > dump.txt
    // Produces "dump.txt" and "dump.xml" files.

    void dump(const char *fname = "dna.root", 
    const char *nname = "ntuple”)      // <=== If needed, change this line.
    {
    if (!fname || !(*fname) || !nname || !(*nname)) return; // just a precaution

    TFile *f = TFile::Open(fname, "READ");
    if (!f) return; // just a precaution

    TTree *t; f->GetObject(nname, t);
    if (!t) { delete f; return; } // just a precaution

    // See:
    // http://root.cern.ch/root/html/TTreePlayer.html#TTreePlayer:Scan
    // http://root.cern.ch/root/html/TTree.html#TTree:Scan
    t->SetScanField(0);
    t->Scan("*");

    // See:
    // http://root.cern.ch/root/html/TObject.html#TObject:SaveAs
    t->SaveAs("dump.xml");
    // t->SaveAs(TString::Format("%s.xml", nname));

    delete f; // no longer needed (automatically deletes "t")
    }

<a id="the-root-online-plotter-root在线绘图仪"></a>
### The ROOT online plotter

**中文：ROOT在线绘图仪**

GATE provides a very convenient tool called the online plotter, which enables online display of several variables. This online analysis is available even if the root output is disabled in your macro, for instance because the user does not want to save a large root file. **But Gate have to be compiled with certain options to have this output available.** The online plotter can be easily used with the following macro:

> 中文：GATE提供了一个非常方便的工具，称为在线绘图仪，它可以在线显示多个变量。即使在宏中禁用了根输出（例如，因为用户不想保存大型根文件），也可以使用此在线分析。 **但是 Gate 必须使用某些选项进行编译才能提供此输出。** 在线绘图仪可以轻松地与以下宏一起使用：

    /gate/output/plotter/enable
    /gate/output/plotter/showPlotter 
    /gate/output/plotter/setNColumns                2                             <=== sets the number of display windows to be used
    /gate/output/plotter/setPlotHeight              250
    /gate/output/plotter/setPlotWidth               300
    /gate/output/plotter/addPlot hist               Ion_decay_time_s              <=== plots an histogram previously defined in GATE
    /gate/output/plotter/addPlot hist               Positron_Kinetic_Energy_MeV   <=== plots a variable from one of the GATE trees
    /gate/output/plotter/addPlot tree Singles       comptonPhantom
    /gate/output/plotter/addPlot tree Coincidences  energy1
    /gate/output/plotter/listPlots

`Root_output` presents an example of online plotter, obtained with the above macro.

> 中文：`Root_output` 展示了通过上述宏获得的在线绘图仪的​​示例。

![Figure 5: Root_output](../figures/Root_output.jpg)

*The Online Plotter*

> 中文：*在线绘图仪*

<a id="interfile-output-of-projection-set-投影集的文件间输出"></a>
## Interfile output of projection set

**中文：投影集的文件间输出**

The Interfile format is especially suited for acquisition protocol using a multiple headed rotating gamma camera. The total description of the Interfilev3.3 format can be found on the Interfile website: <http://www.medphys.ucl.ac.uk/interfile/index.htm>.

> 中文：Interfile 格式特别适合使用多头旋转伽玛相机的采集协议。 Interfilev3.3 格式的完整描述可以在 Interfile 网站上找到：<http://www.medphys.ucl.ac.uk/interfile/index.htm>。

When images are acquired in multiple windows (e.g. energy windows, time windows, multiple heads), the images are recorded according to the order in which the corresponding keys are defined. Thus if multiple energy windows are used, all image data for the first window must be given first, followed by the image data for the second window, etc. This loop structure is defined in the Interfile syntax by the use of the 'for' statement. Two files are created when using the Interfile/Projection output: *your_file.hdr* and *your_file.sin*. The header file contains all information about the acquisition while the *your_file.sin* file contains the binary information. An example of such a header is:

> 中文：当在多个窗口（e.g.能量窗口、时间窗口、多个头）中获取图像时，根据定义相应键的顺序记录图像。因此，如果使用多个能量窗口，则必须首先给出第一个窗口的所有图像数据，然后是第二个窗口的图像数据，依此类推。此循环结构是通过使用“for”语句在 Interfile 语法中定义的。使用 Interfile/Projection 输出时会创建两个文件：*your_file.hdr* 和 *your_file.sin*。头文件包含有关采集的所有信息，而 *your_file.sin* 文件包含二进制信息。此类标头的示例是：

    !INTERFILE :=
    !imaging modality := nucmed
    !version of keys := 3.3
    date of keys := 1992:01:01
    ;
    !GENERAL DATA :=
    data description := GATE simulation
    !data starting block := 0
    !name of data file := your_file.sin
    ;
    !GENERAL IMAGE DATA :=
    !type of data := TOMOGRAPHIC
    !total number of images := 64
    study date := 2003:09:15
    study time := 11:42:34
    imagedata byte order := LITTLEENDIAN
    number of energy windows := 1
    ;
    !SPECT STUDY (general) :=
    number of detector heads := 2
    ;
    !number of images/energy window := 64
    !process status := ACQUIRED
    !number of projections := 32
    !matrix size [1] := 16
    !matrix size [2] := 16
    !number format := UNSIGNED INTEGER
    !number of bytes per pixel := 2
    !scaling factor (mm/pixel) [1] := 1
    !scaling factor (mm/pixel) [2] := 1
    !extent of rotation := 180
    !time per projection (sec) := 10
    study duration (elapsed) sec : = 320
    !maximum pixel count : = 33
    ;
    !SPECT STUDY (acquired data) :=
    !direction of rotation := CW
    start angle := 0
    first projection angle in data set := 0
    acquisition mode := stepped
    orbit := circular
    camera zoom factor := 1
    ;
    !number of images/energy window := 64
    !process status := ACQUIRED
    !number of projections := 32
    !matrix size [1] := 16
    !matrix size [2] := 16
    !number format := UNSIGNED INTEGER
    !number of bytes per pixel := 2
    !scaling factor (mm/pixel) [1] := 1
    !scaling factor (mm/pixel) [2] := 1
    !extent of rotation := 180
    !time per projection (sec) := 10
    study duration (elapsed) sec : = 320
    !maximum pixel count : = 36
    ;
    !SPECT STUDY (acquired data) :=
    !direction of rotation := CW
    start angle := 180
    first projection angle in data set := 180
    acquisition mode := stepped
    orbit := circular
    camera zoom factor := 1
    ;
    GATE GEOMETRY :=
    head x dimension (cm) := 30
    head y dimension (cm) := 80
    head z dimension (cm) := 70
    head material := Air
    head x translation (cm) := -25
    head y translation (cm) := 0
    head z translation (cm) := 0
    crystal x dimension (cm) := 1.5
    crystal y dimension (cm) := 60
    crystal z dimension (cm) := 50
    crystal material := NaI
    ;
    GATE SIMULATION :=
    number of runs := 32
    ;
    !END OF INTERFILE :=

To use the Interfile output, the following lines have to be added to the macro:

> 中文：要使用 Interfile 输出，必须将以下行添加到宏中：

    # PROJECTION
    /gate/output/projection/enable
    /gate/output/projection/setFileName      your_file
    /gate/output/projection/projectionPlane  YZ
    /gate/output/projection/pixelSizeY       1. mm
    /gate/output/projection/pixelSizeX       1. mm
    /gate/output/projection/pixelNumberY     16
    /gate/output/projection/pixelNumberX     16

The projectionPlane should be chosen correctly, according to the simulated experiment. The pixelSize and the pixelNumber are always described in a fixed XY-axes system.

> 中文：根据模拟实验，应正确选择投影平面。 PixelSize 和 PixelNumber 始终在固定的XY轴系统中描述。

<a id="reading-an-interfile-image-with-imagej-使用-imagej-读取文件间图像"></a>
### Reading an interfile image with ImageJ

**中文：使用 ImageJ 读取文件间图像**

The Interfile Output is available as a ".sin" and ".hdr" files directly into the folder of concern. Several software may be used to read the data, among them the software ImageJ is quite often used. The procedure to use is the following:

> 中文：文件间输出可作为“.sin”和“.hdr”文件直接放入相关文件夹中。可以使用多种软件来读取数据，其中最常用的是ImageJ软件。使用过程如下：

Once ImageJ is opened, click on the thumb **File** and select **Import -\> Raw**. A window appears into which the **name.sin** can be selected.

> 中文：打开ImageJ后，单击拇指**文件**并选择**导入-\>原始**。出现一个窗口，可以在其中选择 **name.sin**。

Once the image is selected, select the following information:

> 中文：选择图像后，选择以下信息：

- Image Type: *16-bit Unsigned*
- *Width* & *Height* & *Number of Images* can be read into the **.hdr** files if unknown.
- Tick the case: *Little Endian byte Order*
- Tick the case: *Use Virtual Stack* if the data had multiple projection windows.

中文：
- 图像类型：*16 位无符号*
- 如果未知，*宽度* 和 *高度* 和 *图像数量* 可以读入 **.hdr** 文件。
- 勾选案例：*Little Endian 字节顺序*
- 勾选案例：*如果数据有多个投影窗口，则使用虚拟堆栈*。

![Figure 6: ImageJ_sin](../figures/ImageJ_sin.png)

*Window snapshot in ImageJ for .sin files.*

> 中文：*ImageJ 中 .sin 文件的窗口快照。*

However one must be careful with this editing. Some users complained that the image in tomographic views provided image in stack in a strange fashion.

> 中文：然而，必须小心这一编辑。一些用户抱怨断层扫描视图中的图像以奇怪的方式提供堆叠图像。

A second way to read Interfile images is to use this plugin with ImageJ [Interfile Plugin Decoder](http://www.med.harvard.edu/jpnm/ij/plugins/Interfile.html). The advantage is that the plugin seeks all the information in the .hdr files by itself.

> 中文：读取 Interfile 图像的第二种方法是将此插件与 ImageJ [Interfile 插件解码器](http://www.med.harvard.edu/jpnm/ij/plugins/Interfile.html) 一起使用。优点是插件会自行查找 .hdr 文件中的所有信息。

<a id="reading-an-interfile-image-with-idl-使用-idl-读取文件间图像"></a>
### Reading an interfile image with IDL

**中文：使用 IDL 读取文件间图像**

For a planar projection, the image projections created with GATE may also be read with IDL with the function *Read_Binary"". In the example below, the projection*name.sin\* has to be inserted into the IDL main folder. The image size must be detailed into the READ_BINARY function which might lead to a false image if not specified properly. If in doubt, the image size information is to be obtained in the .hdr files.

> 中文：对于平面投影，使用GATE创建的图像投影也可以使用IDL和函数*Read_Binary""来读取。在下面的示例中，投影*name.sin\* 必须插入IDL主文件夹中。图像大小必须在READ_BINARY函数中详细说明，如果指定不正确，可能会导致错误图像。如果有疑问，可在 .hdr 文件中获取图像大小信息。

- **IDL\>** file = 'name.sin'
- **IDL\>** SizeIMageX = 128
- **IDL\>** SizeImageZ = 128
- **IDL\>** data=READ_BINARY(file,DATA_DIMS=\[SizeIMageX,SizeIMageY\],DATA_TYPE=12,ENDIAN='Little')

中文：
- **IDL\>** 文件 = 'name.sin'
- **IDL\>** SizeIMageX = 128
- **IDL\>** SizeImageZ = 128
- **IDL\>** 数据=READ_BINARY(文件,DATA_DIMS=\[SizeIMageX,SizeIMageY\],DATA_TYPE=12,ENDIAN='小')

<a id="sinogram-output-正弦图输出"></a>
## Sinogram output

**中文：正弦图输出**

If the ecat system or the ecatAccel system have been selected (see `ecat-label`), the sinogram output module can be enable with the following commands:

> 中文：如果选择了 ecat 系统或 ecatAccel 系统（参见`ecat-label`），则可以使用以下命令启用正弦图输出模块：

For the **ecat** system:

> 中文：对于 **ecat** 系统：

    /gate/output/sinogram/enable
    /gate/output/sinogram/setFileName MySinogramFileName

For the **ecatAccel** system:

> 中文：对于 **ecatAccel** 系统：

    /gate/output/sinoAccel/enable
    /gate/output/sinoAccel/setFileName MySinogramFileName

Using this format, the coincidence events are stored in an array of 2D sinograms. There is one 2D sinogram per pair of crystal-rings. For example, for the ECAT EXACT HR+ scanner (32 crystal-rings) from CPS Innovations, there are 1024 2D sinograms. The number of radial bins is specified using the command:

> 中文：使用这种格式，重合事件存储在二维正弦图数组中。每对晶体环都有一个二维正弦图。例如，对于 CPS Innovations 的 ECAT EXACT HR+ 扫描仪（32 个水晶环），有 1024 个 2D 正弦图。使用以下命令指定径向 bin 的数量：

For the ecat system:

> 中文：对于 ecat 系统：

    /gate/output/sinogram/RadialBins 256

For the ecatAccel system:

> 中文：对于 ecatAccel 系统：

    /gate/output/sinoAccel/RadialBins 256

There is a one-to-one correspondence between the sinogram bins and the lines-of-response (LOR) joining two crystals in coincidence. The sinogram bin assignment is not based on the true radial and azimuthal position of the LOR, but on the indexing of the crystals. This means that the sinograms are subject to curvature effects. By default, all coincident events are recorded, regardless of their origin (random, true unscattered or true scattered coincidence). It is possible to discard random events:

> 中文：正弦图箱和同时连接两个晶体的响应线 (LOR) 之间存在一一对应关系。正弦图箱分配不是基于LOR的真实径向和方位角位置，而是基于晶体的索引。这意味着正弦图会受到曲率效应的影响。默认情况下，记录所有重合事件，无论其来源如何（随机、真正的非分散巧合或真正的分散巧合）。可以丢弃随机事件：

For the ecat system:

> 中文：对于 ecat 系统：

    /gate/output/sinogram/TruesOnly true

For the ecatAccel system:

> 中文：对于 ecatAccel 系统：

    /gate/output/sinoAccel/TruesOnly true

In the trues, both scattered and unscattered coincidences are included. There is no simulation of a delayed coincidence window. At the beginning of each run, the content of the 2D sinograms is reset to zero. At the end of each run, the contents of the 2D sinograms can be optionally written to a raw file (one per run). This feature has to be enabled:

> 中文：在真实情况中，既包括分散的巧合，也包括非分散的巧合。不存在延迟符合窗口的simulation。每次运行开始时，二维正弦图的内容都会重置为零。每次运行结束时，可以选择将 2D 正弦图的内容写入原始文件（每次运行一个）。必须启用此功能：

For the ecat system:

> 中文：对于 ecat 系统：

    /gate/output/sinogram/RawOutputEnable

For the ecatAccel system:

> 中文：对于 ecatAccel 系统：

    /gate/output/sinoAccel/RawOutputEnable

Three files are written per run:

> 中文：每次运行写入三个文件：

- the raw data (unsigned short integer) in MySinogramFileName.ima
- a mini ASCII header in MySinogramFileName.dim **\<=== contains the minimal information required to read MySinogram-FileName.ima**
- an information file in MySinogramFileName.info **\<=== describes the ordering of the 2D sinograms in MySinogram-FileName.ima.**

中文：
- MySinogramFileName.ima中的原始数据（无符号短整数）
- MySinogramFileName.dim **\<=== 中的迷你 ASCII 标头包含读取 MySinogram-FileName.ima** 所需的最少信息
- MySinogramFileName.info **\<=== 中的信息文件描述了 MySinogram-FileName.ima.** 中二维正弦图的顺序

Here is an example of a header file with the default settings for the ECAT EXACT HR+ scanner:

> 中文：以下是具有 ECAT EXACT HR+ 扫描仪默认设置的头文件示例：

    288 288 1024    <=== size of the matrix : 1024 2D sinograms with 288 radial bins and 288 azimuthal bins
    -type U16       <=== format : unsigned short integer
    -dx 1.0         <=== size of x-bin; set arbitrarly to 1.
    -dy 1.0         <=== size of y-bin; set arbitrarly to 1.
    -dz 1.0         <=== size of z-bin; set arbitrarly to 1.

Here is an example of the information file with the default settings for the ECAT EXACT HR+ scanner:

> 中文：以下是带有 ECAT EXACT HR+ 扫描仪默认设置的信息文件示例：

    1024 2D sinograms
    [RadialPosition;AzimuthalAngle;AxialPosition;RingDifference]
    RingDifference varies as 0,+1,-1,+2,-2, ...,+31,-31
    AxialPosition varies as |RingDifference|,...,62-|RingDifference| per increment of 2
    AzimuthalAngle varies as 0,...,287 per increment of 1
    RadialPosition varies as 0,...,287 per increment of 1
    Date type : unsigned short integer (U16)

Each 2D sinogram is characterized by the two crystal-rings in coincidence ring1 and ring2 . Instead of indexing the 2D sinograms by ring1 and ring2 , they are indexed by the ring difference ring2 − ring1 and the axial position ring2 + ring1:

> 中文：每个二维正弦图的特征是重合的两个晶体环ring1 和ring2。不是通过ring1和ring2对二维正弦图进行索引，而是通过环差ring2−ring1和轴向位置ring2+ring1对它们进行索引：

    for RingDifference = 0,+1,-1,+2,-2,....,+31,-31
     for AxialPosition = |RingDifference|; AxialPosition <= 62-|RingDifference|; AxialPosition += 2
       ring_1 = (AxialPosition - RingDifference)/2
       ring_2 = RingDifference + (AxialPosition - RingDifference)/2
       Write Sinogram(ring_1;ring_2)

In addition to the sinogram output module, there is a conversion of the 2D sinograms to an ecat7 formatted 3D sinogram in the ecat7 output module. This 3D sinogram is then written to an ecat7 matrix file.

> 中文：除了正弦图输出模块之外，ecat7 输出模块中还可以将 2D 正弦图转换为 ecat7 格式的 3D 正弦图。然后将该 3D 正弦图写入 ecat7 矩阵文件。

<a id="ecat7-output-ecat7输出"></a>
## Ecat7 output

**中文：Ecat7输出**

If and only if both the ecat system and the sinogram output module have been selected, the ecat7 output module can be enable using the following commands:

> 中文：当且仅当同时选择了 ecat 系统和正弦图输出模块时，才可以使用以下命令启用 ecat7 输出模块：

    /gate/output/ecat7/enable
    /gate/output/ecat7/setFileName MySinogramFile

This module writes the content of the 2D sinograms defined in the sinogram output module to an ecat7 formatted matrix scan file, the native file format from CPS Innovations (Knoxville (TN), U.S.A.) for their *ECAT* scanner family. Due to the large size of a full 3D PET data set, the data set size is reduced before writing it to disk. Therefore it is not possible to go back from an *ecat7* formatted 3D sinogram to the original 2D sinograms set.

> 中文：该模块将正弦图输出模块中定义的 2D 正弦图内容写入 ecat7 格式的矩阵扫描文件，该文件格式来自 CPS Innovations（诺克斯维尔（TN）、U.S.A.）的 *ECAT* 扫描仪系列。由于完整 3D PET 数据集较大，因此在将其写入磁盘之前会减小数据集大小。因此，无法从 *ecat7* 格式的 3D 正弦图返回到原始 2D 正弦图集。

<a id="installation-安装"></a>
### Installation

**中文：安装**

In order to compile the ecat7 output module of Gate, the ecat library written at the PET Unit of the Catholic University of Louvain-la-Neuve (UCL, Belgium) is required. It can be downloaded from their web site: <http://www.topo.ucl.ac.be/ecat_Clib.html>

> 中文：为了编译 Gate 的 ecat7 输出模块，需要在新鲁汶天主教大学（UCL，比利时）PET单位编写的 ecat 库。可以从他们的网站下载：<http://www.topo.ucl.ac.be/ecat_Clib.html>

Three files are required: the library file libecat.a and the two header files matrix.h and machine_indep.h.

> 中文：需要三个文件：库文件libecat.a和两个头文件matrix.h和machine_indep.h。

To compile Gate with the ecat7 library without changing the env_gate.csh and GNUmakefile files, the environment variable ECAT7_HOME has to be defined and set to the name of the home directory where the ecat7 library is installed (for example, /usr/local/ecat7). In this ecat7 home directory, two subdirectories should be created : lib and include. The header files are put in the \${ECAT7_HOME}/include directory. For each system, a specific subdirectory named after the G4SYSTEM environment variable value should be created in the \${ECAT7_HOME}/lib directory. The corresponding library file libecat.a has to be located in this \${ECAT7_HOME}/lib/\${G4SYSTEM} directory. The *matrix.h* file has to be modified to add the declaration of the mh_update() function. The following line can be added in the "high level user functions" part of matrix.h:

> 中文：要使用 ecat7 库编译 Gate，而不更改 env_gate.csh 和 GNUmakefile 文件，必须定义环境变量 ECAT7_HOME 并将其设置为安装 ecat7 库的主目录的名称（例如，/usr/local/ecat7）。在此 ecat7 主目录中，应创建两个子目录：lib 和 include。头文件放在\${ECAT7_HOME}/include 目录中。对于每个系统，应在 \${ECAT7_HOME}/lib 目录中创建一个以G4SYSTEM环境变量值命名的特定子目录。相应的库文件libecat.a必须位于\${ECAT7_HOME}/lib/\${G4SYSTEM}目录中。必须修改 *matrix.h* 文件以添加 mh_update() 函数的声明。可以在matrix.h的“高级用户功能”部分添加以下行：

    int mh_update(MatrixFile*);

<a id="data-reduction-数据缩减"></a>
### Data reduction

**中文：数据缩减**

The polar coordinate of a LOR is approximately defined by the crystal-ring index difference between the 2 rings in coincidence. For a scanner with N crystal rings, the total number of polar samples is given by 2 × N − 1. Usually, on ecat systems, not all crystal-ring differences are recorded. Only absolute crystal-ring differences up to a given value, referred to as the maximum ring difference, are recorded. In Gate, this maximum ring difference is defined using:

> 中文：LOR 的极坐标大约由重合的 2 个环之间的晶体环折射率差定义。对于具有 N 个晶体环的扫描仪，极性样本的总数由 2 × N − 1 给出。通常，在 ecat 系统上，不会记录所有晶体环差异。仅记录达到给定值（称为最大环差）的绝对晶体环差。在 Gate 中，最大环差定义为：

    /gate/output/ecat7/maxringdiff 22

The value of the maximum ring difference should be smaller than N.

> 中文：最大环差值应小于N。

A polar mashing is applied to group 2D sinograms with adjacent polar coordinates. The size of this grouping is called the span \[reference\]. Its minimum value is 3 and it should be an odd integer. The span value can be set using:

> 中文：极坐标混合应用于具有相邻极坐标的二维正弦图组。该分组的大小称为跨度\[参考\]。它的最小值是 3，并且应该是奇整数。可以使用以下方式设置跨度值：

    /gate/output/ecat7/span 9

![Figure 7: Michelogram](../figures/Michelogram.jpg)

*Michelogram for a 16 crystal-ring scanner*

> 中文：*用于 16 晶环扫描仪的米氏图谱*

The *Michelogram* represented in `Michelogram` graphically illustrates mashing in the polar coordinate for a 16 crystal-ring scanner with a maximum ring difference set to 12 and a span factor of 5, resulting to 5 polar samples instead of 31. Each dot represents a 2D sinogram for a given pair of crystal-rings. The grouped 2D sinograms are connected by diagonal lines.

> 中文：`Michelogram`中表示的*米歇尔图*以图形方式说明了 16 晶体环扫描仪的极坐标混合，最大环差设置为 12，跨度因子为 5，得到 5 个极性样本，而不是 31 个。每个点代表给定一对晶体环的 2D 正弦图。分组的二维正弦图通过对角线连接。

By default, the maximum ring difference is set to $`N-1`$ and the span factor to 3. After choosing a maximum ring difference value $`MaxRingDiff`$, only certain *span* factors are possible as the resulting number of polar samples must be an integer:

> 中文：默认情况下，最大环差设置为 $`N-1`$，跨度因子设置为 3。选择最大环差值 $`MaxRingDiff`$ 后，仅可能使用某些 *span* 因子，因为生成的极坐标样本数必须为整数：

$`\frac{2 \times MaxRingDiff + 1}{span}`$

> 中文：$`\frac{2 \times MaxRingDiff + 1}{span}`$

In addition to the polar mashing, the number of azimuthal samples can also be reduced from $`N_{azi} = N_{cryst} / 2`$ to $`N_{azi} / m`$ where m is the mashing factor. The mashing factor can be set using:

> 中文：除了极坐标混合之外，方位角样本的数量也可以从 $`N_{azi} = N_{cryst} / 2`$ 减少到 $`N_{azi} / m`$，其中 m 是混合因子。糖化系数可以使用以下方式设置：

    /gate/output/ecat7/mashing 2

The default mashing value is 1.

> 中文：默认混搭值为 1。

<a id="sinogram-file-正弦图文件"></a>
### Sinogram file

**中文：正弦图文件**

At the end of each run, a new 3D sinogram is written with an incremental frame indexing. For example, with the following configuration, 5 frames of 60 seconds each will be generated:

> 中文：每次运行结束时，都会使用增量帧索引写入新的 3D 正弦图。例如，使用以下配置，将生成 5 个帧，每个帧 60 秒：

    /gate/application/setTimeSlice   60 s
    /gate/application/setTimeStart    0 s
    /gate/appication/setTimeStop    300 s

The *ECAT* code of the scanner model is specified by:

> 中文：扫描仪型号的 *ECAT* 代码由以下方式指定：

    /gate/output/ecat7/system 962

This information can be needed by some **ecat7** based reconstruction routines.

> 中文：一些基于 **ecat7** 的重建例程可能需要此信息。

It should be noted that not all fields of the main-header or sub-header are filled. In particular, the *coincidence_sampling_mode* field of the main-header is always set to *Prompts and Delayed* (1), regardless of the value of the /gate/output/sinogram/TruesOnly tag.

> 中文：应当注意的是，并非主标头或子标头的所有字段都被填充。特别是，无论 /gate/output/sinogram/TruesOnly 标签的值如何，主标头的 *coincidence_sampling_mode* 字段始终设置为 *Prompts and Delayed* (1)。

For the scan sub-header, the value of the *prompts* field is correctly filled and the value of the *delayed* field is set to the actual number of random coincidences, and not to the number of delayed coincidences (not simulated).

> 中文：对于扫描子标头，*prompts* 字段的值已正确填写，*delayed* 字段的值设置为实际随机重合数，而不是延迟重合数（未模拟）。

The radial bin size in the scan sub-header is set to half the value of the crystal transverse sampling and does not take into account the arc and depth-of-interaction (DOI) effects. After arc correction, the radial bin size should be slightly increased to account for the DOI effect. Note that this correction is included in the reconstruction software provided with the *ECAT* scanners.

> 中文：扫描子标题中的径向箱大小设置为晶体横向采样值的一半，并且不考虑弧度和相互作用深度（DOI）效应。弧度校正后，径向箱尺寸应稍微增加以考虑DOI效应。请注意，此校正包含在 *ECAT* 扫描仪随附的重建软件中。

![Figure 8: Arceffect](../figures/Arceffect.jpg)

*Increase of the radial bin size due to the DOI effect.*

> 中文：*由于 DOI 效应，径向箱尺寸增加。*

<a id="lmf-output-lmf输出"></a>
## LMF output

**中文：LMF输出**

The Crystal Clear Collaboration has developed a List Mode Format (LMF) to store the data of ClearPET prototypes. Monte Carlo data generated by GATE can also be stored under the same format using the class **GateToLMF**. This format is only available for the cylindricalPET system (see `defining_a_system-label`) and GATE can only store *single* events.

> 中文：Crystal Clear Collaboration 开发了一种列表模式格式 (LMF) 来存储ClearPET原型的数据。由GATE生成的蒙特卡罗数据也可以使用类**GateToLMF**以相同的格式存储。此格式仅适用于圆柱形 PET 系统（请参阅`defining_a_system-label`），并且GATE只能存储*单个*事件。

Several tools enabling the reading of this format and the processing of events are implemented in the LMF library. As an example, coincidences can be created from GATE *single* events. It is also possible to apply different dead-times, and even to generate sinograms in the Interfile format as used by the STIR library, which implements several image reconstruction algorithms.

> 中文：LMF 库中实现了多种能够读取此格式和处理事件的工具。例如，可以从GATE*单个*事件中创建巧合。还可以应用不同的死区时间，甚至可以生成 STIR 库所使用的 Interfile 格式的正弦图，该库实现了多种图像重建算法。

The LMF library and its documentation are available on the OpenGate web site.

> 中文：LMF 库及其文档可在OpenGate 网站上获取。

| Information                    | Size (bytes/single) | Real machines | GATE |
|--------------------------------|---------------------|---------------|------|
| Time                           | 8                   | YES           | YES  |
| Energy                         | 1                   | YES           | YES  |
| detector ID                    | 2                   | YES           | YES  |
| PET's axial position           | 2                   | YES           | YES  |
| PET's angular position         | 2                   | YES           | YES  |
| run ID                         | 4                   | NO            | YES  |
| event ID                       | 4                   | NO            | YES  |
| source ID                      | 2                   | NO            | YES  |
| source XYZ Position            | 6                   | NO            | YES  |
| global XYZ Position            | 6                   | NO            | YES  |
| number of Compton in phantomSD | 1                   | NO            | YES  |
| number of Compton in crystalSD | 1                   | NO            | YES  |

中文：
| 信息 | 大小（字节/单个） | 真机 | GATE |
|--------------------------------|---------------------|---------------|------|
| 时间 | 8 | YES | YES |
| 活力 | 1 | YES | YES |
| 探测器ID | 2 | YES | YES |
| PET的轴向位置 | 2 | YES | YES |
| PET的角位置 | 2 | YES | YES |
| 运行ID | 4 | NO | YES |
| 事件ID | 4 | NO | YES |
| sourceID | 2 | NO | YES |
| sourceXYZ位置 | 6 | NO | YES |
| 全球XYZ位置 | 6 | NO | YES |
| phantomSD 中的康普顿数 | 1 | NO | YES |
| crystalSD 中的康普顿数 | 1 | NO | YES |

Size of information to be stored in LMF.

> 中文：LMF 中要存储的信息大小。

LMF data are composed of two files with the same base-name, but different extensions :

> 中文：LMF数据由两个具有相同基本名称但扩展名不同的文件组成：

- An ASCII file with a .cch extension contains general information about the scan and about the scanner, like the scan duration, the sizes of the detectors, or the angular rotation speed.
- A binary file with a .ccs extension contains headers, which set the topology of the scanner, followed by fixed size records.

中文：
- 扩展名为 .cch 的 ASCII 文件包含有关扫描和扫描仪的一般信息，例如扫描持续时间、探测器的大小或角旋转速度。
- 扩展名为 .ccs 的二进制文件包含标头，用于设置扫描仪的拓扑，后跟固定大小的记录。

The user can generate these two output files automatically by using the macro scripting. All pieces of information are optional, except time, which makes the ClearPET LMF quite versatile. `size_tab` lists all options and memory requirements that can be stored in the **LMF event record** when using the cylindricalPET system:

> 中文：用户可以使用宏脚本自动生成这两个输出文件。除时间外，所有信息都是可选的，这使得 ClearPET LMF 非常通用。 `size_tab`列出了使用圆柱形PET系统时可存储在**LMF事件记录**中的所有选项和内存要求：

    /gate/output/lmf/enable    ( or /gate/output/lmf/disable  to disable LMF output (but it is disable by default)
    /gate/output/lmf/setFileName           myLMFFile   <=== to set the LMF files name. Here the output files will be myLMFFile.ccs and myLMFFile.cch
    /gate/output/lmf/setDetectorIDBool        1        <=== to store (1) or to not store (0) the detector ID
    /gate/output/lmf/setEnergyBool            1        <=== to store (1) or to not store (0) the energy
    /gate/output/lmf/setGantryAxialPosBool    0        <=== to store (1) or to not store (0) the axial position
    /gate/output/lmf/setGantryAngularPosBool  0        <=== to store (1) or to not store (0) the angular position
    /gate/output/lmf/setSourcePosBool         0        <===The following lines must always be included, with option set to 0
    /gate/output/lmf/setNeighbourBool         0
    /gate/output/lmf/setNeighbourhoodOrder    0
    /gate/output/lmf/setCoincidenceBool       0
    /gate/output/lmf/setGateDigiBool          1        <===all information that is not available in real acquisitions is stored in a GateDigi record
    /gate/output/lmf/setComptonBool           1        <===to store (1) or to not store (0) the number of Compton scattering that occured in a phantomSD
    /gate/output/lmf/setComptonDetectorBool   1        <===to store (1) or to not store (0) the number of Compton scattering that occured in a crystalSD
    /gate/output/lmf/setSourceIDBool          0        <=== to store (1) or to not store (0) the source ID
    /gate/output/lmf/setSourceXYZPosBool      0        <=== to store (1) or to not store (0) the source XYZ position
    /gate/output/lmf/setGlobalXYZPosBool      0        <=== to store (1) or to not store (0) the real XYZ position
    /gate/output/lmf/setEventIDBool           1        <=== to store (1) or to not store (0) the event ID
    /gate/output/lmf/setRunIDBool             1        <=== to store (1) or to not store (0) the run ID

<a id="limitations-局限性"></a>
### Limitations

**中文：局限性**

The LMF format was originally designed for the development of small animal PET scanners for which the number of crystals is smaller than for clinical PET scanners. Consequently, the user should carefully read the LMF specifications and make sure that this format allows him to model his scanner design. In particular, the maximum number of sub-volumes in a volume (e.g. the maximum number of sub-modules in a module) is set by the number of bits used to encode the sub-volume ID. The final ID encoding the position of an event has to be stored on 16, 32, or 64 bits only.

> 中文：LMF格式最初设计用于开发小动物PET扫描仪，其晶体数量小于临床PET扫描仪。因此，用户应仔细阅读LMF规范，并确保该格式允许他对其扫描仪设计进行建模。特别地，volume中子volumes的最大数量（e.g.模块中子模块的最大数量）由用于编码子volumeID的位数来设置。编码事件位置的最终ID只能存储在16、32或64位上。

<a id="image-ct-output-图像ct输出"></a>
## Image CT output

**中文：图像CT输出**

The *imageCT* output is a binary matrix of float numbers that stores the number of Singles per pixel and is produced for each time slice:

> 中文：*imageCT* 输出是一个浮点数的二进制矩阵，它存储每个像素的 Singles 数量，并为每个时间片生成：

    /gate/output/imageCT/enable
    /gate/output/imageCT/setFileName     test

The output file name is "test_xxx.dat", where xxx is the corresponding time slice number.

> 中文：输出文件名为“test_xxx.dat”，其中xxx是相应的时间片编号。

In the case of the fast simulation mode, the number of pixels is set by:

> 中文：在快速simulation模式的情况下，像素数设置为：

    /gate/output/imageCT/numPixelX   80
    /gate/output/imageCT/numPixelY   80

In the case of VRT simulation mode (see `ctscanner-label`), the VRT K factor is set by:

> 中文：在 VRT simulation 模式的情况下（参见`ctscanner-label`），VRT K 因子通过以下方式设置：

    /gate/output/imageCT/vrtFactor   10

Finally the random seed can be defined using:

> 中文：最后，可以使用以下方式定义随机种子：

    /gate/output/imageCT/setStartSeed   676567

<a id="new-unified-tree-output-root-numpy-and-more-新的统一树输出-root-numpy-等"></a>
## New unified Tree output (ROOT, numpy and more)

**中文：新的统一树输出（ROOT、numpy 等）**

<a id="introduction-介绍-4"></a>
### Introduction

**中文：介绍**

The GateToTree class in GATE enables a new unified way for saving Hits, Singles and Coincidences. This new system can be used alongside with current ROOT output system

> 中文：GATE 中的GateToTree 类提供了一种新的统一方式来保存命中数、单打数和巧合数。该新系统可与当前的ROOT输出系统一起使用

This class can be used this way, for example if you want to save hits and Singles:

> 中文：这个类可以这样使用，例如如果你想保存点击和单打：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable
    /gate/output/tree/addCollection Singles

Theses commands will create two new files:

> 中文：这些命令将创建两个新文件：

    /tmp/p.hits.npy
    /tmp/p.Singles.npy

where data are saved (hits in /tmp/p.hits.npy and Singles /tmp/p.Singles.npy )

> 中文：保存数据的位置（/tmp/p.hits.npy 中的点击和单曲 /tmp/p.Singles.npy）

Because of the extension ".npy", file is a numpy compatible arrat and ca be used directly in python with something like:

> 中文：由于扩展名“.npy”，文件是一个 numpy 兼容的文件，可以直接在 python 中使用，如下所示：

    import numpy
    hits = numpy.open("/tmp/p.hits.npy")

'hits' is a [Numpy structured array](https://docs.scipy.org/doc/numpy/user/basics.rec.html)

> 中文：'hits' 是一个 [Numpy 结构化数组](https://docs.scipy.org/doc/numpy/user/basics.rec.html)

We can add easely add ROOT output:

> 中文：我们可以轻松添加 ROOT 输出：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/addFileName /tmp/p.root
    /gate/output/tree/hits/enable
    /gate/output/tree/addCollection Singles

Important to notice : in order to have same behavior between ROOT, numpy and ascci output, GateToTree do not save several arrays in same file but will create:

> 中文：需要注意的重要事项：为了在 ROOT、numpy 和 ascci 输出之间具有相同的行为，GateToTree 不会在同一文件中保存多个数组，而是会创建：

    /tmp/p.hits.root
    /tmp/p.Singles.root

In GateToTree, one can disable branch to limit size output (instead of mask):

> 中文：在GateToTree中，可以禁用分支来限制输出大小（而不是掩码）：

    /gate/output/tree/hits/enable
    /gate/output/tree/hits/branches/trackLocalTime/disable

for volumeID\[0\], volumeID\[1\], ...:

> 中文：对于VolumeID\[0\]、VolumeID\[1\]、...：

    /gate/output/tree/hits/branches/volumeIDs/disable

Also implemented for Singles:

> 中文：还针对单身人士实施：

    /gate/output/tree/addCollection Singles
    /gate/output/tree/Singles/branches/comptVolName/disable

and Coincidences:

> 中文：和巧合：

    /gate/output/tree/addCollection Coincidences
    /gate/output/tree/Coincidences/branches/eventID/disable

<a id="implemented-output-format-实现的输出格式"></a>
### Implemented output format

**中文：实现的输出格式**

We take here example of an user which want to save Hits to a file. Output will on a file named "/tmp/p.hits.X" where X depends of the provided extension.

> 中文：我们在这里举一个用户想要将点击次数保存到文件的示例。输出将在名为“/tmp/p.hits.X”的文件上，其中 X 取决于提供的扩展名。

numpy-like format:

> 中文：类似 numpy 的格式：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy #saved to /tmp/p.hits.npy
    /gate/output/tree/hits/enable

ROOT format:

> 中文：ROOT 格式：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.root  #saved to /tmp/p.hits.root
    /gate/output/tree/hits/enable

ASCII format:

> 中文：ASCII 格式：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.txt #saved to /tmp/p.hits.txt
    /gate/output/tree/hits/enable

Binary format is not (yet implemented)

> 中文：二进制格式尚未（尚未实现）

<a id="choice-of-collection-output-format-选择集合输出格式"></a>
### Choice of Collection output format

**中文：选择集合输出格式**

If you want to save only Hits:

> 中文：如果您只想保存点击次数：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable

If you want to save Hits AND Singles:

> 中文：如果您想保存点击次数AND单曲：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable               #saved to /tmp/p.hits.npy
    /gate/output/tree/addCollection Singles     #saved to /tmp/p.Singles.npy

If you want to save Hits AND Singles AND Coincidences:

> 中文：如果您想保存点击次数 AND 单打 AND 巧合：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable                   #saved to /tmp/p.hits.npy
    /gate/output/tree/addCollection Singles         #saved to /tmp/p.Singles.npy
    /gate/output/tree/addCollection Coincidences    #saved to /tmp/p.Coincidences.npy

If you want to save only Singles:

> 中文：如果您只想保存单身人士：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/addCollection Singles     #saved to /tmp/p.Singles.npy

<a id="selection-of-the-variables-to-save-选择要保存的变量"></a>
### Selection of the variables to save

**中文：选择要保存的变量**

In GateToTree, there is a mechanism similar to mask for acscii and binary output in order to select variables to save. However, contrary to mask, the new mechanism is avalaible for Hits, Singles and Coincidences.

> 中文：在GateToTree中，有一个类似于 ASCII 和二进制输出的掩码的机制，以便选择要保存的变量。然而，与掩码相反，新机制适用于命中、单打和巧合。

For example, for disabling 'trackLocalTime' in hits :

> 中文：例如，要禁用 hit 中的“trackLocalTime”：

    /gate/output/tree/hits/enable
    /gate/output/tree/hits/branches/trackLocalTime/disable

Like for mask, the VolumeID variables are enabled/disabled together, as a group:

> 中文：与掩码一样，VolumeID 变量作为一个组一起启用/禁用：

    /gate/output/tree/hits/branches/volumeIDs/disable

Also, for disabling 'comptVolName' in Singles:

> 中文：另外，要在单打中禁用“comptVolName”：

    /gate/output/tree/addCollection Singles
    /gate/output/tree/Singles/branches/comptVolName/disable

In hits, variables that can be disabled are:

> 中文：在点击中，可以禁用的变量有：

    PDGEncoding,
    trackID,parentID,
    trackLocalTime,
    time,
    runID,eventID,
    sourceID,
    primaryID,
    posX,posY,posZ,
    localPosX,localPosY,localPosZ,
    momDirX,momDirY,momDirZ,
    edep,
    stepLength,trackLength,
    rotationAngle,
    axialPos,
    processName,
    comptVolName,RayleighVolName,
    volumeID # for disabling volumeID[0],volumeID[1],volumeID[2],volumeID[3],volumeID[4],volumeID[5],volumeID[6],volumeID[7],volumeID[8],volumeID[9],
    sourcePosX,sourcePosY,sourcePosZ,
    nPhantomCompton,nCrystalCompton,
    nPhantomRayleigh,nCrystalRayleigh,
    gantryID,rsectorID,moduleID,submoduleID,crystalID,layerID,photonID, #/!\ depend on the system type
    gammaType,decayType,sourceType # for Extended source

In Singles, variables that can be disabled are:

> 中文：在单打中，可以禁用的变量有：

    runID,eventID,
    sourceID,
    sourcePosX,sourcePosY,sourcePosZ,
    globalPosX,globalPosY,globalPosZ,
    gantryID,rsectorID,moduleID,submoduleID,crystalID,layerID, #/!\ depend on the system type
    time,
    energy,
    comptonPhantom,comptonCrystal,RayleighPhantom,RayleighCrystal,comptVolName,RayleighVolName,
    rotationAngle,axialPos

In Coincidences, variables that can be disabled are:

> 中文：在巧合中，可以禁用的变量有：

    runID,
    eventID1,eventID2,
    sourceID1,sourceID2,
    sourcePosX1,sourcePosX2,sourcePosY1,sourcePosY2,sourcePosZ1,sourcePosZ2,
    rotationAngle,
    axialPos,
    globalPosX1,globalPosX2,globalPosY1,globalPosY2,globalPosZ1,globalPosZ2,
    time1,time2,
    energy1,energy2,
    comptVolName1,comptVolName2,
    RayleighVolName1,RayleighVolName2,
    comptonPhantom1,comptonPhantom2,
    comptonCrystal1,comptonCrystal2,
    RayleighPhantom1,RayleighPhantom2,
    RayleighCrystal1,RayleighCrystal2,
    gantryID1,rsectorID1,moduleID1,submoduleID1,crystalID1,layerID1, #/!\ depend on the system type
    gantryID2,rsectorID2,moduleID2,submoduleID2,crystalID2,layerID2, #/!\ depend on the system type
    sinogramTheta,
    sinogramS

<a id="multiple-processor-chains-多个处理器链"></a>
### Multiple processor chains

**中文：多个处理器链**

To deal with multiple processor chains as explained here (see `digitizer_multiple_processor_chains-label`) data cas be saved with:

> 中文：要按此处所述处理多个处理器链（请参阅`digitizer_multiple_processor_chains-label`），数据可以保存为：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/addCollection Singles #optionnal
    /gate/output/tree/addCollection LESingles   #saved to /tmp/p.LESingles.npy
    /gate/output/tree/addCollection HESingles   #saved to /tmp/p.HESingles.npy

and for disabling variable output:

> 中文：以及禁用变量输出：

    /gate/output/tree/LESingles/branches/comptVolName/disable

<a id="multi-system-detectors-多系统探测器"></a>
### Multi-system detectors

**中文：多系统探测器**

When "Multi-system detectors" feature is used (see `multi-system-detector-label`), a new variable appears in Hits, Singles and Coincidences : \*systemID". The systemID correspond to the number order of apparation in system definition. For example:

> 中文：当使用“多系统探测器”功能时（参见`multi-system-detector-label`），命中、单数和巧合中会出现一个新变量：\*systemID”。systemID 对应于系统定义中幻影出现的编号顺序。例如：

    /gate/world/daughters/name scanner_lead
    /gate/world/daughters/systemType scanner

    /gate/world/daughters/name scanner_water
    /gate/world/daughters/systemType cylindricalPET

Hits which belong to scanner_lead will have systemID equals to 0 and scanner_water to 1.

> 中文：属于 scanner_lead 的命中的 systemID 等于 0，scanner_water 等于 1。

Concerning componentsID, variables names become "SYSTEMNAME/COMPONENTNAME", for example, here we will have new variables:

> 中文：对于componentsID，变量名称变为“SYSTEMNAME/COMPONENTNAME”，例如，这里我们将有新变量：

    scanner_lead/level1ID, scanner_lead/level2ID, scanner_lead/level3ID, scanner_lead/level4ID, scanner_lead/level5ID
    scanner_water/gantryID, scanner_water/rsectorID, scanner_water/moduleID, scanner_water/submoduleID, scanner_water/crystalID, scanner_water/layerID

<a id="additional-output-summary-附加输出摘要"></a>
### Additional output summary

**中文：附加输出摘要**

The following output, named "summary", will write a txt file at the end of the simulation which indicates the numbers of Hits, Singles, Coincidences.:

> 中文：以下输出名为“summary”，将在 simulation 的末尾写入一个 txt 文件，其中指示命中数、单打数、巧合数：

    /gate/output/summary/enable
    /gate/output/summary/setFileName output/digit_summary.txt
    /gate/output/summary/addCollection Singles
    /gate/output/summary/addCollection Coincidences

Usually, the 'hits' and 'singles' output lead to very large files, often only needed for debug purpose. We recommend to disable the output of 'hits' and 'Singles' and only keep the 'Coincidences' output. The Summary output can still be used to get the total numbers.

> 中文：通常，“hits”和“singles”输出会生成非常大的文件，通常仅用于调试目的。我们建议禁用“hits”和“Singles”的输出，仅保留“Coincidences”输出。摘要输出仍可用于获取总数。

Numpy or Root outputs: what to choose? You will remark that npy outputs are bigger than ROOT ones. You can therefore decide to zip your npy output in order to load it with Python as suggested after: data = np.load('myfile.zip') tab_1 = data\['tab_1.npy'\] tab_2 = data\['tab_2.npy'\]

> 中文：Numpy 或 Root 输出：选择什么？您会注意到 npy 输出大于 ROOT 输出。因此，您可以决定压缩 npy 输出，以便按照以下建议使用 Python 加载它： data = np.load('myfile.zip') tab_1 = data\['tab_1.npy'\] tab_2 = data\['tab_2.npy'\]

Or, you can decide to keep the ROOT files and analyse them using Python and the associated pandas and uproot libraries:

> 中文：或者，您可以决定保留 ROOT 文件并使用 Python 以及相关的 pandas 和 uproot 库来分析它们：

To load a ROOT tree file, read the Hits and/or Singles trees and recover some leaf information:

> 中文：要加载 ROOT 树文件，请读取 Hits 和/或 Singles 树并恢复一些叶子信息：

import uproot import pandas as pd f=uproot.open("myfile.root") rawSingles = f\['Singles'\].pandas.df().to_records() rawHits = f\['Hits'\].pandas.df().to_records() posx = rawSingles\['globalPosX'\] posy = rawSingles\['globalPosY'\] posz = rawSingles\['globalPosZ'\]

> 中文：import uproot import pandas as pd f=uproot.open("myfile.root") rawSingles = f\['Singles'\].pandas.df().to_records() rawHits = f\['Hits'\].pandas.df().to_records() posx = rawSingles\['globalPosX'\] posy = rawSingles\['globalPosY'\] posz = rawSingles\['globalPosZ'\]

To load a ROOT histogram and plot it with Python, you can do:

> 中文：要加载 ROOT 直方图并使用 Python 绘制它，您可以执行以下操作：

import uproot import matplotlib.pyplot as plt f=uproot.open("myfile.root") f.allclasses() h1=f\["histo;1"\] plt.plot(line.get_xdata(),line.get_ydata())

> 中文：import uproot import matplotlib.pyplot as plt f=uproot.open("myfile.root") f.allclasses() h1=f\["histo;1"\] plt.plot(line.get_xdata(),line.get_ydata())

<!-- Source: generating_and_tracking_optical_photons.rst -->

<a id="generating-and-tracking-optical-photons-生成和跟踪光学光子"></a>
# Generating and tracking optical photons

**中文：生成和跟踪光学光子**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="important-note-for-geant4-10-7-and-newer-geant4-10-7-及更新版本的重要说明"></a>
## Important note for Geant4 10.7 and newer

**中文：Geant4 10.7 及更新版本的重要说明**

If you compile GATE with Geant4 10.7 or newer, PDG code for optical photon has changed [from 0 (zéro) to -22](https://geant4.kek.jp/lxr/diff/particles/bosons/src/G4OpticalPhoton.cc?v=10.6.p3;diffval=10.7;diffvar=v) .

> 中文：如果您使用 Geant4 10.7 或更高版本编译 GATE，则光学光子的 PDG 代码已更改 [从 0（零）到 -22](https://geant4.kek.jp/lxr/diff/particles/bosons/src/G4OpticalPhoton.cc?v=10.6.p3;diffval=10.7;diffvar=v)。

<a id="introduction-介绍-5"></a>
## Introduction

**中文：介绍**

To use the optical photon capabilities of GATE, the **GATE_USE_OPTICAL** variable has to be set to **ON** in the configuration process using ccmake.

> 中文：要使用 GATE 的光学光子功能，必须在使用 ccmake 的配置过程中将 **GATE_USE_OPTICAL** 变量设置为 **ON**。

Before discussing how to use the optical photon tracking, it has to be mentioned that there are a few disadvantages in using optical transport. First, the simulation time will increase dramatically. For example, most scintillators used in PET generate in the order of 10,000 optical photons at 511 keV, which means that approximately 10,000 more particles have to be tracked for each annihilation photon that is detected. Although the tracking of optical photons is relatively fast, a simulation with optical photon tracking can easily be a factor thousand slower than one without. Finally, in order to perform optical simulations, many parameters are needed for the materials and surfaces, some of which may be difficult to determine.

> 中文：在讨论如何使用光学光子跟踪之前，必须提到使用光学传输有一些缺点。首先，simulation时间将急剧增加。例如，PET中使用的大多数闪烁体在511 keV处产生大约10,000个光学光子，这意味着对于检测到的每个湮灭光子，必须跟踪大约10,000个以上的粒子。尽管光学光子的跟踪速度相对较快，但带有光学光子跟踪的simulation很容易比不带有光学光子跟踪的§0002慢千倍。最后，为了进行光学模拟，材料和表面需要许多参数，其中一些参数可能难以确定。

<a id="enabling-optical-processes-in-gate-在gate中启用光学过程"></a>
## Enabling optical processes in GATE

**中文：在GATE中启用光学过程**

There are two ways to add optical processes in GATE :

> 中文：在GATE中添加光学处理有两种方法：

<a id="adding-manually-each-processes-手动添加每个进程"></a>
### Adding manually each processes

**中文：手动添加每个进程**

The de facto manner to add optical processes on GATE is to manually add each of wanted optical processes, like this:

> 中文：在GATE上添加光学处理的事实上的方式是手动添加每个想要的光学处理，如下所示：

    /gate/physics/addPhysicsList emlivermore #Standard physics
    /gate/physics/addProcess OpticalAbsorption
    /gate/physics/addProcess OpticalRayleigh
    /gate/physics/addProcess OpticalBoundary
    /gate/physics/addProcess OpticalMie
    /gate/physics/addProcess OpticalWLS
    /gate/physics/addProcess Scintillation
    /gate/physics/addProcess Cerenkov

This manner is used in the rest of the documentation.

> 中文：文档的其余部分都使用这种方式。

<a id="the-g4opticalphysics-physics-list-from-geant4-来自geant4的g4opticalphysics物理列表"></a>
### The `G4OpticalPhysics` physics list from geant4:

**中文：来自geant4的`G4OpticalPhysics`物理列表：**

Or you can use the <span class="title-ref">predefined list </span><span class="title-ref">G4OpticalPhysics</span><span class="title-ref"> \`list \<https://gitlab.cern.ch/geant4/geant4/-/blob/e2d2f9810a9c69a246ddee17ae224bf9d5ac3453/source/physics_lists/builders/include/G4OpticalPhysics.hh\></span>\_ of Geant4:

> 中文：或者您可以使用 <span class="title-ref">predefined list </span><span class="title-ref">G4OpticalPhysics</span><span class="title-ref"> \`list \<https://gitlab.cern.ch/geant4/geant4/-/blob/e2d2f9810a9c69a246ddee17ae224bf9d5ac3453/source/physics_lists/builders/include/G4OpticalPhysics.hh\></span>\_ Geant4：

    /gate/physics/addPhysicsList emlivermore
    /gate/physics/addPhysicsList optical

This will add all optical processes define in G4OpticalPhysics.

> 中文：这将添加G4OpticalPhysics中定义的所有光学过程。

Be careful, GATE also redefined some processes to make them more easy to use or to keep. For example the G4Scintillation process is nore more appliable for gamma in Geant4 10.6, so one have to use GateScintillation version, which is of course not used with the G4OpticalPhysics. To circumvent this, the G4Scintillation can be replaced:

> 中文：请注意，GATE还重新定义了一些流程，使它们更易于使用或维护。例如，G4Scintillation过程不再适用于Geant410.6中的伽马，因此必须使用GateScintillation版本，当然它不与G4OpticalPhysics一起使用。为了避免这种情况，可以替换G4Scintillation：

    /gate/physics/addPhysicsList emlivermore
    /gate/physics/addPhysicsList optical
    /gate/physics/addProcess  Scintillation

<a id="optical-photon-generation-光学光子产生"></a>
## Optical Photon Generation

**中文：光学光子产生**

Example:

> 中文：例子：

    /gate/source/addSource                           Mysource gps
    /gate/source/Mysource/gps/particle               opticalphoton
    /gate/source/Mysource/gps/energytype             Mono
    /gate/source/Mysource/gps/angtype                iso

An optical photon with a wave length of 530nm corresponds to an optical photon of energy=2.34eV \[approximation: 1240/E(eV) = wavelength (nm)\]:

> 中文：波长为530nm的光学光子对应能量=2.34eV的光学光子\[近似值：1240/E(eV)=波长(nm)\]：

    /gate/source/Mysource/gps/monoenergy             2.34 eV

An optical photon which is not assigned a polarization at production may not be Rayleigh scattered:

> 中文：在生产时未分配偏振的光学光子可能不会发生瑞利散射：

    /gate/source/Mysource/gps/polarization           1 0 0

<a id="optical-system-光学系统"></a>
## Optical System

**中文：光学系统**

The GATE **OpticalSystem** is appropriate to model Optical Imaging systems. This system is defined in the following section `opticalsystem-label`.

> 中文：GATE **OpticalSystem** 适用于光学成像系统建模。该系统在以下第 `opticalsystem-label` 节中定义。

<a id="defining-material-properties-定义材料属性"></a>
## Defining material properties

**中文：定义材料属性**

The optical properties of materials are stored in a material property table. In this table each of the properties of a material is identified by a name. There are two kinds of properties. The first are constant properties, these contain only one value. The second are property vectors, these contain properties that depend on the energy of the optical photon. Such a vector is a list of energy-value pairs.

> 中文：材料的光学特性存储在材料特性表中。在此表中，材料的每个属性均由名称标识。有两种属性。第一个是常量属性，它们仅包含一个值。第二个是属性向量，它们包含取决于光学光子能量的属性。这样的向量是能量值对的列表。

The property tables for the materials used in a simulation are to be stored in a file separate from the material database. This makes it easier to change the properties without having to change the material database. This file should be named **Materials.xml**. When Gate reads in a material from the materials database, it also checks if the *Materials.xml* file contains a property table for this material. If so, this table is read in and coupled to the material.

> 中文：simulation中使用的材料的属性表将存储在与材料数据库分开的文件中。这使得更改属性变得更加容易，而无需更改材料数据库。该文件应命名为**Materials.xml**。当 Gate 从材料数据库中读取材料时，它还会检查 *Materials.xml* 文件是否包含该材料的属性表。如果是这样，则读入该表并将其与材料结合起来。

<a id="scintillation-闪烁"></a>
### Scintillation

**中文：闪烁**

A scintillator is characterized by its photon emission spectrum. The scintillation follows an exponential decay with up to three time constants. The relative strength of the components as a fraction of the total scintillation yield is given by **SCINTILLATIONYIELD1**, **SCINTILLATIONYIELD2** and **SCINTILLATIONYIELD3**. The emission spectra of the decays are given by the property vectors **SCINTILLATIONCOMPONENT1**, **SCINTILLATIONCOMPONENT2** and **SCINTILLATIONCOMPONENT3** and the time constants **SCINTILLATIONTIMECONSTANT1**, **SCINTILLATIONTIMECONSTANT2** and **SCINTILLATIONTIMECONSTANT3**. These vectors specify the probability that a photon with the given energy is emitted. The sum of each of the vectors should therefore be one.

> 中文：闪烁体的特征在于其光子发射光谱。闪烁遵循最多三个时间常数的指数衰减。各组分相对强度占总闪烁产额的比例由 **SCINTILLATIONYIELD1**、**SCINTILLATIONYIELD2** 和 **SCINTILLATIONYIELD3** 给出。衰变的发射光谱由属性向量**SCINTILLATIONCOMPONENT1**、**SCINTILLATIONCOMPONENT2**和**SCINTILLATIONCOMPONENT3**以及时间常数**SCINTILLATIONTIMECONSTANT1**、**SCINTILLATIONTIMECONSTANT2**和**SCINTILLATIONTIMECONSTANT3**给出。这些向量指定发射具有给定能量的光子的概率。因此，每个向量的总和应该为 1。

In order to have scintillation in a material, the first parameter that has to be specified is the **SCINTILLATIONYIELD** (1/Mev, 1/keV), which gives the number of photons that is emitted per amount of energy absorbed, or, more precisely, it gives the *expectation* value of this number, since the real number of emitted photons follows a normal distribution. The variance of this normal distribution is **RESOLUTION-SCALE** times this expectation value. Thus, for example, when a gamma photon deposits $`E`$ amount of energy in the scintillator, $`N`$ optical photons are emitted with an expectation value of $`\mu_N`$ = *E* . SCINTILLATIONYIELD

> 中文：为了在材料中产生闪烁，必须指定的第一个参数是 **SCINTILLATIONYIELD** (1/Mev, 1/keV)，它给出了每吸收能量所发射的光子数量，或者更准确地说，它给出了该数字的*期望*值，因为发射光子的实际数量遵循正态分布。此正态分布的方差是 **RESOLUTION-SCALE** 乘以此期望值。因此，例如，当伽马光子在闪烁体中沉积 $`E`$ 能量时，会发射 $`N`$ 光学光子，其期望值为 $`\mu_N`$ = *E*。 SCINTILLATIONYIELD

and a standard deviation of $`\sigma_N = RESOLUTIONSCALE \cdot\sqrt{E\cdot SCINTILLATIONYIELD}`$

> 中文：标准差为 $`\sigma_N = RESOLUTIONSCALE \cdot\sqrt{E\cdot SCINTILLATIONYIELD}`$

The parameters *RESOLUTIONSCALE* can be calculated from the energy resolution of the scintillator. The energy resolutions specified in the literature may contain contributions of electronic noise. The energy resolution needed to calculate the *RESOLUTIONSCALE* should be the intrinsic energy resolution of the scintillator.

> 中文：参数*RESOLUTIONSCALE*可以根据闪烁体的能量分辨率计算出来。文献中指定的能量分辨率可能包含电子噪声的贡献。计算 *RESOLUTIONSCALE* 所需的能量分辨率应该是闪烁体的固有能量分辨率。

$`RESOLUTIONSCALE = \frac{R}{2.35}\cdot\sqrt{E\cdot SCINTILLATIONYIELD}`$

> 中文：$`RESOLUTIONSCALE = \frac{R}{2.35}\cdot\sqrt{E\cdot SCINTILLATIONYIELD}`$

where $`R`$ is the energy resolution (FWHM - Full width at half maximum ) at energy $`E`$:

> 中文：其中 $`R`$ 是能量 $`E`$ 处的能量分辨率（FWHM - 半峰全宽）：

    <material name="LSO">
      <propertiestable>
        <property name="SCINTILLATIONYIELD" value="26000" unit="1/MeV"/>
        <property name="RESOLUTIONSCALE" value="4.41"/>
        <property name="SCINTILLATIONTIMECONSTANT1" value="40" unit="ns"/>
        <property name="SCINTILLATIONYIELD1" value="1"/>
        <propertyvector name="SCINTILLATIONCOMPONENT1" energyunit="eV">
          <ve energy="2.95167" value="1"/>
        </propertyvector>
        <propertyvector name="ABSLENGTH" unit="m" energyunit="eV">
          <ve energy="1.84" value="50"/>
          <ve energy="4.08" value="50"/>
        </propertyvector>
        <propertyvector name="RINDEX" energyunit="eV">
          <ve energy="1.84" value="1.82"/>
          <ve energy="4.08" value="1.82"/>
        </propertyvector>
      </propertiestable>
    </material>

Cerenkov photons \~\~\~\~\~\~\~\~\~~

> 中文：切伦科夫光子 \~\~\~\~\~\~\~\~\~~

The radiation of Cerenkov light occurs when a charged particle moves through a dispersive medium faster than the group velocity of light in that medium. Photons are emitted on the surface of a cone, whose opening angle with respect to the particle’s instantaneous direction decreases as the particle slows down. To generate Cerenkov optical photons in a material, refractive index must be specified using the material property name RINDEX. The user may limit the step size by specifying a maximum (average) number of Cerenkov photons created during the step, using the setMaxPhotons command. The actual number generated will necessarily be different due to the Poissonian nature of the production. In the present implementation, the production density of photons is distributed evenly along the particle’s track segment, even if the particle has slowed significantly during the step. The step can also be limited with the setMaxBetaChange command, where the argument is the allowed change in percent.

> 中文：当带电粒子穿过色散介质的速度快于该介质中光的群速度时，就会发生切伦科夫光的辐射。光子在圆锥体表面发射，圆锥体相对于粒子瞬时方向的张角随着粒子减速而减小。要在材料中生成切伦科夫光学光子，必须使用材料属性名称RINDEX指定折射率。用户可以使用 setMaxPhotons 命令指定在步骤期间创建的切伦科夫光子的最大（平均）数量来限制步骤大小。由于生产的泊松性质，实际生成的数字必然会有所不同。在当前的实现中，光子的产生密度沿粒子的轨迹段均匀分布，即使粒子在该步骤中明显减慢。还可以使用 setMaxBetaChange 命令限制该步长，其中参数是允许的百分比更改。

> **Warning about Cherenkov process:**

> **有关切伦科夫过程的警告：**

It has been shown in recent Gate releases that activating the Cherenkov using in the physics list /gate/physics/addPhysicsList empenelope (or others) /gate/physics/addProcess Cerenkov is not enough to add the Cerenkov process in a Volume one **needs** to define an appropriate physics cut in the volume of interest, for the particule type of interest /gate/physics/Electron/SetCutInRegion Volume 0.1 mm in order to generate Cherenkov photon.

> 中文：最近的 Gate 版本显示，在物理列表 /gate/physicals/addPhysicsList empenelope （或其他） /gate/physicals/addProcess Cerenkov 中使用激活 Cherenkov 不足以将 Cerenkov 过程添加到 Volume 中，**需要** 在感兴趣的 volume 中为感兴趣的粒子类型定义适当的物理切割/gate/physicals/Electron/SetCutInRegion Volume 0.1 mm 以产生切伦科夫光子。

<a id="absorption-吸收"></a>
### Absorption

**中文：吸收**

This process kills the particle. It requires the Material.xml properties filled by the user with the Absorption length *ABSLENGTH* (average distance traveled by a photon before being absorbed by the medium):

> 中文：这个过程杀死了粒子。它需要用户用吸收长度*ABSLENGTH*（光子在被介质吸收之前行进的平均距离）填充Material.xml属性：

    /gate/physics/addProcess OpticalAbsorption

<a id="mie-rayleigh-scattering-米氏-瑞利散射"></a>
### Mie/Rayleigh Scattering

**中文：米氏/瑞利散射**

Mie Scattering is an analytical solution of Maxwell’s equations for scattering of optical photons by spherical particles. It is significant only when the radius of the scattering object is of order of the wave length.The analytical expressions for Mie Scattering are very complicated. One common approximation (followed by Geant4) made is called **Henyey-Greenstein** (HG). For small size parameter (scattering particle diameter) regime the Mie theory reduces to the Rayleigh approximation:

> 中文：米氏散射是球形粒子散射光学光子的麦克斯韦方程组的解析解。仅当散射物体的半径为波length.The量级时，它才有意义。米氏散射的解析表达式非常复杂。一种常见的近似值（后跟 Geant4）称为 **Henyey-Greenstein** (HG)。对于小尺寸参数（散射颗粒直径）范围，米氏理论简化为瑞利近似：

    /gate/physics/addProcess OpticalRayleigh
    /gate/physics/addProcess OpticalMie

For Rayleigh or Mie scattering, we require the final momentum, initial polarization and final polarization to be in the same plane. Mie/Rayleigh processes require material properties to be filled by the user with Mie/Rayleigh scattering length data: **MIEHG/RAYLEIGH**, which is the average distance traveled by a photon before it is Mie/Rayleigh scattered in the medium. In the case of the Mie scattering, the user also needs to provide parameters of the HG approximation: **MIEHG_FORWARD** (forward anisotropy), **MIEHG_BACKWARD** (backward anisotropy), and **MIEHG_FORWARD_RATIO** (ratio between forward and backward angles). Geant4 code allows the forward and backward angles to be treated separately. If your material characteristics provides only one number for the **anisotropy** (= average cosine of the scattering angle), below is an example of how (part of) the Materials.xml file could look like:

> 中文：对于瑞利或米氏散射，我们要求最终动量、初始偏振和最终偏振位于同一平面。米氏/瑞利过程要求用户用米氏/瑞利散射长度数据填充材料属性：**MIEHG/RAYLEIGH**，这是光子在介质中被米氏/瑞利散射之前行进的平均距离。在米氏散射的情况下，用户还需要提供HG近似的参数：**MIEHG_FORWARD**（前向各向异性）、**MIEHG_BACKWARD**（后向各向异性）和**MIEHG_FORWARD_RATIO**（前向和后向角度之间的比率）。 Geant4代码允许分别处理前向和后向角度。如果您的材料特性仅提供一个**各向异性**（= 散射角的平均余弦）数字，则下面是 Materials.xml 文件（部分）的示例：

    <material name="Biomimic">
      <propertiestable>
       <propertyvector name="ABSLENGTH" unit="cm" energyunit="eV">
         <ve energy="1.97" value="0.926"/>
         <ve energy="2.34" value="0.847"/>
        </propertyvector>
        <propertyvector name="RINDEX" energyunit="eV">
          <ve energy="1.97" value="1.521"/>
          <ve energy="2.34" value="1.521"/>
        </propertyvector>
     <property name="MIEHG_FORWARD" value="0.62" />
        <property name="MIEHG_BACKWARD" value="0.62" />
        <property name="MIEHG_FORWARD_RATIO" value="1.0" />
        <propertyvector name="MIEHG" unit="cm" energyunit="eV">
          <ve energy="1.97" value="0.04"/>
          <ve energy="2.34" value="0.043"/>
        </propertyvector>
      </propertiestable>
    </material>

<a id="fluorescence-荧光"></a>
### Fluorescence

**中文：荧光**

Fluorescence is a 3 step process: The fluorophore is in an excited state after the absorption of an optical photon provided by an external source (laser, lamp). The life time of the excited state is of order of 1-10ns during which the fluorophore interacts with its environment and ends-up in a relaxed-excited state. The last step is the emission of a fluorescent photon which energy/wave length is smaller(larger) than the one of the excitation optical photon.

> 中文：荧光是一个 3 步过程：荧光团在吸收外部source（激光、灯）提供的光学光子后处于激发态。激发态的寿命约为 1-10ns，在此期间荧光团与其环境相互作用并最终处于松弛激发态。最后一步是发射能量/波长小于（大于）激发光学光子的荧光光子。

![Figure 1: OpticalFluorescence](../figures/OpticalFluorescence.gif)

*Optical Fluorescence*

> 中文：*光学荧光*

Geant4 simulates the **W** ave **L** ength **S** hifting (WLS) fibers that are used in High Energy Physics experiments. As an example, the CMS hadronic EndCap calorimeter is made of scintillator tiles with WLS fibers embedded. These fibers collect/absorb blue light produced in tiles and re-emit green light so that as much light reaches the PMTs. A new class in Gate has been implemented as a physics builder class that inherits from the G4OpWLS class. The following command line enables the optical photon fluorescence:

> 中文：Geant4 模拟高能物理实验中使用的 **W** ave **L** ength **S** 移位 (WLS) 纤维。例如，CMS强子EndCap量热计由嵌入WLS纤维的闪烁体瓦片制成。这些纤维收集/吸收瓷砖中产生的蓝光并重新发射绿光，以便尽可能多的光到达PMTs。 Gate 中的一个新类已被实现为继承自 G4OpWLS 类的物理构建器类。以下命令行启用光学光子荧光：

    /gate/physics/addProcess OpticalWLS

Gate user needs to provide four parameters/properties to define the fluorescent material: **RINDEX**, **WLSABSLENGTH**, **WLSCOMPONENT** and **WLSTIMECONSTANT**. The **WLSABSLENGTH** defines the fluorescence absorption length which is the average distance travelled by a photon before it is absorbed by the fluorophore. This distance could be very small but probably not set to 0 otherwise the photon will be absorbed immediately upon entering the fluorescent volume and fluorescent photon will appear only from the surface. The **WLSCOMPONENT** describes the emission spectrum of the fluorescent volume by giving the relative strength between different photon energies. Usually these numbers are taken from measurements (i.e. emission spectrum). The **WLSTIMECONSTANT** defines the time delay between the absorption and re-emission.

> 中文：门用户需要提供四个参数/属性来定义荧光材料：**RINDEX**、**WLSABSLENGTH**、**WLSCOMPONENT** 和 **WLSTIMECONSTANT**。 **WLSABSLENGTH** 定义荧光吸收长度，即光子被荧光团吸收之前行进的平均距离。该距离可能非常小，但可能不会设置为 0，否则光子在进入荧光volume后将立即被吸收，并且荧光光子将仅从表面出现。 **WLSCOMPONENT** 通过给出不同光子能量之间的相对强度来描述荧光volume的发射光谱。通常这些数字取自测量结果（i.e.发射光谱）。 **WLSTIMECONSTANT** 定义了吸收和重新发射之间的时间延迟。

**Simulation of the Fluorescein** [see](http://en.wikipedia.org/wiki/Fluorescein) :

> 中文：**Simulation 荧光素** [参见](http://en.wikipedia.org/wiki/Fluorescein)：

    We define the refractive index of the fluorophore’s environment (water or alcohol):
    <material name="Fluorescein">
    <propertiestable>
    <propertyvector name="RINDEX" energyunit="eV">
    <ve energy="1.0" value="1.4"/>
    <ve energy="4.13" value="1.4"/>
    </propertyvector> 

The WLS process has an absorption spectrum and an emission spectrum. If these overlap then a WLS photon may in turn be absorpted and emitted again. If you do not want that you need to avoid such overlap. The WLS process does not distinguish between 'original' photons and WLS photons:

> 中文：WLS过程具有吸收光谱和发射光谱。如果这些重叠，则WLS光子可能会被吸收并再次发射。如果您不希望这样，则需要避免这种重叠。 WLS过程不区分“原始”光子和WLS光子：

    We describe the fluorescein absorption length taken from measurements or literature as function of the photon energy:
    <propertyvector name="WLSABSLENGTH" unit="cm" energyunit="eV">
    <ve energy="3.19" value="2.81"/>
    <ve energy="3.20" value="2.82"/>
    <ve energy="3.21" value="2.81"/>
    </propertyvector>

    We describe the fluorescein Emission spectrum taken from measurements or literature as function of the photon energy:
    <propertyvector name="WLSCOMPONENT" energyunit="eV">
    <ve energy="1.771"  value="0.016"/>
    <ve energy="1.850"  value="0.024"/>
    <ve energy="1.901"  value="0.040"/>
    <ve energy="2.003"  value="0.111"/>
    <ve energy="2.073"  value="0.206"/>
    <ve energy="2.141"  value="0.325"/>
    <ve energy="2.171"  value="0.413"/>
    <ve energy="2.210"  value="0.540"/>
    <ve energy="2.250"  value="0.683"/>
    <ve energy="2.343"  value="0.873"/>
    <ve energy="2.384"  value="0.968"/>
    <ve energy="2.484"  value="0.817"/>
    <ve energy="2.749"  value="0.008"/>
    <ve energy="3.099"  value="0.008"/>
    </propertyvector>
    <property name="WLSTIMECONSTANT" value="1.7" unit="ns"/>
    </propertiestable>
    </material>

<a id="boundary-processes-边界过程"></a>
### Boundary Processes

**中文：边界过程**

When a photon arrives at a medium boundary its behavior depends on the nature of the two materials that join at that boundary:

> 中文：当光子到达介质边界时，其行为取决于在该边界处连接的两种材料的性质：

    /gate/physics/addProcess OpticalBoundary

In the case of two dielectric materials, the photon can undergo total internal reflection, refraction or reflection, depending on the photon’s wavelength, angle of incidence, and the refractive indices on both sides of the boundary. In the case of an interface between a dielectric and a metal, the photon can be absorbed by the metal or reflected back into the dielectric. When simulating a perfectly smooth surface, the user doesn't have to provide a G4Surface. The only relevant property is the refractive index (RINDEX) of the two materials on either side of the interface. Geant4 will calculate from Snell's Law the probabilities of refraction and reflections.

> 中文：在两种介电材料的情况下，光子可以经历全内反射、折射或反射，具体取决于光子的波长、入射角和边界两侧的折射率。在电介质和金属之间的界面的情况下，光子可以被金属吸收或反射回电介质中。当模拟完美光滑的表面时，用户不必提供G4Surface。唯一相关的属性是界面两侧两种材料的折射率 (RINDEX)。 Geant4 将根据斯涅尔定律计算折射和反射的概率。

<a id="defining-surfaces-定义表面"></a>
## Defining surfaces

**中文：定义表面**

![Figure 2: Surface-definition](../figures/Surface-definition.png)

*Surface definition*

> 中文：*表面定义*

The photon travels through the surface between the two volumes **Volume1** and **Volume2**. To create an optical surface with the name **Surface-From-Volume1-To-Volume2**, the following commands should be used:

> 中文：光子穿过两个 volumes **Volume 1 ** 和 **Volume 2 ** 之间的表面。要创建名称为 **Surface-From-Volume1-To-Volume2** 的光学表面，应使用以下命令：

    /gate/**Volume2**/surfaces/name   Surface-From-Volume1-To-Volume2
    /gate/**Volume2**/surfaces/insert **Volume1**

The surface between **Volume1** and **Volume2** is NOT the same surface as that between Volume2 and Volume1; the surface definition is directional. When there is optical transport in both directions, two surfaces should be created. To load the surface properties stored in the Surfaces.xml file. Surface_name can be any surface defined in the Surfaces.xml file:

> 中文：**Volume1** 和 **Volume2** 之间的表面与 Volume2 和 Volume1 之间的表面NOT相同；表面定义是有方向的。当两个方向上都有光传输时，应创建两个表面。加载存储在Surfaces.xml文件中的表面属性。 Surface_name 可以是 Surfaces.xml 文件中定义的任何表面：

    /gate/Volume2/surfaces/Surface-From-Volume1-To-Volume2/SetSurface Surface_name

In Gate, two simulation models that are used at the boundary are available. The recently implemented LUTDavis model (GATE V8.0) and the traditional UNIFIED model (see: source/geometry/src/GateSurface.cc).

> 中文：在 Gate 中，有两个在边界处使用的simulation模型可用。最近实施的LUTDavis模型（GATEV8.0）和传统的UNIFIED模型（参见：source/geometry/src/GateSurface.cc）。

<a id="lut-davis-model-lut戴维斯模型"></a>
### LUT Davis Model

**中文：LUT戴维斯模型**

**Please Note:** Necessary modifications in Geant4 are not implemented until Summer 2017. The user can manually modify the Geant4 code. Find detailed instructions here: `enabling_lut_davis_model-label`

> 中文：**请注意：** Geant4 中的必要修改要到 2017 年夏季才会实施。用户可以手动修改Geant4 代码。在此查找详细说明：`enabling_lut_davis_model-label`

Available in GATE V8.0 is a model for optical transport called the LUT Davis model \[Roncali& Cherry(2013)\]. The model is based on measured surface data and allows the user to choose from a list of available surface finishes. Provided are a rough and a polished surface that can be used without reflector, or in combination with a specular reflector (e.g. ESR) or a Lambertian reflector (e.g. Teflon). The specular reflector can be coupled to the crystal with air or optical grease. Teflon tape is wrapped around the crystal with 4 layers.

> 中文：GATE V8.0 中提供了一种光传输模型，称为 LUT Davis 模型 \[Roncali& Cherry(2013)\]。该模型基于测量的表面数据，并允许用户从可用表面光洁度列表中进行选择。提供了粗糙和抛光表面，可以在没有反射器的情况下使用，或者与镜面反射器（e.g.ESR）或朗伯反射器（e.g.Teflon）结合使用。镜面反射器可以通过空气或光学油脂耦合到晶体。特氟龙胶带缠绕在水晶周围 4 层。

|  | BARE | TEFLON | ESR AIR | ESR GREASE |
|----|----|----|----|----|
| POLISHED | Polished_LUT | PolishedTeflon_LUT | PolishedESR_LUT | PolishedESRGrease_LUT |
| ROUGH | Rough_LUT | RoughTeflon_LUT | RoughESR_LUT | RoughESRGrease_LUT |

中文：
|  | BARE | TEFLON | ESRAIR | ESRGREASE |
|----|----|----|----|----|
| POLISHED | Polished_LUT | PolishedTeflon_LUT | PolishedESR_LUT | PolishedESRGrease_LUT |
| ROUGH | Rough_LUT | RoughTeflon_LUT | RoughESR_LUT | RoughESRGrease_LUT |

Surface names of available LUTs.

> 中文：可用LUTs的表面名称。

The user can extend the list of finishes with custom measured surface data. In GATE V8.0, this can be achieved by contacting the developers of the LUT Davis model. In future releases, a tool to calculate LUTs will be provided in form of a graphical user interface. In the LUT database, typical roughness parameters obtained from the measurements are provided to characterize the type of surface modelled:

> 中文：用户可以使用自定义测量的表面数据来扩展饰面列表。在GATEV8.0中，这可以通过联系LUTDavis模型的开发者来实现。在未来的版本中，将以图形用户界面的形式提供计算LUTs的工具。在LUT数据库中，提供了从测量中获得的典型粗糙度参数来表征建模表面的类型：

- **ROUGH** Ra=0.48 µm, σ=0.57 µm, Rpv=3.12 µm
- **POLISHED** Ra=20.8 nm, σ=26.2 nm, Rpv=34.7 nm

中文：
- **ROUGH** Ra=0.48 µm，σ=0.57 µm，Rpv=3.12 µm
- **POLISHED** Ra=20.8 nm，σ=26.2 nm，Rpv=34.7 nm

with Ra = average roughness; σ = rms roughness, Rpv = peak-to-valley ratio.

> 中文：Ra = 平均粗糙度； σ = 均方根粗糙度，Rpv = 峰谷比。

The desired finish should be defined in Surfaces.xml (file available in <https://github.com/OpenGATE/GateContrib/tree/master/imaging/LUTDavisModel>):

> 中文：所需的表面处理应在Surfaces.xml中定义（文件在<https://github.com/OpenGATE/GateContrib/tree/master/imaging/LUTDavisModel>中提供）：

    <surface model="DAVIS" name="RoughTeflon_LUT" type="dielectric_LUTDAVIS" finish="RoughTeflon_LUT">
     </surface>

    The detector surface, called **Detector_LUT**, defines a polished surface coupled to a photodetector with optical grease or a glass interface (similar index of refraction 1.5). Any surface can be used as a detector surface when the Efficiency is set according to the following example:
    <surface model="DAVIS" name="**Detector_LUT**" type="dielectric_LUTDAVIS" finish="Detector_LUT">
        <propertiestable>
         <propertyvector name="**EFFICIENCY**" energyunit="eV">
           <ve energy="1.84" value="**1**"/>
           <ve energy="4.08" value="**1**"/>
         </propertyvector>
       </propertiestable>
     </surface>

Running the simulation produces an output in the terminal confirming that the LUT data is read in correctly. The user should check the presence of these lines in the terminal. For example:

> 中文：运行simulation会在终端中产生输出，确认LUT数据已正确读取。用户应检查终端中是否存在这些线路。例如：

    ===== XML PATH ====: ./Surfaces.xml 
    ===== XML PATH ====: ...
    LUT DAVIS - data file: .../Rough_LUT.dat read in! 
    Reflectivity LUT DAVIS - data file: .../Rough_LUTR.dat read in! 
    ===== XML PATH ====: ./Surfaces.xml
    ===== XML PATH ====: ...
    LUT DAVIS - data file: .../Detector_LUT.dat read in! 
    Reflectivity LUT DAVIS - data file: .../Detector_LUTR.dat read in!

**Detection of optical photons**

> 中文：**光学光子的检测**

Once the simulation is finished, the optical photon data can be found in the Hits Tree in the ROOT output. The Hits Tree consists of events that ended their path in the geometry defined as the sensitive detector (SD). Thus, photons can either be detected or absorbed in the crystal material when set as SD. The user can identify the optical photons from other particles using the PDGEncoding (0 for optical photons).

> 中文：一旦simulation完成，光学光子数据可以在ROOT输出的命中树中找到。命中树由在定义为敏感探测器 (SD) 的几何结构中结束其路径的事件组成。因此，当设置为SD时，光子可以在晶体材料中被检测到或吸收。用户可以使用PDGEncoding（0代表光学光子）来识别光学光子与其他粒子。

**Example**

> 中文：**例子**

The example (<https://github.com/OpenGATE/GateContrib/tree/master/imaging/LUTDavisModel>) includes a 3 mm x 3 mm x 20 mm scintillation crystal coupled to a 3 mm x 3 mm detector area. The source is positioned at the side of the crystal, irradiating it at 10 mm depth. The set surface is RoughTeflon_LUT in combination with the Detector_LUT as the photo detector surface.

> 中文：该示例 (<https://github.com/OpenGATE/GateContrib/tree/master/imaging/LUTDavisModel>) 包括与 3 mm x 3 mm 探测器区域耦合的 3 mm x 3 mm x 20 mm 闪烁晶体。 source 位于晶体侧面，以 10 毫米深度照射晶体。设置表面为RoughTeflon_LUT，与Detector_LUT组合作为光电检测器表面。

![Figure 3: Example_LUTDavisModel](../figures/Example_LUTDavisModel.png)

*LUT Davis Model*

> 中文：*LUT戴维斯模型*

**Background**

> 中文：**背景**

The crystal topography is obtained with atomic force microscopy (AFM). From the AFM data, the probability of reflection (1) and the reflection directions (2) are computationally determined, for incidence angles ranging from 0° to 90°. Each LUT is computed for a given surface and reflector configuration. The reflection probability in the LUT combines two cases: directly reflected photons from the crystal surface and photons that are transmitted to the reflector surface and later re-enter the crystal. The key operations of the reflection process are the following: The angle between the incident photon (Old Momentum) and the surface normal are calculated. The probability of reflection is extracted from the first LUT. A Bernoulli test determines whether the photon is reflected or transmitted. In case of reflection two angles are drawn from the reflection direction LUT.

> 中文：晶体形貌通过原子力显微镜 (AFM) 获得。根据AFM数据，通过计算确定反射概率 (1) 和反射方向 (2)，入射角范围为 0° 到 90°。每个LUT都是针对给定的表面和反射器配置计算的。 LUT中的反射概率结合了两种情况：从晶体表面直接反射的光子和传输到反射器表面然后重新进入晶体的光子。反射过程的关键操作如下： 计算入射光子（旧动量）与表面法线之间的角度。反射概率是从第一个LUT中提取的。伯努利测试确定光子是反射还是透射。在反射的情况下，从反射方向LUT绘制两个角度。

![Figure 4: FlowChartLUTModel](../figures/FlowChartLUTModel.png)

*FlowChart LUT Model*

> 中文：*FlowChartLUT型号*

Old Momentum to New Momentum. The old momentum is the unit vector that describes the incident photon. The reflected/transmitted photon is the New Momentum described by two angles φ, 𝛳.

> 中文：旧动力到新动力。旧动量是描述入射光子的单位矢量。反射/透射光子是由两个角度 φ、𝛳 描述的新动量。

<a id="unified-model-unified型号"></a>
### UNIFIED Model

**中文：UNIFIED型号**

The UNIFIED model allows the user to **control the radiant intensity** of the surface: **Specular lobe**, **Specular spike**, **Backscatter spike** (enhanced on very rough surfaces) and **Reflectivity** (Lambertian or diffuse distribution). The sum of the four constants is constrained to unity. In that model, the micro-facet normal vectors follow a Gaussian distribution defined by **sigmaalpha** ($`\sigma_{\alpha}`$) given in degrees. This parameter defines the standard deviation of the Gaussian distribution of micro-facets around the average surface normal. In the case of a perfectly polished surface, the normal used by the G4BoundaryProcess is the normal to the surface.

> 中文：UNIFIED模型允许用户**控制表面的辐射强度**：**镜面波瓣**、**镜面尖峰**、**反向散射尖峰**（在非常粗糙的表面上增强）和**反射率**（朗伯分布或漫反射分布）。四个常数的总和被限制为统一。在该模型中，微面法向量遵循由 **sigmaalpha** ($`\sigma_{\alpha}`$) 定义的高斯分布，以度为单位。该参数定义围绕平均表面法线的微面高斯分布的标准偏差。在完美抛光表面的情况下，G4BoundaryProcess 使用的法线是表面的法线。

![Figure 5: ReflectionTypes-and-Microfacets](../figures/ReflectionTypes-and-Microfacets.png)

*Reflection Types and Microfacets*

> 中文：*反射类型和微面*

To load the surface properties stored under **rough_teflon_wrapped** in the Surface.xml file:

> 中文：要加载存储在 Surface.xml 文件中 **rough_teflon_wrapped** 下的表面属性：

    /gate/**Volume2**/surfaces/Surface-From-Volume1-To-Volume2/SetSurface rough_teflon_wrapped

An example of a surface definition looks like:

> 中文：表面定义的示例如下：

    <surface name="rough_teflon_wrapped" type="dielectric_dielectric" sigmaalpha="0.1" finish="groundbackpainted">
     <propertiestable>
       <propertyvector name="SPECULARLOBECONSTANT" energyunit="eV">
         <ve energy="4.08" value="1"/>
         <ve energy="1.84" value="1"/>
       </propertyvector>
       <propertyvector name="RINDEX" energyunit="eV">
         <ve energy="4.08" value="1"/>
         <ve energy="1.84" value="1"/>
       </propertyvector>
       <propertyvector name="REFLECTIVITY" energyunit="eV">
         <ve energy="1.84" value="0.95"/>
         <ve energy="4.08" value="0.95"/>
       </propertyvector>
       <propertyvector name="EFFICIENCY" energyunit="eV">
         <ve energy="1.84" value="0"/>
         <ve energy="4.08" value="0"/>
       </propertyvector>
     </propertiestable>
    </surface>

The attribute *type* can be either *dielectric_dielectric* or *dielectric_metal*, to model either a surface between two dielectrica or between a dielectricum and a metal. The attribute *sigma-alpha* models the surface roughness and is discussed in the next section. The attribute *finish* can have one of the following values: *ground*, *polished*, *ground-back-painted*, *polished-back-painted*, *ground-front-painted* and *polished-front-painted*. It is therefore possible to cover the surface on the inside or outside with a coating that reflects optical photons using **Lambertian reflection**. In case the finish of the surface is *polished*, the surface normal is used to calculate the probability of reflection. In case the finish of the surface is *ground*, the surface is modeled as consisting of small **micro-facets**. When an optical photon reaches a surface, a random angle $`\alpha`$ is drawn for the micro facet that is hit by the optical photon. Using the angle of incidence of the optical photon with respect to this micro facet and the refractive indices of the two media, the probability of reflection is calculated.

> 中文：属性*type*可以是*dielectric_dielectric*或*dielectric_metal*，以模拟两个电介质之间或电介质和金属之间的表面。属性 *sigma-alpha* 对表面粗糙度进行建模，将在下一节中讨论。属性*finish*可以具有以下值之一：*ground*、*polish*、*ground-back-painted*、*polish-back-painted*、*ground-front-painted*和*polish-front-painted*。因此，可以使用**朗伯反射**反射光学光子的涂层覆盖内部或外部表面。如果表面的光洁度是“抛光”的，则使用表面法线来计算反射概率。如果表面的光洁度经过“研磨”，则表面将被建模为由小**微面**组成。当光学光子到达表面时，会为光学光子撞击的微面绘制一个随机角度 $`\alpha`$。使用光学光子相对于该微面的入射角和两种介质的折射率，可以计算反射概率。

In case the optical photon is reflected, four kinds of reflection are possible. The probabilities of the first three are given by the following three property vectors:

> 中文：如果光学光子被反射，可能有四种反射。前三个的概率由以下三个属性向量给出：

- **SPECULARSPIKECONSTANT** gives the probability of specular reflection about the average surface normal
- **SPECULARLOBECONSTANT** gives the probability of specular reflection about the surface normal of the micro facet
- **BACKSCATTERCONSTANT** gives the probability of reflection in the direction the optical photon came from

中文：
- **SPECULARSPIKECONSTANT** 给出关于平均表面法线的镜面反射的概率
- **SPECULARLOBECONSTANT** 给出关于微面的表面法线的镜面反射的概率
- **BACKSCATTERCONSTANT** 给出沿光学光子来源方向反射的概率

**LAMBERTIAN (diffuse)** reflection occurs when none of the other three types of reflection happens. The probability of Lambertian reflection is thus given by one minus the sum of the other three constants.

> 中文：**LAMBERTIAN（漫反射）** 当其他三种类型的反射均未发生时，就会发生反射。因此，朗伯反射的概率由一减去其他三个常数之和得出。

![Figure 6: Reflections_Specular_Diffuse_Spread](../figures/Reflections_Specular_Diffuse_Spread.gif)

*Reflections Specular Diffuse Spread*

> 中文：*反射镜面漫反射扩散*

When the photon is refracted, the angle of refraction is calculated from the surface normal (of the average surface for *polished* and of the micro facet for *rough*) and the refractive indices of the two media.

> 中文：当光子折射时，折射角是根据表面法线（*抛光*的平均表面和*粗糙*的微面）和两种介质的折射率计算的。

When an optical photon reaches a painted layer, the probability of reflection is given by the property vector **REFLECTIVITY**. In case the paint is on the inside of the surface, the refractive indices of the media are ignored, and when the photon is reflected, it undergoes Lambertian reflection.

> 中文：当光学光子到达绘画层时，反射概率由属性向量 **REFLECTIVITY** 给出。如果涂料位于表面内部，则忽略介质的折射率，并且当光子被反射时，它会发生朗伯反射。

When the paint is on the outside of the surface, whether the photon is reflected on the interface between the two media is calculated first, using the method described in the previous section. However, in this case the refractive index given by the property vector *RINDEX* of the surface is used. When the photon is refracted, it is reflected using Lambertian reflection with a probability *REFLECTIVITY*. It then again has to pass the boundary between the two media. For this, the method described in the previous section is used again and again, until the photon is eventually reflected back into the first medium or is absorbed by the paint.

> 中文：当油漆位于表面外侧时，首先使用上一节中描述的方法计算光子是否在两种介质之间的界面上反射。然而，在这种情况下，使用由表面的属性向量 *RINDEX* 给出的折射率。当光子被折射时，它会使用朗伯反射以 *REFLECTIVITY* 的概率进行反射。然后它必须再次穿过两种介质之间的边界。为此，一次又一次地使用上一节中描述的方法，直到光子最终反射回第一介质或被油漆吸收。

A **dielectric_dielectric** surface may have a wavelength dependent property **TRANSMITTANCE**. If this is specified for a surface it overwrites the Snell's law's probability. This allows the simulation of anti-reflective coatings.

> 中文：**dielectric_dielectric** 表面可能具有波长相关属性 **TRANSMITTANCE**。如果为曲面指定此值，则会覆盖斯涅尔定律的概率。这允许simulation抗反射涂层。

**Detection of optical photons**

> 中文：**光学光子的检测**

Optical photons can be detected by using a **dielectric-metal** boundary. In that case, the probability of reflection should be given by the REFLECTIVITY property vector. When the optical photon is reflected, the UNIFIED model is used to determine the reflection angle. When it is absorbed, it is possible to detect it. The property vector EFFICIENCY gives the probability of detecting a photon given its energy and can therefore be considered to give the internal quantum efficiency. Note that many measurements of the quantum efficiency give the external quantum efficiency, which includes the reflection: external quantum efficiency = efficiency\*(1-reflectivity).

> 中文：可以使用**电介质-金属**边界来检测光学光子。在这种情况下，反射概率应由REFLECTIVITY属性向量给出。当光学光子被反射时，UNIFIED模型用于确定反射角。当它被吸收时，就可以检测到它。属性向量EFFICIENCY给出了在给定能量的情况下检测光子的概率，因此可以被认为给出了内部量子效率。请注意，量子效率的许多测量给出了外部量子效率，其中包括反射：外部量子效率 = 效率\*(1-反射率)。

The hits generated by the detection of the optical photons are generated in the volume from which the optical photons reached the surface. This volume should therefore be a sensitive detector.

> 中文：光学光子检测产生的命中是在光学光子到达表面的volume处产生的。因此，volume应该是一个灵敏的探测器。

<a id="digitizer-数字化仪"></a>
## Digitizer

**中文：数字化仪**

The hits generated in the sensitive detector are first processed by *analysis*. Unfortunately *analysis* is quite slow when there are a large number of hits, as is the case when there is optical transport. Therefore, an alternative has been created that is faster ans is therefore called *fastanalysis*:

> 中文：灵敏检测器中生成的命中首先通过*分析*进行处理。不幸的是，当存在大量点击时，“分析”非常慢，就像存在光传输时的情况一样。因此，创建了一种更快的替代方案，因此称为“快速分析”：

    /gate/output/analysis/disable

    /gate/output/fastanalysis/enable

Switching both on has no effect on the results, but only affects the speed of the simulation. After processing the hits with one of the analysis routines, the singles should be created from the hits. This is usually done using the **opticaladder** which adds all hits generated by optical photons. In this way, it is possible to create a digitizer chain containing the singles generated by optical photons:

> 中文：打开两者对结果没有影响，但只会影响simulation的速度。使用分析例程之一处理命中后，应根据命中创建单曲。这通常是使用 **opticalladder** 来完成的，它将光学光子生成的所有命中相加。通过这种方式，可以创建包含光学光子生成的单粒子的数字转换器链：

    /gate/digitizer/Singles/insert opticaladder
    /gate/digitizer/Singles/insert readout
    /gate/digitizer/Singles/readout/setDepth your_detector_readout_level

Digitizer modules like **threshold** or **uphold** can be used (see `thresholder_upholder-label`). This is crucial when you do a fluorescence experience for example. If you want to detect only fluorescent photons you need to apply an energy cut (upholder) in order to discard high energy photons (non-fluorescent photons have higher energy than fluorescent photons):

> 中文：可以使用 **threshold** 或​​ **uphold** 等数字化仪模块（请参阅`thresholder_upholder-label`）。例如，当您进行荧光体验时，这一点至关重要。如果您只想检测荧光光子，则需要应用能量削减（支持）以丢弃高能光子（非荧光光子比荧光光子具有更高的能量）：

    /gate/digitizer/Singles/insert upholder
    /gate/digitizer/Singles/upholder/setUphold 2.0 eV
    /gate/digitizer/Singles/insert thresholder
    /gate/digitizer/Singles/thresholder/setThreshold 1.0 eV

The **projection** (see `binary_output_of_projection_set-label`) associated to this digitizer records only photons corresponding to the defined energy window. The projection image is therefore the fluorescence image.

> 中文：与该数字化仪关联的**投影**（参见`binary_output_of_projection_set-label`）仅记录与定义的能量窗口相对应的光子。因此，投影图像是荧光图像。

<a id="optical-imaging-simulation-outputs-光学成像simulation输出"></a>
## Optical Imaging Simulation Outputs

**中文：光学成像Simulation输出**

<a id="root-output-根输出-2"></a>
### Root output

**中文：根输出**

When working with optical photons, an additional ROOT tree is created: OpticalData. You can decide to fill this tree or not by using the following command:

> 中文：当使用光学光子时，会创建一个额外的ROOT树：OpticalData。您可以使用以下命令决定是否填充此树：

    /gate/output/root/setRootOpticalFlag 0 or 1

OpticalData tree is generated with the following information:

> 中文：OpticalData 树是使用以下信息生成的：

    CrystalLastHitEnergy  CrystalLastHitPos_X CrystalLastHitPos_Y CrystalLastHitPos_Z
    Energy and Positions of the photon **last hit** in the Crystal (Detected photon position)

    PhantomLastHitEnergy  PhantomLastHitPos_X PhantomLastHitPos_Y PhantomLastHitPos_Z
    Energy and Positions of the photon **last hit** in the Phantom

    NumCrystalWLS 
    Number of Fluorescence processes per event(photon) in the Crystal

    NumPhantomWLS 
    Number of Fluorescence processes per event(photon) in the Phantom

    NumScintillation
    Number of Scintillation processes per event(photon) in the Crystal

    CrystalProcessName   PhantomProcessName
    List of process names that occured in the Crystal or in the Phantom

    MomentumDirectionx MomentumDirectiony MomentumDirectionz
    Optical photon momentum direction

<a id="new-unified-tree-output-root-numpy-and-more-新的统一树输出-root-numpy-等-2"></a>
### New unified Tree output (ROOT, numpy and more)

**中文：新的统一树输出（ROOT、numpy 等）**

One can save optical data in precedent section with new system (see `new_unified_tree_output_general_set-label`) like this:

> 中文：人们可以使用新系统保存前一节中的光学数据（参见`new_unified_tree_output_general_set-label`），如下所示：

    /gate/output/tree/enable
    /gate/output/tree/addFileName p.npy
    /gate/output/tree/optical/enable

And variables to save can also be disabled, for example:

> 中文：并且也可以禁用要保存的变量，例如：

    /gate/output/tree/optical/branches/CrystalLastHitEnergy/disable

<a id="binary-output-of-projection-set-投影集的二进制输出"></a>
### Binary output of projection set

**中文：投影集的二进制输出**

In order to create a projection set (see `interfile_output_of_projection_set-label`) using the Optical System in GATE, the following lines have to be added to the macro:

> 中文：为了使用GATE中的光学系统创建投影集（参见`interfile_output_of_projection_set-label`），必须将以下行添加到宏中：

    /gate/output/projection/enable
    /gate/output/projection/setFileName        your_name
    /gate/output/projection/projectionPlane    XY
    /gate/output/projection/pixelSizeX          0.105 cm
    /gate/output/projection/pixelSizeY          0.105 cm
    /gate/output/projection/pixelNumberX        100
    /gate/output/projection/pixelNumberY        100

The result of projection set is saved in a binary file (.bin). A header file (.hdr) is also provided with the following information:

> 中文：投影集的结果保存在二进制文件（.bin）中。还提供了包含以下信息的头文件 (.hdr)：

    !INTERFILE :=
    !imaging modality := optical imaging
    ;
    !GENERAL DATA :=
    data description := GATE simulation
    !name of data file := ./OpticalSimulationProjection.bin
    ;
    !GENERAL IMAGE DATA :=
    !type of data := OPTICAL
    !total number of images := 1
    ;
    !OPTICAL STUDY (general) :=
    number of detector heads := 1 
    ;
    !number of images divided by number of energy window := 1
    projection matrix size [1] := 100
    projection matrix size [2] := 100
    projection pixel size along X-axis (cm) [1] := 0.105
    projection pixel size along Y-axis (cm) [2] := 0.105
    !number of projections := 1
    !extent of rotation := 360
    !time per projection (sec) := 1
    ;
    ;GATE GEOMETRY :=
    ;Optical System x dimension (cm) := 10.5
    ;Optical System y dimension (cm) := 10.5
    ;Optical System z dimension (cm) := 2
    ;Optical System material := Air
    ;Optical System x translation (cm) := 0
    ;Optical System y translation (cm) := 0
    ;Optical System z translation (cm) := 0
    ;
    ;Optical System LEVEL 1 element is crystal := 
    ;Optical System crystal x dimension (cm) := 10.5
    ;Optical System crystal y dimension (cm) := 10.5
    ;Optical System crystal z dimension (cm) := 1
    ;Optical System crystal material := Air
    ;
    ;Optical System LEVEL 2 element is pixel := 
    ;Optical System pixel x dimension (cm) := 2
    ;Optical System pixel y dimension (cm) := 2
    ;Optical System pixel z dimension (cm) := 1
    ;Optical System pixel material := Air
    ;
    !END OF INTERFILE :=

<a id="example-of-an-optical-imaging-simulation-光学成像示例simulation"></a>
## Example of an Optical Imaging Simulation

**中文：光学成像示例Simulation**

In the GateContrib repository you will find simple examples of a bioluminescence/fluorescence experiment. All macros are located under *imaging/Optical*. In addition, a ROOT macro \[*DrawBranches.C*\] is available and draws all branches of the OpticalData tree into a postscript file.

> 中文：在GateContrib存储库中，您将找到生物发光/荧光实验的简单示例。所有宏都位于*成像/光学*下。此外，还可以使用ROOT宏\[*DrawBranches.C*\]并将OpticalData树的所有分支绘制到postscript文件中。

![Figure 7: OpticalImaging-experiments](../figures/OpticalImaging-experiments.png)

*Optical Imaging experiments*

> 中文：*光学成像实验*

The optical imaging system is composed of an array of pixels, an electronic board and an angular aperture that limits the range of angles over which the optical system can accept light. The phantom is composed of a box of water and two layers made of either water, hypodermis or epidermis. In case of a bioluminescence experiment, the tumor is described as a voxelized source of optical photons and is positioned under the inner layer of the phantom. In case of a fluorescence experiment, we assigned the Rhodamine B fluorophore to each voxel of a voxelized tumor and positioned it under the inner layer of the phantom. The fluorophore is excited by two external beam light sources emitting optical photons towards the tumor.

> 中文：光学成像系统由像素阵列、电子板和限制光学系统可接受光线的角度范围的孔径角组成。该模型由一盒水和两层水、皮下组织或表皮组成。在生物发光实验中，肿瘤被描述为光学光子的体素化source，并位于体模的内层下方。在荧光实验中，我们将罗丹明 B 荧光团分配给体素化肿瘤的每个体素，并将其放置在体模的内层下方。荧光团由两束外部光束sources激发，向肿瘤发射光学光子。

These two experiments are available in *imaging/Optical* through the following macros: bioluminescence.mac and fluorescence.mac. The voxelized source or phantom is available in *imaging/Optical/voxelized-source-phantom* with an attenuation file and an optical-flux file. These macros will generate a root output file with the OpticalData tree enabled and a binary file which corresponds to the GATE ProjectionSet on the XY plane (i.e detection plane). Using the root macros MakeBioluminescencePlots.C and MakeFluorescencePlots.C, you can read the root output file and draw the bioluminescent/fluorescent light that is detected by the optical system. In case of the fluorescence experiment, two plots are drawn: all detected light (any wavelength) and the fluorescent light (wavelength cut). The projection binary file (.bin and .hdr) can be viewed directly using Anatomist or Imagej. In case of the fluorescence experiment, an Upholder (uphold cut) was applied through the digitizer so the binary image illustrates the fluorescent light.

> 中文：这两个实验可通过以下宏在*成像/光学*中使用：bioluminescence.mac和fluorescence.mac。体素化source或体模可在*成像/光学/体素化-source-体模*中使用，并带有衰减文件和光通量文件。这些宏将生成启用了OpticalData树的根输出文件和对应于XY平面（i.e检测平面）上的GATEProjectionSet的二进制文件。使用根宏MakeBioluminescencePlots.C和MakeFluorescencePlots.C，您可以读取根输出文件并绘制光学系统检测到的生物发光/荧光。在荧光实验中，绘制两个图：所有检测到的光（任何波长）和荧光（波长截止）。可以使用 Anatomist 或 Imagej 直接查看投影二进制文件（.bin 和 .hdr）。在荧光实验中，通过数字化仪应用支撑物（支撑切割），以便二进制图像显示荧光。

The Materials.xml file is updated with several tissues properties at specific wavelengths (from literature): brain, kidney, epidermis and hypodermis but also with the emission spectra of the Fluorescein and Rhodamine B.

> 中文：Materials.xml 文件更新了特定波长下的多种组织特性（来自文献）：脑、肾、表皮和皮下组织，还更新了荧光素和罗丹明 B 的发射光谱。

<a id="bibliography-参考书目"></a>
## Bibliography

**中文：参考书目**

- The NIST XCOM ([NIST-XCOM](http://www.nist.gov/pml/data/xcom/index.cfm)): Photon Cross Sections Database gives attenuation coefficients. The Database Search Form is available directly through this link [Database Search Form](http://physics.nist.gov/PhysRefData/Xcom/html/xcom1.html).
- [A Review of the Optical Properties of Biological Tissues, IEEE J. Quantum Electronics, 26, 2166-2185 (1990) (W. F. Cheong, S. A. Prahl, and A. J. Welch). Updated by Wai-Fung Cheong. Further additions by Lihong Wang and Steven L. Jacques. August 6, 1993](http://ieeexplore.ieee.org/xpls/abs_all.jsp?arnumber=64354) - IEEE Journal of Quantum Electronics, Vol. 26, Issue 12, pp. 2166 - 2185
- [Optical Absorption of Water](http://omlc.ogi.edu/spectra/water/index.html) with all currently available data (presented in terms of wavelength and absorption coefficient) - Scott Prahl, Oregon Medical Laser Center.
- [Optical Brain Imaging in Vivo: Techniques and Applications from Animal to Man. (E. M. C. Hillman)](http://www.ncbi.nlm.nih.gov/pubmed/17994863) - J. Biomed. Opt. 2007 Sep-Oct;12(5):051402
- [Refractive Index Measurement of Acute Rat Brain Tissue Slices using Optical Coherence Tomography (J. Sun, S. J. Lee, L. Wu, M. Sarntinoranont and H. Xie)](http://www.opticsinfobase.org/oe/abstract.cfm?uri=oe-20-2-1084) - Optics Express, Vol. 20, Issue 2, pp. 1084-1095 (2012)
- [In Vivo Optical Reflectance Imaging of Spreading Depression Waves in Rat Brain with and without Focal Cerebral Ischemia (S. Chen, Z. Feng, P. Li, S. L. Jacques, S. Zeng and Q. Luo)](http://www.ncbi.nlm.nih.gov/pubmed/16822052) - J. Biomed. Opt. 2006 May-Jun;11(3):34002
- [Brain Refractive Index Measured in Vivo with High-NA Defocus-Corrected Full-Field OCT and Consequences for Two-Photon Microscopy (J. Binding, J. Ben Arous, J-F. Leger, S. Gigan, C. Boccara and L. Bourdieu)](http://www.opticsinfobase.org/oe/abstract.cfm?uri=oe-19-6-4833) - Optics Express, Vol. 19, Issue 6, pp. 4833-4847 (2011)
- [Contribution of the Mitochondrial Compartment to the Optical Properties of the Rat Liver: a Theoretical and Practical Approach (B. Beauvoit, T. Kitai and B. Chance)](http://www.ncbi.nlm.nih.gov/pubmed/7696489) - Biophys. J. 1994 Dec;67(6):2501-10
- [Optical Properties of Native and Coagulated human Liver Tissue and Liver Metastases in the Near Infrared Range (C. T. Germer, A. Roggan, J. P. Ritz, C. Isbert, D. Albrecht, G. Muller and H. J. Buhr)](http://www.ncbi.nlm.nih.gov/pubmed/9829430) - Lasers Surg. Med. 1998;23(4):194-203
- [In Vivo Determination of the Optical Properties of Muscle with Time-Resolved Reflectance using a Layered Model (A. Kienle and T. Glanzmann)](http://www.ncbi.nlm.nih.gov/pubmed/10588278) - Phys. Med. Biol. 1999 Nov;44(11):2689-702
- [Optical Properties of Skin, Subcutaneous and Muscle Tissues: a Review (A. N. Bashkatov, E. A. Genina and V. V. Tuchin)](http://www.worldscientific.com/doi/abs/10.1142/S1793545811001319) - J. Innov. Opt. Health Sci. 04, 9 (2011)
- [Determination of the Optical Properties of Rat (Heart) Tissue (A. Singh1, A. E. Karsten, R. M. Smith and G. van Niekerk)](http://researchspace.csir.co.za/dspace/handle/10204/4039) - 2010 European Cells & Materials Ltd
- [In Vitro Double-Integrating-Sphere Optical Properties of Tissues between 630 and 1064nm (J. F. Beek†, P. Blokland, P. Posthumus, M. Aalders, J. W. Pickering, H. J. C. M. Sterenborg and M. J. C. van Gemert)](http://www.ncbi.nlm.nih.gov/pubmed/9394410) - Phys. Med. Biol. 42 (11) 1997 2255-61
- Simpson R, Kohl M, Essenpreis M and Cope M 1998 Near-Infrared optical properties of ex vivo human skin and subcutaneous tissues measured using the Monte Carlo inversion technique Phys. Med. Biol. 43 2465-2478
- Baran T M, Wilson J D, Mitra S, Yao J L, Messing E M, Waldman D L and Foster T H 2012 Optical property measurements establish the feasibility of photodynamic therapy as a minimally invasive intervention for tumors of the kidney J. Biomed. Opt. 17 (9) 098002
- Rolfe P 2000 Brain - In vivo near-infrared spectroscopy Annu. Rev. Biomed. Eng. 2 715-754
- Roncali E & Cherry S 2013 - [Simulation of light transport in scintillators based on 3D characterization of crystal surfaces.](https://www.ncbi.nlm.nih.gov/pubmed/23475145) Phys. Med. Biol., Volume 58(7), p. 2185–2198.

中文：
- NIST XCOM ([NIST-XCOM](http://www.nist.gov/pml/data/xcom/index.cfm))：光子横截面数据库提供衰减系数。数据库检索表可直接通过此链接[数据库检索表](http://physics.nist.gov/PhysRefData/Xcom/html/xcom1.html) 获得。
- [生物组织光学特性综述，IEEE J. Quantum Electronics, 26, 2166-2185 (1990)（W. F. Cheong、S. A. Prahl 和 A. J. Welch）。由张伟峰更新。 Lihong Wang 和 Steven L. Jacques 的进一步补充。 1993 年 8 月 6 日](http://ieeexplore.ieee.org/xpls/abs_all.jsp?arnumber=64354) - IEEE 量子电子杂志，Volume。 26，第 12 期，第 2166 - 2185 页
- [水的光学吸收](http://omlc.ogi.edu/spectra/water/index.html) 以及所有当前可用的数据（以波长和吸收系数表示）- Scott Prahl，俄勒冈州医学激光中心。
- [体内光学脑成像：从动物到人类的技术和应用。 (E.M.C. Hillman)](http://www.ncbi.nlm.nih.gov/pubmed/17994863) - J. Biomed。选择。 2007年9月-10月；12(5):051402
- [使用光学相干断层扫描测量急性大鼠脑组织切片的折射率（J. Sun、S. J. Lee、L. Wu、M. Sarntinoranont 和 H. Xie）](http://www.opticsinfobase.org/oe/abstract.cfm?uri=oe-20-2-1084) - Optics Express，Volume。 20，第2期，第1084-1095页（2012年）
- [有或没有局灶性脑缺血的大鼠脑中传播抑郁波的体内光学反射成像（S. Chen、Z. Feng、P. Li、S. L. Jacques、S. Zeng 和 Q. Luo）](http://www.ncbi.nlm.nih.gov/pubmed/16822052) - J. Biomed。选择。 2006年5月-6月；11(3):34002
- [使用高NA散焦校正全场OCT在体内测量脑折射率以及双光子显微镜的后果（J. Binding、J. Ben Arous、J-F. Leger、S. Gigan、C. Boccara 和 L. Bourdieu）](http://www.opticsinfobase.org/oe/abstract.cfm?uri=oe-19-6-4833) - Optics Express，Volume。 19，第6期，第4833-4847页（2011年）
- [线粒体室对大鼠肝脏光学特性的贡献：理论和实践方法（B. Beauvoit、T. Kitai 和 B. Chance）](http://www.ncbi.nlm.nih.gov/pubmed/7696489) - Biophys。 J.1994年12月；67(6):2501-10
- [近红外范围内天然和凝固的人类肝脏组织和肝脏转移的光学特性（C. T. Germer、A. Roggan、J. P. Ritz、C. Isbert、D. Albrecht、G. Muller 和 H. J. Buhr）](http://www.ncbi.nlm.nih.gov/pubmed/9829430) - Lasers Surg。医学。 1998;23(4):194-203
- [使用分层模型通过时间分辨反射率体内测定肌肉的光学特性（A. Kienle 和 T. Glanzmann）](http://www.ncbi.nlm.nih.gov/pubmed/10588278) - Phys。医学。生物。 1999年11月；44(11):2689-702
- [皮肤、皮下和肌肉组织的光学特性：综述（A. N. Bashkatov、E. A. Genina 和 V. V. Tuchin）](http://www.worldscientific.com/doi/abs/10.1142/S1793545811001319) - J. Innov。选择。健康科学。 04, 9 (2011)
- [大鼠（心脏）组织光学特性的测定（A. Singh1、A. E. Karsten、R. M. Smith 和 G. van Niekerk）](http://researchspace.csir.co.za/dspace/handle/10204/4039) - 2010 Europe Cells & Materials Ltd
- [630 至 1064 nm 之间组织的体外双积分球光学特性（J. F. Beek†、P. Blokland、P. Posthumus、M. Aalders、J. W. Pickering、H. J. C. M. Sterenborg 和 M. J. C. van Gemert）](http://www.ncbi.nlm.nih.gov/pubmed/9394410) - Phys.医学。生物。 42 (11) 1997 2255-61
- Simpson R、Kohl M、Essenpreis M 和 Cope M 1998 使用蒙特卡罗反演技术测量离体人体皮肤和皮下组织的近红外光学特性 Phys。医学。生物。 43 2465-2478
- Baran T M、Wilson J D、Mitra S、Yao J L、Messing E M、Waldman D L 和 Foster T H 2012 年光学特性测量确立了光动力疗法作为肾肿瘤微创干预的可行性 J. Biomed。选择。 17(9)098002
- Rolfe P 2000 Brain - 体内近红外光谱 Annu。生物医学牧师。工程师。 2 715-754
- Roncali E & Cherry S 2013 - [Simulation 基于晶体表面 3D 表征的闪烁体中的光传输。](https://www.ncbi.nlm.nih.gov/pubmed/23475145) Phys。医学。生物，Volume58(7)，p. 2185–2198。

<!-- Source: compton_camera_imaging_simulations.rst -->

<div id="compton_camera_imaging_simulations-label">

> 中文：<div id="compton_camera_imaging_simulations-标签">

Compton camera imaging simulations: CCMod (MOVED TO GENERAL DIGITIZER SINCE GATE 9.3) =======================================

> 中文：康普顿相机成像模拟：CCMod (MOVED TO GENERAL DIGITIZER SINCE GATE 9.3) =========================================

</div>

> 中文：</div>

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="introduction-介绍-6"></a>
# Introduction

**中文：介绍**

The Compton camera imaging system has been designed as an actor (see `tools_to_interact_with_the_simulation_actors-label`) that collects the information of the *Hits* in the different layers of the system. The following commands must be employed to add and attach the actor to a volume that contains the whole system:

> 中文：康普顿相机成像系统被设计为actor（参见`tools_to_interact_with_the_simulation_actors-label`），用于收集系统不同层中的*Hits*信息。必须使用以下命令将 actor 添加并附加到包含整个系统的 volume：

    /gate/actor/addActor  ComptonCameraActor      [Actor Name]
    /gate/actor/[Actor Name]/attachTo             [Vol Name]            

The layers of the Compton camera work as *Sensitive Detectors* storing *Hits* (equivalent to volumes attached to crystalSD in PET/SPECT systems). Therefore the digitizer modules described in `digitizer_and_readout_parameters-label` can be applied to *Hits* get *Singles*.

> 中文：康普顿相机的各层充当*敏感探测器*，存储*命中*（相当于在PET/SPECT系统中附加到crystalSD的volumes）。因此，`digitizer_and_readout_parameters-label`中描述的数字化仪模块可以应用于*Hits*和*Singles*。

A detailed description of CCMod can be found in the article <span class="title-ref">CCMod: a GATE module for Compton Camera imaging simulation \<https://doi.org/10.1088/1361-6560/ab6529\></span>

> 中文：CCMod的详细描述可以在文章<span class="title-ref">CCMod: a GATE module for Compton Camera imaging simulation \<https://doi.org/10.1088/1361-6560/ab6529\></span>中找到

<a id="defining-the-system-定义系统"></a>
# Defining the system

**中文：定义系统**

A Compton camera system is typically composed of two types of detectors: the scatterer and the absorber. These terms work as key words within the actor. The behavior of the volumes associated to absorber and scatterer *Sensitive detectors* is equivalent to the crystalSD behavior in PET/SPECT systems. The sensitive detectors are specified with the following commands:

> 中文：康普顿相机系统通常由两种类型的探测器组成：散射体和吸收体。这些术语作为 actor 中的关键词。与吸收体和散射体*灵敏探测器*相关的volumes的行为相当于PET/SPECT系统中的crystalSD行为。敏感探测器通过以下命令指定：

    /gate/actor/[Actor Name]/absorberSDVolume      [absorber Name]
    /gate/actor/[Actor Name]/scattererSDVolume     [scatterer Name]

For the absorber one single volume is foreseen whereas multiple scatterer layers can be simulated. At least one volume for the absorber and one volume for the scatterer are expected. The total number of scatterer layers must also be specified using the following command:

> 中文：对于吸收体，可以预见单个volume，而可以模拟多个散射体层。预计至少有一个 volume 用于吸收体，一个 volume 用于散射体。还必须使用以下命令指定散射体层的总数：

    /gate/actor/[Actor Name]/numberOfTotScatterers [Num of scatterers]

When multiple scatterer layers are considered, if they are not created using a repeater (copies), the user must name them following a specific guideline. Once the name of one of the volumes is set, the rest of them must share the same name followed by a number to identify them. The numbers are assigned in increasing order starting from 1. For example, if we have three scatterer layers and we want to name them scatterer the name of those volumes must be scatterer, scatterer1 and scatterer2.

> 中文：当考虑多个散射层时，如果它们不是使用中继器（副本）创建的，则用户必须按照特定准则命名它们。一旦设置了其中一个volumes的名称，其余的必须共享相同的名称，后跟一个数字来识别它们。这些数字从 1 开始按递增顺序分配。例如，如果我们有三个散射体层，并且希望将它们命名为 scatterer，则这些 volumes 的名称必须为 scatterer、scatterer1 和 scatterer2。

There are no constrains for the geometry.

> 中文：几何形状没有限制。

For the DIGITIZER check the page: `_digitizer_and_readout_parameters-label`.

> 中文：对于DIGITIZER，请检查页面：`_digitizer_and_readout_parameters-label`。

<a id="sorter-分拣机"></a>
# Sorter

**中文：分拣机**

The sorter developed in GATE for PET systems has been adapted for the CCMod, see `coincidence_sorter-label`. Same command is employed.:

> 中文：GATE 中为PET 系统开发的分拣机已针对CCMod 进行了改造，请参阅`coincidence_sorter-label`。使用相同的命令：

    /gate/digitizer/Coincidences/setWindow [time value]

An additional option has been included to allow only *singles* in the absorber layer to open its own time window, i. e. absorber coincidence trigger. By default, this option is disabled. In order to enable it the following command must be employed:

> 中文：还包括一个附加选项，仅允许吸收层中的“单个”打开其自己的时间窗口，即。 e.吸收器重合触发器。默认情况下，此选项处于禁用状态。为了启用它，必须使用以下命令：

    /gate/digitizer/Coincidences/setTriggerOnlyByAbsorber 1

Different coincidence acceptance policies are available for Compton camera: *keepIfMultipleVolumeIDsInvolved*, *keepIfMultipleVolumeNamesInvolved*, *keepAll*. They can be selected using the following command line:

> 中文：康普顿相机有不同的重合接受策略：*keepIfMultipleVolumeIDsInvolved*、*keepIfMultipleVolumeNamesInvolved*、*keepAll*。可以使用以下命令行选择它们：

    /gate/digitizer/Coincidences/setAcceptancePolicy4CC keepAll

*KeepAll* policy accepts all coincidences, no restriction applied.

> 中文：*KeepAll* 政策接受所有巧合，不施加任何限制。

*KeepIfMultipleVolumeIDsInvolved* policy accepts *coincidences* with at least two *singles* in different volumeIDs.

> 中文：*KeepIfMultipleVolumeIDsInvolved*策略接受不同volumeID中至少有两个*单曲*的*巧合*。

*KeepIfMultipleVolumeNamesInvolved* is the default *coincidence* acceptance policy. *Coincidences* are accepted if at least two of the *singles* within the *coincidence* are recorded in different SD volume names. Volumes created by a repeater have same volume name but different volumeID.

> 中文：*KeepIfMultipleVolumeNamesInvolved* 是默认的“巧合”接受策略。如果*巧合*内至少有两个*单个*以不同的SDvolume名称记录，则接受*巧合*。由中继器创建的Volumes具有相同的volume名称，但不同的VolumeID。

<a id="coincidence-processing-重合处理"></a>
# Coincidence processing

**中文：重合处理**

The described modules in `coincidence_processing-label` to process coincidences in PET systems such as dead-time or memory buffer can be in principle applied directly to CCMod using the same commands:

> 中文：`coincidence_processing-label`中描述的用于处理PET系统中的重合（例如死区时间或内存缓冲区）的模块原则上可以使用相同的命令直接应用于CCMod：

    /gate/digitizer/name sequenceCoincidence  
    /gate/digitizer/insert coincidenceChain
    /gate/digitizer/sequenceCoincidence/addInputName Coincidences

However, since they are designed for PET systems, some of them reject multiple *coincidences* (more than two *singles*).

> 中文：然而，由于它们是为PET系统设计的，其中一些拒绝多个*巧合*（超过两个*单次*）。

Coincidence Sequence Reconstruction (CSR) module has been included for CCMod. It is a *coincidence* processor which modifies the order of the *singles* within a *coincidence* to generate a *sequence coincidence*:

> 中文：CCMod 中包含了重合序列重建 (CSR) 模块。它是一个*巧合*处理器，它修改*巧合*内*单个*的顺序以生成*序列巧合*：

    /gate/digitizer/sequenceCoincidence/insert [name]

Different policies have been implemented to order the *singles* within a *coincidence*: randomly, by increasing single time-stamp value (ideal), axial distance to the source (first scatterer then absorber) or deposited energy. Those policies can be selected using the following commands.:

> 中文：已经实施了不同的策略来在“重合”内对“单个”进行排序：随机地，通过增加单个时间戳值（理想）、到source的轴向距离（第一个散射体然后是吸收体）或沉积能量。可以使用以下命令选择这些策略：

    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy randomly
    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy singlesTime
    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy axialDist2Source
    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy lowestEnergyFirst

In addition, a policy based on the so-called revan analyzer from Megalib (Zoglauer et al. 2008), known as Classic Coincidence Sequence Reconstruction (CCSR) has been included. .. (It is disabled from the messenger since the the errors in energy and posiiton are not properly included in the pulses)

> 中文：此外，还包括基于 Megalib 的所谓 revan 分析器（Zoglauer 等人，2008 年）的策略，称为经典巧合序列重建 (CCSR)。 ..（由于能量和位置的错误未正确包含在脉冲中，因此从信使中禁用）

> /gate/digitizer/sequenceCoincidence/\[name\]/setSequencePolicy revanC_CSR

> /gate/digitizer/sequenceCoincidence/\[名称\]/setSequencePolicy revanC_CSR

<a id="data-output-数据输出-2"></a>
# Data output

**中文：数据输出**

Output data is saved using the following command:

> 中文：使用以下命令保存输出数据：

    /gate/actor/[Actor Name]/save   [FileName]

Data can be saved in .npy, .root or .txt format. The format is taken from the extension included in the chosen FileName. The information of the *Hits*, *Singles*, *Coincidences* and Coincidence chains can be stored:

> 中文：数据可以保存为 .npy、.root 或 .txt 格式。该格式取自所选FileName中包含的扩展名。可以存储 *Hits*、*Singles*、*Coincidences* 和 Coincidence 链的信息：

    /gate/actor/[Actor Name]saveHitsTree         [1/0]                  
    /gate/actor/[Actor Name]/saveSinglesTree       [1/0]                 
    /gate/actor/[Actor Name]/saveCoincidencestTree     [1/0]              
    /gate/actor/[Actor Name]/saveCoincidenceChainsTree  [1/0] 

For each data format (*Hits*, *Singles*, *Coincidences*, processed coincidence name) a new file is generated with the label of the data included. For examples if the FileName is test.root, then *Singles* are saved in the file called test_singles.root.

> 中文：对于每种数据格式（*Hits*、*Singles*、*Coincidences*、已处理的重合名称），都会生成一个包含数据标签的新文件。例如，如果FileName是test.root，那么*单曲*将保存在名为test_singles.root的文件中。

Most of the information in the output file can be enabled or disabled by the user. For example, the information of the energy deposition can be disabled using the following command:

> 中文：输出文件中的大部分信息可由用户启用或禁用。例如，可以使用以下命令禁用能量沉积的信息：

    /gate/actor/[Actor Name]/enableEnergy 0

An additional file with electron escape information can be stored:

> 中文：可以存储带有电子逃逸信息的附加文件：

    /gate/actor/CC_digi_BB/saveEventInfoTree            [1/0]

If this option is enabled and the chosen general FileName is for example *test.root*, a new file *test_eventGlobalInfo.root* is generated. For each electron that goes through a SD volume, a flag that indicates if the electron enters or exits the volume, the SD detector volume name, the energy of the electron, the eventID and the runID are stored.

> 中文：如果启用此选项并且所选的常规FileName例如为*test.root*，则会生成新文件*test_eventGlobalInfo.root*。对于穿过SD、volume的每个电子，存储一个指示电子是否进入或退出volume的标志、SD探测器volume名称、电子能量、事件ID和运行ID。

<a id="optional-additional-source-information-可选的附加source信息"></a>
## Optional additional source information

**中文：可选的附加source信息**

*Hits* and *Singles* contain information about the source, i.e. energy and particle type (PDGEncoding). When an ion source is employed, instead of the information of the ion, the information associated with one of the particles emitted in the decays can be of interest. An extra option has been included in the actor that allows to specify the parentID of the particle that is going to be considered as *source*. By default, this option is disabled. It can be enabled using the following command:

> 中文：*热门歌曲*和*单曲*包含有关source、i.e的信息。能量和粒子类型（PDGEncoding）。当使用离子source时，与衰变中发射的粒子之一相关的信息而不是离子的信息可能是令人感兴趣的。 actor 中包含一个额外选项，允许指定将被视为 *source* 的粒子的 ParentID。默认情况下，此选项处于禁用状态。可以使用以下命令启用它：

    /gate/actor/[Actor Name]/specifysourceParentID 0/1

When the option is enabled (it is set to 1), a text file must be included with a column of integers corresponding to the parentIDs of the particles that are going to be considered as primaries:

> 中文：启用该选项（设置为 1）时，文本文件中必须包含一列整数，这些整数对应于将被视为原色的粒子的 ParentID：

    /gate/actor/[Actor Name]/parentIDFileName  [text file name]

For example, in the case of a 22Na source, we are interested in the 1274 keV emitted gamma-ray and the annihilation photons that can be identified using a value for the parentID of 2 and 4 respectively (at least using livermore or em opt4 physics list).

> 中文：例如，在 22Na source 的情况下，我们对 1274 keV 发射的伽马射线和湮灭光子感兴趣，这些光子可以分别使用 ParentID 值 2 和 4 进行识别（至少使用livermore 或 em opt4 物理列表）。

<a id="offline-processing-离线处理"></a>
# Offline processing

**中文：离线处理**

Be aware that only .root extension output files can be processed offline. The following executables:

> 中文：请注意，只有 .root 扩展名输出文件可以脱机处理。以下可执行文件：

- GateDigit_hits_digitizer
- GateDigit_singles_sorter
- GateDigit_coincidence_processor

中文：
- GateDigit_hits_digitizer
- GateDigit_singles_sorter
- GateDigit_coincidence_processor

perform respectively an offline digitization, an offline sorter and an offline sequence coincidence reconstruction. In order to use these executables during GATE compilation GATE_COMPILE_GATEDIGIT must be set to ON.

> 中文：分别进行离线数字化、离线排序和离线序列重合重建。为了在GATE编译期间使用这些可执行文件，GATE_COMPILE_GATEDIGIT必须设置为ON。

<!-- Source: third_party_reconstruction_software.rst -->

<a id="third-party-reconstruction-software-第三方重建软件"></a>
# Third-party reconstruction software

**中文：第三方重建软件**

Several third-party software can be used to reconstruct images from output of GATE simulations. Here a list (without any particular order).

> 中文：多个第三方软件可用于根据GATE模拟的输出重建图像。这是一个列表（没有任何特定顺序）。

- STIR
- Castor
- OMEGA
- RTK

中文：
- STIR
- 蓖麻
- OMEGA
- RTK

<!-- Source: radiotherapy_and_dosimetry_applications.rst -->

<a id="radiotherapy-and-dosimetry-applications-放射治疗和剂量测定应用"></a>
# Radiotherapy and dosimetry applications

**中文：放射治疗和剂量测定应用**

list of [exercises](https://davidsarrut.pages.in2p3.fr/gate-exercices-site/) and [examples](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry)

> 中文：[练习](https://davidsarrut.pages.in2p3.fr/gate-exercices-site/) 和 [示例](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry) 列表

<!-- Source: general_concept_radiotherapy.rst -->

<a id="radiotherapy-general-concept-放射治疗一般概念"></a>
# Radiotherapy General Concept

**中文：放射治疗一般概念**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="general-concept-一般概念-2"></a>
## General concept

**中文：一般概念**

The Radiotherapy and Dosimetry reference paper *GATE V6: a major enhancement of the GATE simulation platform enabling modelling of CT and radiotherapy* is available [here](http://www.opengatecollaboration.org/sites/default/files/Jan2011.pdf). If you are interested in Gate simulations in a clinical environment for light ion beam radiotherapy, then you may want to have a look at [GateRTion](http://www.opengatecollaboration.org/GateRTion)

> 中文：放射治疗和剂量测定参考文件 *GATE V6：GATE simulation 平台的重大增强，可对 CT 和放射治疗*进行建模，可在[此处](http://www.opengatecollaboration.org/sites/default/files/Jan2011.pdf)获取。如果您对轻离子束放射治疗临床环境中的门模拟感兴趣，那么您可能需要看看 [GateRTion](http://www.opengatecollaboration.org/GateRTion)

A **list of radionuclides** is availabe at [NUCLEIDE.ORG](http://www.nucleide.org/DDEP_WG/DDEPdata.htm).

> 中文：**放射性核素清单**可在 [NUCLEIDE.ORG](http://www.nucleide.org/DDEP_WG/DDEPdata.htm) 处获取。

The concept of Actors is very important for the simulation of radiotherapy treatments and dosimetry. `tools_to_interact_with_the_simulation_actors-label` and `filters-label` are tools which allow to interact with the simulation. They can collect information during the simulation, such as energy deposit, number of particles created in a given volume, etc. They can also modify the behavior of the simulation. There are different types of actors which collect different types of information, however some commands and behavior are common to all actors. To use selection criteria, it is possible to add filters.

> 中文：Actors 的概念对于放射治疗和剂量测定的simulation 非常重要。 `tools_to_interact_with_the_simulation_actors-label`和`filters-label`是允许与simulation交互的工具。他们可以在simulation期间收集信息，例如能量沉积、给定volume中产生的粒子数量等。他们还可以修改simulation的行为。 actors 有不同类型，它们收集不同类型的信息，但是某些命令和行为对于所有 actors 都是通用的。要使用选择标准，可以添加filters。

<a id="insert-a-ct-image-in-the-therapy-simulation-在治疗simulation中插入ct图像"></a>
## Insert a CT image in the therapy simulation

**中文：在治疗simulation中插入CT图像**

For a realistic radiotherapy simulation, one wants to use a patient CT image as the voxelized phantom. For that, the following steps must be followed.

> 中文：对于真实的放射治疗simulation，人们希望使用患者CT图像作为体素化模型。为此，必须遵循以下步骤。

<a id="step1-convert-dicom-image-to-analyze-image-file-format-步骤1-将dicom图像转换为analyze图像文件格式"></a>
### Step1: convert Dicom image to Analyze image file format

**中文：步骤1：将Dicom图像转换为Analyze图像文件格式**

The [vv, the 4D Slicer](https://www.creatis.insa-lyon.fr/rio/vv) software can be used for this purpose. It opens the DICOM image and saves it as a header plus raw data. It can also resample the image.

> 中文：[vv，4D Slicer](https://www.creatis.insa-lyon.fr/rio/vv) 软件可用于此目的。它打开DICOM图像并将其保存为标题和原始数据。它还可以对图像重新采样。

<a id="step2-define-hu-to-materials-conversion-步骤2-定义hu到材料转换"></a>
### Step2: define HU to materials conversion

**中文：步骤2：定义HU到材料转换**

The following macro can be used to generate Hounsfield Unit (HU) to material conversion:

> 中文：以下宏可用于生成亨斯菲尔德单位 (HU) 到材质的转换：

    /gate/HounsfieldMaterialGenerator/SetMaterialTable                       MaterialsTable.txt
    /gate/HounsfieldMaterialGenerator/SetDensityTable                        DensitiesTable.txt
    /gate/HounsfieldMaterialGenerator/SetDensityTolerance                    0.1 g/cm3
    /gate/HounsfieldMaterialGenerator/SetOutputMaterialDatabaseFilename   myimage-HUmaterials.db
    /gate/HounsfieldMaterialGenerator/SetOutputHUMaterialFilename            myimage-HUmat.txt
    /gate/HounsfieldMaterialGenerator/Generate

<a id="step3-insert-image-as-a-volume-步骤3-插入图像作为volume"></a>
### Step3: insert image as a volume

**中文：步骤3：插入图像作为volume**

Example:

> 中文：例子：

    /gate/world/daughters/name                    patient
    /gate/world/daughters/insert                  ImageNestedParametrisedVolume
    /gate/patient/geometry/SetImage               myimage.hdr
    /gate/geometry/setMaterialDatabase            myimage-HUmaterials.db
    /gate/patient/geometry/SetHUToMaterialFile    myimage-HUmat.txt
    /gate/patient/placement/setTranslation        0 0 0 mm

<a id="dose-distribution-dosimetry-剂量分布-剂量测定"></a>
## Dose distribution (Dosimetry)

**中文：剂量分布（剂量测定）**

GATE allows to simulate the dose distribution in a phantom during radiotherapy (therapy with photons) and hadrontherapy (therapy with hadrons : proton, Carbon...). It also allows to perform other radiation simulations such as brachytherapy, dose deposited during x-ray imaging... `RadiotherapyWithGATE` shows an example of a dose distribution map obtained after radiotherapy treatment on a phantom.

> 中文：GATE 允许模拟放射治疗（光子治疗）和强子治疗（强子治疗：质子、碳...）期间体模中的剂量分布。它还允许执行其他辐射模拟，例如近距离放射治疗、X 射线成像过程中沉积的剂量...`RadiotherapyWithGATE` 显示了在体模上进行放射治疗后获得的剂量分布图的示例。

![Figure 1: RadiotherapyWithGATE](../figures/RadiotherapyWithGATE.png)

*Dose distribution after radiotherapy treatment on a phantom.*

> 中文：*对体模进行放射治疗后的剂量分布。*

The `dose_measurement_doseactor-label` is the tool that is used to store the **deposited dose in a 3D matrix** which size and resolution can be specified. It can also be used for 1D and 2D dose maps. It can store *dose*, *edep* or *number of hits* and computes associated statistical uncertainty. The **DoseActor** is attached to a volume which can be voxelized or not.

> 中文：`dose_measurement_doseactor-label` 是用于将**沉积剂量存储在 3D 矩阵**中的工具，可以指定其大小和分辨率。它还可用于一维和二维剂量图。它可以存储*剂量*、*edep* 或*命中次数*并计算相关的统计不确定性。 **DoseActor** 附加到 volume，可以进行体素化，也可以不进行体素化。

<!-- Source: beam_modelling.rst -->

<a id="beam-modelling-梁建模"></a>
# Beam modelling

**中文：梁建模**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="photon-beam-linac-光子束-linac"></a>
## Photon beam : LINAC

**中文：光子束：LINAC**

A realistic photon beam in a multilayer phantom can be modelled using GATE. The phantom is irradiated with a photon beam, originating from a uniform point source at a certain distance from the phantom surface and collimated at the surface of the phantom using `kill_track-label`. The energy spectrum of the point source is modelled using the configurations of a VARIAN Clinac for example. The depth dose distribution was calculated along the central axis with a 1D `dose_measurement_doseactor-label`. The production threshold can be set to different values in the world and in the phantom for electrons, positrons and photons.

> 中文：多层体模中的真实光子束可以使用GATE进行建模。用光子束照射模型，该光子束源自距模型表面一定距离的均匀点source，并使用`kill_track-label`在模型表面准直。例如，点 source 的能谱是使用 VARIAN Clinac 的配置进行建模的。沿中心轴使用 1D `dose_measurement_doseactor-label` 计算深度剂量分布。对于电子、正电子和光子，可以将生产阈值设置为现实世界和幻影中的不同值。

![Figure 1: LINAC](../figures/LINAC.png)

*LINAC*

> 中文：*LINAC*

<a id="hadron-therapy-application-强子治疗应用"></a>
## Hadron therapy application

**中文：强子治疗应用**

As an example of a hadron therapy application, we simulate a **C12** scanning **pencil beam** irradiation of an artificial spherical target inside a patient CT image. The treatment plan comprised different pencil beams. `DoseDepositedCarbonIonBeamInCT` illustrates the dose deposition measured using GATE.

> 中文：作为强子治疗应用的一个例子，我们模拟了对患者CT图像内的人造球形目标的**C12**扫描**笔形束**照射。治疗计划包括不同的笔形束。 `DoseDepositedCarbonIonBeamInCT`说明了使用GATE测量的剂量沉积。

![Figure 2: DoseDepositedCarbonIonBeamInCT](../figures/DoseDepositedCarbonIonBeamInCT.png)

*Dose deposited by a carbon ion beam inside a CT image of a thorax. The colour scale is a warm metal scale, with high values (white) corresponding to high-dose deposit and low values (blue) corresponding to low-dose deposit.*

> 中文：*碳离子束沉积在 CT 胸部图像内的剂量。色标是暖金属色标，高值（白色）对应于高剂量沉积，低值（蓝色）对应于低剂量沉积。*

<a id="in-beam-pet-modelling-光束内pet建模"></a>
## In-beam PET modelling

**中文：光束内PET建模**

GATE is able to jointly model radiation therapy and emission tomography in order to monitor the deposited dose for a C12 treatment using PET imaging as shown in `PETmonitoringOfDose`. It models the Carbon beam, the nuclear fragmentation, the β+ emitters, back to back photon and dose monitoring!

> 中文：GATE能够联合模拟放射治疗和发射断层扫描，以便使用PET成像监测C12治疗的沉积剂量，如`PETmonitoringOfDose`所示。它对碳束、核碎片、β+发射器、背靠背光子和剂量监测进行建模！

![Figure 3: PETmonitoringOfDose](../figures/PETmonitoringOfDose.png)

*Monitoring of the deposited dose using PET imaging for a C12 treatment.*

> 中文：*使用 PET 成像监测 C12 治疗的沉积剂量。*

A 4D CT patient scan was used to define the numerical phantom. A three **beam treatment** plan was modelled with a total production of 3 beams of 10e9 C12 ions. Each beam was composed of 195 independent spots with 42 different incident energies between 175 and 230 MeV/u. All **hadronic and electromagnetic processes** were included in the simulation. Positron range and annihilation photon pair acollinearity were taken into account. A model of the **Siemens HR+ PET system** was used to simulate a 20 min static acquisition starting immediately after the irradiation. PET data were normalized, corrected for attenuation using an attenuation map derived from the CT, and reconstructed using 3D back projection. The simulation was performed in less than 24 h on a cluster of 1000 Intel Nehalem 2.93 GHz CPUs. `DoseDistributionCarbonAndOxygen` shows the reconstructed PET images. It suggests that the C11 activity distribution contains most information regarding the location of the Spread Out Bragg Peak (SOBP), while the O15 activity might be relevant to derive information about the dose to normal tissues.

> 中文：使用 4D CT 患者扫描来定义数字模型。三**射束治疗**计划通过总共产生 3 个 10e9 C12 离子束进行建模。每个光束由 195 个独立光点组成，具有 175 至 230 MeV/u 之间的 42 种不同入射能量。所有**强子和电磁过程**都包含在simulation中。考虑了正电子射程和湮灭光子对的共线性。 **西门子HR+PET系统**模型用于模拟照射后立即开始的 20 分钟静态采集。 PET数据被归一化，使用源自CT的衰减图校正衰减，并使用3D反投影重建。 simulation 在 1000 个 Intel Nehalem 2.93 GHz CPUs 集群上在不到 24 小时内完成。 `DoseDistributionCarbonAndOxygen` 显示重建的PET 图像。它表明 C11 活性分布包含有关展开布拉格峰 (SOBP) 位置的大部分信息，而 O15 活性可能与获取有关正常组织剂量的信息相关。

![Figure 4: DoseDistributionCarbonAndOxygen](../figures/DoseDistributionCarbonAndOxygen.png)

*(a)Dose distribution simulated for a C12 irradiation inside a CT image of a thorax. (b) Simulated PET image of the resulting C11 isotope distribution. (c) Simulated PET image of the O15 isotope distribution.*

> 中文：*(a) CT 胸部图像内 C12 照射模拟的剂量分布。 (b) 生成的 C11 同位素分布的模拟PET图像。 (c) O15 同位素分布的模拟PET图像。*

<!-- Source: thermal_therapy_application.rst -->

<a id="thermal-therapy-application-热疗应用"></a>
# Thermal therapy application

**中文：热疗应用**

<!-- Source: nanoparticle_mediated_hyperthermia.rst -->

<a id="nanoparticle-mediated-hyperthermia-纳米粒子介导的热疗"></a>
# Nanoparticle mediated hyperthermia

**中文：纳米粒子介导的热疗**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="pre-requisite-先决条件"></a>
## Pre-requisite

**中文：先决条件**

To use the nanoparticle mediated hyperthermia capabilities of GATE, you have to install ITK and turn the CMake flag GATE_USE_ITK to ON in the configuration process using ccmake. Please find detailed instructions here: `installation_guide-label`

> 中文：要使用GATE的纳米粒子介导的热疗功能，您必须安装ITK并使用ccmake在配置过程中将CMake标志GATE_USE_ITK转为ON。请在此处找到详细说明：`installation_guide-label`

<a id="theory-理论"></a>
## Theory

**中文：理论**

<a id="optical-photon-deposited-energy-map-光学光子沉积能量图"></a>
### Optical photon deposited energy map

**中文：光学光子沉积能量图**

The optical photons emitted by an illumination light (i.e. laser) will be absorbed by the tissues (*OpticalAbsorption process*) or/and by a tissue loaded with a certain concentration of nanoparticles (*NanoAbsorption process*).

> 中文：照明光（i.e.激光）发射的光学光子将被组织（*OpticalAbsorption过程*）或/和负载一定浓度纳米粒子的组织吸收（*NanoAbsorption过程*）。

In GATE, the optical photon is transported following a step length which is randomly sampled using the mean free path of each physics process associated to the optical photon. The mean free path of the optical photon interaction with the *nanoparticle-infused* medium is $`L_a`$. The inverse of the absorption length is referred to as the absorption coefficient ($`\mu_a`$) and is a function of the density of nanoparticles in the medium (N in m-3) and the nanoparticle absorption cross-section area ($`C_{abs}`$ in m²) : $`\mu_a = N \times C_{abs}`$.

> 中文：在GATE中，光学光子按照使用与光学光子相关的每个物理过程的平均自由程随机采样的步长进行传输。光学光子与*注入纳米颗粒*介质相互作用的平均自由程为$`L_a`$。吸收长度的倒数称为吸收系数 ($`\mu_a`$)，它是介质中纳米颗粒密度（N，以 m-3 为单位）和纳米颗粒吸收横截面积（$`C_{abs}`$，以 m² 为单位）的函数：$`\mu_a = N \times C_{abs}`$。

<a id="pennes-bioheat-model-and-the-analytical-solution-pennes生物热模型及解析解"></a>
### Pennes bioheat model and the analytical solution

**中文：Pennes生物热模型及解析解**

The mathematical model that describes the thermal behavior in biological perfused tissues is the Pennes bioheat model :

> 中文：描述生物灌注组织中热行为的数学模型是 Pennes 生物热模型：

$`\frac{\partial T(x,y,z,t)}{\partial t} = \frac{k}{\rho c} \nabla^2 T(x,y,z,t) + \frac{\rho_b c_b}{\rho c} w_b [T_a(x,y,z,t)-T(x,y,z,t)] + Q(x,y,z,t)`$

> 中文：$`\frac{\partial T(x,y,z,t)}{\partial t} = \frac{k}{\rho c} \nabla^2 T(x,y,z,t) + \frac{\rho_b c_b}{\rho c} w_b [T_a(x,y,z,t)-T(x,y,z,t)] + Q(x,y,z,t)`$

where $`Q`$ represents the energy deposition by any external heat source such as the metabolic heat production in the tissue and is considered to be 0.

> 中文：其中$`Q`$表示任何外部热量source的能量沉积，例如组织中的代谢热产生，并被视为0。

The first term of the equation describes the transfer of energy between objects in contact (i.e. conduction); the second term accounts for the effects of blood perfusion in tissues. $`k, \rho`$ and $`c`$ are the biological tissue thermal conductivity, density and specific heat. Values for blood are given by $`\rho_b`$ and $`c_b`$; $`w_b`$ is the tissue blood perfusion rate which represents the volume of fluid (i.e. blood) that passes per unit time and per tissue volume. $`T_a`$ is the temperature of blood in the main arteries and $`T(x,y,z,t)`$ is the local tissue temperature. Pennes equation is solved analytically via Fourier transformations and convolution theorem. The analytical solution to the Pennes bioheat equation is

> 中文：方程的第一项描述了接触物体之间的能量传递（i.e.传导）；第二项解释了组织中血液灌注的影响。 $`k, \rho`$ 和$`c`$ 是生物组织的热导率、密度和比热。血液的价值由 $`\rho_b`$ 和 $`c_b`$ 给出； $`w_b`$ 是组织血液灌注率，代表每单位时间和每个组织volume通过的液体（i.e.血液）volume。 $`T_a`$ 是主动脉中的血液温度，$`T(x,y,z,t)`$ 是局部组织温度。 Pennes 方程通过傅立叶变换和Volume积定理进行解析求解。 Pennes 生物热方程的解析解为

$`T(x,y,z,t) = [T(x,y,z,0)-T_a] \otimes \frac{1}{(4\pi K_1 t)^{3/2}} e^{{x^2+y^2+z^2}/4K_1t} \times e^{-K_2t} + T_a`$

> 中文：$`T(x,y,z,t) = [T(x,y,z,0)-T_a] \otimes \frac{1}{(4\pi K_1 t)^{3/2}} e^{{x^2+y^2+z^2}/4K_1t} \times e^{-K_2t} + T_a`$

with $`K_1 = \frac{k}{\rho c}`$ the tissue thermal diffusivity.

> 中文：$`K_1 = \frac{k}{\rho c}`$ 为组织热扩散率。

The solution of the diffusion equation is equivalent to convolving the initial conditions (3D energy map) with a Gaussian with a standard deviation $`\sigma = \sqrt{2t K_1}`$. The blood perfusion term appears as an exponential function. The implementation of the heat diffusion in GATE is performed using the *Insight Segmentation and Registration Toolkit* (ITK) which is an open-source, cross-platform system that provides developers with an extensive suite of tools for image analysis.

> 中文：扩散方程的解相当于将初始条件（3D 能量图）与标准差 $`\sigma = \sqrt{2t K_1}`$ 的高斯函数进行Volume积。血液灌注项显示为指数函数。 GATE 中的热扩散是使用 *Insight 分割和配准工具包* (ITK) 执行的，该工具包是一个开放式source、跨平台系统，为开发人员提供了广泛的图像分析工具套件。

<a id="hybrid-monte-carlo-and-analytical-simulation-a-dynamic-process-混合蒙特卡罗和分析simulation-动态过程"></a>
### Hybrid Monte-Carlo and analytical simulation: a dynamic process

**中文：混合蒙特卡罗和分析simulation：动态过程**

During light illumination of a biological tissue, the thermal heat produced by the optical photons deposited energy does not accumulate locally in the tissue; it diffuses in biological tissues during illumination. This dynamic effect has been taken into account in the GATE code. The n seconds light illumination simulation is sampled into p time frame 3D images by setting the simulation parameter *setNumberOfTimeFrames* to p. Each of the p sample images is diffused for a duration of \[1, 2, ..., p-1\] x n/p seconds. The final voxelized image illustrating the heat distribution in the tissues at the end of the illumination time is obtained by adding all diffused images to the last n/p seconds illumination image. This thermal energy (or heat) map will then diffuse in the biological tissues by setting the simulation parameter *setDiffusionTime* to the value of interest. At a certain point in time after the initial temperature boost induced by nanoparticles, the temperature of the tissues will go back to its initial value due to diffusion. This boundary condition is taken into account in a post processing-step of the GATE simulation.

> 中文：在生物组织的光照射期间，由光学光子沉积能量产生的热量不会在组织中局部积聚；它在光照期间在生物组织中扩散。 GATE 代码中已考虑到这种动态效应。通过将simulation参数*setNumberOfTimeFrames*设置为p，将n秒光照明simulation采样为p个时间帧3D图像。每个 p 个样本图像的扩散持续时间为 \[1, 2, ..., p-1\] x n/p 秒。通过将所有漫射图像添加到最后 n/p 秒的照明图像中，获得说明照明时间结束时组织中的热量分布的最终体素化图像。然后，通过将simulation参数*setDiffusionTime*设置为感兴趣的值，该热能（或热量）图将在生物组织中扩散。在纳米颗粒引起初始温度升高后的某个时间点，组织的温度将由于扩散而回到其初始值。在GATEsimulation的后处理步骤中考虑了该边界条件。

<a id="illustration-of-the-heat-diffusion-3d-map-obtained-by-the-thermalactor-thermalactor-获得的热扩散-3d-图的图示"></a>
## Illustration of the heat diffusion 3D map obtained by the ThermalActor

**中文：ThermalActor 获得的热扩散 3D 图的图示**

In the following example, a cubic phantom made of a material defined with an absorption length $`L_a`$ and a thermal diffusivity is illuminated by a light source of optical photons with a certain photon flux (i.e. counts per second). The source direction is set perpendicular and positioned towards the phantom surface.

> 中文：在下面的示例中，由吸收长度 $`L_a`$ 和热扩散率定义的材料制成的立方模型被具有一定光子通量（i.e每秒计数）的光学光子source 的光照亮。 source方向设置为垂直并朝向模型表面定位。

![Figure 1: ValidationGateMatlab-benchmark-wiki](../figures/ValidationGateMatlab-benchmark-wiki.png)

*ThermalActor*

> 中文：*ThermalActor*

The *ThermalActor* provides the 3D map of the deposited optical photon energy which has diffused during illumination. The actor outputs the following images :

> 中文：*ThermalActor* 提供了在照明过程中扩散的沉积光学光子能量的 3D 图。 actor 输出以下图像：

- FinalAbsorptionMap.img/hdr \<= The image at the end of the light illumination (photon energy diffuses during illumination)
- FinalHeatDiffusionMap.img/hdr \<= The image after a certain diffusion time following the end of the light illumination

中文：
- FinalAbsorptionMap.img/hdr \<= 光照结束时的图像（光照期间光子能量扩散）
- FinalHeatDiffusionMap.img/hdr \<= 光照结束后一定扩散时间后的图像

<a id="command-lines-命令行-2"></a>
## Command lines

**中文：命令行**

Example:

> 中文：例子：

    /gate/actor/addActor ThermalActor                 MyActor
    /gate/actor/MyActor/save                          3DMap.hdr
    /gate/actor/MyActor/attachTo                      phantom
    /gate/actor/MyActor/stepHitType                   random
    /gate/actor/MyActor/setPosition                   0. 0. 0. cm
    /gate/actor/MyActor/setVoxelSize                  0.5 0.5 0.5 mm

    Tissue thermal property : 
    /gate/actor/MyActor/setThermalDiffusivity         0.32 mm<sup>2</sup>/s

Density and heat capacity should just be in the same unit for both blood and tissue. In the following example, the density is in kg/mm3 and the heat capacity in mJ kg-1 C-1:

> 中文：对于血液和组织来说，密度和热容量应该采用相同的单位。在以下示例中，密度单位为 kg/mm3，热容量单位为 mJ kg-1 C-1：

    /gate/actor/MyActor/setBloodDensity               1.06E-6
    /gate/actor/MyActor/setBloodHeatCapacity          3.6E6
    /gate/actor/MyActor/setTissueDensity              1.04E-6
    /gate/actor/MyActor/setTissueHeatCapacity         3.65E6
    /gate/actor/MyActor/setBloodPerfusionRate         0.004

    /gate/actor/MyActor/setDiffusionTime              5 s
    /gate/actor/MyActor/setNumberOfTimeFrames         5

<!-- Source: parallel_computing.rst -->

<a id="parallel-computing-并行计算"></a>
# Parallel computing

**中文：并行计算**

<!-- Source: how_to_use_gate_on_a_cluster.rst -->

<a id="how-to-use-gate-on-a-cluster-如何在集群上使用-gate"></a>
# How to use Gate on a Cluster

**中文：如何在集群上使用 Gate**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

To reduce the overall computing time of GATE experiments, a parallel computing platform for running simulations in a cluster of computers was developed which significantly shortens the setup time and provides fast data output handling. To use Gate in cluster mode you need 3 components:

> 中文：为了减少GATE实验的总体计算时间，开发了一个用于在计算机集群中运行模拟的并行计算平台，该平台显着缩短了设置时间并提供快速的数据输出处理。要在集群模式下使用 Gate，您需要 3 个组件：

- The job splitter (gjs)
- The file merger (gjm)
- A cluster aware version of Gate

中文：
- 作业分配器 (gjs)
- 文件合并(gjm)
- Gate 的集群感知版本

<a id="installation-of-the-job-splitter-gjs-安装作业分配器-gjs"></a>
## Installation of the job splitter (gjs)

**中文：安装作业分配器 (gjs)**

The job splitter can be installed in the same directory as Gate. Two environment variables are already added to the environment file used to compile Gate (but you can customize them):

> 中文：作业分割器可以安装在与 Gate 相同的目录中。用于编译 Gate 的环境文件中已经添加了两个环境变量（但您可以自定义它们）：

    export GC_DOT_GATE_DIR=/somedir/
    export GC_GATE_EXE_DIR=/somedir/bin/Linux-g++/

The first variable indicates the location of a hidden directory called .Gate. The directory will contain the split macros for each part of the simulation. Even when splitting the same macro several times, a new directory will be created for each instance (with an incremental number). In normal circumstances, one does not need to look into it. In case of an error, it can be used to run only a specific part of a simulation again (See `what_about_errors-label`).

> 中文：第一个变量指示名为 .Gate 的隐藏目录的位置。该目录将包含simulation每个部分的分割宏。即使多次分割同一个宏，也会为每个实例创建一个新目录（带有增量编号）。一般情况下，无需深究。如果出现错误，它可以用于再次运行simulation的特定部分（参见`what_about_errors-label`）。

The second environment variable indicates the location of the job splitter executable. As the Gate environment file will be used to compile the job splitter source code, the executable will likely be located in the same directory as the Gate executable.

> 中文：第二个环境变量指示作业拆分器可执行文件的位置。由于 Gate 环境文件将用于编译作业分割器source代码，因此可执行文件可能位于与 Gate 可执行文件相同的目录中。

To install, load the Gate/Geant4 environment variables, go to the job splitter directory (bash example):

> 中文：要安装，请加载 Gate/Geant4 环境变量，转到作业分割器目录（bash 示例）：

    source env_gate.sh
    cd jobsplitter
    make

By default, the executable will be created in the jobsplitter directory. If the GATEHOME variable is correctly defined, the executable will also be copied in the same directory as the Gate executable (same for the dynamic library).

> 中文：默认情况下，可执行文件将在 jobsplitter 目录中创建。如果正确定义了GATEHOME变量，可执行文件也将被复制到与 Gate 可执行文件相同的目录中（动态库也相同）。

<a id="installation-of-the-file-merger-gjm-安装文件合并-gjm"></a>
## Installation of the file merger (gjm)

**中文：安装文件合并（gjm）**

To install, it is the same way, go to the file merger directory and compile (bash example):

> 中文：安装也是同样的方法，进入文件合并目录并编译（bash示例）：

    cd filemerger
    make

The file merger executable is located in the current directory (and will also be copied in the Gate bin directory as for the gjs program).

> 中文：文件合并可执行文件位于当前目录中（对于 gjs 程序，也将复制到 Gate bin 目录中）。

<a id="preparing-your-macro-准备你的宏"></a>
## Preparing your macro

**中文：准备你的宏**

The cluster software should be able to handle all GATE macros. However, only ROOT is currently supported as an output format for the gjm program. So be aware that other output formats cannot yet be merged with the gjm program and you will have to do this on your own (but it is usually quite simple ~ addition or mean most of the time).

> 中文：集群软件应该能够处理所有GATE宏。但是，目前仅支持 ROOT 作为 gjm 程序的输出格式。因此请注意，其他输出格式尚无法与 gjm 程序合并，您必须自己执行此操作（但通常非常简单〜大多数情况下是添加或意味着）。

If an isotope with a shorter half life than the acquisition time is simulated, then it may be useful to specify the half life in your macro as follows:

> 中文：如果模拟半衰期短于采集时间的同位素，则在宏中指定半衰期可能会很有用，如下所示：

    /gate/cluster/setTimeSplitHalflife 6600. s

This way, the CPU time will be approximately equal for each job.

> 中文：这样，每个作业的 CPU 时间将大致相等。

In planning simulation time, it is important to be aware that Gate simulations currently seem to benefit only from the addition of physical CPUs. A computer with 8 hyper-threaded physical CPU cores (16 logical CPUs) will have the same computational efficiency if 8 processes are run simultaneously as it would with 16 simultaneous processes.

> 中文：在规划simulation时间时，重要的是要意识到门模拟目前似乎只能从物理CPUs的添加中受益。如果同时运行 8 个进程，则具有 8 个超线程物理 CPU 核心（16 个逻辑 CPUs）的计算机将具有与同时运行 16 个进程相同的计算效率。

<a id="using-the-job-splitter-使用作业分配器"></a>
## Using the job splitter

**中文：使用作业分配器**

To view information regarding general usage, you can run the job splitter executable without any options:

> 中文：要查看有关一般用法的信息，您可以运行作业拆分器可执行文件，不带任何选项：

    +-------------------------------------------+
    | gjs -- The GATE cluster job macro spliter |
    +-------------------------------------------+

    Usage: gjs [-options] your_file.mac

    Options (in any order):
    -a value alias             : use any alias
    -numberofsplits, -n   n    : the number of job splits; default=1
    -clusterplatform, -c  name : the cluster platform, name is one of the following:
                                 openmosix - condor - openPBS - xgrid
                                 This executable is compiled with condor as default

    -openPBSscript, os         : template for an openPBS script 
                                 see the example that comes with the source code (script/openPBS.script)
                                 overrules the environment variable below

    -condorscript, cs          : template for a condor submit file
                                 see the example that comes with the source code (script/condor.script)
    -v                         : verbosity 0 1 2 3 - 1 default 

    Environment variables:
    GC_DOT_GATE_DIR  : indicates the .Gate directory for splitted mac files
    GC_GATE_EXE_DIR  : indicates the directory with the Gate executable
    GC_PBS_SCRIPT : the openPBS template script (!optionnal variable!)

    Usage (bash):
      export GC_DOT_GATE_DIR=/home/user/gatedir/
      export GC_GATE_EXE_DIR=/home/user/gatedir/bin/Linux-g++/

    Examples:
      gjs -numberofsplits 10 -clusterplatform openmosix macro.mac
      gjs -numberofsplits 10 -clusterplatform openmosix -a /somedir/rootfilename ROOT_FILE macro.mac
      gjs -numberofsplits 10 -clusterplatform openPBS -openPBSscript /somedir/script macro.mac
      gjs -numberofsplits 10 -clusterplatform xgrid macro.mac
      gjs -numberofsplits 10  /somedir/script macro.mac

The supported platforms are currently: openMosix, openPBS, Condor and Xgrid.

> 中文：目前支持的平台有：openMosix、openPBS、Condor 和 Xgrid。

Let's take openMosix as an example:

> 中文：我们以 openMosix 为例：

    gjs -numberofsplits 5 -clusterplatform openmosix macro.mac  

The job splitter will subdivide the simulation macro into fully resolved, non-parameterized macros. In this case there are 5 such macros. They are located in the .Gate directory, as specified by the GC_DOT_GATE_DIR environment variable.

> 中文：作业分割器会将simulation宏细分为完全解析的非参数化宏。在本例中，有 5 个这样的宏。它们位于 .Gate 目录中，由GC_DOT_GATE_DIR环境变量指定。

A list of all the data output options is given after successful completion, as well as a list of all activated actors. The user is asked to clearly enable each needed output module and to give them an output file name. It is the same for actors. Remember that by default, no output module nor actor is enabled.

> 中文：成功完成后会给出所有数据输出选项的列表，以及所有激活的actors的列表。要求用户明确启用每个所需的输出模块并为其提供输出文件名。 actors 也是如此。请记住，默认情况下，没有启用输出模块或actor。

If an alias was expected for output files and it was not supplied, then this will be mentioned in the output options list. A standard name will be supplied automatically, as well as appropriate numbering.

> 中文：如果输出文件需要别名但未提供，则输出选项列表中将提及该别名。将自动提供标准名称以及适当的编号。

The time of each sub-macro is manage using a virtual timeStart and a virtual timeStop calculated by the gjs and used by the command /gate/application/startDAQCluster. All defined runs and geometry updates will be totally respected. The only inconsistency in the use of gjs is when using the projection output: the virtualStop minus virtualStart time have to be a multiple of timeSlice, otherwise the GateToProjectionSet output will lead to an error.

> 中文：每个子宏的时间是使用由 gjs 计算并由命令 /gate/application/startDAQCluster 使用的虚拟 timeStart 和虚拟 timeStop 进行管理的。所有定义的运行和几何更新都将得到完全尊重。使用 gjs 时唯一不一致的是使用投影输出时：virtualStop 减去 virtualStart 时间必须是 timeSlice 的倍数，否则 GateToProjectionSet 输出将导致错误。

The .Gate directory will have a subdirectory called as the macro name, that contains the following files:

> 中文：.Gate 目录将有一个名为宏名称的子目录，其中包含以下文件：

    macro1.mac 
    macro2.mac 
    macro3.mac 
    macro4.mac 
    macro5.mac 
    macro.split  

The 5 macros are listed as well as well as the .split file that contains information about the splitted simulation and that will be used to merge the data after the simulation (using the gjm program). The current directory, from which the jobsplitter was called, now contains the cluster submit file. In order to run the split simulation on the cluster, one only needs to execute or call this file with a certain program (depending on the cluster platform used).

> 中文：列出了 5 个宏以及 .split 文件，该文件包含有关分割的 simulation 的信息，并将用于合并 simulation 之后的数据（使用 gjm 程序）。调用 jobsplitter 的当前目录现在包含集群提交文件。为了在集群上运行分割simulation，只需使用特定程序执行或调用该文件（取决于所使用的集群平台）。

The .Gate directory supports automatic numbering. If the same macro is used repeatedly, then the subsequent directories will be numbered using an incremental number.

> 中文：.Gate目录支持自动编号。如果重复使用同一个宏，则后续目录将使用递增编号进行编号。

<a id="using-the-file-merger-使用文件合并"></a>
## Using the file merger

**中文：使用文件合并**

The file merger have to be run giving the split file as input. To view information on general usage, just run the file merger executable without any options:

> 中文：必须运行文件合并，并将分割文件作为输入。要查看有关一般用法的信息，只需运行不带任何选项的文件合并可执行文件：

    +-------------------------------------------+
    | gjm -- The GATE cluster job output merger |
    +-------------------------------------------+

    Usage: gjm [-options] your_file.split

    You may give the name of the split file created by gjs (see inside the .Gate directory).
    !! This merger is only designed to ROOT output. !!

    Options: 
    -outDir path              : where to save the output files default is PWD
    -v                        : verbosity 0 1 2 3 - 1 default 
    -f                        : forced output - an existing output file will be overwritten
    -cleanonly                : do only a the cleanup step i.e. no merging
                                erase work directory in .Gate and the files from the parallel jobs
    -cleanonlyTest            : just tells you what will be erased by the -cleanonly
    -clean                    : merge and then do the cleanup automatically
    -fastMerge                : correct the output in each file, to be used with a TChain (only for Root output)

    Environment variable: 
    GC_DOT_GATE_DIR : points to the .Gate directory

To merge the output files into a single file, just supply the split file to the file merger. The output file could be used as a usual single CPU output file:

> 中文：要将输出文件合并为单个文件，只需将拆分文件提供给文件合并器即可。输出文件可以用作通常的单个CPU输出文件：

    gjm macro.split

    Combining: ./rootf1.root ./rootf2.root ./rootf3.root ./rootf4.root ./rootf5.root $->$ ./rootf.root 

In case a single output file is not required, it is possible to use the option **fastMerge**. This way, the eventIDs in the ouput files are corrected locally. `Rootexample` shows the newly created tree in each ROOT file.

> 中文：如果不需要单个输出文件，可以使用选项 **fastMerge**。这样，输出文件中的 eventID 就会在本地得到纠正。 `Rootexample` 显示每个ROOT 文件中新创建的树。

![Figure 1: Rootexample](../figures/Rootexample.jpg)

*Example of ROOT file with added cluster eventIDs*

> 中文：*添加了集群事件 ID 的 ROOT 文件示例*

A ROOT chain, which is a list of files containing the same tree, is then required to link the output files together for analysis. A chain for the Singles could be made as follows (in a file called chain.c):

> 中文：然后需要使用ROOT链（包含同一树的文件列表）将输出文件链接在一起以进行分析。单打链可以按如下方式制作（在名为chain.c的文件中）：

    \{ 
    gROOT->Reset(); 
    TChain chain("Singles"); 
    chain.Add("rootf1.root"); 
    chain.Add("rootf2.root"); 
    chain.Add("rootf3.root"); 
    chain.Add("rootf4.root"); 
    chain.Add("rootf5.root"); 
    \} 

Once all files are added to the chain, one can use the chain as a regular Ttree, and the normal ROOT prompt is returned:

> 中文：一旦所有文件都添加到链中，就可以将该链用作常规 Ttree，并返回正常的ROOT提示：

    $root chain.c  

    FreeType Engine v2.1.3 used to render TrueType fonts. 
    Compiled for linux with thread support. 
    CINT/ROOT C/C++ Interpreter version 5.15.94, June 30 2003 
    Type ? for help. Commands must be C++ statements. 
    Enclose multiple statements between \{ \}. 
    root [0]  
    Processing chain.c... 
    root [1]  
    root [1] Singles->Draw("energy")

<a id="alternative-to-the-file-merger-文件合并的替代方案"></a>
## Alternative to the file merger

**中文：文件合并的替代方案**

Root files can also be merged by using the **hadd** utility on the command line:

> 中文：还可以通过在命令行上使用 **hadd** 实用程序来合并根文件：

    hadd result.root file1.root file2.root ... filen.root

<a id="what-about-errors-错误怎么办"></a>
## What about errors?

**中文：错误怎么办？**

If something went wrong during a simulation and a ROOT file is corrupted or incomplete, then this will be detected by the file merger. There are two options. First, one can restart only the specific part of the simulation that went wrong. This can be easily done, as the ROOT files are numbered and one can edit the submit file so it only launches that specific part. Alternatively, one can find the macro file that was used to start that part of the simulation in the .Gate directory and start the simulation directly with the macro file and its corresponding seed file.

> 中文：如果在simulation期间出现问题并且ROOT文件已损坏或不完整，则文件合并将检测到这一点。有两种选择。首先，只能重新启动 simulation 中出错的特定部分。这很容易完成，因为ROOT 文件已编号，并且可以编辑提交文件，因此它仅启动该特定部分。或者，可以在 .Gate 目录中找到用于启动 simulation 部分的宏文件，并直接使用该宏文件及其相应的种子文件启动 simulation。

The second option is to edit the split file, located in the .Gate directory. Once the reference to the corrupted root file is removed from it, it is possible to merge the files again. At this point, the eventIDs will not be valid anymore.

> 中文：第二个选项是编辑位于 .Gate 目录中的拆分文件。一旦对损坏的根文件的引用被删除，就可以再次合并文件。此时，eventID 将不再有效。

<!-- Source: how_to_use_gate_on_a_gpu.rst -->

<a id="how-to-use-gate-on-a-gpu-如何在-gpu-上使用-gate"></a>
# How to use Gate on a GPU

**中文：如何在 GPU 上使用 Gate**

**!! The GPU module has been discontinued !!**

> 中文：**！！ GPU 模块已停产！！**

This experiment ends and the code have been removed. You still can find some details here: <https://github.com/OpenGATE/Gate/pull/322>. Part of the experience have been transfered to the GGEMS code: <https://ggems.fr>

> 中文：本次实验结束，代码已被删除。您仍然可以在这里找到一些详细信息：<https://github.com/OpenGATE/Gate/pull/322>。部分经验已转移至GGEMS代码：<https://ggems.fr>

<!-- Source: gate_tools.rst -->

<a id="gatetools-gatetools"></a>
# GateTools

**中文：GateTools**

The [GateTools](https://github.com/OpenGATE/GateTools) repository contains a list of python command line tools to facilitate Gate simulations running and analysis. See associated readme for information.

> 中文：[GateTools](https://github.com/OpenGATE/GateTools) 存储库包含一系列 Python 命令行工具，以方便 Gate 模拟运行和分析。有关信息，请参阅相关的自述文件。

<!-- Source: vgate.rst -->

<a id="vgate-virtual-gate-vgate-虚拟门"></a>
# vGate (virtual Gate)

**中文：vGate（虚拟门）**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

![Figure 1: vgate_9.0_scshot](../figures/vgate_9.0_scshot.png)

<a id="generalities-一般性"></a>
## Generalities

**中文：一般性**

<a id="what-is-vgate-什么是vgate"></a>
### What is vGate?

**中文：什么是vGate？**

vGate stands for Virtual Gate. It is a complete virtual machine running an [Ubuntu](http://www.ubuntu.com/) 64 bits operating system and made using the free software [Virtual Box](http://www.virtualbox.org/). This virtual machine can be run on any host machine (Linux, Windows, MacOS, ...) provided the Virtual Box program is installed and ready for use. Note: also install the VirtualBox Extension Pack that provides support for USB 2.0 and USB 3.0 devices, and will allow you to create a shared folder between your computer and vGate.

> 中文：vGate 代表虚拟门。它是一个运行 [Ubuntu](http://www.ubuntu.com/) 64 位操作系统的完整虚拟机，并使用免费软件 [Virtual Box](http://www.virtualbox.org/) 制作。该虚拟机可以在任何主机（Linux、Windows、MacOS...）上运行，前提是 Virtual Box 程序已安装并可供使用。注意：还要安装VirtualBox扩展包，该扩展包为USB2.0和USB3.0设备提供支持，并允许您在计算机和vGate之间创建共享文件夹。

With vGate you can launch your first GATE simulation in just a few steps! No need to install anything, no need to configure anything, and no time spent to understand compilation and related stuff. A full Linux environment is totally set up to be able to use GATE just by launching a simple command: "Gate".

> 中文：使用 vGate，您只需几个步骤即可启动您的第一个 GATE simulation！不需要安装任何东西，不需要配置任何东西，也不需要花时间去理解编译和相关的东西。完整的 Linux 环境完全设置为能够通过启动一个简单的命令“Gate”来使用GATE。

The following software is installed on this machine (see this [file](https://github.com/OpenGATE/Gate/blob/develop/source/docker/vGate.sh) for more details):

> 中文：本机上安装了以下软件（有关更多详细信息，请参阅此[文件](https://github.com/OpenGATE/Gate/blob/develop/source/docker/vGate.sh)）：

- Ubuntu LTS 22.04 on Virtual Box (40GB virtual HD)
- GATE 9.4
- Geant4 11.2.1
- GateContrib: a user-oriented public repository of Gate (macros, examples and user contributions)
- Root 6.26.08
- libtorch cxx11 (cpu) 1.7.0
- ITK v5.3.0 with Module_RTK=ON
- VTK v9.0.3
- vV 1.4
- ImageJ (Fiji)

中文：
- Virtual Box 上的 Ubuntu LTS 22.04（40GB 虚拟HD）
- GATE9.4
- Geant411.2.1
- GateContrib：面向用户的 Gate 公共存储库（宏、示例和用户贡献）
- 根 6.26.08
- libtorch cxx11（CPU）1.7.0
- ITK v5.3.0 与 Module_RTK=ON
- VTK v9.0.3
- vV 1.4
- ImageJ（斐济）

<a id="how-to-get-vgate-now-现在如何获得vgate"></a>
### How to get vGATE now?

**中文：现在如何获得vGATE？**

Go to the [OpenGate collaboration website](http://opengatecollaboration.org/). You will then be able to download the virtual machine under the "Download/vGATE" menu. The download link can also be found [here](http://dl.opengatecollaboration.org/vgate).

> 中文：转至 [OpenGate 协作网站](http://opengatecollaboration.org/)。然后，您将能够在“下载/vGATE”菜单下下载虚拟机​​。下载链接也可以在[此处](http://dl.opengatecollaboration.org/vgate)找到。

Be aware that the file you will download a pretty big (about 15 GB), so if several users are downloading the file at the same time, your download speed will be limited and you will have to be patient.

> 中文：请注意，您将下载的文件相当大（大约 15 GB），因此如果多个用户同时下载该文件，您的下载速度将受到限制，您必须要有耐心。

Using a download manager with resume capability (like wget).

> 中文：使用具有恢复功能的下载管理器（如 wget）。

<a id="how-to-use-vgate-now-现在如何使用vgate"></a>
### How to use vGATE now?

**中文：现在如何使用vGATE？**

As the vGate machine has been built using the Virtual Box software, you will have to install this software on your host machine first. And since the version of Virtual Box used to build vGate was the release 6.0.18, you have to install at least this version to be able to run the virtual machine.

> 中文：由于 vGate 机器是使用 Virtual Box 软件构建的，因此您必须首先在主机上安装该软件。由于用于构建 vGate 的 Virtual Box 版本是 6.0.18 版本，因此您必须至少安装此版本才能运行虚拟机。

Once Virtual Box is installed, here are the steps to get your virtual machine working:

> 中文：安装 Virtual Box 后，请按照以下步骤让虚拟机正常运行：

- Launch Virtual Box and in the File menu, select Import Appliance. The Appliance Import wizard is displayed in a new window.
- Click on the small yellow folder icon 'Choose', browse to the location containing the *.ovf or*.ova file of the virtual machine you want to import, and click Open. The Appliance Import Settings step will display.
- Click Import. The Appliance Import Wizard is closed and after a few moments, the imported virtual machine will be listed in Oracle VM VirtualBox Manager.
- After the import, select the imported virtual machine and in the toolbar click the Settings button. Review the virtual machine settings to make sure that the virtual machine has the hardware it needs to operate. You can adjust the number of CPUs and the RAM you want to give to the VM.
- Once you have reviewed the settings, select the imported virtual machine and in the toolbar click the Start button.

中文：
- 启动 Virtual Box，然后在“文件”菜单中选择“导入设备”。设备导入向导将显示在新窗口中。
- 单击黄色小文件夹图标“选择”，浏览到包含要导入的虚拟机的 *.ovf 或 *.ova 文件的位置，然后单击“打开”。将显示“设备导入设置”步骤。
- 单击“导入”。设备导入向导关闭，片刻之后，导入的虚拟机将列在 Oracle VM VirtualBox 管理器中。
- 导入后，选择导入的虚拟机，然后在工具栏中单击“设置”按钮。检查虚拟机设置以确保虚拟机具有运行所需的硬件。您可以调整要赋予 VM 的 CPUs 和 RAM 的数量。
- 查看设置后，选择导入的虚拟机，然后在工具栏中单击“开始”按钮。

That's it!

> 中文：就是这样！

Login credentials are (qwerty keyboard):

> 中文：登录凭据为（qwerty 键盘）：

- user: vgate
- password: virtual
- ('gate' is sudo)

中文：
- 用户： vgate
- 密码：虚拟
- （“门”是 sudo）

<a id="how-can-i-find-and-launch-gate-in-vgate-如何在-vgate-中找到并启动-gate"></a>
### How can I find and launch GATE in vGate?

**中文：如何在 vGate 中找到并启动 GATE？**

Everything is already configured in the virtual machine to be able to launch GATE without any difficulty. If you want to know how the machine has been configured, you can find all information inside the virtual machine.

> 中文：虚拟机中的所有内容均已配置完毕，可以毫无困难地启动 GATE。如果你想知道机器是如何配置的，你可以找到虚拟机内部的所有信息。

Once you start the virtual machine, you can launch the web browser Firefox. Firefox is directly showing the documentation pages (in HTML) that are inside the virtual machine. So please refer to this documentation.

> 中文：启动虚拟机后，您可以启动网络浏览器 Firefox。 Firefox 直接显示虚拟机内的文档页面（在HTML中）。所以请参考这个文档。

To launch Gate simply open a terminal and type:

> 中文：要启动 Gate，只需打开终端并输入：

    Gate

Any additional questions can be posted on the gate-users mailing-list.

> 中文：任何其他问题都可以发布在 Gate-Users 邮件列表上。

<a id="miscellaneous-各种各样的"></a>
## Miscellaneous

**中文：各种各样的**

<a id="how-to-share-a-folder-如何共享文件夹"></a>
### How to share a folder?

**中文：如何共享文件夹？**

1.  Share a folder on the host OS

- In VirtualBox, click your OS on the left and click on Settings.
- Click on the Shared Folders tab.
- Click on the folder with the plus on the right.
- Browse to a folder of your choice in the folder path.
- Enter a folder name with no spaces e.g. “Share”.
- Check Auto-mount and Make Permanent, if available.
- Click on OK.

2.  Mount the folder in the guest OS

- Create a folder in your guest OS that you want to share, like mkdir /media/Share
- Open up Terminal.
- Switch to the root user using sudo su and enter your password.
- Browse to the etc folder using cd /etc.
- Edit the rc.local file using vi fstab
- Move your cursor to the last line and press the letter “i” on your keyboard to insert text.
- Type in the following: Share /media/Share vboxsf uid=1000,gid=1000 0 0
- Share should match the folder name from step 1.
- username should match your Linux username.
- /media/Share should be the absolute path of the new folder you created.
- Now hit “ESC”, type :wq and hit ENTER to save and quit the file editing.

中文：
1. 在主机上共享文件夹OS

- 在VirtualBox中，点击左侧的OS，然后点击设置。
- 单击“共享文件夹”选项卡。
- 单击右侧带有加号的文件夹。
- 浏览到文件夹路径中您选择的文件夹。
- 输入不带空格的文件夹名称e.g。 “分享”。
- 选中“自动安装”和“永久设置”（如果可用）。
- 单击OK。

2. 在来宾中装载文件夹OS

- 在您的来宾 OS 中创建一个要共享的文件夹，例如 mkdir /media/Share
- 打开终端。
- 使用 sudo su 切换到 root 用户并输入密码。
- 使用 cd /etc 浏览至 etc 文件夹。
- 使用 vi fstab 编辑 rc.local 文件
- 将光标移动到最后一行，然后按键盘上的字母“i”插入文本。
- 输入以下内容： Share /media/Share vboxsf uid=1000,gid=1000 0 0
- 共享应与步骤 1 中的文件夹名称匹配。
- 用户名应与您的 Linux 用户名匹配。
- /media/Share 应该是您创建的新文件夹的绝对路径。
- 现在点击“ESC”，输入：wq并点击ENTER保存并退出文件编辑。

After you restart the guest OS, your shared folder will be automatically mounted.

> 中文：重新启动来宾OS后，您的共享文件夹将自动安装。

<a id="how-to-get-my-keyboard-properly-working-如何让我的键盘正常工作"></a>
### How to get my keyboard properly working?

**中文：如何让我的键盘正常工作？**

As the keyboard type is automatically detected during the Ubuntu installation, it is for the moment adapted for the person how build the virtual machine! It could be annoying.

> 中文：由于在 Ubuntu 安装过程中会自动检测键盘类型，因此暂时适合如何构建虚拟机！这可能很烦人。

So if you want your keyboard to work properly, proceed as follows:

> 中文：因此，如果您希望键盘正常工作，请按以下步骤操作：

- Go into the "System" menu, then in "Preferences" and finally in "Keyboard".
- Go in the "Layout" tab and choose the appropriate layout corresponding to your keyboard.

中文：
- 进入“系统”菜单，然后进入“首选项”，最后进入“键盘”。
- 进入“布局”选项卡并选择与您的键盘相对应的适当布局。

It should work now.

> 中文：现在应该可以了。

<a id="how-to-get-the-network-working-in-my-virtual-machine-如何让网络在我的虚拟机中正常工作"></a>
### How to get the network working in my virtual machine?

**中文：如何让网络在我的虚拟机中正常工作？**

The default settings should just work fine.

> 中文：默认设置应该可以正常工作。

There is several ways to get a network connection in the virtual machine. This strictly depends on the characteristics of the network of the host machine (public network, private network, dhcp server policy, dynamic IP, static IP, ...). So ask your network administrator or yourself if your are the administrator.

> 中文：有多种方法可以在虚拟机中获取网络连接。这严格取决于主机网络的特性（公共网络、专用网络、dhcp 服务器策略、动态IP、静态IP，...）。因此，请询问您的网络管理员或您自己是否是管理员。

Once you get this information, then you can read the Virtual Box documentation concerning the [network section](http://www.virtualbox.org/manual/ch03.html#settings-network), or at least see the proposed solutions in the machine settings menu. As they say: "In most cases, this default setup will work fine for you."!

> 中文：获得此信息后，您可以阅读有关 [网络部分](http://www.virtualbox.org/manual/ch03.html#settings-network) 的 Virtual Box 文档，或者至少在计算机设置菜单中查看建议的解决方案。正如他们所说：“在大多数情况下，此默认设置对您来说效果很好。”！

<a id="how-to-transfer-files-from-the-virtual-machine-to-my-actual-machine-如何将文件从虚拟机传输到我的实际机器"></a>
### How to transfer files from the virtual machine to my actual machine?

**中文：如何将文件从虚拟机传输到我的实际机器？**

There are several solutions:

> 中文：有几种解决方案：

- Configure a shared directory between the host and the guest machine. This is explained in the [Virtual Box documentation](http://www.virtualbox.org/wiki/Documentation), so please read this [documentation section on Folder Sharing](http://www.virtualbox.org/manual/ch04.html#sharedfolders).
- In case of a connection on a network including machines that you own, you can establish a NFS ([Network File System](http://nfs.sourceforge.net/)) to be able to mount an existing filesystem of another machine in your virtual machine. Again you can read documentation on that by searching for NFS ([documentation for Ubuntu](https://help.ubuntu.com/community/SettingUpNFSHowTo)).
- If you have an internet connection, you can use FTP access (using [FileZilla](http://filezilla-project.org/) for example) on an external FTP server on which you have access.
- At least you can send your files via email!

中文：
- 配置主机和来宾计算机之间的共享目录。 [Virtual Box 文档](http://www.virtualbox.org/wiki/Documentation) 对此进行了解释，因此请阅读[有关文件夹共享的文档部分](http://www.virtualbox.org/manual/ch04.html#sharedfolders)。
- 如果网络连接包括您拥有的计算机，您可以建立NFS（[网络文件系统](http://nfs.sourceforge.net/)），以便能够在虚拟机中挂载另一台计算机的现有文件系统。同样，您可以通过搜索 NFS（[Ubuntu 文档](https://help.ubuntu.com/community/SettingUpNFSHowTo)）来阅读相关文档。
- 如果您有互联网连接，则可以在您有权访问的外部FTP服务器上使用FTP访问（例如使用[FileZilla](http://filezilla-project.org/)）。
- 至少您可以通过电子邮件发送文件！

<a id="how-to-minimize-the-size-of-the-vdi-virtual-disk-image-如何最小化vdi-虚拟磁盘映像-的大小"></a>
### How to minimize the size of the VDI (Virtual Disk Image)?

**中文：如何最小化VDI（虚拟磁盘映像）的大小？**

First you have to force a *fsck* (FileSystem Check) of your guest system to have all data arranged at the beginning of the virtual disk. To do that you have to create an empty file named "forcefsck" at the root level (/), using:

> 中文：首先，您必须强制对来宾系统进行 *fsck*（FileSystem 检查），将所有数据排列在虚拟磁盘的开头。为此，您必须在根级别 (/) 创建一个名为“forcefsck”的空文件，使用：

    sudo touch /forcefsck

Then you can reboot the virtual machine and the *fsck* will be forced at the boot time. Depending on the space used in your disk, it can take some time.

> 中文：然后您可以重新启动虚拟机，并且将在启动时强制执行 *fsck*。根据磁盘中使用的空间，这可能需要一些时间。

Once the machine is rebooted, we have to fill all remaining free space with 0 (zero) value. To do this, just run the following command until there is no free space at all:

> 中文：机器重新启动后，我们必须用 0（零）值填充所有剩余的可用空间。为此，只需运行以下命令，直到完全没有可用空间：

    sudo dd if=/dev/zero of=/dd_zero_file

It can take a while because it will create a file with the size of the total free space before you run the command.

> 中文：这可能需要一段时间，因为在运行命令之前它将创建一个具有总可用空间大小的文件。

**Be aware that the size of the VDI of the virtual machine in your host machine will grow too ! (but not necessarily linearly)'**

> 中文：**请注意，主机中虚拟机VDI的大小也会增长！ （但不一定是线性的）'**

**It will grow to the maximum allowed size of the dynamic VDI (default is 20Gbytes).**

> 中文：**它将增长到动态VDI允许的最大大小（默认为 20Gbytes）。**

**So check your free space.**

> 中文：**所以请检查您的可用空间。**

Once it is done, just remove the created "dd_zero_file" file and shutdown the virtual machine and also the Virtual Box program. Then in your host system, just open a terminal, go in the directory where your VDI file is, and use the following command to finally compress your VDI file:

> 中文：完成后，只需删除创建的“dd_zero_file”文件并关闭虚拟机和 Virtual Box 程序即可。然后在您的主机系统中，只需打开一个终端，进入您的VDI文件所在的目录，并使用以下命令最终压缩您的VDI文件：

    sudo VBoxManage modifyvdi /absolute/path/to/your/image.vdi compact

It will also take a while, but after that, your VDI file will be smaller than initially.

> 中文：这也需要一段时间，但之后，您的 VDI 文件将比最初小。

<a id="how-to-update-the-maximum-allowed-size-of-my-vdi-to-a-bigger-one-如何将我的-vdi-的最大允许大小更新为更大的大小"></a>
### How to update the maximum allowed size of my VDI to a bigger one?

**中文：如何将我的 VDI 的最大允许大小更新为更大的大小？**

To do that, the trick is to do as if you wanted to add a new physical hard drive disk (HDD) to your computer. Every step will be the same except that instead of adding a real HDD, we will add a virtual HDD.

> 中文：要做到这一点，诀窍是就像您想向计算机添加一个新的物理硬盘驱动器磁盘 (HDD) 一样。每个步骤都是相同的，只是我们将添加虚拟的 HDD，而不是添加真实的 HDD。

Here are the steps to have more space into your virtual machine:

> 中文：以下是为虚拟机提供更多空间的步骤：

- The first step is to create a new virtual disk image (VDI). To do that go in Virtual Box in the "File" menu and click on "Virtual Media Manager". Click on "New" to create the VDI, choose a dynamic disk, give it a name, a size, and click on "Finish".

- Then shutdown your machine if it is running, and go into the "Settings" menu. Go into the "Storage" section and click on the "Add Hard Disk" icon. And add your new VDI that you have just created (automatically done in most cases).

- Now turn your virtual machine on. And open a terminal.

- Type the following command:

中文：
- 第一步是创建新的虚拟磁盘映像 (VDI)。为此，请进入“文件”菜单中的 Virtual Box，然后单击“虚拟媒体管理器”。单击“新建”创建VDI，选择一个动态磁盘，为其指定名称、大小，然后单击“完成”。

- 然后关闭正在运行的计算机，然后进入“设置”菜单。进入“存储”部分，然后单击“添加硬盘”图标。并添加您刚刚创建的新VDI（在大多数情况下自动完成）。

- 现在打开您的虚拟机。并打开一个终端。

- 键入以下命令：

      ls -l /dev/sd*

  You will see your new device that appears under a name *sdX*, where *X* will be the next letter in alphabetical order after the last disk you inserted in your system. So if it is the first time you do that, your disk will be *sdb*.

> 中文：您将看到名称为 *sdX* 的新设备，其中 *X* 是您在系统中插入的最后一个磁盘之后按字母顺序排列的下一个字母。因此，如果这是您第一次这样做，您的磁盘将是 *sdb*。

- The next step is to create a partition in this new disk. We will use the *fdisk* program. So type the following command:

中文：
- 下一步是在这个新磁盘中创建一个分区。我们将使用 *fdisk* 程序。因此，输入以下命令：

      sudo fdisk /dev/sdX (where X is the appropriate letter of your disk)

- Then in the *fdisk* menu, you can type **m** to get the list of commands. In our case, type **n** to create a new partition, select 'primary partition' as number 1. Then let the default values to get a full partition on the whole disk.

- Once it is done, type **w** to write the partition table. The program *fdisk* will exit on finish.

- Now you have to format your new partition. This partition appears in *dev/* as *sdX1*. To do that, use the following command:

中文：
- 然后在 *fdisk* 菜单中，您可以键入 **m** 来获取命令列表。在我们的例子中，输入 **n** 创建一个新分区，选择“主分区”作为数字 1。然后让默认值在整个磁盘上获得完整分区。

- 完成后，输入 **w** 写入分区表。程序 *fdisk* 将在完成后退出。

- 现在您必须格式化新分区。该分区在 *dev/* 中显示为 *sdX1*。为此，请使用以下命令：

      sudo mkfs.ext4 /dev/sdX1 (again where X is the appropriate letter of your disk)

- Your disk is ready for use, you just have to mount it somewhere to use it. For example if we want to have this disk in */mnt/* (usual way to do) with the name *my_new_disk*, proceed as follows:

中文：
- 您的磁盘已准备好使用，您只需将其安装到某个位置即可使用。例如，如果我们希望将此磁盘放在 */mnt/*（通常的做法）中，名称为 *my_new_disk*，请按以下步骤操作：

      sudo mkdir /mnt/my_new_disk (to create the directory where the disk will be mounted)
      sudo mount /mnt/sdX1 /mnt/my_new_disk/ (to mount the disk in the directory)

- It is done! You can access and use your new disk in */mnt/my_new_disk*. You can type the command *df* to see your new disk is here.

- Also if you want your new disk to be automatically mounted each time you reboot your machine, you have to add an entry in the file */etc/fstab*. **Be careful as this file is very sensitive to mistakes, your system can be hard to repair if you modify existing lines or introduce mistakes in it!**

- But here is the line to add in this file to have an automated mount of your disk:

中文：
- 完成了！您可以在 */mnt/my_new_disk* 中访问和使用新磁盘。您可以键入命令 *df* 来查看您的新磁盘是否在这里。

- 另外，如果您希望每次重新启动计算机时自动安装新磁盘，则必须在文件 */etc/fstab* 中添加一个条目。 **请小心，因为该文件对错误非常敏感，如果您修改现有行或在其中引入错误，您的系统可能很难修复！**

- 但要在此文件中添加以下行以自动挂载磁盘：

      /dev/sdX1   /mnt/my_new_disk  ext4   defaults   0   3

- Of course do not forget to replace the *sdX1* by the appropriate name of your partition, and also for *my_new_disk* is you choose to give it another name. *ext4* is the type of the file system used here.

- On next reboot your disk will be automatically mounted.

中文：
- 当然，不要忘记将 *sdX1* 替换为您的分区的适当名称，并且对于 *my_new_disk*，您可以选择给它另一个名称。 *ext4* 是此处使用的文件系统的类型。

- 下次重新启动时，您的磁盘将自动安装。

<!-- Source: docker_gate.rst -->

<a id="gate-using-docker-gate-使用-docker"></a>
# GATE using Docker

**中文：GATE 使用 Docker**

<div class="contents" depth="15" local="">

> 中文：<div class="contents" 深度="15" local="">

Table of Contents

> 中文：目录

</div>

> 中文：</div>

<a id="gate-9-2-on-docker-gate-9-2-在-docker-上"></a>
## GATE 9.2 on docker

**中文：GATE 9.2 在 docker 上**

A docker image for gate version 9.2 is available here: [Click here to download GATE 9.2 on docker](https://hub.docker.com/r/opengatecollaboration/gate)

> 中文：此处提供了 Gate 版本 9.2 的 docker 镜像：[点击此处下载 docker 上的 GATE 9.2](https://hub.docker.com/r/opengatecollaboration/gate)

Example to run GATE with Docker on your computer (unix-system): --------------------------------------------------------------

> 中文：在您的计算机（unix 系统）上使用 Docker 运行 GATE 的示例： --------------------------------------------------------------------------

We consider you already have the macro in your computer, you can do:

> 中文：我们认为您的计算机中已经有该宏，您可以执行以下操作：

    cd folder/containing/macFolder
    docker run -i --rm -v $PWD:/APP opengatecollaboration/gate mac/main.mac

If you want to use alias in your macro, you can set the parameters like this:

> 中文：如果你想在宏中使用别名，你可以这样设置参数：

    docker run -i --rm -v $PWD:/APP opengatecollaboration/gate "-a [nb,1000] mac/main.mac"

You can find more information about the docker image on [github](https://github.com/OpenGATE/Gate/tree/develop/source/docker)

> 中文：您可以在 [github](https://github.com/OpenGATE/Gate/tree/develop/source/docker) 上找到有关 docker 镜像的更多信息

Example to install GATE with Docker on Amazon Web Services (AWS) (Amazon Linux machine): ---------------------------------------------------------------------------------------

> 中文：在 Amazon Web Services (AWS) 上使用 Docker 安装GATE 的示例（Amazon Linux 计算机）： ------------------------------------------------------------------------------------------

Example:

> 中文：例子：

    # First: create and launch a Linux Virtual Machine on AWS
    # Second: register your local machine ssh public key to AWS
    # connect with ssh to your new Amazon Server VM on AWS (replace "IPv4" with the corresponding address)
    ssh ec2-user@ec2-"IPv4".eu-west-3.compute.amazonaws.com
    # install docker
    sudo yum update -y
    sudo yum install docker
    sudo service docker start
    sudo usermod -a -G docker ec2-user
    #logout
    exit
    # log back in
    ssh ec2-user@ec2-"IPv4".eu-west-3.compute.amazonaws.com
    docker info
    docker run -it opengatecollaboration/gate:9.2
    Gate

Example to install GATE with Docker on Amazon Web Services (AWS) (Ubuntu Linux machine): ---------------------------------------------------------------------------------------

> 中文：在 Amazon Web Services (AWS) 上使用 Docker 安装GATE 的示例（Ubuntu Linux 计算机）： ------------------------------------------------------------------------------------------

Example:

> 中文：例子：

    # First: create and launch a Linux Virtual Machine on AWS
    # Second: register your local machine ssh public key to AWS
    # connect with ssh to your new Ubuntu Server VM on AWS (replace "IPv4" with the corresponding address)
    ssh ubuntu@ec2-"IPv4".eu-west-3.compute.amazonaws.com
    # install docker
    sudo apt update
    sudo apt install -y docker.io
    # to run docker without sudo
    sudo usermod -a -G docker ubuntu # and then log out and back in
    # launch a docker container with GATE
    docker run -it opengatecollaboration/gate:9.2
    Gate

<!-- Source: package_requirements.rst -->

orphan  

> 中文：孤儿

<a id="installation-of-required-dependendencies-on-some-specific-platforms-在某些特定平台上安装所需的依赖项"></a>
# Installation of required dependendencies on some specific platforms

**中文：在某些特定平台上安装所需的依赖项**

*Note: some of this information may be out of date for the 8.1 release.*

> 中文：*注意：其中一些信息对于 8.1 版本可能已经过时。*

> This list may change frequently, last update: Dec. 31 2015

> 此列表可能会经常更改，最后更新：2015 年 12 月 31 日

<a id="ubuntu-18-04-2-lts-for-gate-v8-2-w-geant4-10-5-p01-ubuntu-18-04-2-lts-适用于-gate-v8-2-和-geant4-10-5-p01"></a>
## Ubuntu 18.04.2 LTS (for GATE v8.2 w/ Geant4 10.5 p01)

**中文：Ubuntu 18.04.2 LTS（适用于 GATE v8.2 和 Geant4 10.5 p01）**

In Terminal, **type** :

> 中文：在终端中，**输入**：

    sudo apt-get update
    sudo apt-get install <package_1 here> <package_2 here> ... <package_N here>

to install the packages. Replace \<package_X here\> with the correct packages. For example:

> 中文：安装软件包。将 \<package_X here\> 替换为正确的包。例如：

    sudo apt-get install cmake cmake-curses-gui build-essential libqt4-opengl-dev qt4-qmake libqt4-dev libx11-dev libxmu-dev libxpm-dev libxft-dev

**The following packages are required for GATE v8.2 with minimal options turned ON (Qt5, OpenGL turned on)** :

> 中文：**GATE v8.2 需要以下软件包，并且最小选项已开启ON（Qt5，OpenGL开启）**：

    cmake-curses-gui libqt5-default libxmu-dev

Note: In the event a package does not exist in the Ubuntu repository, you can search for a potential replacement by typing :

> 中文：注意：如果 Ubuntu 存储库中不存在某个软件包，您可以通过键入以下内容来搜索潜在的替代品：

    sudo apt-cache search <search_term>

<a id="ubuntu-16-04-2-lts-for-gate-v8-0-w-geant4-10-3-p01-and-ubuntu-16-04-lts-for-gate-v7-2-w-geant4-10-2-p01-ubuntu-16-04-2-lts-适用于-gate-v8-0-和-geant4-10-3-p01-和-ubuntu-16-04-lts-适用于-gate-v7-2-和-geant4-10-2-p01"></a>
## Ubuntu 16.04.2 LTS (for GATE v8.0 w/ Geant4 10.3 p01) and Ubuntu 16.04 LTS (for GATE v7.2 w/ Geant4 10.2 p01)

**中文：Ubuntu 16.04.2 LTS（适用于 GATE v8.0 和 Geant4 10.3 p01）和 Ubuntu 16.04 LTS（适用于 GATE v7.2 和 Geant4 10.2 p01）**

In Terminal, **type** :

> 中文：在终端中，**输入**：

    sudo apt-get update
    sudo apt-get install <package_1 here> <package_2 here> ... <package_N here>

to install the packages. Replace \<package_X here\> with the correct packages. For example:

> 中文：安装软件包。将 \<package_X here\> 替换为正确的包。例如：

    sudo apt-get install cmake cmake-curses-gui build-essential libqt4-opengl-dev qt4-qmake libqt4-dev libx11-dev libxmu-dev libxpm-dev libxft-dev

**The following packages are required for GATE v7.2/8.0 with minimal options turned ON (For example, GATE_USE_GPU = OFF)** :

> 中文：**GATE v7.2/8.0 需要以下软件包，其中最少的选项变成ON（例如，GATE_USE_GPU = OFF）**：

    cmake cmake-curses-gui build-essential libqt4-opengl-dev qt4-qmake libqt4-dev libx11-dev libxmu-dev libxpm-dev libxft-dev

**The following package is required for GATE v8.0 with GATE_USE_OPTICAL turned ON** :

> 中文：**GATE v8.0 需要以下软件包，其中 GATE_USE_OPTICAL 变为 ON**：

    libxml2-dev

Note: In the event a package does not exist in the Ubuntu repository, you can search for a potential replacement by typing :

> 中文：注意：如果 Ubuntu 存储库中不存在某个软件包，您可以通过键入以下内容来搜索潜在的替代品：

    sudo apt-cache search <search_term>

<a id="ubuntu-14-04-3-lts-for-gate-v7-1-w-geant4-10-1-p02-and-ubuntu-12-04-5-lts-for-gate-v7-0-w-geant4-9-6-p04-ubuntu-14-04-3-lts-适用于-gate-v7-1-和-geant4-10-1-p02-和-ubuntu-12-04-5-lts-适用于-gate-v7-0-和-geant4-9-6-p04"></a>
## Ubuntu 14.04.3 LTS (for GATE v7.1 w/ Geant4 10.1 p02) and Ubuntu 12.04.5 LTS (for GATE v7.0 w/ Geant4 9.6 p04)

**中文：Ubuntu 14.04.3 LTS（适用于 GATE v7.1 和 Geant4 10.1 p02）和 Ubuntu 12.04.5 LTS（适用于 GATE v7.0 和 Geant4 9.6 p04）**

In Terminal, type :

> 中文：在终端中，输入：

    sudo apt-get update
    sudo apt-get install <package_1 here> <package_2 here> ... <package_N here>

to install the packages. Replace \<package_X here\> with the correct packages. For example:

> 中文：安装软件包。将 \<package_X here\> 替换为正确的包。例如：

    sudo apt-get install cmake cmake-curses-gui build-essential libqt4-opengl libqt4-opengl-dev libqt4-core qt4-qmake libqt4-dev libX11-dev libxmu-dev

**The following packages are required for GATE v7.0/7.1 with minimal options turned ON (For example, GATE_USE_GPU = OFF)** :

> 中文：**GATE v7.0/7.1 需要以下软件包，其中最少的选项变成ON（例如，GATE_USE_GPU = OFF）**：

    cmake cmake-curses-gui build-essential libqt4-opengl libqt4-opengl-dev libqt4-core qt4-qmake libqt4-dev libX11-dev libxmu-dev

Note: In the event a package does not exist in the Ubuntu repository, you can search for a potential replacement by typing:

> 中文：注意：如果 Ubuntu 存储库中不存在某个软件包，您可以通过键入以下内容来搜索潜在的替代品：

    sudo apt-cache search <search_term>

**WARNING: For GATE validation, please refer to** <http://wiki.opengatecollaboration.org/index.php/Validating_Installation>

> 中文：**WARNING：对于GATE验证，请参阅** <http://wiki.opengatecollaboration.org/index.php/Validating_Installation>

**GATE benchmark results here** <http://www.opengatecollaboration.org/PETBenchmark> **appears to be outdated.**

> 中文：**GATE 基准测试结果** <http://www.opengatecollaboration.org/PETBenchmark> **似乎已过时。**

<a id="fedora-软呢帽"></a>
## Fedora

**中文：软呢帽**

Use:

> 中文：使用：

    sudo yum install <packages here>

to install the packages. Replace \<packages here\> with the correct packages.

> 中文：安装软件包。将 \<packages here\> 替换为正确的包。

The following packages are required:

> 中文：需要以下包：

    freeglut freeglut-devel gtkglext-devel gtkglext-libs gcc gcc-gfortran gcc-c++ compat-libgfortran-41
    libgfortran glibc-kernheaders glibc-headers glibc-devel glibc glibc-static openmotif openmotif-devel
    libXaw-devel libXaw libXpm-devel libXpm libxml2-devel libxml2 xerces-c-devel qt qt-devel qt-x11 binutils
    libX11-devel libXft-devel libXext-devel ncurses-devel pcre-devel mesa-libGL-devel mesa-libGL gtkglarea2
    gtkglarea2-devel InventorXt InventorXt-devel lesstif lesstif-devel libfftw3-3 libfftw3-dev libfftw3-doc

<a id="scientific-linux-6-科学linux-6"></a>
## Scientific Linux 6

**中文：科学Linux 6**

Use:

> 中文：使用：

    sudo yum install <packages here>

to install the packages. Replace \<packages here\> with the correct packages.

> 中文：安装软件包。将 \<packages here\> 替换为正确的包。

The following packages are required:

> 中文：需要以下包：

    freeglut freeglut-devel gtkglext-devel gtkglext-libs gcc gcc-gfortran gcc-c++ compat-libgfortran-41
    libgfortran glibc-kernheaders compat-glibc-headers glibc-headers glibc-devel glibc glibc-static
    compat-libstdc++ compat-glibc openmotif openmotif-devel libXaw-devel libXaw libXpm-devel libXpm libxml2-devel
    libxml2 xerces-c-devel qt qt-devel qt-x11 binutils libX11-devel libXft-devel libXext-devel ncurses-devel
    pcre-devel mesa-libGL-devel mesa-libGL libxml2-dev libxml2 gtkglarea2 gtkglarea2-devel fftw-devel fftw2-devel
    fftw fftw2
