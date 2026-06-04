# OpenGATE User Guide / OpenGATE 用户指南

本文件为中英双语版：英文原文在前，中文译文紧随其后。代码块、命令、API 名称、链接和图片路径保持原样，便于复制与核对。

## 术语说明 / Terminology Notes

- Actor：GATE 中用于记录、统计、筛选或处理模拟信息的组件，保留英文术语。
- Source：粒子或放射性源组件，保留英文术语。
- Volume：几何体或体积组件，保留英文术语。
- Filter：用于筛选粒子、步进或事件的组件，保留英文术语。
- Geant4、OpenGATE、GATE、Python、ROOT、DICOM、PET、SPECT 等专有名词保持英文。

## 目录 / Table of Contents

- [OpenGATE User Guide / OpenGATE用户指南](#opengate-user-guide-opengate用户指南)
- [User Guide / 用户指南](#user-guide-用户指南)
  - [Getting started / 入门](#getting-started-入门)
- [How to: Installation / 如何：安装](#how-to-installation-如何-安装)
- [The Motivation Behind GATE 10 / GATE10 背后的动机](#the-motivation-behind-gate-10-gate10-背后的动机)
  - [Background / 背景](#background-背景)
  - [As Time Goes By / 随着时间的流逝](#as-time-goes-by-随着时间的流逝)
  - [Towards New Frontiers / 迈向新领域](#towards-new-frontiers-迈向新领域)
- [Teaching Resources and Examples / 教学资源和实例](#teaching-resources-and-examples-教学资源和实例)
- [Opengate meetings and hackathons / Opengate 会议和黑客马拉松](#opengate-meetings-and-hackathons-opengate-会议和黑客马拉松)
  - [How to setup a simulation / 如何设置simulation](#how-to-setup-a-simulation-如何设置simulation)
- [Set up a first simulation / 设置第一个simulation](#set-up-a-first-simulation-设置第一个simulation)
  - [The Simulation object / Simulation对象](#the-simulation-object-simulation对象)
  - [Components of a simulation / simulation的组成部分](#components-of-a-simulation-simulation的组成部分)
  - [Units / 单位](#units-单位)
  - [References / 参考](#references-参考)
- [How to: Geometry and volumes / 如何：几何和volumes](#how-to-geometry-and-volumes-如何-几何和volumes)
  - [Create a volume / 创建volume](#create-a-volume-创建volume)
  - [Set the parameters of a volume / 设置volume的参数](#set-the-parameters-of-a-volume-设置volume的参数)
  - [Examples of volumes / volumes 的示例](#examples-of-volumes-volumes-的示例)
  - [Volume hierarchy / Volume层次结构](#volume-hierarchy-volume层次结构)
  - [Utility properties / 实用属性](#utility-properties-实用属性)
  - [Materials / 材料](#materials-材料)
  - [Parallel worlds / 平行世界](#parallel-worlds-平行世界)
  - [Volume voxelization / Volume体素化](#volume-voxelization-volume体素化)
  - [Examples of complex geometries: Linac, SPECT, PET, phantoms / 复杂几何形状的示例：直线加速器、SPECT、PET、模型](#examples-of-complex-geometries-linac-spect-pet-phantoms-复杂几何形状的示例-直线加速器-spect-pet-模型)
- [How to: Physics / 如何：物理](#how-to-physics-如何-物理)
  - [Physics List and Decay / 物理列表和衰变](#physics-list-and-decay-物理列表和衰变)
  - [Radioactive Decay / 放射性衰变](#radioactive-decay-放射性衰变)
  - [Electromagnetic Parameters / 电磁参数](#electromagnetic-parameters-电磁参数)
  - [Production cuts / 减产](#production-cuts-减产)
  - [Limit the step size / 限制步长](#limit-the-step-size-限制步长)
- [How to: Sources / 如何：Sources](#how-to-sources-如何-sources)
  - [How to add a source / 如何添加source](#how-to-add-a-source-如何添加source)
  - [How to set the number of primaries / 如何设置初选数量](#how-to-set-the-number-of-primaries-如何设置初选数量)
  - [How to position the source in space / 如何在空间中定位source](#how-to-position-the-source-in-space-如何在空间中定位source)
- [Dynamic parametrisations / 动态参数化](#dynamic-parametrisations-动态参数化)
  - [Run timing intervals / 运行时间间隔](#run-timing-intervals-运行时间间隔)
  - [General user interface / 通用用户界面](#general-user-interface-通用用户界面)
  - [Dynamic geometry / 动态几何](#dynamic-geometry-动态几何)
    - [Moving a volume / 移动volume](#moving-a-volume-移动volume)
    - [Rotating a volume / 旋转volume](#rotating-a-volume-旋转volume)
  - [Dynamic image volumes / 动态图像volumes](#dynamic-image-volumes-动态图像volumes)
  - [Dynamic voxel source / 动态体素source](#dynamic-voxel-source-动态体素source)
    - [Aligning activity and CT images / 对齐活动和CT图像](#aligning-activity-and-ct-images-对齐活动和ct图像)
  - [Automatic changers / 自动换片装置](#automatic-changers-自动换片装置)
  - [Per-run output / 每次运行输出](#per-run-output-每次运行输出)
  - [See also / 参见](#see-also-参见)
- [How to: Actors and Filters / 如何：Actors和Filters](#how-to-actors-and-filters-如何-actors和filters)
  - [Introduction / 介绍](#introduction-介绍)
  - [Attach the actor to a volume / 将 actor 附加到 volume](#attach-the-actor-to-a-volume-将-actor-附加到-volume)
  - [Filtering Actor Data / 过滤Actor数据](#filtering-actor-data-过滤actor数据)
  - [Auxiliary attributes / 辅助属性](#auxiliary-attributes-辅助属性)
  - [Actor output / Actor输出](#actor-output-actor输出)
    - [Configure the output filename / 配置输出文件名](#configure-the-output-filename-配置输出文件名)
      - [Actors with a single output / Actors 单输出](#actors-with-a-single-output-actors-单输出)
      - [Actors with multiple outputs / Actors 具有多个输出](#actors-with-multiple-outputs-actors-具有多个输出)
    - [Accessing output data via file / 通过文件访问输出数据](#accessing-output-data-via-file-通过文件访问输出数据)
    - [Accessing output data via directly from memory / 直接从内存访问输出数据](#accessing-output-data-via-directly-from-memory-直接从内存访问输出数据)
    - [Actor output in simulations with multiple runs / 多次运行模拟中的Actor输出](#actor-output-in-simulations-with-multiple-runs-多次运行模拟中的actor输出)
  - [References / 参考](#references-参考-2)
    - [Common parameters and functions / 常用参数及功能](#common-parameters-and-functions-常用参数及功能)
    - [Actor output / Actor输出](#actor-output-actor输出-2)
- [How to: Electromagnetic fields / 如何：电磁场](#how-to-electromagnetic-fields-如何-电磁场)
  - [Quick example / 快速示例](#quick-example-快速示例)
  - [Available field types / 可用字段类型](#available-field-types-可用字段类型)
    - [Magnetic fields / 磁场](#magnetic-fields-磁场)
    - [Electric fields / 电场](#electric-fields-电场)
    - [Electromagnetic fields / 电磁场](#electromagnetic-fields-电磁场)
  - [Integration accuracy parameters / 积分精度参数](#integration-accuracy-parameters-积分精度参数)
  - [Attaching fields to volumes / 将字段附加到 volumes](#attaching-fields-to-volumes-将字段附加到-volumes)
  - [Visualizing fields / 可视化字段](#visualizing-fields-可视化字段)
  - [Performance: native vs custom fields / 性能：本机字段与自定义字段](#performance-native-vs-custom-fields-性能-本机字段与自定义字段)
  - [Examples / 示例](#examples-示例)
  - [Class reference / 类参考](#class-reference-类参考)
  - [Detailed description of components / 组件详细说明](#detailed-description-of-components-组件详细说明)
- [Details: Simulation object / 详细信息：Simulation对象](#details-simulation-object-详细信息-simulation对象)
  - [Random Number Generator / 随机数生成器](#random-number-generator-随机数生成器)
  - [Run and timing / 跑步与计时](#run-and-timing-跑步与计时)
  - [Verbosity / 冗长](#verbosity-冗长)
  - [Visualisation / 可视化](#visualisation-可视化)
    - [Qt / Qt](#qt-qt)
    - [VRML / VRML](#vrml-vrml)
    - [GDML / GDML](#gdml-gdml)
  - [Multithreading / 多线程](#multithreading-多线程)
  - [Multiprocessing (advanced use) / 多处理（高级使用）](#multiprocessing-advanced-use-多处理-高级使用)
  - [User hooks / 用户挂钩](#user-hooks-用户挂钩)
- [Details: Volumes / 详细信息：Volumes](#details-volumes-详细信息-volumes)
  - [Common parameters / 常用参数](#common-parameters-常用参数)
  - [Image volume / 图片volume](#image-volume-图片volume)
    - [Description / 描述](#description-描述)
    - [Reference / 参考](#reference-参考)
  - [CSG Volumes / CSGVolumes](#csg-volumes-csgvolumes)
    - [Description / 描述](#description-描述-2)
    - [Reference / 参考](#reference-参考-2)
  - [Tesselated (mesh) volumes / 镶嵌（网格）volumes](#tesselated-mesh-volumes-镶嵌-网格-volumes)
    - [Description / 描述](#description-描述-3)
    - [Reference / 参考](#reference-参考-3)
  - [Repeated volumes / 重复volumes](#repeated-volumes-重复volumes)
    - [Description / 描述](#description-描述-4)
    - [Reference / 参考](#reference-参考-4)
  - [Repeat Parametrised Volumes / 重复参数化Volumes](#repeat-parametrised-volumes-重复参数化volumes)
    - [Reference / 参考](#reference-参考-5)
  - [Boolean volumes / 布尔volumes](#boolean-volumes-布尔volumes)
    - [Description / 描述](#description-描述-5)
    - [Reference / 参考](#reference-参考-6)
- [Details: Actors / 详细信息：Actors](#details-actors-详细信息-actors)
  - [Overview: Types of actors / 概述：actors 的类型](#overview-types-of-actors-概述-actors-的类型)
    - [Hits-related actors (digitizers) / 与点击相关的actors（数字转换器）](#hits-related-actors-digitizers-与点击相关的actors-数字转换器)
  - [SimulationStatisticsActor / SimulationStatisticsActor](#simulationstatisticsactor-simulationstatisticsactor)
    - [Description / 描述](#description-描述-6)
    - [Reference / 参考](#reference-参考-7)
  - [KillActor / KillActor](#killactor-killactor)
    - [Description / 描述](#description-描述-7)
    - [Reference / 参考](#reference-参考-8)
  - [DoseActor / DoseActor](#doseactor-doseactor)
    - [Description / 描述](#description-描述-8)
    - [Reference / 参考](#reference-参考-9)
  - [LETActor / LETActor](#letactor-letactor)
    - [Description / 描述](#description-描述-9)
    - [Reference / 参考](#reference-参考-10)
  - [REActor / REActor](#reactor-reactor)
    - [Description / 描述](#description-描述-10)
    - [Reference / 参考](#reference-参考-11)
  - [RBEActor / RBEActor](#rbeactor-rbeactor)
    - [Description / 描述](#description-描述-11)
    - [Reference / 参考](#reference-参考-12)
  - [FluenceActor / FluenceActor](#fluenceactor-fluenceactor)
    - [Description / 描述](#description-描述-12)
    - [Reference / 参考](#reference-参考-13)
  - [DepositedChargeActor / DepositedChargeActor](#depositedchargeactor-depositedchargeactor)
    - [Description / 描述](#description-描述-13)
    - [Reference / 参考](#reference-参考-14)
  - [TLEDoseActor / TLEDoseActor](#tledoseactor-tledoseactor)
    - [Description / 描述](#description-描述-14)
    - [Reference / 参考](#reference-参考-15)
  - [VoxelDepositActor / VoxelDepositActor](#voxeldepositactor-voxeldepositactor)
  - [PhaseSpaceActor / PhaseSpaceActor](#phasespaceactor-phasespaceactor)
    - [Description / 描述](#description-描述-15)
    - [Reference / 参考](#reference-参考-16)
  - [DigitizerHitsCollectionActor / DigitizerHitsCollectionActor](#digitizerhitscollectionactor-digitizerhitscollectionactor)
    - [Reference / 参考](#reference-参考-17)
  - [ProcessDefinedStepInVolumeAttributeLegacy / ProcessDefinedStepInVolumeAttributeLegacy](#processdefinedstepinvolumeattributelegacy-processdefinedstepinvolumeattributelegacy)
    - [Description / 描述](#description-描述-16)
    - [Usage / 用法](#usage-用法)
    - [Filtering / 过滤](#filtering-过滤)
  - [DigitizerAdderActor / DigitizerAdderActor](#digitizeradderactor-digitizeradderactor)
    - [Description / 描述](#description-描述-17)
    - [Reference / 参考](#reference-参考-18)
  - [DigitizerReadoutActor / DigitizerReadoutActor](#digitizerreadoutactor-digitizerreadoutactor)
    - [Description / 描述](#description-描述-18)
    - [Reference / 参考](#reference-参考-19)
  - [DigitizerBlurringActor / DigitizerBlurringActor](#digitizerblurringactor-digitizerblurringactor)
    - [Description / 描述](#description-描述-19)
    - [Reference / 参考](#reference-参考-20)
  - [DigitizerSpatialBlurringActor / DigitizerSpatialBlurringActor](#digitizerspatialblurringactor-digitizerspatialblurringactor)
    - [Description / 描述](#description-描述-20)
    - [Reference / 参考](#reference-参考-21)
  - [DigitizerEnergyWindowsActor / DigitizerEnergyWindowsActor](#digitizerenergywindowsactor-digitizerenergywindowsactor)
    - [Description / 描述](#description-描述-21)
    - [Reference / 参考](#reference-参考-22)
  - [DigitizerProjectionActor / DigitizerProjectionActor](#digitizerprojectionactor-digitizerprojectionactor)
    - [Description / 描述](#description-描述-22)
    - [Reference / 参考](#reference-参考-23)
  - [DigitizerEfficiencyActor / DigitizerEfficiencyActor](#digitizerefficiencyactor-digitizerefficiencyactor)
    - [Description / 描述](#description-描述-23)
    - [Reference / 参考](#reference-参考-24)
  - [DigitizerPileupActor / DigitizerPileupActor](#digitizerpileupactor-digitizerpileupactor)
    - [Description / 描述](#description-描述-24)
    - [Reference / 参考](#reference-参考-25)
  - [Coincidence Sorter / 巧合排序器](#coincidence-sorter-巧合排序器)
    - [Reference / 参考](#reference-参考-26)
  - [CCMod offline tools / CCMod离线工具](#ccmod-offline-tools-ccmod离线工具)
    - [Ideal singles / 理想的单身人士](#ideal-singles-理想的单身人士)
    - [Ideal coincidences / 理想的巧合](#ideal-coincidences-理想的巧合)
    - [Create cones / 创建圆锥体](#create-cones-创建圆锥体)
  - [ARFActor and ARFTrainingDatasetActor / ARFActor和ARFTrainingDatasetActor](#arfactor-and-arftrainingdatasetactor-arfactor和arftrainingdatasetactor)
    - [Description / 描述](#description-描述-25)
    - [Step 1: Creating the Training Dataset / 第 1 步：创建训练数据集](#step-1-creating-the-training-dataset-第-1-步-创建训练数据集)
    - [Step 2: Training the ARF Model / 第 2 步：训练 ARF 模型](#step-2-training-the-arf-model-第-2-步-训练-arf-模型)
    - [Step 3: Using the Trained ARF Model in Simulation / 步骤 3：在 Simulation 中使用经过训练的 ARF 模型](#step-3-using-the-trained-arf-model-in-simulation-步骤-3-在-simulation-中使用经过训练的-arf-模型)
    - [Reference / 参考](#reference-参考-27)
  - [LETActor / LETActor](#letactor-letactor-2)
  - [BremsstrahlungSplittingActor / BremsstrahlungSplittingActor](#bremsstrahlungsplittingactor-bremsstrahlungsplittingactor)
    - [Description / 描述](#description-描述-26)
    - [Reference / 参考](#reference-参考-28)
  - [Free Flight Actors and Directional Biasing / 自由飞行Actors和方向偏置](#free-flight-actors-and-directional-biasing-自由飞行actors和方向偏置)
    - [Description / 描述](#description-描述-27)
    - [GammaFreeFlightActor / GammaFreeFlightActor](#gammafreeflightactor-gammafreeflightactor)
    - [Angular Acceptance and Forced Direction Policies / 角度接受和强制方向策略](#angular-acceptance-and-forced-direction-policies-角度接受和强制方向策略)
    - [ScatterSplittingFreeFlightActor / ScatterSplittingFreeFlightActor](#scattersplittingfreeflightactor-scattersplittingfreeflightactor)
    - [Merging and Uncertainty Calculation / 合并和不确定性计算](#merging-and-uncertainty-calculation-合并和不确定性计算)
    - [Reference / 参考](#reference-参考-29)
  - [Voxelized Prompt-Gamma Actors / Voxelized 提示伽玛 Actors](#voxelized-prompt-gamma-actors-voxelized-提示伽玛-actors)
    - [Description / 描述](#description-描述-28)
    - [Reference / 参考](#reference-参考-30)
- [Reference: Auxiliary Attributes / 参考：辅助属性](#reference-auxiliary-attributes-参考-辅助属性)
  - [Overview / 概述](#overview-概述)
  - [InteractionCounterAttribute / InteractionCounterAttribute](#interactioncounterattribute-interactioncounterattribute)
    - [Description / 描述](#description-描述-29)
    - [Reference / 参考](#reference-参考-31)
  - [ProcessDefinedStepInVolumeAttributeLegacy / ProcessDefinedStepInVolumeAttributeLegacy](#processdefinedstepinvolumeattributelegacy-processdefinedstepinvolumeattributelegacy-2)
    - [Description / 描述](#description-描述-30)
  - [LastProcessDefinedStepInVolumeAttribute / LastProcessDefinedStepInVolumeAttribute](#lastprocessdefinedstepinvolumeattribute-lastprocessdefinedstepinvolumeattribute)
    - [Description / 描述](#description-描述-31)
    - [Reference / 参考](#reference-参考-32)
  - [LastInteractionPositionInVolumeAttribute / LastInteractionPositionInVolumeAttribute](#lastinteractionpositioninvolumeattribute-lastinteractionpositioninvolumeattribute)
    - [Description / 描述](#description-描述-32)
    - [Reference / 参考](#reference-参考-33)
  - [UnscatteredPrimaryAttribute / UnscatteredPrimaryAttribute](#unscatteredprimaryattribute-unscatteredprimaryattribute)
    - [Description / 描述](#description-描述-33)
    - [Reference / 参考](#reference-参考-34)
- [Details: Sources / 详细信息：Sources](#details-sources-详细信息-sources)
- [Common parameters / 常用参数](#common-parameters-常用参数-2)
  - [Coordinate system / 坐标系](#coordinate-system-坐标系)
  - [Reference / 参考](#reference-参考-35)
- [Generic source / 通用source](#generic-source-通用source)
  - [Description / 描述](#description-描述-34)
  - [Particle type / 颗粒类型](#particle-type-颗粒类型)
  - [Particle initial position / 粒子初始位置](#particle-initial-position-粒子初始位置)
  - [Source position visualization / Source位置可视化](#source-position-visualization-source位置可视化)
  - [Particle initial direction / 粒子初始方向](#particle-initial-direction-粒子初始方向)
  - [Polarization / 极化](#polarization-极化)
  - [Acceptance Angle / 接受角](#acceptance-angle-接受角)
  - [Half-life / 半衰期](#half-life-半衰期)
  - [Time Activity Curves (TAC) / 时间活动曲线 (TAC)](#time-activity-curves-tac-时间活动曲线-tac)
  - [Energy / 活力](#energy-活力)
    - [Mono / 单核细胞增多症](#mono-单核细胞增多症)
    - [Range / 范围](#range-范围)
    - [Gauss / 高斯](#gauss-高斯)
    - [Spectra / 光谱](#spectra-光谱)
    - [Predefined energy spectrum for beta+ / β+ 的预定义能谱](#predefined-energy-spectrum-for-beta-的预定义能谱)
  - [Confined source / 受限source](#confined-source-受限source)
  - [Reference / 参考](#reference-参考-36)
- [Confine Source to Detector Volumes / 将 Source 限制在探测器 Volumes 内](#confine-source-to-detector-volumes-将-source-限制在探测器-volumes-内)
  - [Reference Implementation / 参考实现](#reference-implementation-参考实现)
- [Voxelized source / Voxelizedsource](#voxelized-source-voxelizedsource)
  - [Description / 描述](#description-描述-35)
  - [Reference / 参考](#reference-参考-37)
- [Ion Pencil Beam Source / 离子笔束Source](#ion-pencil-beam-source-离子笔束source)
  - [Description / 描述](#description-描述-36)
  - [Reference / 参考](#reference-参考-38)
- [Treatment Plan Pencil Beam source / 治疗计划 Pencil Beam source](#treatment-plan-pencil-beam-source-治疗计划-pencil-beam-source)
  - [Description / 描述](#description-描述-37)
  - [Additional functionality / 附加功能](#additional-functionality-附加功能)
  - [Reference / 参考](#reference-参考-39)
- [GAN sources (Generative Adversarial Network) / GAN sources（生成对抗网络）](#gan-sources-generative-adversarial-network-gan-sources-生成对抗网络)
  - [Description / 描述](#description-描述-38)
    - [Installation Requirements / 安装要求](#installation-requirements-安装要求)
    - [Workflow Overview / 工作流程概述](#workflow-overview-工作流程概述)
    - [Training the GAN / 训练GAN](#training-the-gan-训练gan)
    - [Using the GAN Source in GATE / 在GATE中使用GANSource](#using-the-gan-source-in-gate-在gate中使用gansource)
  - [Reference / 参考](#reference-参考-40)
- [PHID source (Photon from Ion Decay) / PHID source（离子衰变产生的光子）](#phid-source-photon-from-ion-decay-phid-source-离子衰变产生的光子)
  - [Description / 描述](#description-描述-39)
  - [Command line tools / 命令行工具](#command-line-tools-命令行工具)
  - [Reference / 参考](#reference-参考-41)
- [Phase Space Source / 相空间Source](#phase-space-source-相空间source)
  - [Description / 描述](#description-描述-40)
  - [Reference / 参考](#reference-参考-42)
- [Details: Electromagnetic fields / 详细信息：电磁场](#details-electromagnetic-fields-详细信息-电磁场)
  - [Base class reference / 基类参考](#base-class-reference-基类参考)
  - [G4 Field Manager class reference / G4 现场管理器类参考](#g4-field-manager-class-reference-g4-现场管理器类参考)
- [Details: Filters / 详细信息：Filters](#details-filters-详细信息-filters)
  - [Overview / 概述](#overview-概述-2)
  - [Syntax and Logic / 语法和逻辑](#syntax-and-logic-语法和逻辑)
    - [Attribute Comparison / 属性比较](#attribute-comparison-属性比较)
    - [Logical Combination / 逻辑组合](#logical-combination-逻辑组合)
    - [Available Attributes / 可用属性](#available-attributes-可用属性)
  - [Special Filters / 特别Filters](#special-filters-特别filters)
    - [Unscattered Primary Filter / 不分散的初级Filter](#unscattered-primary-filter-不分散的初级filter)
  - [Reference / 参考](#reference-参考-43)
- [Details: Physics / 详细信息：物理](#details-physics-详细信息-物理)
  - [Physics lists / 物理列表](#physics-lists-物理列表)
  - [Radioactive Decay / 放射性衰变](#radioactive-decay-放射性衰变-2)
  - [Production cuts / 减产](#production-cuts-减产-2)
  - [User limits / 用户限制](#user-limits-用户限制)
  - [Acollinearity of Annihilation Photons (APA) / 湮灭光子的共线性 (APA)](#acollinearity-of-annihilation-photons-apa-湮灭光子的共线性-apa)
    - [Ion or e+ source / 离子或 e+ source](#ion-or-e-source-离子或-e-source)
      - [Geant4 default material / Geant4默认材质](#geant4-default-material-geant4默认材质)
      - [Material defined in <span class="title-ref">GateMaterials.db</span> / <span class="title-ref">GateMaterials.db</span> 中定义的材料](#material-defined-in-gatematerials-db-gatematerials-db-中定义的材料)
      - [Material created dynamically / 动态创建的材质](#material-created-dynamically-动态创建的材质)
    - [Back-to-back source / 背靠背source](#back-to-back-source-背靠背source)
  - [Material Ionisation Potential / 材料电离势](#material-ionisation-potential-材料电离势)
  - [Background information on physics lists in Geant4 and GATE / Geant4 和 GATE 中物理列表的背景信息](#background-information-on-physics-lists-in-geant4-and-gate-geant4-和-gate-中物理列表的背景信息)
- [Details: Optical photons / 详细信息：光学光子](#details-optical-photons-详细信息-光学光子)
  - [Optical Photon Generation / 光学光子产生](#optical-photon-generation-光学光子产生)
  - [Optical photon physics / 光学光子物理](#optical-photon-physics-光学光子物理)
  - [Defining material properties / 定义材料属性](#defining-material-properties-定义材料属性)
  - [Scintillation / 闪烁](#scintillation-闪烁)
  - [Cerenkov photons / 切伦科夫光子](#cerenkov-photons-切伦科夫光子)
  - [Absorption / 吸收](#absorption-吸收)
  - [Mie Scattering / 米氏散射](#mie-scattering-米氏散射)
  - [Rayleigh Scattering / 瑞利散射](#rayleigh-scattering-瑞利散射)
  - [Fluorescence / Wavelength shifting (WLS) / 荧光/波长偏移 (WLS)](#fluorescence-wavelength-shifting-wls-荧光-波长偏移-wls)
  - [Boundary Processes / 边界过程](#boundary-processes-边界过程)
    - [Defining surfaces / 定义表面](#defining-surfaces-定义表面)
    - [LUT_Davis model / LUT_Davis型号](#lut-davis-model-lut-davis型号)
      - [Background / 背景](#background-背景-2)
    - [UNIFIED Model / UNIFIED型号](#unified-model-unified型号)
      - [Detection of optical photons / 光学光子的检测](#detection-of-optical-photons-光学光子的检测)
  - [Method 1 - Running OptiGAN with Simulation / 方法 1 - 运行 OptiGAN 和 Simulation](#method-1-running-optigan-with-simulation-方法-1-运行-optigan-和-simulation)
  - [Method 2 - Running OptiGAN After Simulation / 方法 2 - 在 Simulation 之后运行 OptiGAN](#method-2-running-optigan-after-simulation-方法-2-在-simulation-之后运行-optigan)
  - [Workflow of OptiGAN module in Gate 10 / Gate 10 OptiGAN模块的工作流程](#workflow-of-optigan-module-in-gate-10-gate-10-optigan模块的工作流程)
- [Details: Volume and source voxelization / 详细信息：Volume 和 source 体素化](#details-volume-and-source-voxelization-详细信息-volume-和-source-体素化)
  - [From volumes to voxels / 从volumes到体素](#from-volumes-to-voxels-从volumes到体素)
  - [From voxelization to ImageVolumes / 从体素化到ImageVolumes](#from-voxelization-to-imagevolumes-从体素化到imagevolumes)
  - [From activity source to voxelized source / 从活动source到体素化source](#from-activity-source-to-voxelized-source-从活动source到体素化source)
  - [Complete example with the NEAM IEC volume + command line / 使用NEAMIECvolume+命令行的完整示例](#complete-example-with-the-neam-iec-volume-command-line-使用neamiecvolume-命令行的完整示例)
- [Details: Attenuation image / 详细信息：衰减图像](#details-attenuation-image-详细信息-衰减图像)
  - [Preconfigured complex components / 预配置的复杂组件](#preconfigured-complex-components-预配置的复杂组件)
- [Contributions / 贡献](#contributions-贡献)
- [Dose rate computation / 剂量率计算](#dose-rate-computation-剂量率计算)
- [Phantoms / 幻影](#phantoms-幻影)
  - [Phantom: IEC 6 spheres NEMA phantom / 幻影：IEC 6 个球体 NEMA 幻影](#phantom-iec-6-spheres-nema-phantom-幻影-iec-6-个球体-nema-幻影)
  - [Phantom: cylinder phantom for PET NECR / 模型：PETNECR的圆柱体模型](#phantom-cylinder-phantom-for-pet-necr-模型-petnecr的圆柱体模型)
- [Radiation therapy linac / 放射治疗直线加速器](#radiation-therapy-linac-放射治疗直线加速器)
  - [Elekta Synergy (no collimator) / Elekta Synergy（无准直器）](#elekta-synergy-no-collimator-elekta-synergy-无准直器)
  - [Elekta Versa HD / Elekta Versa HD](#elekta-versa-hd-elekta-versa-hd)
- [SPECT imaging systems / SPECT成像系统](#spect-imaging-systems-spect成像系统)
  - [GE Discovery 670 SPECT / GE发现670SPECT](#ge-discovery-670-spect-ge发现670spect)
  - [Siemens Symbia Intevo Bold SPECT / 西门子 Symbia Intevo Bold SPECT](#siemens-symbia-intevo-bold-spect-西门子-symbia-intevo-bold-spect)
  - [Gate to PyTomography Reconstruction / PyTomography重建之门](#gate-to-pytomography-reconstruction-pytomography重建之门)
    - [Part 1: Quick Start / 第 1 部分：快速入门](#part-1-quick-start-第-1-部分-快速入门)
    - [Part 2: Under the Hood / 第 2 部分：幕后花絮](#part-2-under-the-hood-第-2-部分-幕后花絮)
- [PET imaging systems / PET成像系统](#pet-imaging-systems-pet成像系统)
  - [Philips Vereos Digital PET / 飞利浦 Vereos 数码PET](#philips-vereos-digital-pet-飞利浦-vereos-数码pet)
  - [Siemens Biograph Vision PET / 西门子传记愿景PET](#siemens-biograph-vision-pet-西门子传记愿景pet)
  - [How to migrate from GATE 9 to 10 / 如何从GATE9迁移到10](#how-to-migrate-from-gate-9-to-10-如何从gate9迁移到10)
- [From GATE 9 to 10: Intro / 从GATE9到10：简介](#from-gate-9-to-10-intro-从gate9到10-简介)
- [From GATE 9 to 10 - Example Proton CT / 从 GATE 9 到 10 - 例如质子 CT](#from-gate-9-to-10-example-proton-ct-从-gate-9-到-10-例如质子-ct)
  - [Initialization / 初始化](#initialization-初始化)
    - [GATE 9 / GATE9](#gate-9-gate9)
    - [GATE 10 / GATE10](#gate-10-gate10)
  - [Geometry / 几何学](#geometry-几何学)
    - [GATE 9 / GATE9](#gate-9-gate9-2)
    - [GATE 10 / GATE10](#gate-10-gate10-2)
  - [Phantom / 幻影](#phantom-幻影)
    - [GATE 9 / GATE9](#gate-9-gate9-3)
    - [GATE 10 / GATE10](#gate-10-gate10-3)
  - [Beam / 光束](#beam-光束)
    - [GATE 9 / GATE9](#gate-9-gate9-4)
    - [GATE 10 / GATE10](#gate-10-gate10-4)
  - [Physics list / 物理列表](#physics-list-物理列表)
    - [GATE 9 / GATE9](#gate-9-gate9-5)
    - [GATE 10 / GATE10](#gate-10-gate10-5)
  - [Phase spaces / 相空间](#phase-spaces-相空间)
    - [GATE 9 / GATE9](#gate-9-gate9-6)
    - [GATE 10 / GATE10](#gate-10-gate10-6)
  - [Particles stats / 粒子统计](#particles-stats-粒子统计)
    - [GATE 9 / GATE9](#gate-9-gate9-7)
    - [GATE 10 / GATE10](#gate-10-gate10-7)
  - [Main / 主要的](#main-主要的)
    - [GATE 9 / GATE9](#gate-9-gate9-8)
    - [GATE 10 / GATE10](#gate-10-gate10-8)
- [From GATE 9 to 10 - Example Optical Physics / 从 GATE 9 到 10 - 光学物理示例](#from-gate-9-to-10-example-optical-physics-从-gate-9-到-10-光学物理示例)
- [Geometry / 几何学](#geometry-几何学-2)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-2)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-2)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-3)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-3)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-4)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-4)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-5)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-5)
- [Physics / 物理](#physics-物理)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-6)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-6)
- [Optical Surfaces / 光学表面](#optical-surfaces-光学表面)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-7)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-7)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-8)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-8)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-9)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-9)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-10)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-10)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-11)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-11)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-12)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-12)
- [Electron Source / 电子Source](#electron-source-电子source)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-13)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-13)
- [Actor / Actor](#actor-actor)
  - [Gate 9 / 9号登机口](#gate-9-9号登机口-14)
  - [Gate 10 / 10号登机口](#gate-10-10号登机口-14)
  - [Command line tools / 命令行工具](#command-line-tools-命令行工具-2)
- [Additional Functionalities / 附加功能](#additional-functionalities-附加功能)

<a id="opengate-user-guide-opengate用户指南"></a>
# OpenGATE User Guide

**中文：OpenGATE用户指南**

Source: https://github.com/OpenGATE/opengate/tree/master/docs/source/user_guide

> 中文：Source：https://github.com/OpenGATE/opengate/tree/master/docs/source/user_guide

Commit: `952f38add2b89ae48f4bc4203f4036c428bad1df`

> 中文：提交：`952f38add2b89ae48f4bc4203f4036c428bad1df`

Merge order: recursive expansion of `index.rst` toctree entries.

> 中文：合并顺序：`index.rst`目录树条目的递归扩展。



<!-- Source: index.rst -->


<a id="user-guide-用户指南"></a>
# User Guide

**中文：用户指南**


<a id="getting-started-入门"></a>
## Getting started

**中文：入门**



<!-- Source: user_guide_installation.rst -->


<a id="how-to-installation-如何-安装"></a>
# How to: Installation

**中文：如何：安装**

Install GATE with:

> 中文：安装GATE：

``` bash
python -m venv opengate_env
source opengate_env/bin/activate
pip install --upgrade pip
pip install opengate
```

Then, you can create a simulation using the <span class="title-ref">opengate</span> module (see below). For **developers**, please check the [developer guide](developer_guide/index.html) for the developer installation.

> 中文：然后，您可以使用<span class="title-ref">opengate</span>模块创建simulation（见下文）。对于**开发者**，请查看[开发者指南](developer_guide/index.html)以了解开发者安装。

> [!TIP]
> We highly recommend creating a specific Python environment to 1) ensure all dependencies are handled properly, and 2) avoid mixing with your other Python modules. For example, you can use <span class="title-ref">venv</span>.

> [!TIP]
> 我们强烈建议创建一个特定的 Python 环境，以 1) 确保正确处理所有依赖项，2) 避免与其他 Python 模块混合。例如，您可以使用<span class="title-ref">venv</span>。

If you already have <span class="title-ref">opengate</span> installed, upgrade it with:

> 中文：如果您已经安装了<span class="title-ref">opengate</span>，请使用以下命令进行升级：

``` bash
pip install --upgrade opengate
```

Once installed, we recommend checking the installation by printing GATE information and running the tests:

> 中文：安装后，我们建议通过打印GATE信息并运行测试来检查安装：

``` bash
opengate_info
opengate_tests
```

The first time a simulation is executed, Geant4 data must be downloaded and installed. This step is automated but may take some time depending on your bandwidth. Note that this is only done once. Running <span class="title-ref">opengate_info</span> will display details and the path of the data.

> 中文：第一次执行simulation时，必须下载并安装Geant4数据。此步骤是自动执行的，但可能需要一些时间，具体取决于您的带宽。请注意，此操作仅执行一次。运行<span class="title-ref">opengate_info</span>将显示详细信息和数据路径。

For some systems (clusters or older computers), the main <span class="title-ref">opengate_core</span> cannot be used due to the lack of libGL or other visualization libraries. For Linux systems, we offer a version without visualization and using older libraries. You can install it with:

> 中文：对于某些系统（集群或较旧的计算机），由于缺少 libGL 或其他可视化库，无法使用主<span class="title-ref">opengate_core</span>。对于 Linux 系统，我们提供了一个没有可视化并使用旧库的版本。您可以使用以下命令安装它：

``` bash
python -m venv opengate_env
source opengate_env/bin/activate
pip install --upgrade pip
pip install opengate
pip install --force-reinstall "opengate[novis]"
```

Note that the option <span class="title-ref">--force-reinstall</span> is only needed if you already installed the conventional <span class="title-ref">opengate</span> before.

> 中文：请注意，仅当您之前已经安装了传统的<span class="title-ref">opengate</span>时才需要选项<span class="title-ref">--force-reinstall</span>。

Additional help : ["Installing Gate 10 in Ubuntu 22 in WSL2 in Windows 11 AMD64"](https://drive.google.com/file/d/1lQW2u-935ev0l5oqt5MUDaLGhYRlanVB/view?usp=drive_link)

> 中文：其他帮助：[“在 Windows 11 AMD64 中的 WSL2 中的 Ubuntu 22 中安装 Gate 10”](https://drive.google.com/file/d/1lQW2u-935ev0l5oqt5MUDaLGhYRlanVB/view?usp=drive_link)


<!-- Source: user_guide_intro.rst -->


<a id="the-motivation-behind-gate-10-gate10-背后的动机"></a>
# The Motivation Behind GATE 10

**中文：GATE10 背后的动机**

<a id="background-背景"></a>
## Background

**中文：背景**

The GATE project is more than 15 years old, and it has evolved significantly over that time. The software, in its version 9.x, can perform a wide range of particle transport simulations, especially in medical physics, including various imaging systems (PET, SPECT, Compton Cameras, X-ray, etc.) and dosimetry calculations (external and internal radiotherapy, ion beam therapy, nuclear medicine, etc.). GATE has been instrumental in numerous academic research projects and industrial developments, resulting in hundreds of scientific publications since its inception.

> 中文：GATE 项目已有 15 年以上的历史，并且在这段时间里已经发生了显着的发展。该软件的 9.x 版本可以执行广泛的粒子输运模拟，特别是在医学物理领域，包括各种成像系统（PET、SPECT、康普顿相机、X 射线等）和剂量计算（体外和体内放射治疗、离子束治疗、核医学等）。 GATE 自成立以来在众多学术研究项目和工业发展中发挥了重要作用，出版了数百种科学出版物。

GATE fully relies on [Geant4](http://www.geant4.org) for the Monte Carlo engine and provides: 1) easy access to Geant4 functionalities, 2) additional features (e.g., variance reduction techniques), and 3) collaborative development to share source code.

> 中文：GATE 完全依赖于 Monte Carlo 引擎的 [Geant4](http://www.geant4.org)，并提供：1) 轻松访问 Geant4 功能，2) 附加功能（e.g.，方差减少技术），以及 3) 协作开发以共享 source 代码。

Traditionally, GATE users configured simulations using "macro" files (<span class="title-ref">.mac</span>). These static configuration files contained Geant4-style commands, enabling users to set up simulations without directly implementing any C++ Geant4 code. Other projects, such as Gamos or Topas, follow similar principles.

> 中文：传统上，GATE 用户使用“宏”文件 (<span class="title-ref">.mac</span>) 配置模拟。这些静态配置文件包含Geant4风格的命令，使用户能够设置模拟，而无需直接实现任何C++Geant4代码。其他项目，例如 Gamos 或 Topas，也遵循类似的原则。

<a id="as-time-goes-by-随着时间的流逝"></a>
## As Time Goes By

**中文：随着时间的流逝**

Since GATE's inception, significant changes have occurred in computer science and medical physics, including the rise of machine learning. The Python programming language has become widely used for various tasks in medical physics-oriented research and applications. Moreover, the Geant4 project remains very active and is guaranteed to be maintained for at least ten more years (as of 2020).

> 中文：自GATE成立以来，计算机科学和医学物理学发生了重大变化，包括机器学习的兴起。 Python 编程语言已广泛用于医学物理导向的研究和应用中的各种任务。此外，Geant4项目仍然非常活跃，并保证至少维持十年（截至2020年）。

Despite its utility and unique features (collaborative, open-source, dedicated to medical physics), the legacy GATE software is beginning to show its age from a software development perspective. The source code has evolved over nearly 20 years, shaped by contributions from hundreds of developers. The current GitHub repository lists around 70 unique [contributors](https://github.com/OpenGATE/Gate/blob/develop/AUTHORS), although this repository was only established around 2012, so early contributors are not all listed. This diversity has fostered innovation and experimentation, but it has also led to maintenance challenges. Some parts of the code are "abandoned," and others are duplicated. Additionally, the C++ language has evolved significantly over the past 20 years, introducing efficient and convenient concepts like smart pointers, lambda functions, and the <span class="title-ref">auto</span> keyword, which enhance code robustness and maintainability.

> 中文：尽管其实用性和独特功能（协作、开放source、致力于医学物理），遗留的GATE软件从软件开发的角度开始显示出它的时代性。 source 代码经过近 20 年的发展，受到数百名开发人员的贡献。当前的GitHub存储库列出了大约70个独特的[贡献者](https://github.com/OpenGATE/Gate/blob/develop/AUTHORS)，尽管该存储库仅在2012年左右建立，因此早期贡献者并未全部列出。这种多样性促进了创新和实验，但也带来了维护方面的挑战。代码的某些部分被“废弃”，而其他部分则被重复。此外，C++ 语言在过去 20 年中取得了显着发展，引入了智能指针、lambda 函数和 <span class="title-ref">auto</span> 关键字等高效便捷的概念，增强了代码的稳健性和可维护性。

<a id="towards-new-frontiers-迈向新领域"></a>
## Towards New Frontiers

**中文：迈向新领域**

Mindful of GATE's core principles (community-based, open-source, and oriented towards medical physics), we embarked on a project to propose a new way of performing Monte Carlo simulations in medical physics. The goal of GATE 10 is to provide a simple-to-use yet flexible Python-based interface through which users can set up Geant4 simulations. Internally, GATE 10 aims to offer developers and contributors structures and interfaces that simplify implementing and maintaining new features.

> 中文：考虑到GATE的核心原则（基于社区、开放source、面向医学物理学），我们启动了一个项目，提出一种在医学物理学中执行蒙特卡罗模拟的新方法。 GATE10 的目标是提供一个简单易用且灵活的基于Python的界面，用户可以通过该界面设置Geant4模拟。在内部，GATE10 旨在为开发人员和贡献者提供简化实施和维护新功能的结构和接口。

We undertook this (ambitious?) experiment, fully aware of the substantial effort it would require. Initially, we were uncertain if the goal was feasible. Today, we are proud that GATE 10 is a fully functional Monte Carlo software capable of (almost) replacing the legacy GATE 9.x code. This has been possible thanks to the group of developers who have tirelessly worked on the new software and the courageous users who tried GATE 10 at early stages and provided invaluable feedback.

> 中文：我们进行了这个（雄心勃勃的？）实验，充分意识到它需要付出巨大的努力。最初，我们不确定这个目标是否可行。今天，我们感到自豪的是，GATE10 是一款功能齐全的蒙特卡罗软件，能够（几乎）取代旧版GATE9.x 代码。这要归功于为新软件不懈努力的开发人员团队以及在早期阶段尝试GATE10并提供宝贵反馈的勇敢用户。

Many exciting and fun features are awaiting development and implementation, so take a seat and hop on board.

> 中文：许多令人兴奋和有趣的功能正在等待开发和实施，所以坐下来加入吧。

Never stop exploring!

> 中文：永远不要停止探索！

\(2024\)

> 中文：\（2024年\）


<!-- Source: user_guide_resources.rst -->


<a id="teaching-resources-and-examples-教学资源和实例"></a>
# Teaching Resources and Examples

**中文：教学资源和实例**

*Warning*: These resources are only updated infrequently, you may need to adapt them to changes in the Opengate version.

> 中文：*警告*：这些资源很少更新，您可能需要调整它们以适应 Opengate 版本中的更改。

- [Exercises](https://gitlab.in2p3.fr/davidsarrut/gate_exercices_2) (initially developed for DQPRM, French medical physics diploma)
- [Training](https://drive.google.com/drive/folders/1bcIS5OPLOBzhLo0NvrLJL5IxVQidNYCF) (initially developed for Opengate teaching)
- [Introduction to GATE10](https://www.dropbox.com/scl/fi/zk6z48yuihyx7dhuuuqyd/python-gate-10.pdf?rlkey=stkcdgygudp265qu4sh4gcni2&dl=0) (end of 2025, warning may not be up to date)
- [Slides (very raw!) from some technical meetings](https://www.dropbox.com/scl/fo/dv9dh8rl54h70esu7z5n2/AJzMLceFVT62eZZI5Rlzy9s?rlkey=uc6kccwlarrs25o0uoxqaonxo&st=pi7y8z9j&dl=0) (more some notes than real ressources)
- [Geant 4 66th Forum end 2025](https://indico.cern.ch/event/1615896/timetable/?view=standard) Geant4 information
- [Geant 4 events](https://geant4.web.cern.ch/collaboration/events) Geant4 events
- [Geant 4 past events](https://geant4.web.cern.ch/collaboration/events?past) Geant4 past events

中文：
- [练习](https://gitlab.in2p3.fr/davidsarrut/gate_exercices_2)（最初为DQPRM开发，法国医学物理文凭）
- [培训](https://drive.google.com/drive/folders/1bcIS5OPLOBzhLo0NvrLJL5IxVQidNYCF)（最初为 Opengate 教学开发）
- [GATE10](https://www.dropbox.com/scl/fi/zk6z48yuihyx7dhuuuqyd/python-gate-10.pdf?rlkey=stkcdgygudp265qu4sh4gcni2&dl=0) 简介（2025 年底，警告可能不是最新的）
- [来自一些技术会议的幻灯片（非常原始！）](https://www.dropbox.com/scl/fo/dv9dh8rl54h70esu7z5n2/AJzMLceFVT62eZZI5Rlzy9s?rlkey=uc6kccwlarrs25o0uoxqaonxo&st=pi7y8z9j&dl=0)（更多注释而不是真正的资源）
- [Geant 4 第 66 届论坛 2025 年底](https://indico.cern.ch/event/1615896/timetable/?view=standard) Geant4 信息
- [Geant 4 事件](https://geant4.web.cern.ch/collaboration/events) Geant4 事件
- [Geant 4 过去的事件](https://geant4.web.cern.ch/collaboration/events?past) Geant4 过去的事件


<!-- Source: user_guide_meetings.rst -->


<a id="opengate-meetings-and-hackathons-opengate-会议和黑客马拉松"></a>
# Opengate meetings and hackathons

**中文：Opengate 会议和黑客马拉松**

You should find a lot of presentations and materials in the following events:

> 中文：您应该在以下活动中找到大量演示文稿和材料：

- 2026 *opengate meeting*, Strasbourg, France **soon (31 April)** <https://indico.in2p3.fr/event/37870/>
- 2026 **Hackathon**, Deflt, the Netherlands <https://indico.in2p3.fr/event/37622>
- 2025 *opengate meeting*, Athens, Greece <https://indico.in2p3.fr/e/gate2025>
- 2024 *opengate meeting*, Orsay, France <https://indico.in2p3.fr/e/gate2024>
- 2024 **Hackathon**, Lyon, France <https://indico.in2p3.fr/event/30972>
- 2023 *opengate meeting*, Kraków, Poland <https://indico.in2p3.fr/e/gate2023>
- 2023 **Hackathon**, Kraków, Poland <https://indico.in2p3.fr/event/28828/page/3389-hackathon>
- 2022 *opengate meeting*, on line (covid) <https://indico.in2p3.fr/e/gate2022>
- 2021 *opengate meeting*, on line (covid) <https://indico.in2p3.fr/event/25334>
- 2020 *opengate meeting*, on line (covid) <https://indico.in2p3.fr/event/21826>
- 2019 *opengate meeting*, Lyon, France <https://indico.in2p3.fr/event/19280>
- 2018 *opengate meeting*, Orsay, France <https://indico.in2p3.fr/event/18030>
- 2017 *opengate meeting*, Clermont Ferrand, France <https://indico.in2p3.fr/event/14255>
- 2016 *opengate meeting*, Strasbourg, France
- 2016 *opengate meeting*, Orsay, France
- 2015 *opengate meeting*, Vienna, Austria
- 2015 *opengate meeting*, Toulouse, France
- 2014 *opengate meeting*, Köln, Germany
- and more ... lost in our memories ;)

中文：
- 2026 年 *opengate 会议*，法国斯特拉斯堡 **很快（4 月 31 日）** <https://indico.in2p3.fr/event/37870/>
- 2026 **黑客马拉松**，荷兰 Deflt <https://indico.in2p3.fr/event/37622>
- 2025 年 *opengate 会议*，希腊雅典 <https://indico.in2p3.fr/e/gate2025>
- 2024 年 *opengate 会议*，法国奥赛 <https://indico.in2p3.fr/e/gate2024>
- 2024 **黑客马拉松**，法国里昂 <https://indico.in2p3.fr/event/30972>
- 2023 年 *opengate 会议*，波兰克拉科夫 <https://indico.in2p3.fr/e/gate2023>
- 2023 **黑客马拉松**，克拉科夫，波兰 <https://indico.in2p3.fr/event/28828/page/3389-hackathon>
- 2022 年 *opengate 会议*，在线 (covid) <https://indico.in2p3.fr/e/gate2022>
- 2021 年 *opengate 会议*，在线 (covid) <https://indico.in2p3.fr/event/25334>
- 2020 *opengate 会议*，在线 (covid) <https://indico.in2p3.fr/event/21826>
- 2019 *opengate 会议*，法国里昂 <https://indico.in2p3.fr/event/19280>
- 2018 *opengate 会议*，奥赛，法国 <https://indico.in2p3.fr/event/18030>
- 2017 *opengate 会议*，法国克莱蒙费朗 <https://indico.in2p3.fr/event/14255>
- 2016 *opengate 会议*，法国斯特拉斯堡
- 2016 *opengate 会议*，法国奥赛
- 2015 *opengate 会议*，奥地利维也纳
- 2015 *opengate 会议*，法国图卢兹
- 2014 *opengate 会议*，德国科隆
- 还有更多......迷失在我们的记忆中；）


<a id="how-to-setup-a-simulation-如何设置simulation"></a>
## How to setup a simulation

**中文：如何设置simulation**



<!-- Source: user_guide_first_simulation.rst -->


<a id="set-up-a-first-simulation-设置第一个simulation"></a>
# Set up a first simulation

**中文：设置第一个simulation**

<a id="the-simulation-object-simulation对象"></a>
## The Simulation object

**中文：Simulation对象**

Any simulation starts by defining the `~.opengate.managers.Simulation` object. A script can only contain **one** such `~.opengate.managers.Simulation` object.

> 中文：任何simulation都从定义`~.opengate.managers.Simulation`对象开始。脚本只能包含 **一个** 这样的 `~.opengate.managers.Simulation` 对象。

``` python
import opengate as gate
sim = gate.Simulation()
```

You can set general options via the `~.opengate.managers.Simulation` object, for example:

> 中文：您可以通过 `~.opengate.managers.Simulation` 对象设置常规选项，例如：

``` python
import opengate as gate

sim = gate.Simulation()
sim.g4_verbose = False
sim.visu = False
sim.random_seed = 'auto'
sim.number_of_threads = 1
```

To know all input parameters and their default values, you can do:

> 中文：要了解所有输入参数及其默认值，您可以执行以下操作：

``` python
import opengate as gate
gate.help_on_user_info(gate.Simulation)
```

To get help about a specific input parameter, you can do:

> 中文：要获取有关特定输入参数的帮助，您可以执行以下操作：

``` python
import opengate as gate
gate.help_on_user_info(gate.Simulation.number_of_threads)
```

<a id="components-of-a-simulation-simulation的组成部分"></a>
## Components of a simulation

**中文：simulation的组成部分**

A simulation usually contains four kinds of main components that will be described in more detail further down:

> 中文：simulation通常包含四种主要组件，下面将对其进行更详细的描述：

- **Geometry**: all geometrical elements that compose the scene, such as phantoms, detectors, etc. These are referred to as *Volumes*.
- **Sources**: all sources of primary particles.
- **Physics**: the physics models used by Geant4 and their parameters.
- **Actors**: these are the building blocks that actually extract information from the simulation and generate output, or that interact and steer the simulation. Typical examples are actors that calculate dose deposition on a voxel grid or detect particles and their properties. Note: other Monte Carlo use the term 'scorer'.

中文：
- **几何**：构成场景的所有几何元素，例如模型、探测器等。这些被称为 *Volumes*。
- **Sources**：所有初级粒子sources。
- **物理**：Geant4使用的物理模型及其参数。
- **Actors**：这些是实际从simulation中提取信息并生成输出，或者与simulation交互和引导的构建块。典型的例子是actors，计算体素网格上的剂量沉积或检测粒子及其特性。注意：其他蒙特卡洛使用术语“得分手”。

The general structure of a GATE 10 simulation script follows this simple example:

> 中文：GATE 10 simulation 脚本的一般结构遵循以下简单示例：

``` python
import opengate as gate

if __name__ == "__main__":
    sim = gate.Simulation()
    sim.output_dir = <YOUR_OUTPUT_DIRECTORY_OF_CHOICE>

    wb = sim.add_volume("Box", name="waterbox")
    # configure the volume ...
    cm = gate.g4_units.cm
    wb.size = [10 * cm, 5 * cm, 10 * cm]
    # ...

    source = sim.add_source("GenericSource", name="Default")
    MeV = gate.g4_units.MeV
    Bq = gate.g4_units.Bq
    source.particle = "proton"
    source.energy.mono = 240 * gate.g4_units.MeV
    # ...

    stats = sim.add_actor("SimulationStatisticsActor", "Stats")

    sim.run()
```

The simulation is started by the command `sim.run()`. Optionally, the simulation can be run in a subprocess via

> 中文：simulation 由命令`sim.run()`启动。或者，simulation 可以通过以下方式在子进程中运行

``` python
sim.run(start_new_process=True)
```

This is necessary if a simulation is run multiple times from the same script, e.g., in a loop, or when working in an interactive python terminal or notebook.

> 中文：如果simulation在循环中从同一脚本e.g.运行多次，或者在交互式Python终端或笔记本中工作时，这是必要的。

> [!IMPORTANT]
> You **should always** place the part of the script that actually executes the simulation in a block protected by `if __name__ == "__main__":`, as in the example above. Key functionalities of GATE 10 will not work otherwise.

> [!IMPORTANT]
> 您**应该始终**将实际执行simulation的脚本部分放置在受`if __name__ == "__main__":`保护的块中，如上例所示。否则，GATE10 的关键功能将无法工作。

<a id="units-单位"></a>
## Units

**中文：单位**

Geant4 physics units are collected in <span class="title-ref">opengate.g4_units</span> and you can assign the ones you need to a variable inside your script for convenience:

> 中文：Geant4 物理单位收集在 <span class="title-ref">opengate.g4_units</span> 中，为了方便起见，您可以将所需的物理单位分配给脚本内的变量：

``` python
import opengate as gate

cm = gate.g4_units.cm
eV = gate.g4_units.eV
MeV = gate.g4_units.MeV
x = 32 * cm
energy = 150 * MeV
print(f'The energy is {energy/eV} eV')
```

The units behave like in the Geant4 [system of units](https://geant4.web.cern.ch/documentation/dev/bfad_html/ForApplicationDevelopers/Fundamentals/unitSystem.html).

> 中文：这些单位的行为类似于 Geant4 [单位系统](https://geant4.web.cern.ch/documentation/dev/bfad_html/ForApplicationDevelopers/Fundamentals/unitSystem.html)。

<a id="references-参考"></a>
## References

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.managers.Simulation

> 中文：opengate.managers.Simulation

</div>

> 中文：</div>

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.managers.Simulation.run

> 中文：opengate.managers.Simulation.run

</div>

> 中文：</div>


<!-- Source: user_guide_volumes.rst -->


<a id="how-to-geometry-and-volumes-如何-几何和volumes"></a>
# How to: Geometry and volumes

**中文：如何：几何和volumes**

Gate fundamentally relies on the geometry principles of Geant4, but provides the user with an easy-to-use interface to set up the geometry of a simulation. In this part of the Gate user guide, we explain how a simulation geometry is set up in Gate.

> 中文：Gate 从根本上依赖于Geant4的几何原理，但为用户提供了一个易于使用的界面来设置simulation的几何形状。在 Gate 用户指南的这一部分中，我们解释了如何在 Gate 中设置 simulation 几何体。

Under the hood, geometry is handled and parametrized by Geant4. GATE just sets it up for you. Therefore, it might be worthwhile looking at the [Geant4 user guide](http://geant4-userdoc.web.cern.ch/geant4-userdoc/UsersGuides/ForApplicationDeveloper/html/Detector/Geometry/geomSolids.html#constructed-solid-geometry-csg-solids) as well.

> 中文：在引擎盖下，几何图形由Geant4处理和参数化。 GATE 只是为您设置。因此，也可能值得查看[Geant4用户指南](http://geant4-userdoc.web.cern.ch/geant4-userdoc/UsersGuides/ForApplicationDeveloper/html/Detector/Geometry/geomSolids.html#constructed-solid-geometry-csg-solids)。

Volumes are the components that make up the simulation geometry. Following Geant4 logic, a volume contains information about its shape, its placement in space, its material, and possibly settings about physics modeling within that volume. In Gate, all these properties are stored and handled in a single volume object, e.g.a `opengate.geometry.volumes.BoxVolume`, `opengate.geometry.volumes.SphereVolume`, `opengate.geometry.volumes.ImageVolume`.

> 中文：Volumes 是构成simulation 几何体的组件。遵循Geant4逻辑，volume包含有关其形状、其在空间中的位置、其材料以及有关volume内的物理建模的可能设置的信息。在 Gate 中，所有这些属性都在单个 volume 对象、e.g.a `opengate.geometry.volumes.BoxVolume`、`opengate.geometry.volumes.SphereVolume`、`opengate.geometry.volumes.ImageVolume` 中存储和处理。

<a id="create-a-volume-创建volume"></a>
## Create a volume

**中文：创建volume**

Volumes are managed by the VolumeManager and can be created in two ways:

> 中文：Volumes 由VolumeManager 管理，可以通过两种方式创建：

1)  … with the `add_volume` command, providing the type of volume as string argument. It is mandatory to provide a unique name as well. A volume is created according to the specified volume type and the volume object is returned. Example:

> 中文：1)  … with the `add_volume` command, providing the type of volume as string argument.还必须提供唯一的名称。 A volume is created according to the specified volume type and the volume object is returned.例子：

``` python
import opengate as gate
sim = gate.Simulation()
myboxvol = sim.add_volume('Box', name='mybox')
```

Most users will opt for this way of creating volumes.

> 中文：大多数用户会选择这种创建volumes的方式。

2)  … by calling the volume class. In this case, the volume is created, but not yet added to the simulation. It has to be added to the simulation explicitly. Example:

> 中文：2) ...通过调用volume类。在本例中，已创建 volume，但尚未添加到 simulation。必须将其明确添加到 simulation 中。例子：

``` python
import opengate as gate
sim = gate.Simulation()
myspherevol = gate.geometry.volumes.SphereVolume(name='mysphere')
sim.add_volume(myspherevol)
```

This second way of creating volumes is useful in cases where the volume is needed but should not be part of the simulation. For example, if it serves as basis for a `boolean operation <boolean_vol>`, e.g. to be intersected with another volume.

> 中文：创建 volumes 的第二种方法在需要 volume 但不应成为 simulation 一部分的情况下很有用。例如，如果它作为 `boolean operation <boolean_vol>`、e.g 的基础。 与另一个volume相交。

Note that the `add_volume` command in the second example does not require the `name` because the volume already exists and already has a name. For the same reason, the `add_volume` command does not return anything, i.e. it returns `None`.

> 中文：请注意，第二个示例中的`add_volume`命令不需要`name`，因为volume已经存在并且已经有名称。出于同样的原因，`add_volume` 命令不返回任何内容，i.e。 它返回`None`。

Note: Every simulation has a default volume called `world` (lowercase) which is automatically created.

> 中文：注意：每个simulation都有一个自动创建的默认volume，称为`world`（小写）。

<a id="set-the-parameters-of-a-volume-设置volume的参数"></a>
## Set the parameters of a volume

**中文：设置volume的参数**

The parameters of a volume can be set as follows:

> 中文：volume的参数可以设置如下：

``` python
import opengate as gate
sim = gate.Simulation()
vol = sim.add_volume('Box', 'mybox')
vol.material = 'G4_AIR'
vol.mother = 'world'  # by default
cm = gate.g4_units.cm
mm = gate.g4_units.mm
vol.size = [10 * cm, 5 * cm, 15 * mm]
```

Use `print` to get an overview of all the parameters of a volume:

> 中文：使用 `print` 获取 volume 的所有参数的概览：

``` python
print(vol)
```

In an interactive python console, e.g. ipython, you can also type `help(vol)` to get an explanation of the parameters.

> 中文：在交互式 python 控制台中，e.g。 ipython，您还可以输入`help(vol)`来获取参数的解释。

To dump a list of all available volume types:

> 中文：要转储所有可用 volume 类型的列表：

``` python
print('Volume types :')
print(sim.volume_manager.dump_volume_types())
```

<a id="examples-of-volumes-volumes-的示例"></a>
## Examples of volumes

**中文：volumes 的示例**

These are examples of how to add and configure volumes in Gate. A more detailed description is in section `volumes-reference-label`. A test with all available volumes is available in [test0089_geometries.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test089_geometries.py).

> 中文：这些是如何在 Gate 中添加和配置 volumes 的示例。更详细的描述参见第 `volumes-reference-label` 节。 [test0089_geometries.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test089_geometries.py)中提供了包含所有可用volumes的测试。

``` python
# A box
myBoxVolume = sim.add_volume("Box", "myBoxVolume")
myBoxVolume.size = [8 * cm, 20 * cm, 8 * cm]
myBoxVolume.translation = [0 * cm, 8 * cm, 0 * cm]
myBoxVolume.mother = "world"
myBoxVolume.material = "Water" # from your GateMaterials.db
myBoxVolume.color = [0, 0, 0, 0.5]
myBoxVolume.style = "solid"
```

``` python
# A sphere
mySphereVolume = sim.add_volume("Sphere", "mySphereVolume")
mySphereVolume.mother = "world"
mySphereVolume.rmin = 0 * cm
mySphereVolume.rmax = 5 * cm
mySphereVolume.translation = [0 * cm, 0 * cm, 20 * cm]
mySphereVolume.material = "Water" # from your GateMaterials.db
mySphereVolume.color = [1, 0, 0, 1]
mySphereVolume.style = "wireframe"
```

<a id="volume-hierarchy-volume层次结构"></a>
## Volume hierarchy

**中文：Volume层次结构**

All volumes have a parameter `mother` which contains the name of the volume to which they are attached. You can also pass a volume object to the `mother` parameter and Gate will extract its name from it. By default, a volume’s mother is the world volume (which has the name `world`). Gate creates a hierarchy of volumes based on each volume’s `mother` parameter, according to Geant4’s logic of hierarchically nested volumes. The volume hierarchy can be inspected with the function `opengate.managers.VolumeManager.dump_volume_tree` of the volume manager. Example:

> 中文：所有volumes都有一个参数`mother`，其中包含它们所附加的volume的名称。您还可以将 volume 对象传递给 `mother` 参数，Gate 将从中提取其名称。默认情况下，volume的母亲是世界volume（其名称为`world`）。 Gate 根据Geant4的分层嵌套volumes的逻辑，基于每个volume的`mother`参数创建volumes的层次结构。可以使用volume管理器的功能`opengate.managers.VolumeManager.dump_volume_tree`来检查volume层次结构。例子：

``` python
import opengate as gate
sim = gate.Simulation
b1 = sim.add_volume('Box', name='b1')
b1_a = sim.add_volume('Box', name='b1_a')
b1_b = sim.add_volume('Box', name='b1_b')
b1_a.mother = b1
b1_b.mother = b1
sim.volume_manager.dump_volume_tree()
```

Take a look at [test007](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test007_volumes.py) as example for simple volumes.

> 中文：看一下 [test007](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test007_volumes.py) 作为简单volumes的示例。

<a id="utility-properties-实用属性"></a>
## Utility properties

**中文：实用属性**

Volume objects come with several properties which allow you to extract information about the volume. The following description assumes that you have created a volume already, i.e.

> 中文：Volume 对象具有多个属性，允许您提取有关 volume 的信息。以下描述假设您已经创建了volume、i.e。

``` python
import opengate as gate
sim = gate.Simulation()
mysphere = sim.add_volume('SphereVolume', name='mysphere')
```

You can use the following properties to obtain information about the volume `mysphere`: - `mysphere.volume_depth_in_tree`: this yields the depth in the hierarchy tree of volumes where *0* is the world, *1* is a volume attached to the world, *2* the first-level subvolume of another volume, and so forth. - `mysphere.world_volume`: returns the world volume to which this volume is linked through the volume hierarchy. Useful in a simulation with [parallel worlds](#parallel-worlds). - `mysphere.volume_type`: returns the volume type, e.g. “BoxVolume”, “BooleanVolume”, “ImageVolume”. Technically speaking, it yields the name of the volume’s class. - `mysphere.bounding_limits`: returns the corner coordinates (3 element list: (x,y,z)) of the bounding box of the volume - `mysphere.bounding_box_size`: returns the size of the bounding box along x, y, z

> 中文：您可以使用以下属性来获取有关 volume `mysphere` 的信息： - `mysphere.volume_depth_in_tree`：这会生成 volumes 的层次树中的深度，其中 *0* 是世界，*1* 是附加到世界的 volume，*2* 另一个 volume 的第一级子Volume，依此类推。 - `mysphere.world_volume`：返回世界volume，该volume通过volume层次结构链接到该世界。在带有[平行世界](#parallel-worlds)的simulation中很有用。 - `mysphere.volume_type`：返回volume类型，e.g。 “BoxVolume”、“BooleanVolume”、“ImageVolume”。从技术上讲，它产生了 volume 类的名称。 - `mysphere.bounding_limits`：返回volume的边界框的角坐标（3个元素列表：(x,y,z)） - `mysphere.bounding_box_size`：返回边界框沿x、y、z的大小

Note that the above properties are read-only - you cannot set their values.

> 中文：请注意，上述属性是只读的 - 您无法设置它们的值。

<a id="materials-材料"></a>
## Materials

**中文：材料**

From the simulation point of view, a material is a set of parameters describing its chemical composition and physical properties such as its density.

> 中文：从simulation的角度来看，材料是一组描述其化学成分和物理特性（例如密度）的参数。

Geant4 defines a set of default materials which are also available in GATE. A prominent example is “G4_WATER”. The full list of Geant4 materials is available [here](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/Appendix/materialNames.html).

> 中文：Geant4 定义了一组默认材料，这些材料在GATE 中也可用。一个突出的例子是“G4_WATER”。 Geant4 材料的完整列表可在[此处](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/Appendix/materialNames.html) 获取。

On top of that, Gate provides different mechanisms to define additional materials. One option is via a text file which can be loaded with

> 中文：最重要的是，Gate 提供了不同的机制来定义附加材料。一种选择是通过可以加载的文本文件

``` python
sim.volume_manager.add_material_database("GateMaterials.db")
```

All material names defined in the “GateMaterials.db” can then be used for any volume. Please check the file in `tests/data/GateMaterials.db` for the required format of database file.

> 中文：“GateMaterials.db”中定义的所有材料名称均可用于任何volume。请检查`tests/data/GateMaterials.db`中的文件以了解所需的数据库文件格式。

A material can also be described using isotopes. An example is available in `tests/data/GateMaterials_Isotopes.db`. The format is similar to the one used for elements, but with the addition of a line starting with `[Isotopes]`.

> 中文：材料也可以使用同位素来描述。 `tests/data/GateMaterials_Isotopes.db` 中有一个示例。该格式与用于元素的格式类似，但添加了以 `[Isotopes]` 开头的行。


<a id="parallel-worlds-平行世界"></a>
## Parallel worlds

**中文：平行世界**

In Geant4, volumes must not overlap; any intersection between volumes can lead to undefined behavior since Geant4 cannot reliably determine which volume a particle belongs to. However, certain scenarios, such as those encountered in SPECT simulations with body-contour trajectories, require describing volumes that intersect. For example, simulating a patient represented by a voxelized CT image might result in an overlap with detector components. Such overlaps could produce inaccurate simulations due to ambiguity in volume assignments.

> 中文：在Geant4、volumes中不得重叠； volumes之间的任何交集都可能导致未定义的行为，因为Geant4无法可靠地确定粒子属于哪个volume。然而，某些场景，例如在具有身体轮廓轨迹的SPECT模拟中遇到的场景，需要描述相交的volumes。例如，模拟由体素化CT图像表示的患者可能会导致与探测器组件重叠。由于 volume 分配的模糊性，这种重叠可能会产生不准确的模拟。

The concept of “parallel worlds” in Geant4 addresses this issue by allowing overlapping volumes to exist in separate, independent worlds. Each “world” operates without interference from the others, enabling accurate simulation while maintaining the required geometric relationships. When a particle is tracked in both volumes at the same time, the second world is chosen.

> 中文：Geant4中的“平行世界”概念通过允许重叠的volumes存在于单独的、独立的世界中来解决这个问题。每个“世界”的运行都不受其他世界的干扰，从而在保持所需的几何关系的同时实现精确的simulation。当同时在两个volumes中跟踪粒子时，选择第二个世界。

The following example demonstrates how to simulate a clinical scenario with a voxelized CT patient overlapping detector blocks using parallel worlds:

> 中文：以下示例演示了如何使用平行世界通过体素化CT患者重叠检测器块来模拟临床场景：

``` python
world = sim.world
world.size = [1 * m, 1 * m, 1 * m]
world.material = "G4_AIR"

# patient
ct = sim.add_volume("Image", "voxelized_ct")
ct.image = "data/phantom.mha"
ct.mother = "world"

# create two other parallel worlds
sim.add_parallel_world("parallel_world")

# detector in w2 (on top of world)
det = sim.add_volume("Box", "detector")
det.mother = "parallel_world"
det.material = "NaI"
det.size = [400 * mm, 400 * mm, 40 * mm]
det.translation = [0, 0, 100 * mm]
```

In this setup, the voxelized CT is placed in the primary world, representing the patient anatomy and the detector is placed in a parallel world to avoid conflicts with the CT volume.

> 中文：在此设置中，体素化的CT被放置在主要世界中，代表患者的解剖结构，并且探测器被放置在平行世界中以避免与CTvolume冲突。

<a id="volume-voxelization-volume体素化"></a>
## Volume voxelization

**中文：Volume体素化**

Tools to convert any volume into voxelized image (a matrix of voxels) is provided. It is described in `Voxelization <voxelization>`.

> 中文：提供了将任何volume转换为体素化图像（体素矩阵）的工具。它在`Voxelization <voxelization>`中描述。

<a id="examples-of-complex-geometries-linac-spect-pet-phantoms-复杂几何形状的示例-直线加速器-spect-pet-模型"></a>
## Examples of complex geometries: Linac, SPECT, PET, phantoms

**中文：复杂几何形状的示例：直线加速器、SPECT、PET、模型**

Examples of complex nested geometries, partly relying on boolean and repeat operations, can be found in the subpackages `opengate.contrib.pet`, `opengate.contrib.spect`, `opengate.contrib.linacs`, `opengate.contrib.phantoms`. Also have a look at some of the tests that use these geometries, e.g. `test015` (iec phantom), `test019` (linac Elekta), `test028` (SPECT GE NM670), `test037` (Philips Vereos PET).

> 中文：部分依赖于布尔和重复运算的复杂嵌套几何图形的示例可以在子包`opengate.contrib.pet`、`opengate.contrib.spect`、`opengate.contrib.linacs`、`opengate.contrib.phantoms`中找到。另请查看一些使用这些几何形状的测试，e.g。 `test015`（iec 模型）、`test019`（linac Elekta）、`test028`（SPECTGENM670）、`test037`（飞利浦 Vereos PET）。


<!-- Source: user_guide_physics.rst -->


<a id="how-to-physics-如何-物理"></a>
# How to: Physics

**中文：如何：物理**

The management of physics in Geant4 is rich and complex, with hundreds of options. OPENGATE proposes a subset of available options.

> 中文：Geant4中的物理管理丰富而复杂，有数百个选项。 OPENGATE提出了可用选项的子集。

<a id="physics-list-and-decay-物理列表和衰变"></a>
## Physics List and Decay

**中文：物理列表和衰变**

With GATE, you can (and should) use Geant4 physics lists, i.e. pre-defined sets of physics processes. You can set the physics list via the <span class="title-ref">physics_manager</span> like this:

> 中文：对于GATE，您可以（并且应该）使用Geant4物理列表，i.e。预定义的物理过程集。您可以通过<span class="title-ref">physics_manager</span>设置物理列表，如下所示：

``` python
sim = gate.Simulation()
# ...
sim.physics_manager.physics_list_name = 'QGSP_BERT_EMZ'
```

The default physics list is QGSP_BERT_EMV. You find more details about physics lists and processes in the detailed part of this used guide in section `physics-lists-details-label` and in the [Geant4 guide](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html).

> 中文：默认物理列表是QGSP_BERT_EMV。您可以在本使用指南的第`physics-lists-details-label`节和[Geant4指南](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html)的详细部分中找到有关物理列表和过程的更多详细信息。

You can use the following python command to get a list of all physics lists available in GATE:

> 中文：您可以使用以下 python 命令获取 GATE 中所有可用物理列表的列表：

``` python
print(sim.physics_manager.dump_available_physics_lists())
```

You can also activate additional sets of processes bundled in so-called "special physics constructors". To see which are available and which are active, use:

> 中文：您还可以激活捆绑在所谓的“特殊物理构造函数”中的附加进程集。要查看哪些可用以及哪些处于活动状态，请使用：

``` python
print(sim.physics_manager.special_physics_constructors)
```

If you want to activate one of them, say G4EmDNAPhysics, you add this line to your script:

> 中文：如果您想激活其中之一，例如 G4EmDNAPhysics，您可以将此行添加到脚本中：

``` python
sim.physics_manager.special_physics_constructors.G4EmDNAPhysics = True
```

<a id="radioactive-decay-放射性衰变"></a>
## Radioactive Decay

**中文：放射性衰变**

Not all Geant4 physics lists include radioactive decay. If you want to enable radioactive decay regardless of the list, use:

> 中文：并非所有Geant4物理列表都包含放射性衰变。如果您想要启用放射性衰变而不考虑列表，请使用：

``` python
sim.physics_manager.enable_decay = True
```

> [!IMPORTANT]
> This will **not** turn off radioactive decay if the physics list actually includes it. Think of the option as a light switch that turns on the light, but does not turn it off.

> [!IMPORTANT]
> 如果物理列表实际上包含放射性衰变，这将**不会**关闭它。将该选项视为一个灯开关，可以打开灯，但不会关闭它。

<a id="electromagnetic-parameters-电磁参数"></a>
## Electromagnetic Parameters

**中文：电磁参数**

Specific electromagnetic parameters can be turned on or off like this:

> 中文：具体的电磁参数可以这样打开或关闭：

``` python
sim.physics_manager.em_parameters.fluo = True
sim.physics_manager.em_parameters.auger = True
sim.physics_manager.em_parameters.auger_cascade = True
sim.physics_manager.em_parameters.pixe = True
sim.physics_manager.em_parameters.deexcitation_ignore_cut = True
```

<a id="production-cuts-减产"></a>
## Production cuts

**中文：减产**

Geant4 allows you to tune the conditions under which it should actually produce anbd track secodnary particles, i.e. particles produced as the results of interactions of an existing particles with the target (or from fragmentation). More specifically, you can set the production cut in terms of range for a given particle. For example, a 10 mm cut applied to electrons means that secondary electrons are only produced if their energy gives them a range of at least 10 mm in the material where they are. As a rule of thumb: the higher the cut value the faster but also the less accurate the simulation.

> 中文：Geant4 允许您调整实际产生并跟踪二次粒子i.e 的条件。现有粒子与目标相互作用（或破碎）而产生的粒子。更具体地说，您可以根据给定粒子的范围设置生产削减。例如，对电子应用 10 毫米切割意味着只有当二次电子的能量使其在其所在材料中的范围至少为 10 毫米时，才会产生二次电子。根据经验：切割值越高，simulation 速度越快，但精度也越低。

You can set production cuts globally, i.e. apply them to the entire world, either like this:

> 中文：您可以在全球范围内设置减产，i.e。将它们应用到整个世界，就像这样：

``` python
sim.physics_manager.global_production_cuts.electron = 10 * gate.g4_units.mm
```

or like this:

> 中文：或者像这样：

``` python
sim.physics_manager.set_production_cut("world", "electron", 10 * gate.g4_units.mm)
```

Both of the above commands are equivalent.

> 中文：上述两个命令是等效的。

If you want to apply a cut only to a certain volume, you can either do:

> 中文：如果您只想对某个 volume 应用剪切，您可以执行以下操作：

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
sim.physics_manager.set_production_cut("my_vol", "electron", 10 * gate.g4_units.mm)
```

or set the cut via the volume like this:

> 中文：或者通过 volume 设置剪切，如下所示：

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
my_vol.set_production_cut("electron", 10 * gate.g4_units.mm)
```

Both of the above commands are equivalent.

> 中文：上述两个命令是等效的。

> [!IMPORTANT]
> Geant4 only applies production cuts to electron, positrons, gammas, and protons. Use "all" instead of a specific particle to apply the cuts to all four particles.

> [!IMPORTANT]
> Geant4仅适用于电子、正电子、伽马和质子的产量削减。使用“全部”而不是特定粒子将剪切应用于所有四个粒子。

Have a look at section `production-cuts-details-label` in the detailed part of this user guide for more information.

> 中文：请参阅本用户指南详细部分中的第 `production-cuts-details-label` 节以了解更多信息。

<a id="limit-the-step-size-限制步长"></a>
## Limit the step size

**中文：限制步长**

Geant4 automatically determines the best step size to be used in given circumstances while it transports a particle. Generally speaking, if interactions are not likely to occur close to the current position of the particle, Geant4 takes a large step. If a next interaction is likely to occur close by the current position, the step size will be small. Clearly, this not only depends on the particle properties, but also on the material, e.g. on its density.

> 中文：Geant4 在传输粒子时自动确定在给定情况下使用的最佳步长。一般来说，如果相互作用不太可能发生在粒子当前位置附近，则Geant4会迈出一大步。如果下一次交互可能发生在当前位置附近，则步长会很小。显然，这不仅取决于粒子属性，还取决于材料，e.g。就其密度而言。

You can impose a maximum step size that Geant4 may use, e.g. to guarantee a certain level of accuracy, in a specific volume in your simulation. There are two equivalent ways to achieve this. You can either do:

> 中文：您可以施加 Geant4 可以使用的最大步长，e.g。为了保证一定程度的准确性，在您的simulation中的特定volume中。有两种等效方法可以实现此目的。你可以这样做：

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
sim.physics_manager.set_max_step_size(my_vol.name, 1 * gate.g4_units.mm)
```

or

> 中文：或者

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
my_vol.set_max_step_size(1 * gate.g4_units.mm)
```

Additionally, you need to tell GATE to which particles you want to apply the step limit. To apply the 1 mm limit to electrons and positrons, you need this line:

> 中文：此外，您需要告诉GATE您想要对哪些粒子应用步长限制。要将 1 毫米限制应用于电子和正电子，您需要以下行：

``` python
sim.physics_manager.set_user_limits_particles(['electron', 'positron'])
```

There are other user limits like ''maximum track length'' and ''minimium kinetic energy'', that are used in analogy to the ''maximum step size''. You can also use Regions if your geometry is complex. Have a look at the section `user-limits-details-label` in the detailed part of this user guide for more info.

> 中文：还有其他用户限制，例如“最大轨迹长度”和“最小动能”，与“最大步长”类似。如果您的几何图形很复杂，您也可以使用区域。请参阅本用户指南详细部分中的第 `user-limits-details-label` 部分以了解更多信息。


<!-- Source: user_guide_sources.rst -->


<a id="how-to-sources-如何-sources"></a>
# How to: Sources

**中文：如何：Sources**

Sources are the objects that create the primary particles in a simulation. A GATE simulation can contain multiple sources at the same time.

> 中文：Sources是在simulation中产生初级粒子的物体。一个GATEsimulation可以同时包含多个sources。

Information about the available sources may be displayed with:

> 中文：有关可用 sources 的信息可能会显示为：

``` python
# Print all types of source
print(sim.dump_source_types())

# Print information about all sources
print(sim.dump_sources())
```

Look at the section `sources-detailed-label` in the detailed part of the user guide for a description of all available sources and their parameters.

> 中文：请参阅用户指南详细部分中的`sources-detailed-label`部分，了解所有可用sources及其参数的说明。

<a id="how-to-add-a-source-如何添加source"></a>
## How to add a source

**中文：如何添加source**

You can add a to the simulation like this:

> 中文：您可以将 a 添加到 simulation，如下所示：

``` python
sim = gate.Simulation()
# ...
source1 = sim.add_source('GenericSource', 'MyFirstSource')
source2 = sim.add_source('VoxelSource', 'MySecondSource')
```

<a id="how-to-set-the-number-of-primaries-如何设置初选数量"></a>
## How to set the number of primaries

**中文：如何设置初选数量**

You will obviously want to specify how many primary particles the source should produce. The preferred way to do that is by specifying the activity, i.e. how many particles per time interval are produced. Continuing the example above:

> 中文：显然，您需要指定 source 应该产生多少个初级粒子。首选的方法是指定活动i.e。每个时间间隔产生多少个粒子。继续上面的例子：

``` python
source2.activity = 10 * gate.g4_units.Bq
```

The total number of particles is given by this activity and the length of the run timing interval(s) of the simulation. **Be default, a GATE simulation has one run timing interval that is 1 second long**. The source `source2` above will therefore produce (about) 10 particles on total. The activity is stochastic so it will be 10 on average.

> 中文：粒子总数由该活动和simulation的运行计时间隔的长度给出。 **默认情况下，GATEsimulation有一个运行计时间隔，长度为 1 秒**。因此，上面的source`source2`将总共产生（大约）10个粒子。该活动是随机的，因此平均为 10。

In simulations with multiple run timing intervals, e.g. in moving geometries, the number of primary particles per run is the source activity times the length of each run timing interval.

> 中文：在具有多个运行时间间隔的模拟中，e.g。在移动几何结构中，每次运行的初级粒子数量是source活动乘以每次运行计时间隔的长度。

Alternatively, you can specify the fixed number of primary particles to be generated, e.g.

> 中文：或者，您可以指定要生成的固定数量的初级粒子，e.g。

``` python
source1.n = 100
```

Note, however, that certain functionality regarding simulations with multiple runs is currently not supported when sources specify the fixed number of particles as above.

> 中文：但请注意，当 sources 指定上述固定粒子数时，当前不支持有关多次运行模拟的某些功能。

<a id="how-to-position-the-source-in-space-如何在空间中定位source"></a>
## How to position the source in space

**中文：如何在空间中定位source**

Geant4 creates primary particles *ex nihilo*, i.e. out of nothing anywhere in the simulation geometry. It is often convenient, however, to have a source follow a volume, e.g. if the source is actually inside the gantry of a linac in radiotherapy. Therefore, you can attach the source to a volume. For the `source2` from above, this would be:

> 中文：Geant4创建初级粒子*无中生有*，i.e。 simulation几何中的任何地方都没有。然而，将 source 放在 volume、e.g 后面通常很方便。如果source实际上位于放射治疗中直线加速器的龙门架内。因此，您可以将 source 附加到 volume。对于上面的 `source2`，这将是：

``` python
my_gantry = sim.add_volume("BoxVolume", name="my_gantry")
source2.attached_to = my_gantry
```

Whenver the volume `my_gantry` moves, the source will move with it.

> 中文：当volume `my_gantry`移动时，source也会随之移动。

If you want the source itself to change from run to run, for example by using a different activity image in a `VoxelSource`, see `user_guide_dynamic_parametrisations`.

> 中文：如果您希望source本身在不同的运行中发生变化，例如在`VoxelSource`中使用不同的活动图像，请参阅`user_guide_dynamic_parametrisations`。


<!-- Source: user_guide_dynamic_parametrisations.rst -->


<a id="dynamic-parametrisations-动态参数化"></a>
# Dynamic parametrisations

**中文：动态参数化**

Dynamic parametrisations provide a user-facing way to change parts of a simulation from one run to the next. They are used for dynamic geometry, such as moving or rotating volumes, and also for dynamic sources, such as a `VoxelSource` whose activity image changes over time.

> 中文：动态参数化提供了一种面向用户的方法，可以将 simulation 的部分从一次运行更改为下一次运行。它们用于动态几何图形，例如移动或旋转volumes，也用于动态sources，例如其活动图像随时间变化的`VoxelSource`。

The key idea is simple:

> 中文：关键思想很简单：

- a simulation is split into several internal runs,
- each run corresponds to one time interval,
- a dynamic object provides one value per run for each dynamic parameter.

中文：
- simulation 被分成几个内部运行，
- 每次运行对应一个时间间隔，
- 动态对象为每个动态参数每次运行提供一个值。

<a id="run-timing-intervals-运行时间间隔"></a>
## Run timing intervals

**中文：运行时间间隔**

The temporal structure of a dynamic simulation is defined by `sim.run_timing_intervals`.

> 中文：动态simulation的时间结构由`sim.run_timing_intervals`定义。

Example:

> 中文：例子：

``` python
sec = gate.g4_units.s

sim.run_timing_intervals = [
    (0.0 * sec, 0.5 * sec),
    (0.5 * sec, 1.0 * sec),
    (1.5 * sec, 2.0 * sec),
]
```

Each tuple corresponds to one Geant4 run. The intervals do not need to be continuous: gaps are allowed.

> 中文：每个元组对应于一次Geant4运行。间隔不需要是连续的：允许有间隙。

For dynamic parametrisations, the important rule is:

> 中文：对于动态参数化，重要的规则是：

- if there are `N` run timing intervals, there must be `N` values for each dynamic parameter.

中文：
- 如果有`N`运行计时间隔，则每个动态参数必须有`N`值。

<a id="general-user-interface-通用用户界面"></a>
## General user interface

**中文：通用用户界面**

Dynamic objects use the method:

> 中文：动态对象使用方法：

``` python
obj.add_dynamic_parametrisation(...)
```

The arguments of this method are the dynamic parameters and their values for each run.

> 中文：此方法的参数是每次运行的动态参数及其值。

For example, a translation evolving over three runs could be specified as:

> 中文：例如，经过三次运行的翻译可以指定为：

``` python
box.add_dynamic_parametrisation(
    translation=[
        [0 * mm, 0 * mm, 0 * mm],
        [5 * mm, 0 * mm, 0 * mm],
        [10 * mm, 0 * mm, 0 * mm],
    ]
)
```

The same interface is used for other dynamic parameters, such as rotation or image.

> 中文：相同的接口用于其他动态参数，例如旋转或图像。

<a id="dynamic-geometry-动态几何"></a>
## Dynamic geometry

**中文：动态几何**

<a id="moving-a-volume-移动volume"></a>
### Moving a volume

**中文：移动volume**

Volumes can be moved dynamically by providing one translation per run:

> 中文：Volumes 可以通过每次运行提供一次翻译来动态移动：

``` python
import opengate as gate

sim = gate.Simulation()
mm = gate.g4_units.mm
sec = gate.g4_units.s

sim.run_timing_intervals = [
    (0.0 * sec, 1.0 * sec),
    (1.0 * sec, 2.0 * sec),
    (2.0 * sec, 3.0 * sec),
]

box = sim.add_volume("Box", "moving_box")
box.size = [50 * mm, 50 * mm, 50 * mm]
box.material = "G4_WATER"

box.add_dynamic_parametrisation(
    translation=[
        [0 * mm, 0 * mm, 0 * mm],
        [10 * mm, 0 * mm, 0 * mm],
        [20 * mm, 0 * mm, 0 * mm],
    ]
)
```

<a id="rotating-a-volume-旋转volume"></a>
### Rotating a volume

**中文：旋转volume**

Rotations follow the same pattern. One rotation matrix is provided per run:

> 中文：轮换遵循相同的模式。每次运行提供一个旋转矩阵：

``` python
from scipy.spatial.transform import Rotation

rot0 = Rotation.from_euler("z", 0, degrees=True).as_matrix()
rot1 = Rotation.from_euler("z", 20, degrees=True).as_matrix()
rot2 = Rotation.from_euler("z", 40, degrees=True).as_matrix()

box.add_dynamic_parametrisation(
    rotation=[rot0, rot1, rot2]
)
```

Translation and rotation can also be combined in a single dynamic parametrisation.

> 中文：平移和旋转也可以组合在单个动态参数化中。

<a id="dynamic-image-volumes-动态图像volumes"></a>
## Dynamic image volumes

**中文：动态图像volumes**

`ImageVolume` also supports a dynamic `image` parameter. This allows, for example, the use of a 4D CT where the image changes from run to run.

> 中文：`ImageVolume` 还支持动态`image` 参数。例如，这允许使用 4D CT，其中图像在每次运行时都会发生变化。

``` python
patient = sim.add_volume("Image", "patient")
patient.image = "ct_0.mhd"
patient.material = "G4_AIR"
patient.voxel_materials = [[0, 10000, "G4_WATER"]]

patient.add_dynamic_parametrisation(
    image=[
        "ct_0.mhd",
        "ct_1.mhd",
        "ct_2.mhd",
    ]
)
```

This uses the same interface as dynamic translations and rotations: one value per run.

> 中文：这使用与动态平移和旋转相同的接口：每次运行一个值。

<a id="dynamic-voxel-source-动态体素source"></a>
## Dynamic voxel source

**中文：动态体素source**

`VoxelSource` supports a dynamic `image` parameter for the activity map. This means that the source distribution can change from one run to the next while keeping the same source object.

> 中文：`VoxelSource`支持活动图的动态`image`参数。这意味着source分布可以从一次运行改变到下一次运行，同时保持相同的source对象。

The image is used as a relative spatial activity distribution for position sampling. Scaling all voxel values by the same constant does not change the total emitted activity; it leaves the same normalized spatial distribution. The total source strength is controlled separately by `activity`, `half_life`, TAC parameters, or `n`.

> 中文：该图像用作位置采样的相对空间活动分布。按相同常数缩放所有体素值不会改变总发射活动；它留下相同的标准化空间分布。 source 总强度由`activity`、`half_life`、TAC 参数或`n` 单独控制。

Example:

> 中文：例子：

``` python
source = sim.add_source("VoxelSource", "vox_source")
source.attached_to = patient.name
source.particle = "alpha"
source.image = "activity_0.mhd"
source.direction.type = "iso"
source.energy.mono = 1 * MeV
source.n = [2000, 2000, 2000]

source.add_dynamic_parametrisation(
    image=[
        "activity_0.mhd",
        "activity_1.mhd",
        "activity_2.mhd",
    ]
)
```

This follows the same user interface as the dynamic image of an `ImageVolume`.

> 中文：这遵循与 `ImageVolume` 的动态图像相同的用户界面。

<a id="aligning-activity-and-ct-images-对齐活动和ct图像"></a>
### Aligning activity and CT images

**中文：对齐活动和CT图像**

When the activity image and the CT image share the same image coordinate system, the voxel source should usually be translated so that both image centers match in the GATE convention.

> 中文：当活动图像和CT图像共享相同的图像坐标系时，通常应平移体素source，以便两个图像中心在GATE约定中匹配。

This can be done with:

> 中文：这可以通过以下方式完成：

``` python
source.position.translation = gate.image.get_translation_between_images_center(
    patient.image, "activity_0.mhd"
)
```

See also the voxel source reference page for additional details on image alignment.

> 中文：另请参阅体素source参考页，了解有关图像对齐的更多详细信息。

<a id="automatic-changers-自动换片装置"></a>
## Automatic changers

**中文：自动换片装置**

In the normal user workflow, no extra setup is needed beyond `add_dynamic_parametrisation(...)`. For supported dynamic parameters, GATE creates and configures the required runtime changer automatically.

> 中文：在正常的用户工作流程中，除了`add_dynamic_parametrisation(...)`之外不需要额外的设置。对于支持的动态参数，GATE会自动创建和配置所需的运行时更改器。

So for most users, dynamic parametrisations are simply:

> 中文：因此，对于大多数用户来说，动态参数化很简单：

1.  define `sim.run_timing_intervals`,
2.  call `add_dynamic_parametrisation(...)`,
3.  provide one value per run.

中文：
1. 定义`sim.run_timing_intervals`，
2. 拨打`add_dynamic_parametrisation(...)`，
3. 每次运行提供一个值。

Advanced users can also create custom changers manually, but this is typically not needed for standard moving-geometry or dynamic-voxel-source use cases.

> 中文：高级用户还可以手动创建自定义转换器，但这对于标准移动几何或动态体素source用例通常不需要。

<a id="per-run-output-每次运行输出"></a>
## Per-run output

**中文：每次运行输出**

When a simulation contains dynamic components, it is often useful to retrieve actor outputs separately for each run.

> 中文：当simulation包含动态组件时，为每次运行单独检索actor输出通常很有用。

Many outputs support this with:

> 中文：许多输出支持这一点：

``` python
actor_output.keep_data_per_run = True
```

This is particularly useful to inspect how a moving geometry or changing source affects the result from one run to the next.

> 中文：这对于检查移动几何体或更改 source 如何影响从一次运行到下一次运行的结果特别有用。

<a id="see-also-参见"></a>
## See also

**中文：参见**

- `user_guide_reference_simulation`
- `user_guide_reference_volumes`
- `user_guide_reference_sources_voxel_source`

中文：
- `user_guide_reference_simulation`
- `user_guide_reference_volumes`
- `user_guide_reference_sources_voxel_source`


<!-- Source: user_guide_actors.rst -->


<a id="how-to-actors-and-filters-如何-actors和filters"></a>
# How to: Actors and Filters

**中文：如何：Actors和Filters**

> [!NOTE]
> This section is a general guide on how to use actors in GATE. A detailed description of all actors is here: `actors-label`.

> [!NOTE]
> 本节是有关如何在 GATE 中使用 actors 的一般指南。所有 actors 的详细说明如下：`actors-label`。

<a id="introduction-介绍"></a>
## Introduction

**中文：介绍**

The "Actors" are scorers that can store information during simulation, such as dose map or phase-space (like a "tally" in MCNPX). They can also be used to modify the behavior of a simulation without actually scoring any quantity. For example, the `~.opengate.actors.miscactors.KillActor` removes particles ad-hoc from tracking when they reach some defined regions. This is why GATE uses the term "actors" rather than "scorers".

> 中文：“Actors”是可以在simulation期间存储信息的记分器，例如剂量图或相空间（类似于MCNPX中的“计数”）。它们还可以用于修改 simulation 的行为，而无需实际评分任何数量。例如，当粒子到达某些定义的区域时，`~.opengate.actors.miscactors.KillActor` 会从跟踪中临时删除粒子。这就是为什么GATE 使用术语“actors”而不是“记分员”。

In analogy to other components, an actor can be added to a simulation via the command `~.opengate.managers.ActorManager.add_actor`. Example:

> 中文：与其他组件类似，可以通过命令 `~.opengate.managers.ActorManager.add_actor` 将actor 添加到simulation 中。例子：

``` python
import opengate as gate
sim = gate.Simulation()
dose_actor_patient = sim.add_actor("DoseActor", name="dose_actor_patient")
```

This creates a dose actor, adds it to the internal registry of actors of the simulation `sim` under the name ''dose_actor_patient'' dose and returns a python object that we chose to call `dose_actor_patient`. Note: The name passed as argument to the function `add_actor()` dose not need to match the variable name of the returned actor object, but it makes the script clearer. The actor in this example can be configured via the object `dose_actor_patient`.

> 中文：这将创建一个剂量actor，将其添加到simulation`sim`的actors的内部注册表中，名称为“dose_actor_patient”剂量，并返回一个我们选择调用`dose_actor_patient`的Python对象。注意：作为参数传递给函数`add_actor()`的名称不需要与返回的actor对象的变量名称匹配，但它使脚本更清晰。本例中的actor可以通过对象`dose_actor_patient`进行配置。

<a id="attach-the-actor-to-a-volume-将-actor-附加到-volume"></a>
## Attach the actor to a volume

**中文：将 actor 附加到 volume**

Many actors need to be attached to a certain volume in the simulation geometry because the actions of the actor are triggered when a particle enters, exits, or moved inside the volume, depending on the actor.

> 中文：许多actors需要附加到simulation几何体中的某个volume，因为当粒子进入、退出或在volume内移动时，actor的动作被触发，具体取决于actor。

In the example above, you might want to attach the dose actor to an `~.opengate.geometry.volumes.ImageVolume` containing the patient anatomy via a CT image. You can achieve this with the parameter `~.opengate.actors.base.ActorBase.attached_to`. Continuing the above example:

> 中文：在上面的示例中，您可能希望通过 CT 图像将剂量 actor 连接到包含患者解剖结构的 `~.opengate.geometry.volumes.ImageVolume`。您可以使用参数`~.opengate.actors.base.ActorBase.attached_to`来实现这一点。继续上面的例子：

``` python
import opengate as gate
sim = gate.Simulation()
dose_actor_patient = sim.add_actor("DoseActor", name="dose_actor_patient")
patient = sim.add_volume("ImageVolume", name="patient")
dose_actor_patient.attached_to = patient
```

<a id="filtering-actor-data-过滤actor数据"></a>
## Filtering Actor Data

**中文：过滤Actor数据**

You can attach filters to an actor to select which data should be processed or stored. For example, you might want a `PhaseSpaceActor` to record only Gamma particles, or a `DoseActor` to score dose only from electrons.

> 中文：您可以将filters附加到actor来选择应处理或存储哪些数据。例如，您可能希望 `PhaseSpaceActor` 仅记录伽马粒子，或 `DoseActor` 仅记录电子剂量。

``` python
# Create the filter factory
F = gate.GateFilterBuilder()

# Define the filter: Accept only gammas with energy > 100 keV
my_filter = (F.ParticleName == "gamma") & (F.KineticEnergy > 100 * keV)

# Apply to the actor
dose_actor_patient.filter = my_filter
```

For a complete list of available attributes and logical operators, see `filters-label`.

> 中文：有关可用属性和逻辑运算符的完整列表，请参阅`filters-label`。

<a id="auxiliary-attributes-辅助属性"></a>
## Auxiliary attributes

**中文：辅助属性**

Auxiliary attributes are simulation-level attributes that are computed by tracking logic extending beyond the information natively available from the current Geant4 step alone. They are useful for quantities such as:

> 中文：辅助属性是simulation级属性，通过跟踪逻辑来计算，这些逻辑超出了当前Geant4步骤本身可用的信息。它们对于以下数量很有用：

- how many times a given process has occurred so far along a track
- the last process seen in a given volume
- the last interaction position in a volume

中文：
- 到目前为止，给定过程沿轨道发生了多少次
- 给定volume中看到的最后一个进程
- volume 中的最后一个交互位置

In practice, an auxiliary attribute is first added to the simulation and configured, and can then be used by actors in the same way as other attributes.

> 中文：在实际应用中，辅助属性首先被添加到simulation中并进行配置，然后可以像其他属性一样被actors使用。

Example: count how often Compton scattering occurred in a given volume and store the value in a `~.opengate.actors.digitizers.PhaseSpaceActor`:

> 中文：示例：计算给定 volume 中发生康普顿散射的频率，并将该值存储在 `~.opengate.actors.digitizers.PhaseSpaceActor` 中：

``` python
import opengate as gate

sim = gate.Simulation()

water_box = sim.add_volume("Box", "water_box")
water_box.size = [10 * cm, 10 * cm, 5 * cm]
water_box.material = "G4_WATER"

aux = sim.activate_auxiliary_attribute(
    "ProcessDefinedStepInVolumeAttribute",
    "ProcessDefinedStep__compt__water_box",
)
aux.process_name = "compt"
aux.volume_name = water_box.name

phsp = sim.add_actor("PhaseSpaceActor", "phsp")
phsp.attached_to = "some_plane"
phsp.attributes = ["KineticEnergy", aux.name]
```

The same auxiliary attribute can also be used in filters. For example, to keep only particles for which the count is strictly positive:

> 中文：相同的辅助属性也可以用在filters中。例如，仅保留计数严格为正的粒子：

``` python
F = gate.GateFilterBuilder()
phsp.filter = F(aux.name) > 0
```

This is especially useful when a quantity depends on the track history rather than only on the current step.

> 中文：当数量取决于轨迹历史记录而不仅仅是当前步骤时，这尤其有用。

Some auxiliary attributes can also be used by non-ROOT-based actors internally through their C++ runtime getter API. From a user point of view, however, the main workflow is:

> 中文：一些辅助属性也可以由基于非ROOT的actors通过其C++运行时获取器API在内部使用。然而，从用户的角度来看，主要工作流程是：

1.  add and configure the auxiliary attribute in the simulation
2.  use its name in an actor attribute list and/or a filter

中文：
1. 在simulation中添加并配置辅助属性
2. 在 actor 属性列表和/或 filter 中使用其名称

<a id="actor-output-actor输出"></a>
## Actor output

**中文：Actor输出**

Many actors generate at least one kind of output. Some of them generate multiple outputs. The `~.opengate.actors.doseactors.DoseActor`, for example, can score deposited energy (`~.opengate.actors.doseactors.DoseActor.edep`), dose (`~.opengate.actors.doseactors.DoseActor.dose`), the uncertainty of the deposited energy (`~.opengate.actors.doseactors.DoseActor.edep_uncertainty`) and of the dose (`~.opengate.actors.doseactors.DoseActor.dose_uncertainty`), the number of deposits per voxels, (`~.opengate.actors.doseactors.DoseActor.counts`), and it can provide the density map on the same grid as used for scoring (`~.opengate.actors.doseactors.DoseActor.density`).

> 中文：许多actors至少生成一种输出。其中一些会生成多个输出。例如，`~.opengate.actors.doseactors.DoseActor`可以对沉积能量（`~.opengate.actors.doseactors.DoseActor.edep`）、剂量（`~.opengate.actors.doseactors.DoseActor.dose`）、沉积能量（`~.opengate.actors.doseactors.DoseActor.edep_uncertainty`）和剂量（`~.opengate.actors.doseactors.DoseActor.dose_uncertainty`）的不确定性、每个体素的沉积数量（`~.opengate.actors.doseactors.DoseActor.counts`）进行评分，并且它可以在用于评分的同一网格上提供密度图（`~.opengate.actors.doseactors.DoseActor.density`）。

Other actors, e.g. many digitizers and the `~.opengate.actors.digitizers.PhaseSpaceActor`, only provide a single ROOT output, e.g. (`~.opengate.actors.digitizers.PhaseSpaceActor.root_output`).

> 中文：其他actors、e.g。许多数字化仪和`~.opengate.actors.digitizers.PhaseSpaceActor`仅提供单个ROOT输出，e.g。 （`~.opengate.actors.digitizers.PhaseSpaceActor.root_output`）。

You can configure the output of an actor in different ways, depending whether the actor has one or multiple outputs.

> 中文：您可以用不同的方式配置actor的输出，具体取决于actor是有一个还是多个输出。

<a id="configure-the-output-filename-配置输出文件名"></a>
### Configure the output filename

**中文：配置输出文件名**

<a id="actors-with-a-single-output-actors-单输出"></a>
#### Actors with a single output

**中文：Actors 单输出**

The `~.opengate.actors.digitizers.PhaseSpaceActor` has only a single output, namely a ROOT file.

> 中文：`~.opengate.actors.digitizers.PhaseSpaceActor` 只有一个输出，即ROOT 文件。

``` python
import opengate as gate
sim = gate.Simulation()
sim.output_dir = "/my/preferred/location/"
phsp_actor1 = sim.add_actor("PhaseSpaceActor", name="phsp_actor1")
phsp_actor1.output_filename = 'phsp1.root'
phsp_actor2 = sim.add_actor("PhaseSpaceActor", name="phsp_actor2")
phsp_actor2.output_filename = 'phsp2.root'
```

In the example above, we set the global output directory of the simulation to our preferred location via `~.opengate.managers.Simulation.output_dir` and define the filename for each actor via `~.opengate.actors.digitizers.PhaseSpaceActor.output_filename`. GATE will automatically combine the filenames with the output path. You can also use relative paths including subfolders, like:

> 中文：在上面的示例中，我们通过 `~.opengate.managers.Simulation.output_dir` 将 simulation 的全局输出目录设置为我们的首选位置，并通过 `~.opengate.actors.digitizers.PhaseSpaceActor.output_filename` 定义每个 actor 的文件名。 GATE 将自动将文件名与输出路径组合起来。您还可以使用包括子文件夹的相对路径，例如：

``` python
from pathlib import Path
subfolder = Path('phsp')
phsp_actor1.output_filename = subfolder / 'phsp1.root'
phsp_actor2.output_filename = subfolder / 'phsp2.root'
```

This will create a subfolder ''phsp'' in your preferred output folder defined via `sim.output_dir = "/my/preferred/location/"` and save the ROOT files in there.

> 中文：这将在通过`sim.output_dir = "/my/preferred/location/"`定义的首选输出文件夹中创建一个子文件夹“phsp”，并将ROOT文件保存在其中。

> [!NOTE]
> We highly recommend the pathlib library to work with paths. It makes things very easier and platform independent.

> [!NOTE]
> 我们强烈推荐使用 pathlib 库来处理路径。它使事情变得非常容易并且独立于平台。

You can also decide not to write data to disk, if you wish so. In the above example, set `~.opengate.actors.digitizers.PhaseSpaceActor.write_to_disk` to `False`:

> 中文：如果您愿意，您还可以决定不将数据写入磁盘。在上面的示例中，将 `~.opengate.actors.digitizers.PhaseSpaceActor.write_to_disk` 设置为 `False`：

``` python
phsp_actor1.write_to_disk = False
```

<a id="actors-with-multiple-outputs-actors-具有多个输出"></a>
#### Actors with multiple outputs

**中文：Actors 具有多个输出**

If your actor handles more than one output, you can configure each output individually. The `~.opengate.actors.doseactors.DoseActor` is a good example. If you want to score deposited energy as well as dose and dose uncertainty, you can do this:

> 中文：如果您的actor处理多个输出，您可以单独配置每个输出。 `~.opengate.actors.doseactors.DoseActor` 就是一个很好的例子。如果您想对沉积能量以及剂量和剂量不确定性进行评分，您可以这样做：

``` python
import opengate as gate
sim = gate.Simulation()
sim.output_dir = "/my/preferred/location/"

dose_actor_patient = sim.add_actor("DoseActor", name="dose_actor_patient")

dose_actor_patient.dose.active = True
dose_actor_patient.dose_uncertainty.active = True
```

This turns on dose and dose_uncertainty, which are inactive by default. Deposited energy scoring, `~.opengate.actors.doseactors.DoseActor.edep`, is always active.

> 中文：这将打开剂量和dose_uncertainty，默认情况下它们是不活动的。沉积能量评分`~.opengate.actors.doseactors.DoseActor.edep`始终处于活动状态。

You can specify the filename individually per output, e.g.

> 中文：您可以为每个输出单独指定文件名，e.g。

``` python
dose_actor_patient.edep.output_filename = "patient_deposited_energy.mhd"
dose_actor_patient.dose.output_filename = "patient_dose.mhd"
dose_actor_patient.dose_uncertainty.output_filename = "patient_dose_uncertainty.mhd"
```

or, you can set a filename via the actor:

> 中文：或者，您可以通过actor设置文件名：

``` python
dose_actor_patient = "dose_actor_patient.mhd"
```

In this latter case, GATE will automatically append a suffix to each output corresponding to the output name, i.e. ''dose_actor_patient-edep.mhd'', ''dose_actor_patient-dose.mhd'',m and ''dose_actor_patient-dose_uncertainty.mhd''.

> 中文：在后一种情况下，GATE 将自动为与输出名称 i.e 相对应的每个输出附加后缀。 ''dose_actor_patient-edep.mhd''、''dose_actor_patient-dose.mhd''、m 和 ''dose_actor_patient-dose_uncertainty.mhd''。

<a id="accessing-output-data-via-file-通过文件访问输出数据"></a>
### Accessing output data via file

**中文：通过文件访问输出数据**

The common way of accessing actor output is by opening the file(s) the actor wrote to your disk. To this end, the most convenient way to get the output path is to ask the actor.

> 中文：访问actor输出的常见方法是打开actor写入磁盘的文件。为此，获取输出路径最方便的方法是询问actor。

In case your actor handles a single output, as for example the `~.opengate.actors.digitizers.PhaseSpaceActor`, you can do:

> 中文：如果您的 actor 处理单个输出，例如 `~.opengate.actors.digitizers.PhaseSpaceActor`，您可以执行以下操作：

``` python
# this gives you an absolute path as a pathlib.Path object
path_to_root_file = phsp_actor1.get_output_path()
# if you need the string, do
path_to_root_file_string = str(path_to_root_file)
```

In case your actor handles multiple outputs, get the path for the output you want. For the `~.opengate.actors.doseactors.DoseActor`, for example:

> 中文：如果您的actor处理多个输出，请获取所需输出的路径。对于`~.opengate.actors.doseactors.DoseActor`，例如：

``` python
path_to_dose = dose_actor_patient.dose.get_output_path()
path_to_dose_uncertainty = dose_actor_patient.dose_uncertainty.get_output_path()
```

<a id="accessing-output-data-via-directly-from-memory-直接从内存访问输出数据"></a>
### Accessing output data via directly from memory

**中文：直接从内存访问输出数据**

The nice thing about GATE 10 is that your simulation actually runs in a python session. So you might might want to do some post-processing right after the end of your simulation. In this case, you can directly access the output data from your actor **without** reading any file from disk.

> 中文：GATE 10 的好处是你的 simulation 实际上在 python 会话中运行。因此，您可能希望在 simulation 结束后立即进行一些后处理。在这种情况下，您可以直接访问 actor 的输出数据，而无需**从磁盘读取任何文件。

If your actor supports this, like e.g. the `~.opengate.actors.doseactors.DoseActor`, you can do:

> 中文：如果您的 actor 支持此功能，例如 e.g。 `~.opengate.actors.doseactors.DoseActor`，你可以这样做：

``` python
import numpy as np

# these are ITK images
dose_image = dose_actor_patient.dose.image
dose_uncertainty_image = dose_actor_patient.dose_uncertainty.image

# you can convert them to numpy arrays, if you want:
dose_array = np.asarray(dose_image)
dose_uncertainty_array = np.asarray(dose_uncertainty_image)
```

In the above example, you will get the dose and dose_uncertainty, respectively, scored over the entire simulation.

> 中文：在上面的示例中，您将分别获得剂量和dose_uncertainty，在整个simulation上得分。

The property `~.opengate.actors.actoroutput.UserInterfaceToActorOutputImage.image` is a shortcut specific to image-like output that is equivalent to

> 中文：属性 `~.opengate.actors.actoroutput.UserInterfaceToActorOutputImage.image` 是特定于类似图像输出的快捷方式，相当于

``` python
# these are ITK images
dose_image = dose_actor_patient.dose.get_data()
dose_uncertainty_image = dose_actor_patient.dose_uncertainty.get_data()
```

> [!NOTE]
> Currently, actors with ROOT output do not support access to the ROOT structure via memory. You have to load the file from disk, e.g. with `uproot`.

> [!NOTE]
> 目前，带有ROOT输出的actors不支持通过内存访问ROOT结构。您必须从磁盘加载文件，e.g。与`uproot`。

<a id="actor-output-in-simulations-with-multiple-runs-多次运行模拟中的actor输出"></a>
### Actor output in simulations with multiple runs

**中文：多次运行模拟中的Actor输出**

You simulation might have multiple internal runs (G4Runs), e.g. because part of the geometry is dynamic (moving volumes, 4D CT image). In this case, many actors can store the output data per run additionally to the output data corresponding to the entire simulation. To activate that for specific output, use:

> 中文：您simulation可能有多个内部运行（G4Runs）、e.g。因为部分几何体是动态的（移动volumes，4DCT图像）。在这种情况下，除了对应于整个simulation的输出数据之外，许多actors还可以存储每次运行的输出数据。要激活特定输出，请使用：

``` python
dose_actor_patient.dose.keep_data_per_run = True
dose_actor_patient.dose_uncertainty.keep_data_per_run = True
```

Alternatively, you can apply the setting to all outputs of the actor:

> 中文：或者，您可以将该设置应用于 actor 的所有输出：

``` python
dose_actor_patient.keep_data_per_run = True
print(dose_actor_patient.dose.keep_data_per_run)
print(dose_actor_patient.dose_uncertainty.keep_data_per_run)
```

To access data from a specific run, you need to use the `~.opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_data` method with the keyword argument `which`:

> 中文：要访问特定运行中的数据，您需要使用带有关键字参数 `which` 的 `~.opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_data` 方法：

``` python
# This is the dose image from the second run because indexing starts at 0
dose_runindex_1 = dose_actor_patient.dose.get_data(which=1)
```

<a id="references-参考-2"></a>
## References

**中文：参考**

<a id="common-parameters-and-functions-常用参数及功能"></a>
### Common parameters and functions

**中文：常用参数及功能**

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.managers.ActorManager.add_actor

> 中文：opengate.managers.ActorManager.add_actor

</div>

> 中文：</div>

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.managers.ActorManager.remove_actor

> 中文：opengate.managers.ActorManager.remove_actor

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.base.ActorBase.attached_to

> 中文：opengate.actors.base.ActorBase.attached_to

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.base.ActorBase.priority

> 中文：opengate.actors.base.ActorBase.priority

</div>

> 中文：</div>

<a id="actor-output-actor输出-2"></a>
### Actor output

**中文：Actor输出**

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_data

> 中文：opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_data

</div>

> 中文：</div>

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_output_path

> 中文：opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_output_path

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.output_filename

> 中文：opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.output_filename

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.write_to_disk

> 中文：opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.write_to_disk

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.keep_data_per_run

> 中文：opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.keep_data_per_run

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.active

> 中文：opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.active

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.digitizers.PhaseSpaceActor.root_output

> 中文：opengate.actors.digitizers.PhaseSpaceActor.root_output

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.managers.Simulation.output_dir

> 中文：opengate.managers.Simulation.output_dir

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.digitizers.PhaseSpaceActor.output_filename

> 中文：opengate.actors.digitizers.PhaseSpaceActor.output_filename

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.digitizers.PhaseSpaceActor.write_to_disk

> 中文：opengate.actors.digitizers.PhaseSpaceActor.write_to_disk

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.actoroutput.UserInterfaceToActorOutputImage.image

> 中文：opengate.actors.actoroutput.UserInterfaceToActorOutputImage.image

</div>

> 中文：</div>


<!-- Source: user_guide_fields.rst -->


<a id="how-to-electromagnetic-fields-如何-电磁场"></a>
# How to: Electromagnetic fields

**中文：如何：电磁场**

GATE provides an interface to define electromagnetic fields within simulation volumes. Under the hood, GATE configures Geant4's field tracking machinery (equation of motion, Runge-Kutta stepper, chord finder) for you.

> 中文：GATE提供了一个接口来定义simulationvolumes内的电磁场。在引擎盖下，GATE 为您配置Geant4 的场跟踪机制（运动方程、龙格-库塔步进器、和弦查找器）。

Fields are defined as standalone objects, then attached to one or more volumes with `~opengate.geometry.volumes.VolumeBase.add_field`. Each volume can hold at most one field. A single field object can be shared across multiple volumes.

> 中文：字段被定义为独立对象，然后附加到一个或多个带有 `~opengate.geometry.volumes.VolumeBase.add_field` 的 volumes。每个volume最多可以容纳一个字段。单个字段对象可以在多个volumes之间共享。

<a id="quick-example-快速示例"></a>
## Quick example

**中文：快速示例**

``` python
import opengate as gate
from opengate.geometry import fields

sim = gate.Simulation()
tesla = gate.g4_units.tesla
cm = gate.g4_units.cm

box = sim.add_volume("Box", "magnet")
box.size = [50 * cm, 50 * cm, 50 * cm]
box.material = "G4_Galactic"

field = fields.UniformMagneticField(name="B_field_for_box")
field.field_vector = [0, 1 * tesla, 0]
box.add_field(field)
```

<a id="available-field-types-可用字段类型"></a>
## Available field types

**中文：可用字段类型**

<a id="magnetic-fields-磁场"></a>
### Magnetic fields

**中文：磁场**

**UniformMagneticField** -- Constant magnetic field throughout the volume. Uses the native Geant4 `G4UniformMagField` under the hood.

> 中文：**UniformMagneticField** - 整个volume 内有恒定磁场。在引擎盖下使用本机Geant4`G4UniformMagField`。

``` python
field = fields.UniformMagneticField(name="B_uniform")
field.field_vector = [0, 0, 2 * tesla]   # [Bx, By, Bz]
box.add_field(field)
```

**QuadrupoleMagneticField** -- Quadrupole magnetic field defined via a field gradient. Uses the native Geant4 `G4QuadrupoleMagField` under the hood.

> 中文：**QuadrupoleMagneticField**——通过场梯度定义的四极磁场。在引擎盖下使用本机Geant4`G4QuadrupoleMagField`。

``` python
field = fields.QuadrupoleMagneticField(name="B_quad")
field.gradient = 10 * tesla / m   # field gradient (T/m)
box.add_field(field)
```

**CustomMagneticField** -- Arbitrary magnetic field defined by a Python callback. The function receives `(x, y, z, t)` in Geant4 internal units and must return `[Bx, By, Bz]`.

> 中文：**CustomMagneticField** -- 由Python回调定义的任意磁场。该函数以 Geant4 内部单位接收 `(x, y, z, t)`，并且必须返回 `[Bx, By, Bz]`。

``` python
def my_B_field(x, y, z, t):
    # Spatially varying field
    return [0, (1 + x * z / m**2) * tesla, 0]

field = fields.CustomMagneticField(name="B_custom")
field.field_function = my_B_field
box.add_field(field)
```

> [!WARNING]
> Performance warning
>
> Custom fields are evaluated via a Python callback for every field evaluation during tracking. This will significantly slow down the simulation. Prefer native types when possible. We are currently working on developing a faster custom field implementation. For more details, see `user_guide_fields_performance`.

> [!WARNING]
> 性能警告
>
> 自定义字段通过跟踪期间每个字段评估的 Python 回调进行评估。这将显着减慢simulation的速度。尽可能首选本机类型。我们目前正在致力于开发更快的自定义字段实现。有关更多详细信息，请参阅`user_guide_fields_performance`。

<a id="electric-fields-电场"></a>
### Electric fields

**中文：电场**

**UniformElectricField** -- Constant electric field. Uses the native Geant4 `G4UniformElectricField` under the hood.

> 中文：**UniformElectricField** -- 恒定电场。在引擎盖下使用本机Geant4`G4UniformElectricField`。

``` python
volt = gate.g4_units.volt
m = gate.g4_units.m

field = fields.UniformElectricField(name="E_uniform")
field.field_vector = [1e6 * volt / m, 0, 0]   # [Ex, Ey, Ez]
box.add_field(field)
```

**CustomElectricField** -- Arbitrary electric field defined by a Python callback. The function receives `(x, y, z, t)` in Geant4 internal units and must return `[Ex, Ey, Ez]`.

> 中文：**CustomElectricField**——由Python回调定义的任意电场。该函数以 Geant4 内部单位接收 `(x, y, z, t)`，并且必须返回 `[Ex, Ey, Ez]`。

``` python
def my_E_field(x, y, z, t):
    return [1e6 * volt / m, 0, 0]

field = fields.CustomElectricField(name="E_custom")
field.field_function = my_E_field
box.add_field(field)
```

<a id="electromagnetic-fields-电磁场"></a>
### Electromagnetic fields

**中文：电磁场**

Combined magnetic and electric fields.

> 中文：磁场和电场的组合。

**CustomElectroMagneticField** -- Arbitrary combined field. The callback must return all six components `[Bx, By, Bz, Ex, Ey, Ez]`.

> 中文：**CustomElectroMagneticField** -- 任意组合字段。回调必须返回所有六个组件`[Bx, By, Bz, Ex, Ey, Ez]`。

``` python
def my_EM_field(x, y, z, t):
    return [0, 1 * tesla, 0, 1e6 * volt / m, 0, 0]

field = fields.CustomElectroMagneticField(name="EM_custom")
field.field_function = my_EM_field
box.add_field(field)
```

<a id="integration-accuracy-parameters-积分精度参数"></a>
## Integration accuracy parameters

**中文：积分精度参数**

All field types inherit the following parameters that control the numerical integration of the equation of motion. The defaults are suitable for most cases, but they can be tuned for better accuracy or performance.

> 中文：所有场类型都继承以下控制运动方程数值积分的参数。默认值适用于大多数情况，但可以对其进行调整以获得更好的准确性或性能。

| Parameter | Default | Description |
|----|----|----|
| `step_minimum` | 0.01 mm | Minimum step size for the chord finder. |
| `delta_chord` | 0.001 mm | Maximum sagitta (miss distance between the chord approximation and the true curved trajectory). |
| `delta_one_step` | 0.001 mm | Positional accuracy per integration step. |
| `delta_intersection` | 0.0001 mm | Positional accuracy at volume boundaries. |
| `min_epsilon_step` | 1e-7 | Minimum relative integration accuracy. |
| `max_epsilon_step` | 1e-5 | Maximum relative integration accuracy. |

中文：
| 范围 | 默认 | 描述 |
|----|----|----|
| `step_minimum` | 0.01毫米 | 和弦查找器的最小步长。 |
| `delta_chord` | 0.001毫米 | 最大矢矢（弦近似值与真实曲线轨迹之间的偏差距离）。 |
| `delta_one_step` | 0.001毫米 | 每个积分步骤的位置精度。 |
| `delta_intersection` | 0.0001毫米 | volume 边界处的位置精度。 |
| `min_epsilon_step` | 1e-7 | 最小相对积分精度。 |
| `max_epsilon_step` | 1e-5 | 最大相对积分精度。 |

Example:

> 中文：例子：

``` python
field = fields.UniformMagneticField(name="B")
field.field_vector = [0, 0, 1 * tesla]
field.delta_chord = 0.01 * mm
field.step_minimum = 0.1 * mm
box.add_field(field)
```

<a id="attaching-fields-to-volumes-将字段附加到-volumes"></a>
## Attaching fields to volumes

**中文：将字段附加到 volumes**

Use `~opengate.geometry.volumes.VolumeBase.add_field` to attach a field to a volume. The volume must already be added to the simulation.

> 中文：使用 `~opengate.geometry.volumes.VolumeBase.add_field` 将字段附加到 volume。 volume 必须已添加到 simulation 中。

``` python
box = sim.add_volume("Box", "my_box")
# ...configure box and define field
box.add_field(field)
```

**One field per volume.** Attempting to attach a second field raises an error.

> 中文：**每 volume一个字段。** 尝试附加第二个字段会引发错误。

**Shared fields.** The same field object can be attached to multiple volumes. This is useful when several volumes should have the same field configuration:

> 中文：**共享字段。** 同一字段对象可以附加到多个volumes。当多个 volumes 应该具有相同的字段配置时，这很有用：

``` python
field = fields.UniformMagneticField(name="B_shared")
field.field_vector = [0, 0, 1 * tesla]
box1.add_field(field)
box2.add_field(field)
```

**Unique names.** Field names must be unique across the simulation. Two different field objects with the same name will raise an error.

> 中文：**唯一名称。** 字段名称在 simulation 中必须是唯一的。两个具有相同名称的不同字段对象将引发错误。

**Propagation to daughter volumes.** A field attached to a volume automatically propagates to all of its daughter volumes. A daughter volume can override this by attaching its own field. In that case, the parent's field stops at the daughter's boundary and the daughter's field is used inside. This mirrors standard Geant4 behaviour.

> 中文：**传播到子代 volumes。** 附加到 volume 的字段会自动传播到其所有子代 volumes。子代volume可以通过附加自己的字段来覆盖它。在这种情况下，父项的字段在子项的边界处停止，并且女儿的字段在内部使用。这反映了标准Geant4行为。

``` python
outer = sim.add_volume("Box", "outer")
inner = sim.add_volume("Box", "inner")
inner.mother = "outer"

field_outer = fields.UniformMagneticField(name="B_outer")
field_outer.field_vector = [0, 0, 1 * tesla]
outer.add_field(field_outer)
# "inner" inherits B_outer automatically.

# To override it inside the daughter, attach a different field:
field_inner = fields.UniformMagneticField(name="B_inner")
field_inner.field_vector = [0, 2 * tesla, 0]
inner.add_field(field_inner)
# Now "inner" uses B_inner; "outer" still uses B_outer outside of "inner".
```

<a id="visualizing-fields-可视化字段"></a>
## Visualizing fields

**中文：可视化字段**

Geant4 can overlay field arrows on the visualization of the geometry. The Geant4 command is `/vis/scene/add/magneticField <arrow density> <arrow type>` (or `/vis/scene/add/electricField` for electric fields). It can be passed to GATE via the `visu_commands` parameter:

> 中文：Geant4 可以在几何图形的可视化上叠加字段箭头。 Geant4 命令为 `/vis/scene/add/magneticField <arrow density> <arrow type>`（对于电场为 `/vis/scene/add/electricField`）。它可以通过 `visu_commands` 参数传递给 GATE：

``` python
sim.visu = True
sim.visu_type = "qt"
sim.visu_commands.append("/vis/scene/add/magneticField 20 lightArrow")
```

<a id="performance-native-vs-custom-fields-性能-本机字段与自定义字段"></a>
## Performance: native vs custom fields

**中文：性能：本机字段与自定义字段**

Native field types (`UniformMagneticField`, `UniformElectricField`, `QuadrupoleMagneticField`) are evaluated entirely in C++ by Geant4. They have no Python overhead and are the recommended choice when they match your use case.

> 中文：本机字段类型（`UniformMagneticField`、`UniformElectricField`、`QuadrupoleMagneticField`）完全在 C++ 中通过 Geant4 进行评估。它们没有 Python 开销，并且在符合您的用例时是推荐选择。

Custom fields (`CustomMagneticField`, `CustomElectricField`, `CustomElectroMagneticField`) call a Python function for **every evaluation** of `GetFieldValue` during tracking. This means that the GIL is acquired and released on every call, which can significantly slow down the simulation, especially in multithreaded mode where all threads serialize through the Python callback.

> 中文：自定义字段（`CustomMagneticField`、`CustomElectricField`、`CustomElectroMagneticField`）会调用 Python 函数，以在跟踪期间对 `GetFieldValue` 进行**每次评估**。这意味着每次调用时都会获取和释放GIL，这会显着减慢simulation的速度，尤其是在多线程模式下，其中所有线程都通过Python回调进行序列化。

**Recommendation:** Use native types whenever possible.

> 中文：**建议：** 尽可能使用本机类型。

<a id="examples-示例"></a>
## Examples

**中文：示例**

The field implementation is covered by the `test099_fields_*` tests in `opengate/tests/src/geometry/`. These tests can be used as examples of how to define and use fields in GATE. They include:

> 中文：`opengate/tests/src/geometry/` 中的 `test099_fields_*` 测试涵盖了现场实施。这些测试可以用作如何定义和使用GATE中的字段的示例。它们包括：

- `test099_fields_analytical_B` -- Uniform B field vs analytical cyclotron radius.
- `test099_fields_analytical_E` -- Uniform E field vs analytical energy gain.
- `test099_fields_custom_vs_native_B` -- Custom trampoline B vs native G4 (bit-identical).
- `test099_fields_custom_vs_native_E` -- Custom trampoline E vs native G4 (bit-identical).
- `test099_fields_serialization` -- Round-trip serialization for all non-custom types.
- `test099_fields_api` -- API guards.

中文：
- `test099_fields_analytical_B`——均匀 B 场与分析回旋半径。
- `test099_fields_analytical_E`——均匀 E 场与分析能​​量增益。
- `test099_fields_custom_vs_native_B`——定制蹦床 B 与原生 G4（位相同）。
- `test099_fields_custom_vs_native_E`——定制蹦床 E 与原生 G4（位相同）。
- `test099_fields_serialization`——所有非自定义类型的往返序列化。
- `test099_fields_api`-API守卫。

<a id="class-reference-类参考"></a>
## Class reference

**中文：类参考**

<div class="autoclass" members="" noindex="">

> 中文：<div class="autoclass" Members="" noindex="">

opengate.geometry.fields.FieldBase

> 中文：opengate.geometry.fields.FieldBase

</div>

> 中文：</div>

<div class="autoclass" members="">

> 中文：<div class="autoclass" 成员="">

opengate.geometry.fields.UniformMagneticField

> 中文：opengate.geometry.fields.UniformMagneticField

</div>

> 中文：</div>

<div class="autoclass" members="">

> 中文：<div class="autoclass" 成员="">

opengate.geometry.fields.QuadrupoleMagneticField

> 中文：opengate.geometry.fields.QuadrupoleMagneticField

</div>

> 中文：</div>

<div class="autoclass" members="">

> 中文：<div class="autoclass" 成员="">

opengate.geometry.fields.CustomMagneticField

> 中文：opengate.geometry.fields.CustomMagneticField

</div>

> 中文：</div>

<div class="autoclass" members="">

> 中文：<div class="autoclass" 成员="">

opengate.geometry.fields.UniformElectricField

> 中文：opengate.geometry.fields.UniformElectricField

</div>

> 中文：</div>

<div class="autoclass" members="">

> 中文：<div class="autoclass" 成员="">

opengate.geometry.fields.CustomElectricField

> 中文：opengate.geometry.fields.CustomElectricField

</div>

> 中文：</div>

<div class="autoclass" members="">

> 中文：<div class="autoclass" 成员="">

opengate.geometry.fields.CustomElectroMagneticField

> 中文：opengate.geometry.fields.CustomElectroMagneticField

</div>

> 中文：</div>

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.geometry.volumes.VolumeBase.add_field

> 中文：opengate.geometry.volumes.VolumeBase.add_field

</div>

> 中文：</div>


<a id="detailed-description-of-components-组件详细说明"></a>
## Detailed description of components

**中文：组件详细说明**



<!-- Source: user_guide_reference_simulation.rst -->


<a id="details-simulation-object-详细信息-simulation对象"></a>
# Details: Simulation object

**中文：详细信息：Simulation对象**

You can configure the general behavior of your simulation via the parameters of the `opengate.managers.Simulation` object.

> 中文：您可以通过 `opengate.managers.Simulation` 对象的参数配置 simulation 的一般行为。

<a id="random-number-generator-随机数生成器"></a>
## Random Number Generator

**中文：随机数生成器**

The random number generator used by Geant4 can be set with `sim.random_engine = "MersenneTwister"`. The default one is "MixMaxRng" and not "MersenneTwister" because it is recommended by Geant4 for multithreading.

> 中文：Geant4使用的随机数发生器可以通过`sim.random_engine = "MersenneTwister"`进行设置。默认值是“MixMaxRng”而不是“MersenneTwister”，因为Geant4建议将其用于多线程。

You can set the seed of the random number generator with `sim.random_seed = 123456789` to any number. Fixing the seed means that the results will be identical if you run the same simulation twice, which can be useful for testing. There are some exceptions to that behavior, for example when using PyTorch-based GAN. By default, it is set to "auto", which means that the seed is randomly chosen.

> 中文：您可以使用 `sim.random_seed = 123456789` 将随机数生成器的种子设置为任何数字。修复种子意味着如果您运行相同的simulation两次，结果将是相同的，这对于测试很有用。该行为有一些例外，例如使用基于 PyTorch 的 GAN 时。默认情况下，它设置为“auto”，这意味着种子是随机选择的。

<a id="run-and-timing-跑步与计时"></a>
## Run and timing

**中文：跑步与计时**

The simulation can be split into several runs, each of them with a given time duration. This is used for example for simulations with a dynamic geometry, e.g. a rotating gantry or a breathing patient. Gaps between the intervals are allowed. By default, the simulation has only one run with a duration of 1 second.

> 中文：simulation 可以分为多个运行，每个运行都有给定的持续时间。例如，这用于动态几何图形e.g的模拟。旋转的机架或呼吸的患者。间隔之间允许有间隙。默认情况下，simulation 仅运行一次，持续时间为 1 秒。

See also `user_guide_dynamic_parametrisations` for the user-facing dynamic parametrisation interface used by moving geometries, dynamic image volumes, and dynamic voxel sources.

> 中文：另请参见`user_guide_dynamic_parametrisations`，了解移动几何体、动态图像volumes和动态体素sources所使用的面向用户的动态参数化界面。

Splitting a simulation into multiple runs is faster than executing a simulation multiple times because Geant4 is initialized only once at the beginning.

> 中文：将 simulation 拆分为多个运行比多次执行 simulation 更快，因为 Geant4 在开始时仅初始化一次。

In the following example, we define 3 runs, the first has a duration of half a second and starts at 0, the 2nd run goes from 0.5 to 1 second. The 3rd run starts later at 1.5 seconds and lasts 1 second.

> 中文：在下面的示例中，我们定义了 3 次运行，第一次运行持续时间为半秒，从 0 开始，第二次运行从 0.5 秒到 1 秒。第三次运行稍后在 1.5 秒处开始，持续 1 秒。

``` python
sim.run_timing_intervals = [
    [0, 0.5 * sec],
    [0.5 * sec, 1.0 * sec],
    # Watch out: there is (on purpose) a 'hole' in the timeline
    [1.5 * sec, 2.5 * sec],
]
```

<a id="verbosity-冗长"></a>
## Verbosity

**中文：冗长**

The **verbosity**, i.e., the messages printed on the screen, are controlled via various parameters:

> 中文：**详细程度**，i.e.，打印在屏幕上的消息，通过各种参数进行控制：

- <div class="autoproperty">

中文：
- <div 类=“自动属性”>

  opengate.Simulation.verbose_level

> 中文：opengate.Simulation.verbose_level

  </div>

> 中文：</div>

- <div class="autoproperty">

中文：
- <div 类=“自动属性”>

  opengate.Simulation.running_verbose_level

> 中文：opengate.Simulation.running_verbose_level

  </div>

> 中文：</div>

- <div class="autoproperty">

中文：
- <div 类=“自动属性”>

  opengate.Simulation.g4_verbose

> 中文：opengate.Simulation.g4_verbose

  </div>

> 中文：</div>

- <div class="autoproperty">

中文：
- <div 类=“自动属性”>

  opengate.Simulation.g4_verbose_level

> 中文：opengate.Simulation.g4_verbose_level

  </div>

> 中文：</div>

- <div class="autoproperty">

中文：
- <div 类=“自动属性”>

  opengate.Simulation.g4_verbose_level_tracking

> 中文：opengate.Simulation.g4_verbose_level_tracking

  </div>

> 中文：</div>

- <div class="autoproperty">

中文：
- <div 类=“自动属性”>

  opengate.Simulation.visu_verbose

> 中文：opengate.Simulation.visu_verbose

  </div>

> 中文：</div>

<a id="visualisation-可视化"></a>
## Visualisation

**中文：可视化**

You can enable **visualisation** with `sim.visu = True`.

> 中文：您可以使用`sim.visu = True`启用**可视化**。

GATE 10 can visualize your simulation is different ways, namely using the native Geant4 Qt-based visualization, or via vrml or gdml files. You can select the type of visualization with

> 中文：GATE 10 可以通过不同的方式可视化你的simulation，即使用基于Qt的本机Geant4可视化，或通过vrml或gdml文件。您可以选择可视化类型

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.Simulation.visu_type

> 中文：opengate.Simulation.visu_type

</div>

> 中文：</div>

<a id="qt-qt"></a>
### Qt

**中文：Qt**

![image](../figures/visu_qt.png)

If you set <span class="title-ref">visu_type='qt'</span>, you can customize the Geant4 visualization commands with

> 中文：如果设置<span class="title-ref">visu_type='qt'</span>，则可以使用以下命令自定义Geant4可视化命令

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.Simulation.visu_commands

> 中文：opengate.Simulation.visu_commands

</div>

> 中文：</div>

> [!NOTE]
> When the simulation contains an `opengate.geometry.volumes.ImageVolume`, the visualization displays the middle slices of the image. See [test009](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test009_voxels_visu.py) (and others).

> [!NOTE]
> 当simulation包含`opengate.geometry.volumes.ImageVolume`时，可视化显示图像的中间切片。请参阅 [test009](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test009_voxels_visu.py)（及其他）。

<a id="vrml-vrml"></a>
### VRML

**中文：VRML**

![image](../figures/visu_vrml.png)

You can choose VRML visualization with `sim.visu_type = "vrml"`. Opengate uses `pyvista` for the GUI, so you need to install it with:

> 中文：您可以使用 `sim.visu_type = "vrml"` 选择VRML 可视化。 Opengate 使用 `pyvista` 代替 GUI，因此您需要使用以下命令安装它：

`pip install pyvista`

> 中文：`pip install pyvista`

Alternatively, if you want to use an external VRML viewer, you can save a VRML file with `sim.visu_type = "vrml_file_only"`. In such cases, the GUI is not opened, and you do not need `pyvista`. In both cases, you need to set `sim.visu_filename = "geant4VisuFile.wrl"` to save the VRML file.

> 中文：或者，如果您想使用外部VRML查看器，则可以使用`sim.visu_type = "vrml_file_only"`保存VRML文件。在这种情况下，GUI 不会打开，并且您不需要`pyvista`。在这两种情况下，您都需要设置`sim.visu_filename = "geant4VisuFile.wrl"`来保存VRML文件。

If you want to personalize the `pyvista` GUI, you can set `sim.visu_type = "vrml_file_only"` and execute your own code in your Python script. You can find an example in [test004_simple_visu_vrml](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/others/test004_simple_visu_vrml.py) .

> 中文：如果您想个性化`pyvista` GUI，您可以设置`sim.visu_type = "vrml_file_only"`并在Python脚本中执行您自己的代码。您可以在 [test004_simple_visu_vrml](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/others/test004_simple_visu_vrml.py) 中找到示例。

<a id="gdml-gdml"></a>
### GDML

**中文：GDML**

![image](../figures/visu_gdml.png)

With GDML visualization, you can only view the geometry, not the paths of the particles. It is enabled with `sim.visu_type = "gdml"`. GDML visualization needs to be enabled in Geant4 with `GEANT4_USE_GDML=ON` during the compilation, but you need to have `xerces-c` available on your computer (install it with yum, brew, or apt-get, ...).

> 中文：通过GDML可视化，您只能查看几何形状，而不能查看粒子的路径。它通过`sim.visu_type = "gdml"`启用。在编译期间，需要在 Geant4 和 `GEANT4_USE_GDML=ON` 中启用 GDML 可视化，但您的计算机上需要有 `xerces-c`（使用 yum、brew 或 apt-get 安装，...）。

Opengate uses `pyg4ometry` for the GUI, so you need to install it with:

> 中文：Opengate 使用 `pyg4ometry` 来表示 GUI，因此您需要使用以下命令安装它：

`pip install pyg4ometry`

> 中文：`pip install pyg4ometry`

`pyg4ometry` uses opencascade libraries, so install opencascade with your package manager. If you want to use an external GDML viewer, you can save the visualization to a GDML file with `sim.visu_type = "gdml_file_only"`. In such cases, the GUI is not open, and you do not need `pyg4ometry`. In both cases, you need to set `sim.visu_filename = "geant4VisuFile.gdml"` to save the GDML file. You can find an example in [test004_simple_visu_gdml](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/others/test004_simple_visu_gdml.py) .

> 中文：`pyg4ometry` 使用 opencascade 库，因此请使用包管理器安装 opencascade。如果您想使用外部GDML查看器，您可以将可视化效果保存到带有`sim.visu_type = "gdml_file_only"`的GDML文件中。在这种情况下，GUI 未打开，并且您不需要`pyg4ometry`。在这两种情况下，您都需要设置`sim.visu_filename = "geant4VisuFile.gdml"`来保存GDML文件。您可以在 [test004_simple_visu_gdml](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/others/test004_simple_visu_gdml.py) 中找到示例。

<a id="multithreading-多线程"></a>
## Multithreading

**中文：多线程**

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.Simulation.number_of_threads

> 中文：opengate.Simulation.number_of_threads

</div>

> 中文：</div>

> [!WARNING]
> The speedup is not optimal in all situations. First, it takes time to start a new thread, so if the simulation is short, MT does not bring any speedup. Second, if the simulation contains several runs (e.g., for moving volumes), the master thread will wait for all threads to terminate the run before starting another one. This synchronization takes time and impacts the speedup.

> [!WARNING]
> 加速比并非在所有情况下都是最佳的。首先，启动新线程需要时间，因此如果simulation很短，MT不会带来任何加速。其次，如果simulation包含多个运行（e.g.，用于移动volumes），则主线程将等待所有线程终止运行，然后再开始另一运行。这种同步需要时间并影响加速。

However, for other cases, MT is very efficient and brings almost linear speedups, at least for a "low" number of threads (we tested it with 8 threads on dose computation, leading to almost x8 time gain).

> 中文：然而，对于其他情况，MT 非常高效，并且带来几乎线性的加速，至少对于“低”数量的线程而言（我们在剂量计算上使用 8 个线程进行了测试，导致几乎 x8 的时间增益）。

<a id="multiprocessing-advanced-use-多处理-高级使用"></a>
## Multiprocessing (advanced use)

**中文：多处理（高级使用）**

The Geant4 kernel can only be executed once per process and cannot be reused in the same process. Therefore, you can (normally) not call <span class="title-ref">sim.run()</span> twice in the same script.

> 中文：Geant4内核每个进程只能执行一次，并且不能在同一进程中重复使用。因此，您（通常）不能在同一脚本中调用 <span class="title-ref">sim.run()</span> 两次。

This could be a problem in certain scenarios, e.g. when using interactive Python terminal (ipython) or Python notebooks, or when you would need to run a simulation multiple times from a single script. To overcome this limitation, the simulation can be executed in a separate process (different from the one where your script is running). All you need to do is to set <span class="title-ref">start_new_process=True</span> when running the simulation:

> 中文：在某些情况下这可能是一个问题，e.g。当使用交互式Python终端（ipython）或Python笔记本时，或者当您需要从单个脚本运行simulation多次时。为了克服这一限制，simulation 可以在单独的进程中执行（与运行脚本的进程不同）。您需要做的就是在运行simulation时设置<span class="title-ref">start_new_process=True</span>：

``` python
sim.run(start_new_process=True)
```

When this option is used, the Geant4 engine will be created and run in a separate process, which will be terminated after the simulation is finished. The output of the simulation will be copied back to the main process that called the `run()` method. This allows for the use of Gate in Python Notebooks, as long as this option is not forgotten.

> 中文：使用此选项时，将创建Geant4引擎并在单独的进程中运行，该引擎将在simulation完成后终止。 simulation 的输出将被复制回调用`run()` 方法的主进程。只要不忘记此选项，就可以在Python笔记本中使用 Gate。

<a id="user-hooks-用户挂钩"></a>
## User hooks

**中文：用户挂钩**

TODO

> 中文：TODO


<!-- Source: user_guide_reference_volumes.rst -->


<a id="details-volumes-详细信息-volumes"></a>
# Details: Volumes

**中文：详细信息：Volumes**

This section describes the different volumes available in GATE 10 and their parameters.

> 中文：本节介绍 GATE 10 中可用的不同volumes 及其参数。

<a id="common-parameters-常用参数"></a>
## Common parameters

**中文：常用参数**

Some of the parameters are common to **all** volumes, while others are specific to a certain type of volume. Given a volume `vol`, use `print(vol)` to display the volume’s parameters and their default values.

> 中文：有些参数是**所有** volumes 所共有的，而其他参数则特定于某种类型的volume。给定 volume `vol`，使用 `print(vol)` 显示 volume 的参数及其默认值。

Common parameters are:

> 中文：常用参数有：

- `mother`: the name of the mother volume (`world` by default) in the hierarchy of volumes. Volumes are always positioned with respect to the reference frame of the mother volume and therefore moves with the mother volume.

- `material`: the name of the material that composes the volume, e.g. `G4_WATER`. See section `Materials <materials_section>`

- `translation`: list of 3 numerical values, e.g. `[0, 2*cm, 3*mm]`. It defines the translation of the volume with respect to the reference frame of the mother volume. Note: the origin of the reference frame is always at the center of the shape in Geant4.

- `rotation`: a 3x3 rotation matrix. Rotation of the volume with respect to the mother volume. We advocate the use of `scipy.spatial.transform.Rotation` to manage the rotation matrix.

- `color`: a list of 4 values (Red, Green, Blue, Opacity) between 0 and 1, e.g. `[1, 0, 0, 0.5]`. Only used when visualization is on.

- `style`: forced visualization style for this volume. Can be `'solid'`,  

中文：
- `mother`：volumes层次结构中母亲volume（默认为`world`）的姓名。 Volumes始终相对于母volume的参考系定位，因此与母volume一起移动。

- `material`：构成volume、e.g的材料名称。 `G4_WATER`。参见第`Materials <materials_section>`节

- `translation`：3 个数值的列表，e.g。 `[0, 2*cm, 3*mm]`。它定义了volume相对于母volume的参考系的翻译。注意：参考系的原点始终位于Geant4中形状的中心。

- `rotation`：3x3 旋转矩阵。 volume 相对于母volume 的旋转。我们提倡使用`scipy.spatial.transform.Rotation`来管理旋转矩阵。

- `color`：0 到 1 之间的 4 个值（红、绿、蓝、不透明度）的列表，e.g。 `[1, 0, 0, 0.5]`。仅在可视化打开时使用。

- `style`：此volume的强制可视化样式。可以是`'solid'`，
  or `'wireframe'`. Otherwise or not set, the volume will be displayed according to global visualization style. Only available with qt.

> 中文：或`'wireframe'`。否则或未设置，volume将根据全局可视化样式显示。仅适用于 qt。

<a id="image-volume-图片volume"></a>
## Image volume

**中文：图片volume**

<a id="description-描述"></a>
### Description

**中文：描述**

An image volumes is essentially a box filled with a voxelized volumetric (3D) image. The box containing the image behaves pretty much like a `opengate.geometry.volumes.BoxVolume` and its size is automatically adjusted to match the size of the input image. The image should be provided in a format readable by the *itk* package and the path to the image file is set via the parameter `image`. In general, we advocate the use of the mhd/raw file format, but other itk-compatible file formats can be used as well. The image must be 3D, with any pixel type (float, int, char, etc.).

> 中文：图像volumes本质上是一个充满体素化Volume（3D）图像的盒子。包含图像的框的行为与`opengate.geometry.volumes.BoxVolume`非常相似，并且其大小会自动调整以匹配输入图像的大小。图像应以 *itk* 包可读的格式提供，并且图像文件的路径通过参数`image`设置。一般来说，我们提倡使用mhd/raw文件格式，但也可以使用其他itk兼容的文件格式。图像必须是 3D，具有任何像素类型（float、int、char 等）。

From the simulation point of view, a voxel is like a small box through which particles need to be transported. Therefore, in order for Gate/Geant4 to make use of the image, the image values need to be mapped to materials to be associated with the corresponding voxel. To this end, you need to provide a lookup table via the parameter `voxel_materials`, which is a list of 3-item-lists, each defining a value range (half-closed interval) and the material name to be used. Take the following example:

> 中文：从simulation的角度来看，体素就像一个小盒子，粒子需要通过它进行传输。因此，为了让 Gate/Geant4 使用图像，图像值需要映射到与相应体素关联的材质。为此，您需要通过参数`voxel_materials`提供一个查找表，它是一个包含3项列表的列表，每个列表定义一个值范围（半闭区间）和要使用的材料名称。举个例子：

``` python
import opengate as gate
sim = gate.Simulation()
patient = sim.add_volume("Image", name="patient")
patient.image = "data/myimage.mhd"
patient.mother = "world"
patient.material = "G4_AIR"  # material used by default
patient.voxel_materials = [
  # range format [)
  [-2000, -900, "G4_AIR"],
  [-900, -100, "Lung"],
  [-100, 0, "G4_ADIPOSE_TISSUE_ICRP"],
  [0, 300, "G4_TISSUE_SOFT_ICRP"],
  [300, 800, "G4_B-100_BONE"],
  [800, 6000, "G4_BONE_COMPACT_ICRU"],
]
patient.dump_label_image = "labels.mhd"
```

In the example above, the material “Lung” will be assigned to every voxel with a value between -900 and -100 (not including -100). Voxels whose value does not fall into any of the intervals are considered to contain the volume’s default material, i.e. `patient.material = "G4_AIR"` in the example above. If a path is provided as `dump_label_image` parameter of the image volume, an image will be written to the provided path containing material labels. Label 0 stands for voxels to which the default material was assigned, and labels greater than 1 represent all other materials, in ascending order of the lower interval bounds provided in `voxel_materials`. In the example above, voxels with label 3 correspond to “G4_ADIPOSE_TISSUE_ICRP”, voxels with label 4 correspond to “G4_TISSUE_SOFT_ICRP”, and so forth. See test [test009](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry) as an example simulation using an Image volume.

> 中文：在上面的例子中，材质“肺”将被分配给每个体素，其值在-900到-100之间（不包括-100）。其值不属于任何区间的体素被视为包含volume的默认材料i.e。上例中的`patient.material = "G4_AIR"`。如果提供路径作为图像volume的`dump_label_image`参数，则图像将被写入包含材料标签的提供路径。标签 0 代表分配了默认材料的体素，大于 1 的标签代表所有其他材料，按 `voxel_materials` 中提供的间隔下限的升序排列。在上面的示例中，具有标签 3 的体素对应于“G4_ADIPOSE_TISSUE_ICRP”，具有标签 4 的体素对应于“G4_TISSUE_SOFT_ICRP”，依此类推。请参阅测试 [test009](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry) 作为使用图像volume的示例simulation。

The frame of reference of an Image is linked to the bounding box and treated like other Geant4 volumes, i.e. by default, the center of the image box is positioned at the origin of the mother volume’s frame of reference. Important: Currently, the origin provided by the input image (e.g. in the DICOM or mhd file) is ignored. If you want to place the Image volume according to the origin and rotation provided by the input image, you need to extract that information and set it via the `translation` and `rotation` parameters of the image volume. A future version of Gate 10 might provide an option to do this automatically. If you are motivated, you can implement that feature and contribute it to the opengate package.

> 中文：图像的参考框架链接到边界框，并像其他Geant4volumes、i.e一样处理。默认情况下，图像框的中心位于母体volume参考系的原点。重要提示：目前，输入图像（DICOM或mhd文件中的e.g.）提供的原点被忽略。如果您想根据输入图像提供的原点和旋转来放置图像volume，则需要提取该信息并通过图像volume的`translation`和`rotation`参数进行设置。 Gate 10 的未来版本可能会提供自动执行此操作的选项。如果您有动力，您可以实现该功能并将其贡献给 opengate 包。

There is a helper function `HounsfieldUnit_to_material` to create an interval-material list that can be used as input to the `voxel_materials` parameter, specifically for CT images expressed in Hounsfield Units:

> 中文：有一个辅助函数 `HounsfieldUnit_to_material` 用于创建间隔材料列表，该列表可用作 `voxel_materials` 参数的输入，特别适用于以亨斯菲尔德单位表示的 CT 图像：

``` python
import opengate as gate
sim = gate.Simulation()
gcm3 = gate.g4_units.g_cm3
f1 = "PATH_TO_OPENGATE/tests/data/Schneider2000MaterialsTable.txt"
f2 = "PATH_TO_OPENGATE/tests/data/Schneider2000DensitiesTable.txt"
tol = 0.05 * gcm3
voxel_materials, materials = gate.geometry.materials.HounsfieldUnit_to_material(sim, tol, f1, f2)
```

The function `HounsfieldUnit_to_material` returns two objects: 1) A list of intervals and material names which can be used as parameter `voxel_materials` 2) A list of materials for other use

> 中文：函数`HounsfieldUnit_to_material`返回两个对象： 1) 可用作参数`voxel_materials`的间隔和材料名称列表 2) 用于其他用途的材料列表

The input parameters of the function `HounsfieldUnit_to_material` are 1) An existing simulation (here `sim`) 2) The density tolerance (in g/cm3) 3) The path to a file containing a list of reference *materials* 4) The path to a file containing a list of reference *densities*

> 中文：函数`HounsfieldUnit_to_material`的输入参数为 1) 现有simulation（此处为`sim`） 2) 密度公差（单位为g/cm3） 3) 包含参考*材料*列表的文件的路径 4) 包含参考*密度*列表的文件的路径

Examples of such files can be found in the `opengate/tests/data` folder. See test `test009` as example.

> 中文：此类文件的示例可以在`opengate/tests/data`文件夹中找到。请参阅测试`test009`作为示例。

<a id="reference-参考"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.ImageVolume

> 中文：opengate.geometry.volumes.ImageVolume

</div>

> 中文：</div>

<a id="csg-volumes-csgvolumes"></a>
## CSG Volumes

**中文：CSGVolumes**

<a id="description-描述-2"></a>
### Description

**中文：描述**

CSG volumes have a shape that can be analytically described and parametrised, such as a sphere, a cone, a box. GATE provides the CSG volumes implemented in Geant4. They can be repeated.

> 中文：CSGvolumes具有可以分析描述和参数化的形状，例如球体、圆锥体、盒子。 GATE提供了在Geant4中实施的CSGvolumes。它们可以重复。

<a id="reference-参考-2"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.BoxVolume

> 中文：opengate.geometry.volumes.BoxVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.HexagonVolume

> 中文：opengate.geometry.volumes.HexagonVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.ConsVolume

> 中文：opengate.geometry.volumes.ConsVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.PolyhedraVolume

> 中文：opengate.geometry.volumes.PolyhedraVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.SphereVolume

> 中文：opengate.geometry.volumes.SphereVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.TrapVolume

> 中文：opengate.geometry.volumes.TrapVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.TrdVolume

> 中文：opengate.geometry.volumes.TrdVolume

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.TubsVolume

> 中文：opengate.geometry.volumes.TubsVolume

</div>

> 中文：</div>

<a id="tesselated-mesh-volumes-镶嵌-网格-volumes"></a>
## Tesselated (mesh) volumes

**中文：镶嵌（网格）volumes**

<a id="description-描述-3"></a>
### Description

**中文：描述**

It is possible to create a tessellated volume shape based on a mesh file: STL, OBJ, OFF, CTK, … full list available at <https://github.com/nschloe/meshio>.

> 中文：可以基于网格文件创建细分的 volume 形状：STL、OBJ、OFF、CTK...完整列表可在 <https://github.com/nschloe/meshio> 中找到。

To create such a volume add a volume of type “Tesselated”. Please keep in mind, that no material information is provided, it has to be specified by the user. A Tesselated volume inherits the same basic options as other solids described above such as translation or rotation. A basic example how to import a Standard Triangle Language (STL) file into a geometry “MyTesselatedVolume” and assign the material G4_WATER to it can be found below. In order to verify the correct generation of the solid, one could look at the volume.

> 中文：要创建这样的 volume，请添加“Tesselated”类型的 volume。请记住，没有提供任何重要信息，必须由用户指定。镶嵌volume继承了与上述其他实体相同的基本选项，例如平移或旋转。下面是如何将标准三角形语言 (STL) 文件导入几何体“MyTesselatedVolume”并为其分配材质 G4_WATER 的基本示例。为了验证固体的生成是否正确，可以查看volume。

``` python
import opengate as gate
sim = gate.Simulation()
tes = sim.add_volume("Tesselated", name="MyTesselatedVolume")
tes.material = "G4_WATER"
tes.mother = "world"  # by default
tes.file_name = "myTesselatedVolume.stl"
tes.origin_at_cog = True  # by default
#to read the volume of the generated solid
print("volume: ",sim.volume_manager.get_volume(
        "MyTesselatedVolume"
    ).solid_info.cubic_volume)
#an alternative way read the volume of the generated solid
print("same volume: ",tes.solid_info.cubic_volume)
```

See test test067_tesselated_volume \<https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test067_tesselated_volume.py\>\`\_ for example.

> 中文：例如，请参阅测试 test067_tessselated_volume \<https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test067_tesselated_volume.py\>\`\_。

<a id="reference-参考-3"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.TesselatedVolume

> 中文：opengate.geometry.volumes.TesselatedVolume

</div>

> 中文：</div>

<a id="repeated-volumes-重复volumes"></a>
## Repeated volumes

**中文：重复volumes**

<a id="description-描述-4"></a>
### Description

**中文：描述**

The first method, described in this section, is controlled via the `translation` and `rotation` parameters. To instruct Geant4 to repeat a volume in multiple locations, it is sufficient to provide a list of translation vectors to the volume parameter `translation`. Gate will make sure that a G4PhysicalVolume is created for each entry. Consequently, the length of the list of translations determines the number of copies. If only a single rotation matrix is provided as volume parameter `rotation`, this will be used for all copies. If each copies requires a separate individual rotation, e.g. when repeating volume around a circle, then the volume parameter `rotation` should receive a list of rotation matrices. Obviously, the number of rotations and translation should match.

> 中文：本节中描述的第一种方法是通过`translation`和`rotation`参数控制的。为了指示Geant4在多个位置重复volume，向volume参数`translation`提供平移向量列表就足够了。 Gate 将确保为每个条目创建G4PhysicalVolume。因此，翻译列表的长度决定了副本的数量。如果仅提供单个旋转矩阵作为volume参数`rotation`，则这将用于所有副本。如果每个副本都需要单独轮换，e.g。 当围绕一个圆重复volume时，volume参数`rotation`应该接收旋转矩阵列表。显然，旋转和平移的次数应该匹配。

Each volume copy corresponds to a G4PhysicalVolume in Geant4 with its own unique name. Gate automatically generates this name. It can be obtained from a given copy index (counting starts at 0) via the method

> 中文：每个 volume 副本都对应于 Geant4 中的 G4PhysicalVolume，并具有自己的唯一名称。 Gate 自动生成此名称。可以通过给定的复制索引（从0开始计数）通过方法获取

`opengate.geometry.volumes.RepeatableVolume.get_repetition_name_from_index`

> 中文：`opengate.geometry.volumes.RepeatableVolume.get_repetition_name_from_index`

. Or vice versa, the copy index can be obtained from the copy name via

> 中文：。反之亦然，可以通过以下方式从副本名称获取副本索引

`opengate.geometry.volumes.RepeatableVolume.get_repetition_index_from_name`

> 中文：`opengate.geometry.volumes.RepeatableVolume.get_repetition_index_from_name`

Gate comes with utility functions to generate translation and rotation parameters for common types of volume repetitions - see below.

> 中文：Gate 附带了实用函数，可以为常见类型的 volume 重复生成平移和旋转参数 - 见下文。

``` python
import opengate as gate
from scipy.spatial.transform import Rotation

cm = gate.g4_units.cm
crystal = sim.add_volume("Box", "crystal")
crystal.size = [1 * cm, 1 * cm, 1 * cm]
crystal.material = "LYSO"
m = Rotation.identity().as_matrix()
crystal.translation = [[1 * cm, 0 * cm, 0],
                       [0.2 * cm, 2 * cm, 0],
                       [-0.2 * cm, 4 * cm, 0]]
print(f"The crystal is repeated in {crystal.number_of_repetitions} locations. ")
print(f"Specified by the following translation vectors: ")
for i, t in enumrate(crystal.translation):
    print(f"Repetition {crystal.get_repetition_name_from_index(i)}: {t}. ")
```

In this example, the volume named `crystal`, with the shape of a box, a size of 1x1x1 cm3, and made of LYSO, is repeated in 3 positions. In this example, only the translation is modified, the rotation is set to the same default identity matrix.

> 中文：在此示例中，名为 `crystal` 的volume 具有盒子形状，尺寸为 1x1x1 cm3，由 LYSO 制成，在 3 个位置重复。在此示例中，仅修改平移，旋转设置为相同的默认单位矩阵。

There are utility functions that help you to generate lists of translations and rotations. For example:

> 中文：有一些实用函数可以帮助您生成平移和旋转列表。例如：

``` python
import opengate as gate
mm = gate.g4_units.mm
crystal = sim.add_volume("Box", "crystal")
translations_grid = gate.geometry.utility.get_grid_repetition(size=[1, 4, 5], spacing=[0, 32.85 * mm, 32.85 * mm])
crystal.translation = translations_grid
# or
detector = sim.add_volume("Box", "detector")
translations_circle, rotations_circle = gate.geometry.utility.get_circular_repetition(number_of_repetitions=18, first_translation=[391.5 * mm, 0, 0], axis=[0, 0, 1])
detector.translation = translations_circle
detector.rotation = rotations_circle
```

To get help about the utility functions, do:

> 中文：要获取有关实用函数的帮助，请执行以下操作：

``` python
import opengate as gate
help(gate.geometry.utility.get_grid_repetition)
help(gate.geometry.utility.get_circular_repetition)
```

You can also have a look at the `philipsvereos.py` and `siemensbiograph.py` examples in the `opengate/contrib/pet/` folder.

> 中文：您还可以查看 `opengate/contrib/pet/` 文件夹中的 `philipsvereos.py` 和 `siemensbiograph.py` 示例。

You are obviously free to generate your own list of translations and rotations to suit your needs and they do not need to be regularly spaced and/or follow any spatial pattern such as a grid or ring. Just remember that Geant4 does not allow volumes to overlap and make sure that repetitions to not geometrically interfere (overlap) with each other.

> 中文：显然，您可以自由生成自己的平移和旋转列表以满足您的需求，并且它们不需要规则间隔和/或遵循任何空间模式，例如网格或环。请记住，Geant4 不允许 volumes 重叠，并确保重复不会在几何上相互干扰（重叠）。

Volume repetitions controlled via the `translation` and `rotation` parameter are a convenient and generic way to construct a “not too large” number of repeated objects. In case of “many” repetitions, the Geant4 tracking engine can become slow. In that case, it is better to use parameterised volumes described in the next section. It is not easy to quantify “not too many” repetitions. Based on our experience, a few hundred is still acceptable, but you might want to check in your case. Note that, if the volume contains sub-volumes (via their `mother` parameter, everything will be repeated, albeit in an optimized and efficient way.

> 中文：通过`translation`和`rotation`参数控制的Volume重复是构造“不太大”数量的重复对象的便捷且通用的方法。在“多次”重复的情况下，Geant4跟踪引擎可能会变慢。在这种情况下，最好使用下一节中描述的参数化volumes。量化“不要太多”的重复并不容易。根据我们的经验，几百仍然可以接受，但您可能需要检查一下您的情况。请注意，如果volume包含子volumes（通过其`mother`参数，所有内容都将被重复，尽管是以优化且有效的方式。

<a id="reference-参考-4"></a>
### Reference

**中文：参考**

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.geometry.volumes.RepeatableVolume.get_repetition_name_from_index

> 中文：opengate.geometry.volumes.RepeatableVolume.get_repetition_name_from_index

</div>

> 中文：</div>

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.geometry.volumes.RepeatableVolume.get_repetition_index_from_name

> 中文：opengate.geometry.volumes.RepeatableVolume.get_repetition_index_from_name

</div>

> 中文：</div>

<a id="repeat-parametrised-volumes-重复参数化volumes"></a>
## Repeat Parametrised Volumes

**中文：重复参数化Volumes**

In some situations, the repeater concept explained in the previous section is not sufficient and can be inefficient when the number of repetitions is large. A specific example is a collimator for SPECT imaging containing a large number of holes. `opengate.geometry.volumes.RepeatParametrisedVolume` is an alternative repeated volume type which suits this use case. See this example:

> 中文：在某些情况下，上一节中解释的中继器概念是不够的，并且当重复次数很大时可能效率低下。一个具体的例子是用于SPECT成像的包含大量孔的准直器。 `opengate.geometry.volumes.RepeatParametrisedVolume` 是适合此用例的替代重复volume 类型。看这个例子：

``` python
import opengate as gate
mm = gate.g4_units.mm
crystal = sim.add_volume("Box", "crystal")
param_vol = sim.add_volume("RepeatParametrised", f"my_param")
param_vol.repeated_volume_name = "crystal"
param_vol.translation = None
param_vol.rotation = None
size = [183, 235, 1]
tr = [2.94449 * mm, 1.7 * mm, 0]
param_vol.linear_repeat = size
param_vol.translation = tr
param_vol.start = [-(x - 1) * y / 2.0 for x, y in zip(size, tr)]
param_vol.offset_nb = 1
param_vol.offset = [0, 0, 0]
```

Note that the RepeatParametrisedVolume is still partly work in progress. The user guide on this will soon be updated and extended.

> 中文：请注意，RepeatParametrisedVolume 的部分工作仍在进行中。有关此的用户指南将很快更新和扩展。

``` python
param = sim.add_volume("RepeatParametrised", f"my_param")
param.repeated_volume_name = "crystal"
param.translation = None
param.rotation = None
size = [183, 235, 1]
tr = [2.94449 * mm, 1.7 * mm, 0]
param.linear_repeat = size
param.translation = tr
param.start = [-(x - 1) * y / 2.0 for x, y in zip(size, tr)]
param.offset_nb = 1
param.offset = [0, 0, 0]
```

<a id="reference-参考-5"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.RepeatParametrisedVolume

> 中文：opengate.geometry.volumes.RepeatParametrisedVolume

</div>

> 中文：</div>

<a id="boolean-volumes-布尔volumes"></a>
## Boolean volumes

**中文：布尔volumes**

<a id="description-描述-5"></a>
### Description

**中文：描述**

Geant4 provides a mechanism to combine volumetric shapes (Solids in Geant4) into new ones via boolean operations, i.e. `union`, `intersection`, and `subtraction`. In GATE, the details of this mechanism are taken care of under the hood and the user can directly combine compatible volumes. For example:

> 中文：Geant4提供了一种通过布尔运算将Volume形状（Geant4中的实体）组合成新形状的机制，i.e。 `union`、`intersection`和`subtraction`。在GATE中，该机制的细节在幕后得到处理，用户可以直接组合兼容的volumes。例如：

``` python
import opengate as gate
from scipy.spatial.transform import Rotation

sim = gate.Simulation()
cm = gate.g4_units.cm
b = gate.geometry.volumes.BoxVolume(name="box")
b.size = [10 * cm, 10 * cm, 10 * cm]
s = gate.geometry.volumes.SphereVolume(name="sph")
s.rmax = 5 * cm
t = gate.geometry.volumes.TubsVolume(name="t")
t.rmin = 0
t.rmax = 2 * cm
t.dz = 15 * cm

combined_b_s = gate.geometry.volumes.unite_volumes(b, s, translation=[0, 1 * cm, 5 * cm])
final_vol = gate.geometry.volumes.subtract_volumes(combined_b_s, t, rotation=Rotation.from_euler("x", 3, degrees=True).as_matrix())

final_vol.translation = [5 * cm, 5 * cm, 5 * cm]
final_vol.mother = "world"
final_vol.material = "G4_WATER"
sim.add_volume(final_vol)
```

The keyword arguments `translation` and `rotation` specify how the second shape is translated and rotated, respectively, with respect to the first shape prior to the boolean operation. The absolute placement in space in the simulation is irrelevant for this. On the other hand, the line `final_vol.translation = [5 * cm, 5 * cm, 5 * cm]` simply refers to the `common parameter <common_parameters>` which specifies the placement of the final volume in space with respect to its mother, in this case the world volume.

> 中文：关键字参数`translation`和`rotation`分别指定在布尔运算之前第二个形状相对于第一个形状如何平移和旋转。 simulation 中空间的绝对位置与此无关。另一方面，第 `final_vol.translation = [5 * cm, 5 * cm, 5 * cm]` 行仅指第 `common parameter <common_parameters>`，它指定了最后的volume相对于其母体（在本例中为世界volume）在空间中的位置。

Only the finally resulting volume `final_vol` is actually added to the simulation while the others are only created as intermediate steps of the contruction.

> 中文：只有最终生成的volume `final_vol` 实际上被添加到simulation 中，而其他的仅作为构造的中间步骤创建。

Note that not all volumes are compatible with boolean operations. For example, image volumes cannot be combined. You will receive an error message when trying to apply booelan operations to incompatible volumes.

> 中文：请注意，并非所有 volumes 都与布尔运算兼容。例如，图像volumes无法组合。当尝试将布尔运算应用于不兼容的volumes时，您将收到一条错误消息。

Boolean operations are a great tool to build complex shapes. The phantoms in `opengate.contrib.phantoms` are good examples. Also have a look at [test016](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test016_bool_volumes.py) . Be aware, however, that the Geant4 user guide warns that very extensive use of boolean operations can slow down particle tracking speed.

> 中文：布尔运算是构建复杂形状的绝佳工具。 `opengate.contrib.phantoms`中的幻影就是很好的例子。另请查看 [test016](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test016_bool_volumes.py)。但请注意，Geant4 用户指南警告说，大量使用布尔运算可能会减慢粒子跟踪速度。

<a id="reference-参考-6"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.geometry.volumes.BooleanVolume

> 中文：opengate.geometry.volumes.BooleanVolume

</div>

> 中文：</div>

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.geometry.volumes.unite_volumes

> 中文：opengate.geometry.volumes.unite_volumes

</div>

> 中文：</div>

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.geometry.volumes.subtract_volumes

> 中文：opengate.geometry.volumes.subtract_volumes

</div>

> 中文：</div>

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.geometry.volumes.intersect_volumes

> 中文：opengate.geometry.volumes.intersect_volumes

</div>

> 中文：</div>


<!-- Source: user_guide_reference_actors.rst -->


<a id="details-actors-详细信息-actors"></a>
# Details: Actors

**中文：详细信息：Actors**

<a id="overview-types-of-actors-概述-actors-的类型"></a>
## Overview: Types of actors

**中文：概述：actors 的类型**

<a id="hits-related-actors-digitizers-与点击相关的actors-数字转换器"></a>
### Hits-related actors (digitizers)

**中文：与点击相关的actors（数字转换器）**

GATE contains a number of actors that work on a per-hit or per-event basis. A hit in Geant4 refers to a single interaction, i.e. with an associated position, potentially deposited energy, etc. Historically, these actors were developed to mimic the digitization chain in nuclear imaging scanners and are therefore called <span class="title-ref">digitizers</span>, but they are actually just actors.

> 中文：GATE包含许多actors，它们在每次点击或每个事件的基础上工作。 Geant4 中的点击指的是单次交互，i.e。具有相关位置、潜在沉积能量等。从历史上看，这些actors是为了模仿核成像扫描仪中的数字化链而开发的，因此被称为<span class="title-ref">digitizers</span>，但它们实际上只是actors。

Digitizers can store rich information about the particle involved in the hit, e.g. the type of particle, the kinetic properties, position, as well as information about the hit itself.

> 中文：数字化仪可以存储有关撞击e.g中涉及的粒子的丰富信息。粒子的类型、动力学特性、位置以及有关撞击本身的信息。

Most digitizers can be enchained so that the output of one digitizer provides the input to the next one. The `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` is usually the first one in such a processing chain. It simply collects every hit that occurs in a certain volume and stores in a ROOT file.

> 中文：大多数数字化仪都可以链接起来，以便一个数字化仪的输出为下一个数字化仪提供输入。 `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` 通常是此类处理链中的第一个。它只是收集某个 volume 中发生的每个命中并将其存储在 ROOT 文件中。

The `~.opengate.actors.digitizers.PhaseSpaceActor` is actually a special case of the `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` that stores only certain hits in a volume, rather than all, e.g. the first hit.

> 中文：`~.opengate.actors.digitizers.PhaseSpaceActor`实际上是`~.opengate.actors.digitizers.DigitizerHitsCollectionActor`的特例，它仅存储volume中的某些命中，而不是全部e.g。第一击。

Most of the other digitizers process data per event, i.e. one entry in the data is related to one primary particle. The ''compression'' from per-hit to per-event data is for example achieved by the `~.opengate.actors.digitizers.DigitizerAdderActor`.

> 中文：大多数其他数字化仪处理每个事件的数据，i.e。数据中的一个条目与一个初级粒子相关。例如，从每次点击到每次事件数据的“压缩”是通过`~.opengate.actors.digitizers.DigitizerAdderActor`实现的。

Most digitizers create a ROOT file as output (except `~.opengate.actors.digitizers.DigitizerProjectionActor`, which outputs an image). The output can be written to disk with `my_digitizer.root_output.write_to_disk = True`.

> 中文：大多数数字化仪都会创建 ROOT 文件作为输出（`~.opengate.actors.digitizers.DigitizerProjectionActor` 除外，它输出图像）。可以使用`my_digitizer.root_output.write_to_disk = True`将输出写入磁盘。

If your simulation contains repeated volumes, you need to decide whether you allow a digitizer to be attached to them or not. You can do that via the parameter `~.opengate.actors.digitizers.DigitizerBase.authorize_repeated_volumes`: Set this to True to work with repeated volumes, such as in PET systems. However, for SPECT heads, you may want to avoid recording hits from both heads in the same file, in which case, set the flag to False.

> 中文：如果您的simulation包含重复的volumes，您需要决定是否允许将数字化仪连接到它们。您可以通过参数`~.opengate.actors.digitizers.DigitizerBase.authorize_repeated_volumes`来做到这一点：将其设置为True以处理重复的volumes，例如在PET系统中。但是，对于 SPECT 磁头，您可能希望避免在同一文件中记录两个磁头的命中，在这种情况下，请将标志设置为 False。

<a id="simulationstatisticsactor-simulationstatisticsactor"></a>
## SimulationStatisticsActor

**中文：SimulationStatisticsActor**

<a id="description-描述-6"></a>
### Description

**中文：描述**

The SimulationStatisticsActor actor is a very basic tool that allows counting the number of runs, events, tracks, and steps that have been created during a simulation. Most simulations should include this actor as it gives valuable information. The <span class="title-ref">stats</span> object contains the <span class="title-ref">counts</span> dictionary that contains all results.

> 中文：SimulationStatisticsActor actor 是一个非常基本的工具，可以计算simulation期间创建的跑步、事件、轨迹和步数。大多数模拟应包含此actor，因为它提供了有价值的信息。 <span class="title-ref">stats</span> 对象包含 <span class="title-ref">counts</span> 字典，该字典包含所有结果。

``` python
# ...
stats = sim.add_actor('SimulationStatisticsActor', 'Stats')
stats.track_types_flag = True
# ...

sim.run()
print(stats)
print(stats.counts)
```

In addition, if the flag <span class="title-ref">track_types_flag</span> is enabled, the actor will save a dictionary structure with all types of particles that have been created during the simulation, which is available as <span class="title-ref">stats.counts.track_types</span>. The start and end time of the whole simulation are available and speeds are estimated (primary per sec, track per sec, and step per sec).

> 中文：此外，如果启用了标志<span class="title-ref">track_types_flag</span>，actor将保存一个字典结构，其中包含在simulation期间创建的所有类型的粒子，该字典结构可作为<span class="title-ref">stats.counts.track_types</span>使用。整个simulation的开始和结束时间是可用的，并且速度是估计的（每秒主要、每秒跟踪和每秒步数）。

<a id="reference-参考-7"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.miscactors.SimulationStatisticsActor

> 中文：opengate.actors.miscactors.SimulationStatisticsActor

</div>

> 中文：</div>

<a id="killactor-killactor"></a>
## KillActor

**中文：KillActor**

<a id="description-描述-7"></a>
### Description

**中文：描述**

The KillActor enables the user to "kill", i.e. to stop this particle tracking, during its first step in a defined volume where this actor is attached. The number of killed particle can be retrieved printing the actor object.

> 中文：KillActor使用户能够“杀死”i.e。停止此粒子跟踪，在定义的volume的第一步中，其中附加了actor。可以通过打印actor对象来检索被杀死的粒子的数量。

``` python
kill_actor = sim.add_actor("KillActor", "KillAct")
kill_actor.attached_to = kill_plane
print(kill_actor)

# Example: Kill only electrons with energy below 10 keV in the volume
F = gate.GateFilterBuilder(sim)
kill_actor.filter = (F.ParticleName == "e-") & (F.KineticEnergy < 10 * keV)
```

Refers to the [test064](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test064_kill_actor_mt.py) for more details.

> 中文：有关更多详细信息，请参阅 [test064](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test064_kill_actor_mt.py)。

<a id="reference-参考-8"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.miscactors.KillActor

> 中文：opengate.actors.miscactors.KillActor

</div>

> 中文：</div>

------------------------------------------------------------------------

> 中文：------------------------------------------------------------------------------------

<a id="doseactor-doseactor"></a>
## DoseActor

**中文：DoseActor**

<a id="description-描述-8"></a>
### Description

**中文：描述**

The DoseActor scores the energy deposition (edep) or absorbed dose map in a given volume. The dose map is a 3D matrix parameterized with: size (number of voxels), spacing (voxel size), and translation (according to the coordinate system of the attached volume) and rotation. By default, the matrix is centered according to the volume center. Note that this virtual scoring grid is independent of a potential geometric grid (e.g. simulation using a voxelized CT image as geometry). The dose map may also have singleton dimensions (dose.size values with 1) reducing its effecctive dimension.

> 中文：DoseActor 对给定volume 中的能量沉积 (edep) 或吸收剂量图进行评分。剂量图是一个 3D 矩阵，参数化为：大小（体素数量）、间距（体素大小）、平移（根据所附volume的坐标系）和旋转。默认情况下，矩阵按照volume中心居中。请注意，此虚拟评分网格独立于潜在的几何网格（e.g.simulation使用体素化CT图像作为几何图形）。剂量图也可能具有单一维度（dose.size值为 1），从而减少其有效维度。

A sample code to score the energy deposition (default) is shown below. Let's assume a geometry of type box with name "waterbox" is already defined and is `[200, 200, 200] * mm` big. The dose actor output would now cover the entire size of the "waterbox" and has the same center.

> 中文：下面显示了对能量沉积进行评分（默认）的示例代码。假设已经定义了名为“waterbox”的盒子类型的几何图形，并且大小为`[200, 200, 200] * mm`。剂量actor输出现在将覆盖“水箱”的整个尺寸并具有相同的中心。

``` python
dose_act_obj = sim.add_actor("DoseActor", "dose_act_obj")
dose_act_obj.output_filename = "test008-edep.mhd"
dose_act_obj.attached_to = "waterbox"
dose_act_obj.size = [100, 100, 100]
mm = gate.g4_units.mm
dose_act_obj.spacing = [2 * mm, 2 * mm, 2 * mm]
```

Adding following lines

> 中文：添加以下行

``` python
dose_act_obj.dose.active = True
dose_act_obj.dose_uncertainty.active = True
dose_act_obj.edep_uncertainty.active = True
```

to the dose actor object will trigger an additional image scoring the dose. The uncertainty tag will additionally provide an uncertainty image for each of the scoring quantities. Set user_output.edep.active False to disable the edep computation and only return the dose.

> 中文：剂量为actor的物体将触发额外的图像对剂量进行评分。不确定性标签还将额外提供每个评分量的不确定性图像。设置 user_output.edep.active False 以禁用 edep 计算并仅返回剂量。

**Setting and Evaluating the Statistical Uncertainty Goal**

> 中文：**设定和评估统计不确定性目标**

This section demonstrates how to monitor and enforce a statistical uncertainty goal during a Monte Carlo simulation, particularly in dose simulations using GATE10. It includes how to define the uncertainty criteria, how often to check it, and how to evaluate the final result based on the deposited energy distribution.

> 中文：本节演示如何在蒙特卡罗simulation期间监控和执行统计不确定性目标，特别是在使用GATE10的剂量模拟中。它包括如何定义不确定性标准、检查频率以及如何根据沉积能量分布评估最终结果。

To ensure simulation efficiency, we may wish to stop early when a target uncertainty (e.g., 5%) is reached in the high-dose (high-edep) region.

> 中文：为了确保simulation效率，我们可能希望在高剂量（高-edep）区域达到目标不确定性（e.g.，5%）时尽早停止。

``` python
# Target statistical uncertainty (e.g., 5%)
unc_goal = 0.05

# Define how "high-dose" voxels are selected:
# first compute the mean edep of the N highest voxels,
# then keep voxels above 70% of that reference value
n_top_voxels = 20
thresh_voxel_edep_for_unc_calc = 0.7

# Planned number of primary particles or events (e.g., 100 MBq)
n_planned = 100 * 1e6  # 100 million particles
```

These parameters are then passed to the dose actor:

> 中文：然后将这些参数传递给剂量actor：

``` python
dose.uncertainty_goal = unc_goal # 0.05
dose.uncertainty_first_check_after_n_events = 0.01 * n_planned # check statistical uncertainty every 1 MBq particles
dose.uncertainty_top_voxels_count = n_top_voxels # 20
dose.uncertainty_voxel_edep_threshold = thresh_voxel_edep_for_unc_calc # 0.7
```

Uncertainty is computed only in high-deposition voxels to focus on the clinically relevant region:

> 中文：仅在高沉积体素中计算不确定性，以关注临床相关区域：

``` python
def calculate_mean_unc(edep_arr, unc_arr, n_top_voxels=20, edep_thresh_rel=0.7):
    # Average the uncertainty values ​​over the high energy deposition areas
    flat = edep_arr.ravel()
    top_n = np.partition(flat, -n_top_voxels)[-n_top_voxels:]
    edep_mean_max = float(top_n.mean())
    mask = edep_arr > edep_mean_max * edep_thresh_rel
    unc_used = unc_arr[mask]
    unc_mean = np.mean(unc_used)

    return unc_mean
```

The parameter `uncertainty_top_voxels_count` must be greater than 0 and no larger than the number of voxels in the scoring image.

> 中文：参数`uncertainty_top_voxels_count`必须大于0且不大于评分图像中的体素数量。

At the end of the simulation, the actual mean uncertainty and the number of events used are reported:

> 中文：在simulation的末尾，报告了实际平均不确定性和使用的事件数量：

``` python
# test that final mean uncertainty satisfies the goal uncertainty
edep_arr = np.asarray(dose.edep.image)
unc_array = np.asarray(dose.edep_uncertainty.image)
unc_mean = calculate_mean_unc(edep_arr, unc_array, edep_thresh_rel=thresh_voxel_edep_for_unc_calc)
n_effective = stats.counts.events

print(f"{unc_goal = }")
print(f"{unc_mean = }")
print(f"{n_planned = }")
print(f"{n_effective = }")
if n_effective < n_planned: print("Simulation ended early.")
```

This can help determine if the simulation converged early due to meeting the uncertainty goal.

> 中文：这可以帮助确定simulation是否由于满足不确定性目标而提前收敛。

Like any image, the output dose map will have an origin, spacing and orientation. By default, it will consider the coordinate system of the volume it is attached to, so at the center of the image volume. The user can manually change the output origin using the option <span class="title-ref">output_origin</span> of the DoseActor. Alternatively, if the option <span class="title-ref">img_coord_system</span> is set to <span class="title-ref">True</span>, the final output origin will be automatically computed from the image the DoseActor is attached to. This option calls the function <span class="title-ref">get_origin_wrt_images_g4_position</span> to compute the origin.

> 中文：与任何图像一样，输出剂量图将具有原点、间距和方向。默认情况下，它将考虑其所附加的volume的坐标系，因此位于图像volume的中心。用户可以使用DoseActor的选项<span class="title-ref">output_origin</span>手动更改输出原点。或者，如果选项<span class="title-ref">img_coord_system</span>设置为<span class="title-ref">True</span>，最终输出原点将根据DoseActor所附加的图像自动计算。该选项调用函数<span class="title-ref">get_origin_wrt_images_g4_position</span>来计算原点。

![image](../figures/image_coord_system.png)

Several tests depict the usage of DoseActor: test008, test009, test021, test035, etc. The following would translate and rotate the scored image:

> 中文：几个测试描述了 DoseActor 的用法：test008、test009、test021、test035 等。以下代码将平移和旋转评分图像：

``` python
from scipy.spatial.transform import Rotation
mm = gate.g4_units.mm
dose_act_obj.translation = [2 * mm, 3 * mm, -2 * mm]
dose_act_obj.rotation = Rotation.from_euler("y", 90, degrees=True).as_matrix()
```

In this example a uniform scoring object was created for simplicity. To test trans- and rotations, non-uniform sized and spaced voxelized image are highly encouraged.

> 中文：在此示例中，为了简单起见，创建了统一的评分对象。为了测试横向和旋转，强烈建议使用大小和间隔不均匀的体素化图像。

The DoseActor has the following output:

> 中文：DoseActor 具有以下输出：

- `~.opengate.actors.doseactors.DoseActor.edep`
- `~.opengate.actors.doseactors.DoseActor.edep_uncertainty`
- `~.opengate.actors.doseactors.DoseActor.dose`
- `~.opengate.actors.doseactors.DoseActor.dose_uncertainty`
- `~.opengate.actors.doseactors.DoseActor.counts`
- `~.opengate.actors.doseactors.DoseActor.density`

中文：
- `~.opengate.actors.doseactors.DoseActor.edep`
- `~.opengate.actors.doseactors.DoseActor.edep_uncertainty`
- `~.opengate.actors.doseactors.DoseActor.dose`
- `~.opengate.actors.doseactors.DoseActor.dose_uncertainty`
- `~.opengate.actors.doseactors.DoseActor.counts`
- `~.opengate.actors.doseactors.DoseActor.density`

Note: to report dose and uncertainty in radiation therapy, please refer to TG-268 report : <https://aapm.onlinelibrary.wiley.com/doi/10.1002/mp.12702>

> 中文：注：要报告放射治疗的剂量和不确定性，请参阅TG-268报告：<https://aapm.onlinelibrary.wiley.com/doi/10.1002/mp.12702>

<a id="reference-参考-9"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.doseactors.DoseActor

> 中文：opengate.actors.doseactors.DoseActor

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.DoseActor.edep

> 中文：opengate.actors.doseactors.DoseActor.edep

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.DoseActor.edep_uncertainty

> 中文：opengate.actors.doseactors.DoseActor.edep_uncertainty

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.DoseActor.dose

> 中文：opengate.actors.doseactors.DoseActor.dose

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.DoseActor.dose_uncertainty

> 中文：opengate.actors.doseactors.DoseActor.dose_uncertainty

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.DoseActor.counts

> 中文：opengate.actors.doseactors.DoseActor.counts

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.DoseActor.density

> 中文：opengate.actors.doseactors.DoseActor.density

</div>

> 中文：</div>

<a id="letactor-letactor"></a>
## LETActor

**中文：LETActor**

<a id="description-描述-9"></a>
### Description

**中文：描述**

The LET Actor scores the fluence- (also referred to as track-) or dose averaged LET within a volume using a voxelizing parametrization identical to the Dose Actor. Hence, see the Dose Actor documentation for spatial commands like image resolution, origin etc. - the same commands apply for the LET Actor.

> 中文：LETActor使用与剂量Actor相同的体素化参数化对volume内的平均通量-（也称为轨迹-）或剂量LET进行评分。因此，请参阅 Dose Actor 文档了解图像分辨率、原点等空间命令 - 相同的命令适用于 LET Actor。

> [!NOTE]
> In most use cases of LET in literature, only a subset of particles is considered for the calculation of averaged LET, e.g. in proton radiotherapy, where often only protons are considered. Therefore, the LET actor often goes along with a particle filter. See [test050](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test050_let_actor_letd_mt.py) as an example.

> [!NOTE]
> 在文献中LET的大多数用例中，仅考虑粒子子集来计算平均LET、e.g。在质子放射治疗中，通常只考虑质子。因此，LET actor 通常与粒子 filter 一起出现。请参阅 [test050](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test050_let_actor_letd_mt.py) 作为示例。

> [!NOTE]
> Refer to test050 for a current example.

> [!NOTE]
> 有关当前示例，请参阅 test050。

<a id="reference-参考-10"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.doseactors.LETActor

> 中文：opengate.actors.doseactors.LETActor

</div>

> 中文：</div>

<a id="reactor-reactor"></a>
## REActor

**中文：REActor**

<a id="description-描述-10"></a>
### Description

**中文：描述**

The REActor scores the dose-averaged relative effectiveness (RE) map within a given volume, according to [Herrmann et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21626919/). Spatial options are identical to those of `~.opengate.actors.doseactors.DoseActor`.

> 中文：根据 [Herrmann et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21626919/)，REActor 对给定 volume 内的剂量平均相对有效性 (RE) 图进行评分。空间选项与`~.opengate.actors.doseactors.DoseActor`的相同。

> [!NOTE]
> Refer to [test087_beam_quality_actor_re](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test087_beam_quality_actor_re.py) for a current example.

> [!NOTE]
> 有关当前示例，请参阅 [test087_beam_quality_actor_re](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test087_beam_quality_actor_re.py)。

The actor reads a lookup table of RE values as a function of particle and kinetic energy, by <span class="title-ref">lookup_table_path</span>. The kinetic energy can be in the unit of either MeV/u or MeV, while remaining consistent with <span class="title-ref">energy_per_nucleon</span> option.

> 中文：actor读取RE值的查找表作为粒子和动能的函数，通过<span class="title-ref">lookup_table_path</span>。动能的单位可以是MeV/u 或MeV，同时与<span class="title-ref">energy_per_nucleon</span>选项保持一致。

> [!NOTE]
> Particle species with atomic number from 1 to 10 are supported.

> [!NOTE]
> 支持原子序数为 1 到 10 的粒子种类。

The actor has the following outputs:

> 中文：actor 具有以下输出：

- `~.opengate.actors.doseactors.REActor.RE_mix`

中文：
- `~.opengate.actors.doseactors.REActor.RE_mix`

<a id="reference-参考-11"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.doseactors.REActor

> 中文：opengate.actors.doseactors.REActor

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.REActor.RE_mix

> 中文：opengate.actors.doseactors.REActor.RE_mix

</div>

> 中文：</div>

<a id="rbeactor-rbeactor"></a>
## RBEActor

**中文：RBEActor**

<a id="description-描述-11"></a>
### Description

**中文：描述**

The RBEActor scores the relative biological effectiveness (RBE) map within a given volume. Spatial options are identical to those of `~.opengate.actors.doseactors.DoseActor`. The available values for the <span class="title-ref">model</span> option are: <span class="title-ref">mMKM</span>, <span class="title-ref">LEM1lda</span>.

> 中文：RBEActor 对给定volume内的相对生物有效性（RBE）图进行评分。空间选项与`~.opengate.actors.doseactors.DoseActor`的相同。 <span class="title-ref">model</span> 选项的可用值为：<span class="title-ref">mMKM</span>、<span class="title-ref">LEM1lda</span>。

- **mMKM**: The implementation of modified microdosimetric kinetic model (mMKM) was based on [Inaniwa et al., 2010](https://doi.org/10.1088/0031-9155/55/22/008). The actor reads a lookup table of saturation-corrected dose-averaged specific energy (z\*\_1D) values by <span class="title-ref">lookup_table_path</span>.
- **LEM1lda**: The implementation of local effect model I with low dose approximation (LEM1lda) was based on [Krämer and Scholz, 2006](https://doi.org/10.1088/0031-9155/51/8/001). The actor reads a lookup table of initial slope (alpha_z) values by <span class="title-ref">lookup_table_path</span>.

中文：
- **mMKM**：改进的微剂量动力学模型 (mMKM) 的实施基于 [Inaniwa et al., 2010](https://doi.org/10.1088/0031-9155/55/22/008)。 actor读取<span class="title-ref">lookup_table_path</span>的饱和校正剂量平均比能(z\*\_1D)值的查找表。
- **LEM1lda**：低剂量近似的局部效应模型 I (LEM1lda) 的实施基于 [Krämer 和 Scholz, 2006](https://doi.org/10.1088/0031-9155/51/8/001)。 actor按<span class="title-ref">lookup_table_path</span>读取初始斜率(alpha_z)值的查找表。

The format requirement of the lookup table is identical to that in `~.opengate.actors.doseactors.REActor`. By default, the actor uses the radiosensitivity parameters of aerobic <span class="title-ref">HSG</span> cells. In order to calculate RBE using the radiosentivity parameters of <span class="title-ref">Chordoma</span>, the user should specify by the <span class="title-ref">cell_type</span> option.

> 中文：查找表的格式要求与`~.opengate.actors.doseactors.REActor`中的相同。默认情况下，actor 使用需氧<span class="title-ref">HSG</span> 细胞的放射敏感性参数。为了使用<span class="title-ref">Chordoma</span>的辐射敏感度参数计算RBE，用户应通过<span class="title-ref">cell_type</span>选项指定。

| Available cell types | alpha_ref | beta_ref |
|----------------------|-----------|----------|
| HSG                  | 0.764     | 0.0615   |
| Chordoma             | 0.1       | 0.05     |

中文：
| 可用的细胞类型 | alpha_ref | beta_ref |
|----------------------|-----------|----------|
| HSG | 0.764 | 0.0615 |
| 脊索瘤 | 0.1 | 0.05 |

The actor has the following outputs:

> 中文：actor 具有以下输出：

- `~.opengate.actors.doseactors.RBEActor.rbe` (if <span class="title-ref">write_RBE_dose_image</span> is set to <span class="title-ref">True</span>, which is the default setting)
- `~.opengate.actors.doseactors.RBEActor.rbe_dose` (if <span class="title-ref">write_RBE_dose_image</span> is set to <span class="title-ref">True</span>, which is the default setting)
- `~.opengate.actors.doseactors.RBEActor.alpha_mix`
- `~.opengate.actors.doseactors.RBEActor.beta_mix` (if <span class="title-ref">model</span> is set to <span class="title-ref">LEM1lda</span>)

中文：
- `~.opengate.actors.doseactors.RBEActor.rbe`（如果<span class="title-ref">write_RBE_dose_image</span>设置为<span class="title-ref">True</span>，这是默认设置）
- `~.opengate.actors.doseactors.RBEActor.rbe_dose`（如果<span class="title-ref">write_RBE_dose_image</span>设置为<span class="title-ref">True</span>，这是默认设置）
- `~.opengate.actors.doseactors.RBEActor.alpha_mix`
- `~.opengate.actors.doseactors.RBEActor.beta_mix`（如果<span class="title-ref">model</span>设置为<span class="title-ref">LEM1lda</span>）

The user can refer to [test087_beam_quality_actor_rbe_mMKM](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test087_beam_quality_actor_rbe_mMKM_mt.py) for an example. The test case simulates the central RBE profile (shown in the following figure) and alpha_mix profile of a quasi-monoenergetic carbon ion beam in water, using the <span class="title-ref">mMKM</span> model and z\*\_1D lookup table generated with SURVIVAL ([Manganaro et al., 2018](https://doi.org/10.1088/1361-6560/aab697)). The "reference" RBE profile was simulated using the same configurations, but better statistics (1e5 primaries). The "filter" `~.opengate.actors.doseactors.DoseActor.edep` profile is shown in arbituary unit to indicate the Bragg peak position, up to which the evaluation is conducted.

> 中文：用户可以参考[test087_beam_quality_actor_rbe_mMKM](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test087_beam_quality_actor_rbe_mMKM_mt.py)作为示例。该测试用例使用<span class="title-ref">mMKM</span>模型和由SURVIVAL生成的z\*\_1D查找表模拟水中准单能碳离子束的中心RBE轮廓（如下图所示）和alpha_mix轮廓（[Manganaro et al., 2018](https://doi.org/10.1088/1361-6560/aab697)）。 “参考”RBE 配置文件使用相同的配置进行模拟，但统计数据更好（1e5 初选）。 “filter”`~.opengate.actors.doseactors.DoseActor.edep`轮廓以任意单位显示，以指示布拉格峰值位置，直到该位置进行评估。

![image](../figures/test087-RBE_rbe_test.png)

> [!NOTE]
> This test case serves as a reference and does not prescribe specific choices or computations of lookup tables. A publication on the validation of `~.opengate.actors.doseactors.RBEActor` is planned.

> [!NOTE]
> 该测试用例仅供参考，并不规定查找表的具体选择或计算。计划发布有关 `~.opengate.actors.doseactors.RBEActor` 验证的出版物。

<a id="reference-参考-12"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.doseactors.RBEActor

> 中文：opengate.actors.doseactors.RBEActor

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.RBEActor.rbe

> 中文：opengate.actors.doseactors.RBEActor.rbe

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.RBEActor.rbe_dose

> 中文：opengate.actors.doseactors.RBEActor.rbe_dose

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.RBEActor.alpha_mix

> 中文：opengate.actors.doseactors.RBEActor.alpha_mix

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.doseactors.RBEActor.beta_mix

> 中文：opengate.actors.doseactors.RBEActor.beta_mix

</div>

> 中文：</div>

<a id="fluenceactor-fluenceactor"></a>
## FluenceActor

**中文：FluenceActor**

<a id="description-描述-12"></a>
### Description

**中文：描述**

This actor scores the particle fluence on a voxel grid, essentially by counting the number of particles passing through each voxel. When a particle enters a voxel, it records either the counts or the kinetic energy of the incoming particle. If a particle is created within a voxel of the geometry to which the Fluence Actor is attached, this particle is not counted as part of the incoming flux for that voxel. A basic example of its usage is provided below:

> 中文：该actor对体素网格上的粒子注量进行评分，主要是通过计算穿过每个体素的粒子数量。当粒子进入体素时，它会记录进入粒子的计数或动能。如果在 Fluence Actor 所附着的几何体的体素内创建粒子，则该粒子不会被计为该体素的传入通量的一部分。下面提供了其用法的基本示例：

``` python
fluence_actor = sim.add_actor("FluenceActor", "fluence_actor")
fluence_actor.counts_uncertainty.active = True
fluence_actor.counts_squared.active = True
fluence_actor.energy.active = True
fluence_actor.energy_uncertainty.active = True
fluence_actor.energy_squared.active = True
fluence_actor.output_filename = "test099.mhd"
fluence_actor.attached_to = fluence_plane
fluence_actor.size = [10, 10, 1]
ts = [10 * cm, 10 * cm, 1 * nm]
fluence_actor.spacing = [x / y for x, y in zip(ts, fluence_actor.size)]
fluence_actor.hit_type = "random"
```

In addition, it is possible to generate separate fluence maps resolving the particle's tracking state and underlying physics processes (<span class="title-ref">primaries</span>, <span class="title-ref">secondaries</span>, <span class="title-ref">compton</span>, and <span class="title-ref">rayleigh</span>). These maps are created as follows: particles originating directly from the source without interacting are recorded as <span class="title-ref">primaries</span>, while all others are recorded as <span class="title-ref">secondaries</span>. Furthermore, if the incoming particle is a gamma photon and its last interaction was either Compton or Rayleigh scattering, the counts (and optionally the photon energy) are also recorded in the corresponding scattering-process maps. At present, pair production is not yet included as a recordable process. This actor is also compatible with the FreeFlightAngularAcceptance variance reduction technique. To enable the recording of these additional maps, simply set the following boolean to True:

> 中文：此外，还可以生成单独的注量图来解析粒子的跟踪状态和底层物理过程（<span class="title-ref">primaries</span>、<span class="title-ref">secondaries</span>、<span class="title-ref">compton</span>和<span class="title-ref">rayleigh</span>）。这些贴图的创建方式如下：直接源自source且没有相互作用的粒子被记录为<span class="title-ref">primaries</span>，而所有其他粒子被记录为<span class="title-ref">secondaries</span>。此外，如果传入粒子是伽马光子，并且其最后的相互作用是康普顿散射或瑞利散射，则计数（以及可选的光子能量）也会记录在相应的散射过程图中。目前，配对生产尚未纳入可记录流程。该actor也与FreeFlightAngularAcceptance方差减少技术兼容。要启用这些附加地图的记录，只需将以下布尔值设置为 True：

``` python
fluence_actor.score_by_process = True
```

The activation of the squared counts (and energies) and their associated uncertainty maps is handled automatically, according to the global settings defined by the user for counts and energy scoring.

> 中文：根据用户为计数和能量评分定义的全局设置，自动处理平方计数（和能量）及其相关不确定性图的激活。

<a id="reference-参考-13"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.doseactors.FluenceActor

> 中文：opengate.actors.doseactors.FluenceActor

</div>

> 中文：</div>

<a id="depositedchargeactor-depositedchargeactor"></a>
## DepositedChargeActor

**中文：DepositedChargeActor**

<a id="description-描述-13"></a>
### Description

**中文：描述**

The DepositedChargeActor accumulates the net electric charge deposited in a volume during a simulation. The result is expressed in elementary-charge units (Geant4's `eplus`).

> 中文：DepositedChargeActor累积simulation期间沉积在volume中的净电荷。结果以基本电荷单位（Geant4的`eplus`）表示。

Charge is counted at track endpoints: when a charged track is *born* inside the attached volume, its charge is subtracted from the running total; when a charged track *dies* inside the volume, its charge is added. This counting method is robust with respect to nested geometries and to particles whose tracks end mid-volume from range cuts or in-flight interactions. Each contribution is weighted by the track weight, so totals remain correct under biasing or weighted sources.

> 中文：费用在赛道端点进行计数：当带电赛道在附加的volume内“诞生”时，其费用将从运行总数中减去；当带电轨道在volume内“死亡”时，其电荷会被添加。这种计数方法对于嵌套几何形状以及由于范围切割或飞行中交互而轨迹在volume中段结束的粒子而言是稳健的。每个贡献均按轨道权重进行加权，因此在偏置或加权sources下总数仍然正确。

Two quantities are accumulated in parallel:

> 中文：两个量并行累加：

> - `deposited_nominal_charge`: uses the PDG charge from `G4ParticleDefinition::GetPDGCharge`.
> - `deposited_dynamic_charge`: uses the effective charge from `G4DynamicParticle::GetCharge`, which accounts for the ionisation state of heavy ions.

> - `deposited_nominal_charge`：使用来自`G4ParticleDefinition::GetPDGCharge`的PDG费用。
> - `deposited_dynamic_charge`：使用`G4DynamicParticle::GetCharge`的有效电荷，它解释了重离子的电离态。

For leptons and ordinary protons the two are identical. They diverge only when a track's effective charge differs from its nominal charge, e.g. for partially-stripped ions.

> 中文：对于轻子和普通质子来说，两者是相同的。仅当轨道的有效电荷与其名义电荷e.g不同时，它们才会出现分歧。对于部分剥离的离子。

``` python
target = sim.add_volume("Box", "target")
target.size = [5 * cm, 5 * cm, 5 * cm]
target.material = "G4_WATER"

charge = sim.add_actor("DepositedChargeActor", "charge")
charge.attached_to = target.name

sim.run()
print(charge)
print(f"nominal: {charge.deposited_nominal_charge} e")
print(f"dynamic: {charge.deposited_dynamic_charge} e")
```

Refer to the test files [test099_deposited_charge_actor\*.py](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/actors) for examples covering stopping electrons, stopping positrons, neutral beams, traversal geometries, nested volumes, and multithreaded simulations.

> 中文：请参阅测试文件 [test099_deposited_charge_actor\*.py](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/actors)，了解有关停止电子、停止正电子、中性束、遍历几何结构、嵌套volumes和多线程模拟的示例。

> [!NOTE]
> Nested geometries are treated as a partition of space: the charge scored in a mother volume does **not** include the contribution from its daughters. To score the daughter region, attach a second `DepositedChargeActor` to the daughter, so that the totals from both actors add up to the charge deposited in the mother's full geometric extent.

> [!NOTE]
> 嵌套几何图形被视为空间的划分：母亲volume中得分的电荷**不**包括其女儿的贡献。要对子区域进行评分，请将第二个 `DepositedChargeActor` 附加到子区域，以便两个 actors 的总和加起来等于沉积在母区域的完整几何范围内的电荷。

> [!NOTE]
> For repeated volume placements, the actor will score the total charge deposited across all instances of the volume.

> [!NOTE]
> 对于重复的 volume 放置，actor 将计算 volume 的所有实例中存入的总费用。

<a id="reference-参考-14"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.miscactors.DepositedChargeActor

> 中文：opengate.actors.miscactors.DepositedChargeActor

</div>

> 中文：</div>

<a id="tledoseactor-tledoseactor"></a>
## TLEDoseActor

**中文：TLEDoseActor**

<a id="description-描述-14"></a>
### Description

**中文：描述**

This is a variant of the normal `~.opengate.actors.doseactors.DoseActor` which scores dose due to low-energy gammas through a Track Length Estimator (TLE) formulation. Most options and outputs are identical to those of the `~.opengate.actors.doseactors.DoseActor`.

> 中文：这是正常`~.opengate.actors.doseactors.DoseActor`的变体，它通过轨道长度估计器（TLE）公式对低能伽玛剂量进行评分。大多数选项和输出与`~.opengate.actors.doseactors.DoseActor`的相同。

It is based on the work of [Baldacci et al., 2014](https://doi.org/10.1016/j.zemedi.2014.04.001). It is designed to model a photon population instead of treating each photon as an isolated stochastic energy-deposition event. This enables efficient and accurate dose calculation by allowing a single photon track to contribute dose continuously along its path.

> 中文：它基于 [Baldacci et al., 2014](https://doi.org/10.1016/j.zemedi.2014.04.001) 的工作。它旨在对光子群体进行建模，而不是将每个光子视为孤立的随机能量沉积事件。通过允许单个光子轨道沿其路径连续贡献剂量，可以实现高效、准确的剂量计算。

**How It Works** During a step, where a typical photon would interact and deposit its energy stochastically, a TLE photon deposits dose based on the material's mass energy-absorption coefficient (`mu_en`) and the step length. This implies a local dose deposition at the voxel scale, even though secondary electrons are emitted. The actor does not replace Geant4 tracking; it changes how dose is scored for tracks that enter the TLE mode.

> 中文：**工作原理** 在一个步骤中，典型的光子会随机相互作用并沉积其能量，TLE 光子根据材料的质量能量吸收系数 (`mu_en`) 和步长沉积剂量。这意味着即使发射二次电子，也会在体素尺度上发生局部剂量沉积。 actor 不会取代 Geant4 跟踪；它改变了进入TLE模式的曲目的剂量评分方式。

Since the database does not take into account the radiative part during the TLE energy-deposition calculation, this method is applied to all photons, whether originating from the primary source or from secondary radiative processes. This approach offers a computationally efficient alternative to traditional dose calculation methods.

> 中文：由于数据库在TLE能量沉积计算期间不考虑辐射部分，因此该方法适用于所有光子，无论是源自初级source还是次级辐射过程。这种方法为传统剂量计算方法提供了一种计算高效的替代方案。

**Energy Threshold Option** A key feature of the TLE actor is the ability to activate or deactivate the TLE mechanism according to user-defined criteria:

> 中文：**能量阈值选项** TLE actor 的一个关键功能是能够根据用户定义的标准激活或停用 TLE 机制：

- no threshold
- photon energy threshold
- maximum-range threshold
- average-range threshold

中文：
- 无门槛
- 光子能量阈值
- 最大范围阈值
- 平均范围阈值

This provides flexibility in simulations, allowing users to tailor the behavior of the TLE actor to the energy ranges and materials of interest.

> 中文：这提供了模拟的灵活性，允许用户根据感兴趣的能量范围和材料定制TLEactor的行为。

Here is a classical way to use the TLEDoseActor:

> 中文：这是使用 TLEDoseActor 的经典方法：

``` python
tle_dose_actor = sim.add_actor("TLEDoseActor", "tle_dose_actor")
tle_dose_actor.output_filename = "my_output.mhd"
tle_dose_actor.attached_to = irradiated_volume.name
tle_dose_actor.dose.active = True
tle_dose_actor.dose_uncertainty.active = True
tle_dose_actor.size = [200, 200, 200]
tle_dose_actor.spacing = [x / y for x, y in zip(irradiated_volume.size, tle_dose_actor.size)]
tle_dose_actor.tle_threshold_type = "max range"
tle_dose_actor.tle_threshold = 10 * mm
tle_dose_actor.database = "EPDL"
```

Refer to the `test081_tle_*` tests in `opengate/tests/src/actors` for more details.

> 中文：有关更多详细信息，请参阅`opengate/tests/src/actors`中的`test081_tle_*`测试。

<a id="reference-参考-15"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.doseactors.TLEDoseActor

> 中文：opengate.actors.doseactors.TLEDoseActor

</div>

> 中文：</div>

<a id="voxeldepositactor-voxeldepositactor"></a>
## VoxelDepositActor

**中文：VoxelDepositActor**

This is a common base class used by the actors that scored quantities deposited on voxel grid like the `~.opengate.actors.doseactors.DoseActor`, `~.opengate.actors.doseactors.LETActor`, `~.opengate.actors.doseactors.FluenceActor`, `~.opengate.actors.doseactors.TLEDoseActor`.

> 中文：这是actors使用的通用基类，它对沉积在体素网格上的数量进行评分，如`~.opengate.actors.doseactors.DoseActor`、`~.opengate.actors.doseactors.LETActor`、`~.opengate.actors.doseactors.FluenceActor`、`~.opengate.actors.doseactors.TLEDoseActor`。

> [!IMPORTANT]
> You cannot use this actor directly in your simulation.

> [!IMPORTANT]
> 您不能直接在您的 simulation 中使用此 actor。

<a id="phasespaceactor-phasespaceactor"></a>
## PhaseSpaceActor

**中文：PhaseSpaceActor**

<a id="description-描述-15"></a>
### Description

**中文：描述**

A PhaseSpaceActor stores any set of particles reaching a given volume during the simulation. The list of attributes that are kept for each stored particle can be specified by the user.

> 中文：PhaseSpaceActor存储在simulation期间到达给定volume的任何粒子组。用户可以指定为每个存储的粒子保留的属性列表。

``` python
phsp = sim.add_actor("PhaseSpaceActor", "PhaseSpace")
phsp.attached_to = plane.name
phsp.attributes = [
    "KineticEnergy",
    "Weight",
    "PostPosition",
    "PrePosition",
    "ParticleName",
    "PreDirection",
    "PostDirection",
    "TimeFromBeginOfEvent",
    "GlobalTime",
    "LocalTime",
    "EventPosition",
]
phsp.output_filename = "test019_hits.root"
# Create a filter for gammas only
F = gate.GateFilterBuilder(sim)
phsp.filter = F.ParticleName == "gamma"
```

In this example, the PhaseSpaceActor will store all particles reaching the given plane. For each particle, some information will be stored, as shown in the attributes array: energy, position, name, time, etc. The list of available attribute names can be found in the file: [GateDigiAttributeList.cpp](https://github.com/OpenGATE/opengate/blob/master/core/opengate_core/opengate_lib/digitizer/GateDigiAttributeList.cpp).

> 中文：在此示例中，PhaseSpaceActor 将存储到达给定平面的所有粒子。对于每个粒子，将存储一些信息，如属性数组中所示：能量、位置、名称、时间等。可用属性名称的列表可以在文件中找到：[GateDigiAttributeList.cpp](https://github.com/OpenGATE/opengate/blob/master/core/opengate_core/opengate_lib/digitizer/GateDigiAttributeList.cpp)。

The output is a ROOT file that contains a tree. It can be analyzed, for example, with <span class="title-ref">uproot</span>.

> 中文：输出是包含树的ROOT文件。例如，可以使用 <span class="title-ref">uproot</span> 对其进行分析。

By default, the PhaseSpaceActor stores information about particles entering the volume. This behavior can be modified by the following options:

> 中文：默认情况下，PhaseSpaceActor 存储有关进入volume 的粒子的信息。可以通过以下选项修改此行为：

``` python
phsp.steps_to_store = "entering"  # this is the default
phsp.steps_to_store = "entering exiting first"  # other options (combined)
phsp.steps_to_store = "all"   # all steps (including secondary particles)
```

If `steps_to_store` includes `"exiting"` and `attached_to` contains multiple volumes, the actor resolves the exit condition independently for each attached physical volume. This allows repeated volumes and attached volumes with different mothers to be handled consistently.

> 中文：如果`steps_to_store`包含`"exiting"`且`attached_to`包含多个volumes，则actor独立地解决每个附加物理volume的退出条件。这样可以对不同母亲重复的volumes和附加的volumes进行一致的处理。

The option “first” stores the particle information when it enters the volume to which the actor is attached for the first time. The variables to be used are the PrePosition, PreDirection, etc.

> 中文：“first”选项存储第一次进入volume（actor所附着的volume）时的粒子信息。要使用的变量是PrePosition、PreDirection等。

The option “entering” stores the particle information whenever it is at the boundary between the surrounding environment (world, another volume) and the volume to which the actor is attached. The variables to be used are the PrePosition, PreDirection, etc. For example: if a particle enters the volume only once, its information is stored only once; the option entering is equal to the option first. If a particle passes through a volume, performs n scattering outside of it, and re-enters the volume, its entry information will be stored n times. If a particle interacts with the volume interfaces without exiting the volume (e.g., the reflection of optical photons), the actor will store all instances when the particle is at the boundary (all reflections are stored).

> 中文：每当粒子位于周围环境（世界，另一个volume）和actor所附着的volume之间的边界时，“进入”选项就会存储粒子信息。使用的变量为PrePosition、PreDirection等。例如：如果粒子仅进入volume一次，则其信息仅存储一次；输入的选项等于先输入的选项。如果一个粒子穿过volume，在其外部进行n次散射，并重新进入volume，则其进入信息将被存储n次。如果粒子与volume界面相互作用而没有退出volume（e.g.，光学光子的反射），则actor将存储粒子位于边界处时的所有实例（所有反射都被存储）。

The option “exiting” stores the particle information whenever, starting from within the volume, it is at the boundary between the volume to which the actor is attached and the surrounding environment (world, another volume). The variables to be used are the PostPosition, PostDirection, etc.

> 中文：选项“退出”存储粒子信息，无论何时，从volume内开始，位于actor所附着的volume与周围环境（世界，另一个volume）之间的边界。要使用的变量是PostPosition、PostDirection等。

The option “all” stores the particle information for every step in the volume, including secondary particles generated in the volume. If you want to track all steps for both primary and secondary particles, use this option.

> 中文：选项“all”存储volume中每一步的粒子信息，包括volume中生成的次级粒子。如果您想要跟踪初级粒子和次级粒子的所有步骤，请使用此选项。

When using local coordinates such as `PrePositionLocal` or `PostPositionLocal` with multiple `attached_to` volumes, each stored position is expressed in the local frame of the volume touched by that step. To interpret these entries afterwards, it is useful to also store a volume-identifying attribute such as `PreStepUniqueVolumeID` or `PostStepUniqueVolumeID`. For simpler cases, `TrackVolumeName` together with `PreStepVolumeCopyNo` or `PostStepVolumeCopyNo` can also help distinguish the contributing volumes. If uniquely meaningful local coordinates are important for the analysis, it is often simpler to attach one `PhaseSpaceActor` per volume rather than combining several `attached_to` volumes in the same actor.

> 中文：当将诸如`PrePositionLocal`或`PostPositionLocal`之类的局部坐标与多个`attached_to`volumes一起使用时，每个存储的位置都在该步骤所触及的volume的局部框架中表示。为了随后解释这些条目，还可以存储volume标识属性，例如`PreStepUniqueVolumeID`或`PostStepUniqueVolumeID`。对于更简单的情况，`TrackVolumeName` 与`PreStepVolumeCopyNo` 或`PostStepVolumeCopyNo` 一起也可以帮助区分贡献的volumes。如果唯一有意义的局部坐标对于分析很重要，则每 volume 附加一个 `PhaseSpaceActor` 通常比在同一个 actor 中组合多个 `attached_to` volumes 更简单。

<a id="reference-参考-16"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.PhaseSpaceActor

> 中文：opengate.actors.digitizers.PhaseSpaceActor

</div>

> 中文：</div>

<a id="digitizerhitscollectionactor-digitizerhitscollectionactor"></a>
## DigitizerHitsCollectionActor

**中文：DigitizerHitsCollectionActor**

The `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` collects hits occurring in a given volume (or its daughter volumes). Every time a step occurs in the volume, a list of attributes is recorded. The list of attributes is defined by the user:

> 中文：`~.opengate.actors.digitizers.DigitizerHitsCollectionActor` 收集发生在给定volume（或其子volumes）中的点击。每次volume中发生一个步骤时，都会记录一个属性列表。属性列表由用户定义：

``` python
hc = sim.add_actor('DigitizerHitsCollectionActor', 'Hits')
hc.attached_to = ['crystal1', 'crystal2']
hc.output_filename = 'test_hits.root'
hc.attributes = ['TotalEnergyDeposit', 'KineticEnergy', 'PostPosition',
                 'CreatorProcess', 'GlobalTime', 'VolumeName', 'RunID', 'ThreadID', 'TrackID']
```

In this example, the actor is attached to (attached_to option) several volumes (crystal1 and crystal2 ) but most of the time, one single volume is sufficient. This volume is important: every time an interaction (a step) is occurring in this volume, a hit will be created. The list of attributes is defined with the given array of attribute names. The names of the attributes are as close as possible to the Geant4 terminology. They can be of a few types: 3 (ThreeVector), D (double), S (string), I (int), U (unique volume ID, see DigitizerAdderActor section). The list of available attributes is defined in the file <span class="title-ref">GateDigiAttributeList.cpp</span> and can be printed with:

> 中文：在此示例中，actor 附加到（attached_to 选项）多个 volumes（crystal1 和 crystal2），但大多数时候，一个 volume 就足够了。此volume很重要：每次在此volume中发生交互（步骤）时，都会创建一个点击。属性列表是使用给定的属性名称数组定义的。属性的名称尽可能接近Geant4术语。它们可以有几种类型：3（ThreeVector）、D（双精度）、S（字符串）、I（整数）、U（唯一的volumeID，参见DigitizerAdderActor部分）。可用属性列表在文件<span class="title-ref">GateDigiAttributeList.cpp</span>中定义，并且可以使用以下命令打印：

``` python
import opengate_core as gate_core
am = gate_core.GateDigiAttributeManager.GetInstance()
print(am.GetAvailableDigiAttributeNames())
```

> [!WARNING]
> KineticEnergy, Position and Direction are available for PreStep and for PostStep, and there is a “default” version corresponding to the legacy Gate (9.X).

> [!WARNING]
> KineticEnergy、位置和方向可用于PreStep和PostStep，并且有一个与旧版 Gate (9.X) 相对应的“默认”版本。

| Pre version      | Post version      | default version     |
|------------------|-------------------|---------------------|
| PreKineticEnergy | PostKineticEnergy | KineticEnergy (Pre) |
| PrePosition      | PostPosition      | Position (Post)     |
| PreDirection     | PostDirection     | Direction (Post)    |

中文：
| 预版 | 发布版本 | 默认版本 |
|------------------|-------------------|---------------------|
| PreKineticEnergy | PostKineticEnergy | KineticEnergy（预） |
| PrePosition | PostPosition | 职位（岗位） |
| PreDirection | PostDirection | 方向（岗位） |

Attribute correspondence with Gate 9.X for Hits and Singles:

> 中文：Hits 和 Singles 与 Gate 9.X 的属性对应关系：

| Gate 9.X                   | Gate 10                              |
|----------------------------|--------------------------------------|
| edep or energy             | TotalEnergyDeposit                   |
| posX/Y/Z or globalPosX/Y/Z | PostPosition_X/Y/Z or Position_X/Y/Z |
| time                       | GlobalTime                           |
| PDGEncoding                | PDGCode                              |
| parentID                   | ParentID                             |
| momDirX/Y/Z                | PostDirection_X/Y/Z                  |
| localPosX/Y/Z              | PostPositionLocal_X/Y/Z              |
| runID                      | RunID                                |
| stepLength                 | StepLength                           |
| processName                | TrackCreatorProcess                  |
| trackID                    | TrackID                              |
| trackLength                | TrackLength                          |

中文：
| 9.X号登机口 | 10号登机口 |
|----------------------------|--------------------------------------|
| edep 或能量 | TotalEnergyDeposit |
| posX/Y/Z 或 globalPosX/Y/Z | PostPosition_X/Y/Z 或 Position_X/Y/Z |
| 时间 | GlobalTime |
| PDGEncoding | PDGCode |
| 家长ID | ParentID |
| 妈妈目录X/Y/Z | PostDirection_X/Y/Z |
| 本地PosX/Y/Z | PostPositionLocal_X/Y/Z |
| 运行ID | RunID |
| 步长 | StepLength |
| 进程名 | TrackCreatorProcess |
| 曲目ID | TrackID |
| 轨道长度 | TrackLength |

At the end of the simulation, the list of hits can be written as a root file and/or used by subsequent digitizer modules (see next sections). The Root output is optional, if the output name is None nothing will be written. Note that, like in Gate, every hit with zero deposited energy is ignored. If you need them, you should probably use a PhaseSpaceActor. Several tests using DigitizerHitsCollectionActor are proposed: test025, test028, test035, etc.

> 中文：在simulation的末尾，命中列表可以写入根文件和/或由后续数字化仪模块使用（参见下一节）。 Root 输出是可选的，如果输出名称为 None，则不会写入任何内容。请注意，就像在《Gate》中一样，每次沉积能量为零的命中都会被忽略。如果您需要它们，您可能应该使用PhaseSpaceActor。建议使用DigitizerHitsCollectionActor进行一些测试：test025、test028、test035等。

The actors used to convert some <span class="title-ref">hits</span> to one <span class="title-ref">digi</span> are <span class="title-ref">DigitizerHitsAdderActor</span> and <span class="title-ref">DigitizerReadoutActor</span> (see next sections).

> 中文：用于将某些 <span class="title-ref">hits</span> 转换为 <span class="title-ref">digi</span> 的 actors 是 <span class="title-ref">DigitizerHitsAdderActor</span> 和 <span class="title-ref">DigitizerReadoutActor</span>（请参阅下一节）。

![image](../figures/digitizer_adder_readout.png)

<a id="reference-参考-17"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerHitsCollectionActor

> 中文：opengate.actors.digitizers.DigitizerHitsCollectionActor

</div>

> 中文：</div>

> [!NOTE]
> The `ProcessDefinedStepInVolumeAttribute` "hidden actor" was recently (May 2026) replaced by the `auxiliary` actor. These docs will get corresponding updates soon.

> [!NOTE]
> `ProcessDefinedStepInVolumeAttribute`“隐藏actor”最近（2026 年 5 月）被`auxiliary`actor取代。这些文档很快就会得到相应的更新。

<a id="processdefinedstepinvolumeattributelegacy-processdefinedstepinvolumeattributelegacy"></a>
## ProcessDefinedStepInVolumeAttributeLegacy

**中文：ProcessDefinedStepInVolumeAttributeLegacy**

<a id="description-描述-16"></a>
### Description

**中文：描述**

This is a helper class used to define a custom attribute for hits-related actors (such as `~.opengate.actors.digitizers.PhaseSpaceActor` or `~.opengate.actors.digitizers.DigitizerHitsCollectionActor`).

> 中文：这是一个帮助器类，用于定义与点击相关的actors（例如`~.opengate.actors.digitizers.PhaseSpaceActor`或`~.opengate.actors.digitizers.DigitizerHitsCollectionActor`）的自定义属性。

It creates a new integer attribute that **counts** the number of times a particle has undergone a specific physics process (e.g. Compton, Rayleigh) within a specific volume.

> 中文：它创建了一个新的整数属性，用于**计算**粒子在特定volume内经历特定物理过程（e.g。康普顿，瑞利）的次数。

- **Value:** The attribute contains the cumulative number of interactions of the defined type that the track has experienced in the volume up to the current step.

中文：
- **值：** 该属性包含轨道在volume中直到当前步骤所经历的已定义类型的交互的累积次数。

This is useful for analyzing particle history, for example, to determine how many times a detected photon has scattered in a collimator or patient.

> 中文：这对于分析粒子历史非常有用，例如，确定检测到的光子在准直器或患者中散射了多少次。

<a id="usage-用法"></a>
### Usage

**中文：用法**

To use it, you must instantiate the class with the simulation object, the process name (as defined in Geant4), and the volume name. The instance provides a `.name` property that must be added to the actor's attribute list.

> 中文：要使用它，您必须使用simulation对象、进程名称（如Geant4中定义）和volume名称来实例化该类。该实例提供了 `.name` 属性，必须将其添加到 actor 的属性列表中。

``` python
from opengate.actors.digitizers import ProcessDefinedStepInVolumeAttributeLegacy

# 1. Define the custom attributes
# Count "compt" (Compton scattering) interactions in volume "Waterbox1"
att_compt = ProcessDefinedStepInVolumeAttributeLegacy(sim, "compt", "Waterbox1")

# Count "Rayl" (Rayleigh scattering) interactions in volume "world"
att_rayl = ProcessDefinedStepInVolumeAttributeLegacy(sim, "Rayl", "world")

# 2. Create the actor (e.g. PhaseSpace)
phsp = sim.add_actor("PhaseSpaceActor", "PhaseSpace")
phsp.attached_to = "Detector"

# 3. Add the custom attributes to the list
phsp.attributes = [
    "KineticEnergy",
    "PrePosition",
    "EventID",
    att_compt.name,  # Add the custom counter here
    att_rayl.name
]
```

<a id="filtering-过滤"></a>
### Filtering

**中文：过滤**

Once defined, this custom attribute behaves like any other standard attribute (e.g. `KineticEnergy`). This means you can use it in a filter to select specific particles.

> 中文：定义后，此自定义属性的行为与任何其他标准属性类似（e.g.`KineticEnergy`）。这意味着您可以在filter中使用它来选择特定的粒子。

``` python
# Create a filter using the custom attribute name
# Example: Keep only particles that have undergone at least one Compton scatter in the waterbox
F = gate.GateFilterBuilder(sim)
phsp.filter = F(att_compt.name) > 0
```

> [!NOTE]
> \* **Process Name:** Must match the internal Geant4 process name (e.g., `compt`, `phot`, `Rayl`, `eBrem`). \* **Volume Name:** Must be the name of a volume existing in the simulation.

> [!NOTE]
> \* **进程名称：** 必须与内部Geant4进程名称匹配（e.g.、`compt`、`phot`、`Rayl`、`eBrem`）。 \* **Volume 名称：** 必须是 simulation 中现有的 volume 的名称。

<a id="digitizeradderactor-digitizeradderactor"></a>
## DigitizerAdderActor

**中文：DigitizerAdderActor**

<a id="description-描述-17"></a>
### Description

**中文：描述**

This actor groups the hits per different volumes according to the option <span class="title-ref">group_volume</span> (by default, this is the deeper volume that contains the hit). All hits occurring in the same event in the same volume are gathered into one single digi according to one of two available policies:

> 中文：此actor根据选项<span class="title-ref">group_volume</span>对每个不同volumes的命中进行分组（默认情况下，这是包含命中的更深的volume）。根据两个可用策略之一，同一事件中同一volume中发生的所有点击都会被收集到一个数字中：

- **EnergyWeightedCentroidPosition**:
  - The final energy (<span class="title-ref">TotalEnergyDeposit</span>) is the sum of all deposited energy.
  - The position (<span class="title-ref">PostPosition</span>) is the energy-weighted centroid position.
  - The time (<span class="title-ref">GlobalTime</span>) is the time of the earliest hit.
- **EnergyWinnerPosition**:
  - The final energy (<span class="title-ref">TotalEnergyDeposit</span>) is the energy of the hit with the largest deposited energy.
  - The position (<span class="title-ref">PostPosition</span>) is the position of the hit with the largest deposited energy.
  - The time (<span class="title-ref">GlobalTime</span>) is the time of the earliest hit.

中文：
- **EnergyWeightedCentroidPosition**：
  - 最终能量 (<span class="title-ref">TotalEnergyDeposit</span>) 是所有沉积能量的总和。
  - 位置 (<span class="title-ref">PostPosition</span>) 是能量加权质心位置。
  - 时间 (<span class="title-ref">GlobalTime</span>) 是最早命中的时间。
- **EnergyWinnerPosition**：
  - 最终能量（<span class="title-ref">TotalEnergyDeposit</span>）是具有最大沉积能量的击中能量。
  - 位置（<span class="title-ref">PostPosition</span>）是具有最大沉积能量的击中位置。
  - 时间 (<span class="title-ref">GlobalTime</span>) 是最早命中的时间。

``` python
sc = sim.add_actor("DigitizerAdderActor", "Singles")
sc.output_filename = 'test_hits.root'
sc.input_digi_collection = "Hits"
sc.policy = "EnergyWeightedCentroidPosition"
# sc.policy = "EnergyWinnerPosition"
sc.group_volume = crystal.name
```

> [!NOTE]
> This actor is only triggered at the end of an event, so the <span class="title-ref">attached_to</span> volume has no effect. Examples are available in [test 037](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/) .

> [!NOTE]
> 此actor 仅在事件结束时触发，因此<span class="title-ref">attached_to</span> volume 无效。示例可在 [测试 037](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/) 中找到。

<a id="reference-参考-18"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerAdderActor

> 中文：opengate.actors.digitizers.DigitizerAdderActor

</div>

> 中文：</div>

<a id="digitizerreadoutactor-digitizerreadoutactor"></a>
## DigitizerReadoutActor

**中文：DigitizerReadoutActor**

<a id="description-描述-18"></a>
### Description

**中文：描述**

This actor is similar to the `~.opengate.actors.digitizers.DigitizerAdderActor`, with one additional option: the resulting positions of the digi are set at the center of the defined volumes (discretized). The option `~.opengate.actors.digitizers.DigitizerReadoutActor.discretize_volume` indicates the volume name where the discrete position will be taken.

> 中文：此actor与`~.opengate.actors.digitizers.DigitizerAdderActor`类似，但有一个附加选项：数字的结果位置设置在定义的volumes（离散化）的中心。选项`~.opengate.actors.digitizers.DigitizerReadoutActor.discretize_volume`表示将采用离散位置的volume名称。

``` python
sc = sim.add_actor("HitsReadoutActor", "Singles")
sc.input_digi_collection = "Hits"
sc.group_volume = stack.name
sc.discretize_volume = crystal.name
sc.policy = "EnergyWeightedCentroidPosition"
```

Examples are available in test 037.

> 中文：测试 037 中提供了示例。

<a id="reference-参考-19"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerReadoutActor

> 中文：opengate.actors.digitizers.DigitizerReadoutActor

</div>

> 中文：</div>

<a id="digitizerblurringactor-digitizerblurringactor"></a>
## DigitizerBlurringActor

**中文：DigitizerBlurringActor**

<a id="description-描述-19"></a>
### Description

**中文：描述**

This module applies blurring to an attribute, such as time or energy. The method can be Gaussian, InverseSquare, or Linear:

> 中文：该模块将模糊应用于属性，例如时间或能量。该方法可以是高斯、InverseSquare或线性：

For Gaussian blurring, specify the sigma or FWHM with <span class="title-ref">blur_sigma</span> or <span class="title-ref">blur_fwhm</span>.

> 中文：对于高斯模糊，请使用 <span class="title-ref">blur_sigma</span> 或 <span class="title-ref">blur_fwhm</span> 指定 sigma 或 FWHM。

For InverseSquare blurring, specify the reference energy value with <span class="title-ref">blur_reference_value</span> and the FWHM (at the reference energy) with <span class="title-ref">blur_resolution</span> (equation TBD).

> 中文：对于InverseSquare模糊，用<span class="title-ref">blur_reference_value</span>指定参考能量值，用<span class="title-ref">blur_resolution</span>指定FWHM（在参考能量处）（方程TBD）。

For Linear blurring, specify <span class="title-ref">blur_reference_value</span>, <span class="title-ref">blur_slope</span>, and <span class="title-ref">blur_reference_value</span> (equation TBD).

> 中文：对于线性模糊，指定<span class="title-ref">blur_reference_value</span>、<span class="title-ref">blur_slope</span>和<span class="title-ref">blur_reference_value</span>（等式TBD）。

``` python
bc = sim.add_actor("DigitizerBlurringActor", "Singles_with_blur")
bc.output_filename = "output.root"
bc.input_digi_collection = "Singles_readout"
bc.blur_attribute = "GlobalTime"
bc.blur_method = "Gaussian"
bc.blur_fwhm = 100 * ns
```

<a id="reference-参考-20"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerBlurringActor

> 中文：opengate.actors.digitizers.DigitizerBlurringActor

</div>

> 中文：</div>

<a id="digitizerspatialblurringactor-digitizerspatialblurringactor"></a>
## DigitizerSpatialBlurringActor

**中文：DigitizerSpatialBlurringActor**

<a id="description-描述-20"></a>
### Description

**中文：描述**

> The blurring operation may cause points to fall outside the volume. If you want to forbud this, use the <span class="title-ref">keep_in_solid_limits</span> option. This will push the hits back to the closest edge of the crystal. Alternatively the <span class="title-ref">use_truncated_Gaussian</span> option can be used with <span class="title-ref">keep_in_solid_limits</span> to recreate a more realistic scenario. This option changes the common Gaussian distribution to a new truncated Gaussian that preserves the standard deviation of the distribution within the crystal. This variation is paramount when using big crystals with spatial resolution, since it is the only way to preserve the original standard deviation of the reconstructed distribution. This is useful for monolithic crystals, but should not be used for pixelated crystals.

> 模糊操作可能会导致点落在volume之外。如果您想阻止这种情况，请使用<span class="title-ref">keep_in_solid_limits</span>选项。这会将撞击推回到晶体最近的边缘。或者，<span class="title-ref">use_truncated_Gaussian</span>选项可以与<span class="title-ref">keep_in_solid_limits</span>一起使用来重新创建更真实的场景。此选项将常见高斯分布更改为新的截断高斯分布，保留晶体内分布的标准偏差。当使用具有空间分辨率的大晶体时，这种变化至关重要，因为这是保留重建分布的原始标准偏差的唯一方法。这对于单片晶体很有用，但不应用于像素化晶体。

``` python
bc = sim.add_actor("DigitizerSpatialBlurringActor", f"Singles_{crystal.name}_SpatialBlurring")
bc.attached_to = hc.attached_to
bc.output_filename = hc.output_filename
bc.input_digi_collection = sc.name
bc.keep_in_solid_limits = True
bc.use_truncated_Gaussian = True
bc.blur_attribute = "PostPosition"
bc.blur_fwhm = [5*mm, 5*mm, 5*mm]
```

<a id="reference-参考-21"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerSpatialBlurringActor

> 中文：opengate.actors.digitizers.DigitizerSpatialBlurringActor

</div>

> 中文：</div>

<a id="digitizerenergywindowsactor-digitizerenergywindowsactor"></a>
## DigitizerEnergyWindowsActor

**中文：DigitizerEnergyWindowsActor**

<a id="description-描述-21"></a>
### Description

**中文：描述**

The `~.opengate.actors.digitizers.DigitizerEnergyWindowsActor` is used in both PET and SPECT simulations to define energy windows that filter particles by energy range. This helps to reduce noise and select relevant events.

> 中文：`~.opengate.actors.digitizers.DigitizerEnergyWindowsActor` 用于PET 和SPECT 模拟中，以按能量范围定义filter 粒子的能量窗口。这有助于减少噪音并选择相关事件。

For PET, the window is centered around the 511 keV annihilation photon:

> 中文：对于PET，窗口以 511 keV 湮灭光子为中心：

``` python
# EnergyWindows for PET
ew = sim.add_actor("DigitizerEnergyWindowsActor", "EnergyWindows")
ew.attached_to = hc.attached_to
ew.input_digi_collection = "Singles"
ew.channels = [{"name": ew.name, "min": 425 * keV, "max": 650 * keV}]  # 511 keV window
ew.output_filename = root_name
```

For SPECT, the windows can be more complex, with multiple channels:

> 中文：对于SPECT，窗口可以更复杂，具有多个通道：

``` python
# EnergyWindows for SPECT
ew = sim.add_actor("DigitizerEnergyWindowsActor", "EnergyWindows")
ew.attached_to = hc.attached_to
ew.input_digi_collection = "Singles"
ew.channels = [
    {"name": "scatter", "min": 114 * keV, "max": 126 * keV},
    {"name": "peak140", "min": 126 * keV, "max": 154.55 * keV},  # Tc-99m
]
ew.output_filename = hc.output_filename
```

For PET, refer to test037; for SPECT, refer to test028.

> 中文：对于PET，请参考测试037；对于SPECT，请参阅测试028。

<a id="reference-参考-22"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerEnergyWindowsActor

> 中文：opengate.actors.digitizers.DigitizerEnergyWindowsActor

</div>

> 中文：</div>

<a id="digitizerprojectionactor-digitizerprojectionactor"></a>
## DigitizerProjectionActor

**中文：DigitizerProjectionActor**

<a id="description-描述-22"></a>
### Description

**中文：描述**

The `~.opengate.actors.digitizers.DigitizerProjectionActor` generates 2D projections from digitized particle hits in SPECT or PET simulations. It takes input collections and creates a projection image based on predefined grid spacing and size.

> 中文：`~.opengate.actors.digitizers.DigitizerProjectionActor` 根据SPECT 或PET 模拟中的数字化粒子撞击生成 2D 投影。它获取输入集合并根据预定义的网格间距和大小创建投影图像。

``` python
proj = sim.add_actor("DigitizerProjectionActor", "Projection")
proj.attached_to = hc.attached_to  # Attach to crystal volume
proj.input_digi_collections = ["scatter", "peak140", "Singles"]  # Use multiple energy channels
proj.spacing = [4.41806 * mm, 4.41806 * mm]  # Set pixel spacing in mm
proj.size = [128, 128]  # Image size in pixels (128x128)
proj.origin_as_image_center = False  # Origin is not at image center
proj.output_filename = 'projection.mhd'
```

Refer to test028 for SPECT examples.

> 中文：请参阅 test028 以获取 SPECT 示例。

<a id="reference-参考-23"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerProjectionActor

> 中文：opengate.actors.digitizers.DigitizerProjectionActor

</div>

> 中文：</div>

<a id="digitizerefficiencyactor-digitizerefficiencyactor"></a>
## DigitizerEfficiencyActor

**中文：DigitizerEfficiencyActor**

<a id="description-描述-23"></a>
### Description

**中文：描述**

This module simulates detection with non-100% efficiency, which can be set as a float between 0 and 1 (where 1 means all digis are stored). For each digi, a random number determines if the digi is kept.

> 中文：该模块模拟非 100% 效率的检测，可以设置为 0 到 1 之间的浮点数（其中 1 表示存储所有数字）。对于每个数字，有一个随机数决定是否保留该数字。

``` python
ea = sim.add_actor("DigitizerEfficiencyActor", "Efficiency")
ea.input_digi_collection = "Hits"
ea.efficiency = 0.3
```

Refer to [test057](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test057_digit_efficiency.py) for more details.

> 中文：请参阅 [test057](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test057_digit_efficiency.py) 了解更多详细信息。

<a id="reference-参考-24"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerEfficiencyActor

> 中文：opengate.actors.digitizers.DigitizerEfficiencyActor

</div>

> 中文：</div>

<a id="digitizerpileupactor-digitizerpileupactor"></a>
## DigitizerPileupActor

**中文：DigitizerPileupActor**

<a id="description-描述-24"></a>
### Description

**中文：描述**

Pile‑up occurs when multiple detector interactions happen within a time interval shorter than the resolving/shaping time. As a result, their pulses overlap and cannot be distinguished as separate events. The `~.opengate.actors.digitizers.DigitizerPileupActor` simulates this by combining singles in the same volume (set by <span class="title-ref">group_volume</span>) if they occur in a time interval set by <span class="title-ref">time_window</span>.

> 中文：当多个检测器相互作用在短于解析/整形时间的时间间隔内发生时，就会发生堆积。因此，它们的脉冲重叠并且不能被区分为单独的事件。如果它们出现在由<span class="title-ref">time_window</span>设置的时间间隔内，则`~.opengate.actors.digitizers.DigitizerPileupActor`通过组合相同volume（由<span class="title-ref">group_volume</span>设置）中的单点来模拟这一点。

The actor applies the following rules to combine singles:

> 中文：actor适用以下规则来组合单打：

- The first single occurring after a time period of at least <span class="title-ref">time_window</span> without singles opens a time window of duration <span class="title-ref">time_window</span>.

- Any additional single occurring in that time window is merged with the other singles in that window.

- Depending on the value of <span class="title-ref">time_window_policy</span>, the time window may be extended if new singles arrive before the end of the current time window:

  - NonParalyzable (default): the time window remains fixed in duration, starting from the first single.
  - Paralyzable: the time window is extended to end <span class="title-ref">time_window</span> after the most recent single.

中文：
- 在至少 <span class="title-ref">time_window</span> 的时间段后没有单曲出现的第一首单曲将打开持续时间 <span class="title-ref">time_window</span> 的时间窗口。

- 该时间窗口中出现的任何其他单曲都会与该窗口中的其他单曲合并。

- 根据<span class="title-ref">time_window_policy</span>的值，如果新的单身人士在当前时间窗口结束之前到达，则时间窗口可能会延长：

  - NonParalyzable（默认）：时间窗口的持续时间保持固定，从第一首单曲开始。
  - 可瘫痪：时间窗口延长至最新单曲后的<span class="title-ref">time_window</span>结束。

  \* EnergyWinnerParalyzable: if the most recent single's deposited energy is higher than that of all preceding singles in the same time window, the time window is extended to end <span class="title-ref">time_window</span> after the most recent single.

> 中文：\* EnergyWinnerParalyzable：如果最近的单曲的沉积能量高于同一时间窗口内所有先前单曲的能量，则时间窗口将延长至最近的单曲之后的<span class="title-ref">time_window</span>结束。

- The resulting combined single gets an attribute value TotalEnergyDeposit that is the sum of the deposited energy of all singles in the window.

- The resulting combined single gets an attribute value PostPosition that depends on the value of \`position_attribute_policy\`:

  - EnergyWeightedCentroid (default): energy-weighted centroid of all singles in the window
  - EnergyWinner: position of the single with the highest deposited energy in the window

- All other attribute values of the resulting combined single are determined by the value of \`attribute_policy\`:  
  - First (default): attribute values are taken from the first single in the window.
  - EnergyWinner: attribute values are taken from the single with the highest deposited energy in the window.
  - Last: attribute values are taken from the last single in the window.

中文：
- 生成的组合单曲获得属性值TotalEnergyDeposit，它是窗口中所有单曲沉积能量的总和。

- 生成的组合单曲获得属性值 PostPosition，该值取决于 \`position_attribute_policy\` 的值：

  - EnergyWeightedCentroid（默认）：窗口中所有单点的能量加权质心
  - EnergyWinner：窗口中沉积能量最高的单个位置

- 生成的组合单曲的所有其他属性值均由 \`attribute_policy\` 的值确定：
  - 第一个（默认）：属性值取自窗口中的第一个单曲。
  - EnergyWinner：属性值取自窗口中具有最高沉积能量的单个值。
  - 最后：属性值取自窗口中的最后一个单曲。

To obtain the same pile-up behavior as in GATE 9, set the following options:

> 中文：要获得与GATE9中相同的堆积行为，请设置以下选项：

``` python
time_window_policy = "EnergyWinnerParalyzable"
position_attribute_policy = "EnergyWinner"
attribute_policy = "EnergyWinner"
```

The `~.opengate.actors.digitizers.DigitizerPileupActor` can currently only be used in single-threaded simulations.

> 中文：`~.opengate.actors.digitizers.DigitizerPileupActor` 目前只能用于单线程模拟。

``` python
pu = sim.add_actor("DigitizerPileupActor", "Singles_with_pileup")
pu.input_digi_collection = "Singles"
pu.group_volume = crystal.name
pu.authorize_repeated_volumes = True
pu.time_window = 100.0 * ns
pu.output_filename = "singles.root"
```

Refer to test097 for an example.

> 中文：请参阅 test097 的示例。

<a id="reference-参考-25"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.DigitizerPileupActor

> 中文：opengate.actors.digitizers.DigitizerPileupActor

</div>

> 中文：</div>

<a id="coincidence-sorter-巧合排序器"></a>
## Coincidence Sorter

**中文：巧合排序器**

Coincidence sorting finds pairs of coincident singles within a defined time window and groups them into coincidence events. Various policies are available for handling multiple coincidences.

> 中文：重合排序在定义的时间窗口内找到成对的重合单个事件，并将它们分组为重合事件。有多种策略可用于处理多个巧合。

It can be performed on-line during the simulation with the `~.opengate.actors.digitizers.CoincidenceSorterActor`, or off-line after the simulation with the <span class="title-ref">CoincidenceSorter</span> class.

> 中文：它可以在simulation和`~.opengate.actors.digitizers.CoincidenceSorterActor`课程期间在线执行，或者在simulation之后和<span class="title-ref">CoincidenceSorter</span>课程离线执行。

``` python
# On-line coincidence sorting (minimal example)
cc = sim.add_actor("CoincidenceSorterActor", "Coincidences")
cc.input_digi_collection = "Singles"
cc.window = 1e-9 * sec
cc.output_filename = "coincidences.root"
```

``` python
# Off-line coincidence sorting (minimal example)
from opengate.actors.coincidences import CoincidenceSorter
sorter = CoincidenceSorter()
sorter.window = 1e-9 * sec
coincidences_pd = sorter.run("singles.root", "Singles")
```

Coincidences with oblique lines of response can be excluded by limiting the axial distance between their two singles (<span class="title-ref">max_axial_distance</span>). Likewise, coincidences between adjacent detectors can be excluded by imposing a minimum transaxial distance (<span class="title-ref">min_transaxial_distance</span>). The <span class="title-ref">transaxial_plane</span> can be <span class="title-ref">"XY"</span>, <span class="title-ref">"YZ"</span>, or <span class="title-ref">"XZ"</span>, depending on the scanner geometry. Coincidences that comply with the given <span class="title-ref">max_distance_axial</span> and <span class="title-ref">max_distance_axial</span> are referred to as "good pairs" in the definitions below.

> 中文：可以通过限制两个单线之间的轴向距离（<span class="title-ref">max_axial_distance</span>）来排除响应斜线的重合。同样，可以通过施加最小跨轴距离（<span class="title-ref">min_transaxial_distance</span>）来排除相邻探测器之间的重合。 <span class="title-ref">transaxial_plane</span> 可以是 <span class="title-ref">"XY"</span>、<span class="title-ref">"YZ"</span> 或 <span class="title-ref">"XZ"</span>，具体取决于扫描仪几何形状。符合给定<span class="title-ref">max_distance_axial</span>和<span class="title-ref">max_distance_axial</span>的巧合在下面的定义中被称为“好对”。

The following policies are supported to deal with multiple coincidences in the same time window:

> 中文：支持以下策略来处理同一时间窗口内的多个重合：

- **RemoveMultiples**: No multiple coincidences are accepted, even if there are good pairs.
- **TakeAllGoods**: Each good pair is considered.
- **TakeWinnerOfGoods**: From all good pairs, only the one with the highest energy is considered.
- **TakeIfOnlyOneGood**: If exactly one good pair exists, keep it, otherwise discard all pairs.
- **TakeWinnerIfIsGood**: If the highest energy pair is good, take it, otherwise discard all pairs.
- **TakeWinnerIfAllAreGoods**: If all pairs are good, then take the one with the highest energy, otherwise discard all pairs.

中文：
- **RemoveMultiples**：不接受多重巧合，即使有好的配对。
- **TakeAllGoods**：每一对都被考虑。
- **TakeWinnerOfGoods**：在所有好的配对中，仅考虑能量最高的一对。
- **TakeIfOnlyOneGood**：如果恰好存在一对好对，则保留它，否则丢弃所有对。
- **TakeWinnerIfIsGood**：如果最高能量对是好的，则接受它，否则丢弃所有对。
- **TakeWinnerIfAllAreGoods**：如果所有对都很好，则选择能量最高的对，否则丢弃所有对。

On-line coincidence sorting does not require saving singles to a file, which is more economical in terms of disk space if the singles are not needed after the simulation.

> 中文：在线重合排序不需要将单项保存到文件中，如果在simulation之后不需要单项，则在磁盘空间方面更经济。

With off-line coincidence sorting, coincidences are returned from the <span class="title-ref">CoincidenceSorter.run()</span><span class="title-ref"> method as a pandas DataFrame. Alternatively, \`output_file_path</span> can be specified for saving the coincidences to a file. In this case, the run() method returns <span class="title-ref">None</span>. The output file format is ROOT, except when the extension of <span class="title-ref">output_file_path</span> indicates that HDF5 format should be used (<span class="title-ref">.hdf5</span> or <span class="title-ref">h5</span>). Saving coincidences to a file is recommended when processing large numbers of singles, to avoid running out of memory. A current limitation of off-line coincidence sorting is that a delayed time window is not supported.

> 中文：通过离线重合排序，重合从<span class="title-ref">CoincidenceSorter.run()</span><span class="title-ref"> method as a pandas DataFrame. Alternatively, \`output_file_path</span>返回，可以指定将重合保存到文件中。在这种情况下，run() 方法返回<span class="title-ref">None</span>。输出文件格式为 ROOT，除非扩展名 <span class="title-ref">output_file_path</span> 指示应使用 HDF5 格式（<span class="title-ref">.hdf5</span> 或 <span class="title-ref">h5</span>）。在处理大量单数时，建议将重合保存到文件中，以避免内存不足。当前离线重合排序的局限性是不支持延迟时间窗口。

Refer to [test072](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) and [test098](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) for examples of off-line and on-line coincidence sorting, respectively.

> 中文：有关离线和在线重合排序的示例，请分别参阅 [test072](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) 和 [test098](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors)。

<a id="reference-参考-26"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.digitizers.CoincidenceSorterActor

> 中文：opengate.actors.digitizers.CoincidenceSorterActor

</div>

> 中文：</div>

<a id="ccmod-offline-tools-ccmod离线工具"></a>
## CCMod offline tools

**中文：CCMod离线工具**

A few functionalities from the Compton camera module (CCMod) have been added. These tools are currently available only for offline use.

> 中文：添加了康普顿相机模块 (CCMod) 的一些功能。这些工具目前仅供离线使用。

<a id="ideal-singles-理想的单身人士"></a>
### Ideal singles

**中文：理想的单身人士**

The `ccmod_ideal_singles` function uses as input a PhaseSpace file that stores all steps n the slected volume (Compton camera volume), including those with zero energy deposition. The following attributes are needed : "EventID", "PostPosition_X", "PostPosition_Y", "PostPosition_Z", "ProcessDefinedStep", "PreKineticEnergy", "PostKineticEnergy", "PDGCode", "ParentID". It filters hits with "PDGCode" = 22 and "ParentID" equals to 0 and "ProcessDefinedStep" different from "Transportation" and "Rayl". Therefore, for a gamma source, it stores only the photonic interactions (except Rayleigh) of the primary photons. In order to use this function for ion sources the "ParentID" corresponding to the primary photons should be selected. This function also creates a new attribute "IdealTotalEnergyDeposit" using the "PreKineticEnergy" and "PostKineticEnergy" of the photons at each interaction. Therefore, we can recover Compton and Photoelectric interactions with the correct position and the ideal energy deposition obtained from the energy lost by the photon in the interaction. Position information and "EventID" are needed for the following steps when coincidences or cones are created.

> 中文：`ccmod_ideal_singles`函数使用PhaseSpace文件作为输入，该文件存储所选volume（康普顿相机volume）中的所有步骤，包括零能量沉积的步骤。需要以下属性：“EventID”、“PostPosition_X”、“PostPosition_Y”、“PostPosition_Z”、“ProcessDefinedStep”、“PreKineticEnergy”、“PostKineticEnergy”、“PDGCode”、“ParentID”。它filters命中“PDGCode” = 22，“ParentID”等于0，“ProcessDefinedStep”与“Transportation”和“Rayl”不同。因此，对于 gamma source，它仅存储初级光子的光子相互作用（瑞利除外）。为了对离子sources使用此函数，应选择与初级光子相对应的“ParentID”。此函数还在每次交互时使用光子的“PreKineticEnergy”和“PostKineticEnergy”创建新属性“IdealTotalEnergyDeposit”。因此，我们可以恢复康普顿和光电相互作用的正确位置，并从相互作用中光子损失的能量得到理想的能量沉积。创建重合或锥体时，以下步骤需要位置信息和“EventID”。

``` python
root_file = uproot.open(root_filename)
phSp_tree = root_file["PhaseSpace"]
data = phSp_tree.arrays(library="pd")
data_singles = ccmod_ideal_singles(data)
```

See [test096 step1](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) for an example simulation that generates the PhaseSpace file.

> 中文：有关生成 PhaseSpace 文件的 simulation 示例，请参阅 [test096 步骤 1](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors)。

<a id="ideal-coincidences-理想的巧合"></a>
### Ideal coincidences

**中文：理想的巧合**

The `ccmod_ideal_coincidences` sorts entries (hits or singles) by eventID and groups them into coincidence events by adding a coincidence identification attribute "CoincID". This function can be used with hits or singles (ideal or not). It adds the "CoincID" attribute to the data when more than two entries have the same eventID, and removes entries where the eventID value appears only once. The input and output are a pandas data frame.

> 中文：`ccmod_ideal_coincidences`按事件ID对条目（命中或单打）进行排序，并通过添加重合标识属性“CoincID”将它们分组为重合事件。此功能可以与命中或单打一起使用（理想或不理想）。当两个以上条目具有相同的 eventID 时，它会向数据添加“CoincID”属性，并删除 eventID 值仅出现一次的条目。输入和输出是 pandas 数据框。

``` python
data_coinc = ccmod_ideal_coincidences(data_singles)
```

<a id="create-cones-创建圆锥体"></a>
### Create cones

**中文：创建圆锥体**

The `ccmod_make_cones` takes the pandas data frame for coincidences (i.e. with "CoincID" attribute). Attributes for position and energy must be present. The name of these attributes can be specified in the function. By default "TotalEnergyDeposit", "PostPosition_X", "PostPosition_Y" and "PostPosition_Z" are employed. This function creates a new data frame with the information needed to create Compton cones. The new attributes for each "CoincID" value (each entry) are "Energy1" (energy of the first interaction of the coincidence), "EnergyRest" (the energy corresponding to the rest of the interactions in the coincidence), and the position of the first ("X1", "Y1", "Z1") and second interaction ("X2", "Y2", "Z2").

> 中文：`ccmod_make_cones` 采用 pandas 数据帧进行重合（i.e. 具有“CoincID”属性）。位置和能量的属性必须存在。这些属性的名称可以在函数中指定。默认情况下使用“TotalEnergyDeposit”、“PostPosition_X”、“PostPosition_Y”和“PostPosition_Z”。此函数创建一个新的数据框，其中包含创建康普顿锥体所需的信息。每个“CoincID”值（每个条目）的新属性是“Energy1”（重合的第一个相互作用的能量）、“EnergyRest”（对应于重合中其余相互作用的能量）以及第一个（“X1”、“Y1”、“Z1”）和第二个相互作用（“X2”、“Y2”、“Z2”）的位置。

In the following example cones are created using the "IdealTotalEnergyDeposit" attribute instead of "TotalEnergyDeposit".

> 中文：在以下示例中，使用“IdealTotalEnergyDeposit”属性而不是“TotalEnergyDeposit”创建圆锥体。

``` python
data_cones = ccmod_make_cones(data_coinc,energy_key_name = "IdealTotalEnergyDeposit", posX_key_name = "PostPosition_X", posY_key_name = "PostPosition_Y",posZ_key_name = "PostPosition_Z")
```

Refer to [test096 step2](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) for more details.

> 中文：请参阅 [test096 步骤 2](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) 了解更多详细信息。

<a id="arfactor-and-arftrainingdatasetactor-arfactor和arftrainingdatasetactor"></a>
## ARFActor and ARFTrainingDatasetActor

**中文：ARFActor和ARFTrainingDatasetActor**

<a id="description-描述-25"></a>
### Description

**中文：描述**

The Angular Response Function (ARF) is a method designed to accelerate SPECT simulations by replacing full particle tracking within the SPECT head (collimator and crystal) with an analytical function. This function provides the detection probability of a photon across all energy windows based on its direction and energy. Specifically, ARF estimates the probability that an incident photon will interact with or pass through the collimator and reach the detector plane at a specified energy window. By approximating the SPECT head’s behavior in this manner, ARF allows for faster planar and SPECT simulations. Using ARF involves three steps:

> 中文：角度响应函数 (ARF) 是一种旨在通过用分析函数替换 SPECT 头（准直器和晶体）内的完整粒子跟踪来加速 SPECT 模拟的方法。该函数根据光子的方向和能量提供跨所有能量窗口的光子检测概率。具体来说，ARF估计入射光子与准直器相互作用或穿过准直器并在指定能量窗口到达探测器平面的概率。通过以这种方式近似SPECT头部的行为，ARF允许更快的平面和SPECT模拟。使用ARF涉及三个步骤：

1.  Create a training dataset.
2.  Build the ARF function.
3.  Apply the trained ARF to enhance simulation efficiency.

中文：
1. 创建训练数据集。
2. 构建ARF函数。
3. 应用经过训练的ARF来提高simulation的效率。

> [!WARNING]
> Ensure that torch and garf (Gate ARF) packages are installed prior to use. Install them with: `pip install torch gaga_phsp garf`

> [!WARNING]
> 确保在使用前安装了 torch 和 garf (Gate ARF) 包。安装它们：`pip install torch gaga_phsp garf`

<a id="step-1-creating-the-training-dataset-第-1-步-创建训练数据集"></a>
### Step 1: Creating the Training Dataset

**中文：第 1 步：创建训练数据集**

The initial step involves creating a dataset for training. This can be implemented by following the example in [test043_garf_training_dataset.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/test043_garf_training_dataset.py) . Configure a simplified simulation to emit photons across the expected energy range (e.g., slightly above 140.5 keV for Tc99m) through the SPECT head, recording detected counts. The <span class="title-ref">ARFTrainingDatasetActor</span> is utilized here, with input from a detector plane positioned directly in front of the collimator. This actor stores detected counts per energy window in a ROOT file. For efficiency, a Russian roulette technique reduces the data size for photons with low detection probabilities due to large incident angles. Users must specify energy windows by referencing the name of the <span class="title-ref">DigitizerEnergyWindowsActor</span> associated with the SPECT system.

> 中文：第一步涉及创建用于训练的数据集。这可以按照 [test043_garf_training_dataset.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/test043_garf_training_dataset.py) 中的示例来实现。配置简化的simulation，通过SPECT头发射预期能量范围内的光子（e.g.，Tc99m 略高于 140.5 keV），记录检测到的计数。这里使用<span class="title-ref">ARFTrainingDatasetActor</span>，输入来自直接位于准直器前面的探测器平面。此actor将每个能量窗口检测到的计数存储在ROOT文件中。为了提高效率，俄罗斯轮盘赌技术减少了由于大入射角而检测概率低的光子的数据大小。用户必须通过引用与SPECT系统关联的<span class="title-ref">DigitizerEnergyWindowsActor</span>的名称来指定能源窗。

``` python
# arf actor for building the training dataset
arf = sim.add_actor("ARFTrainingDatasetActor", "my_arf_actor")
arf.attached_to = detector_plane.name
arf.output_filename = "arf_training_dataset.root"
arf.energy_windows_actor = ene_win_actor.name
arf.russian_roulette = 50
```

<a id="step-2-training-the-arf-model-第-2-步-训练-arf-模型"></a>
### Step 2: Training the ARF Model

**中文：第 2 步：训练 ARF 模型**

After generating the dataset, train the ARF model using garf_train, which trains a neural network to represent the ARF function. This requires the previous dataset as input, with training options specified in a JSON configuration file (e.g., <span class="title-ref">train_arf_v058.json</span> in <span class="title-ref">tests/data/test043</span>). A suitable GPU is recommended for training. The output is a .pth file containing the trained model and its associated weights.

> 中文：生成数据集后，使用 garf_train 训练 ARF 模型，该模型训练神经网络来表示 ARF 函数。这需要以前的数据集作为输入，并在JSON配置文件中指定训练选项（e.g.、<span class="title-ref">tests/data/test043</span>中的<span class="title-ref">train_arf_v058.json</span>）。建议使用合适的GPU进行培训。输出是一个 .pth 文件，其中包含经过训练的模型及其关联的权重。

``` bash
garf_train  train_arf_v058.json arf_training_dataset.root arf.pth
```

<a id="step-3-using-the-trained-arf-model-in-simulation-步骤-3-在-simulation-中使用经过训练的-arf-模型"></a>
### Step 3: Using the Trained ARF Model in Simulation

**中文：步骤 3：在 Simulation 中使用经过训练的 ARF 模型**

With the trained model (.pth file), you can now substitute direct photon tracking in the SPECT head with the ARF model. This is accomplished with the <span class="title-ref">ARFActor</span>, which takes the trained .pth file, consider a detector plane, and generates a 2D projection image with estimated detection counts. Note that the values represent probabilities rather than integer counts, as this is a variance reduction method. Although the computation time per particle is comparable to full tracking, ARF accelerates convergence towards the mean counts across all pixels. Consequently, an ARF-based simulation can achieve the same noise level as a traditional simulation but with up to 5-10 times fewer particles. The <span class="title-ref">distance_to_crystal</span> parameter defines the spacing between the detector plane and the crystal center, allowing for positional correction in the 2D projection.

> 中文：使用经过训练的模型（.pth 文件），您现在可以将 SPECT 头部中的直接光子跟踪替换为 ARF 模型。这是通过 <span class="title-ref">ARFActor</span> 完成的，它采用经过训练的 .pth 文件，考虑检测器平面，并生成具有估计检测计数的 2D 投影图像。请注意，这些值代表概率而不是整数计数，因为这是一种方差减少方法。尽管每个粒子的计算时间与完全跟踪相当，但ARF加速了所有像素的平均计数的收敛。因此，基于 ARF 的 simulation 可以达到与传统simulation 相同的噪声水平，但颗粒数量最多可减少 5-10 倍。 <span class="title-ref">distance_to_crystal</span>参数定义了探测器平面和晶体中心之间的间距，允许在二维投影中进行位置校正。

``` python
arf = sim.add_actor("ARFActor", "arf")
arf.attached_to = detector_plane
arf.output_filename = "projection.mhd"
arf.image_size = [128, 128]
arf.image_spacing = [4.41806 * mm, 4.41806 * mm]
arf.verbose_batch = True
arf.distance_to_crystal = 74.625 * mm
arf.pth_filename = "arf.pth"
arf.batch_size = 2e5
arf.gpu_mode = "auto"
```

<a id="reference-参考-27"></a>
### Reference

**中文：参考**

The source code for garf is here : <https://github.com/OpenGATE/garf> The associated publication is:

> 中文：garf 的 source 代码在这里：<https://github.com/OpenGATE/garf> 相关出版物是：

> Learning SPECT detector angular response function with neural network for accelerating Monte-Carlo simulations. Sarrut D, Krah N, Badel JN, Létang JM. Phys Med Biol. 2018 Oct 17;63(20):205013. doi: 10.1088/1361-6560/aae331. <https://www.ncbi.nlm.nih.gov/pubmed/30238925>

> 使用神经网络学习SPECT探测器角度响应函数，以加速蒙特卡罗模拟。 Sarrut D、Krah N、Badel JN、Létang JM。物理医学生物学。 2018年10月17日；63(20):205013。 doi：10.1088/1361-6560/aae331。 <https://www.ncbi.nlm.nih.gov/pubmed/30238925>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.arfactors.ARFTrainingDatasetActor

> 中文：opengate.actors.arfactors.ARFTrainingDatasetActor

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.arfactors.ARFActor

> 中文：opengate.actors.arfactors.ARFActor

</div>

> 中文：</div>

<a id="letactor-letactor-2"></a>
## LETActor

**中文：LETActor**

> [!NOTE]
> Documentation TODO. Refer to test050 \<https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test050_let_actor_letd_mt.py\>\`\_ for current examples.

> [!NOTE]
> 文档TODO。有关当前示例，请参阅 test050 \<https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test050_let_actor_letd_mt.py\>\`\_。

<a id="bremsstrahlungsplittingactor-bremsstrahlungsplittingactor"></a>
## BremsstrahlungSplittingActor

**中文：BremsstrahlungSplittingActor**

<a id="description-描述-26"></a>
### Description

**中文：描述**

This actor replicates the behaviour of the bremsstrahlung splitting which can be used using GEANT4 command line. When an electron or a positron occurs a bremsstrahlung process, the interaction is split in splitting_factor particles, with a weight of 1/splitting_factor.

> 中文：该actor复制了轫致辐射分裂的行为，可以使用GEANT4命令行来使用。当电子或正电子发生轫致辐射过程时，相互作用会分裂为splitting_factor粒子，重量为1/splitting_factor。

``` python
nb_split = 100
brem_splitting_actor = sim.add_actor("BremSplittingActor", "eBremSplittingW")
brem_splitting_actor.attached_to = W_tubs.name
brem_splitting_actor.splitting_factor = nb_split
brem_splitting_actor.particles = "e-", "e+"
```

To be noted that the GEANT4 command line is a more straightforward way to obtain the same result.

> 中文：需要注意的是，GEANT4命令行是获得相同结果的更直接的方法。

<a id="reference-参考-28"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.biasingactors.BremsstrahlungSplittingActor

> 中文：opengate.actors.biasingactors.BremsstrahlungSplittingActor

</div>

> 中文：</div>

<a id="free-flight-actors-and-directional-biasing-自由飞行actors和方向偏置"></a>
## Free Flight Actors and Directional Biasing

**中文：自由飞行Actors和方向偏置**

<a id="description-描述-27"></a>
### Description

**中文：描述**

Free Flight is a variance reduction technique (VRT) designed to accelerate simulations, particularly in SPECT imaging, by replacing stochastic particle transport with analytical probability calculations. Instead of tracking a photon step-by-step through a collimator or SPECT head, these actors analytically "project" the probability of a photon reaching a target volume (like a detector plane) without interaction. See [\[Sarrut et al, PMB, 2026\]](https://doi.org/10.1088/1361-6560/ae622a).

> 中文：自由飞行是一种方差减少技术 (VRT)，旨在通过用分析概率计算代替随机粒子输运来加速模拟，特别是在SPECT成像中。这些actors不是通过准直器或SPECT头逐步跟踪光子，而是通过分析“投影”光子在没有相互作用的情况下到达目标volume（如探测器平面）的概率。参见 [\[Sarrut 等人，PMB, 2026\]](https://doi.org/10.1088/1361-6560/ae622a)。

OpenGATE provides two main actors for this purpose:

> 中文：为此目的，OpenGATE提供了两个主要的actors：

- **GammaFreeFlightActor**: Primarily used for "primary" photons (unscattered) or those originating directly from the source.
- **ScatterSplittingFreeFlightActor**: Used to handle photons that undergo Compton or Rayleigh scattering within a volume, such as a patient phantom.

中文：
- **GammaFreeFlightActor**：主要用于“初级”光子（未散射）或直接源自source的光子。
- **ScatterSplittingFreeFlightActor**：用于处理在volume内经历康普顿或瑞利散射的光子，例如患者体模。

<a id="gammafreeflightactor-gammafreeflightactor"></a>
### GammaFreeFlightActor

**中文：GammaFreeFlightActor**

This actor is typically attached to the world or a specific phantom volume. It ensures that photons directed towards the detector are accounted for analytically\[cite: 249\]. It is often used in conjunction with **Forced Direction** or **Angular Acceptance** source settings to focus the simulation on the detector's field of view.

> 中文：该actor通常附加到世界或特定的幻影volume。它确保分析考虑到指向探测器的光子\[引用：249\]。它通常与 **强制方向** 或 **角度接受** source 设置结合使用，以将 simulation 聚焦在探测器的视野上。

``` python
# Add the actor to the simulation
ff = sim.add_actor("GammaFreeFlightActor", "ff")
ff.attached_to = "world"

# Optionally exclude specific volumes like the detector crystal
# to let standard Geant4 tracking take over once the particle reaches the detector.
ff.exclude_volumes = ["spect_1_crystal"]
```

<a id="angular-acceptance-and-forced-direction-policies-角度接受和强制方向策略"></a>
### Angular Acceptance and Forced Direction Policies

**中文：角度接受和强制方向策略**

When configuring directional biasing, the choice of policy is important.

> 中文：配置方向偏置时，策略的选择很重要。

> [!WARNING]
> The **Rejection** policy should only be used when the acceptance probability is spatially uniform (e.g., for point sources or far-field approximations). When the acceptance probability varies spatially, as is common with volumetric sources near a detector, this policy introduces a systematic spatial bias by "warping" the simulated activity distribution.

> [!WARNING]
> 仅当接受概率在空间上均匀时才应使用 **拒绝** 策略（e.g.，对于点sources或远场近似）。当接受概率在空间上变化时，就像探测器附近的Volumesources常见的那样，该策略通过“扭曲”模拟的活动分布引入系统的空间偏差。

For quantitative SPECT simulations, use one of the following:

> 中文：对于定量SPECT模拟，请使用以下方法之一：

- **ForceDirection (Recommended)**: This forces particles into the acceptance cone and adjusts their statistical weight (w = w_initial \* P_acc). This preserves the correct spatial activity distribution.
- **ZeroEnergy (or Kill)**: This maintains correct timing and event counts by simply terminating particles that fall outside the acceptance criteria, though it is less computationally efficient than weighting.

中文：
- **ForceDirection（推荐）**：这会迫使粒子进入接收锥并调整其统计权重 (w = w_initial \* P_acc)。这保留了正确的空间活动分布。
- **ZeroEnergy（或 Kill）**：这通过简单地终止超出接受标准的粒子来保持正确的计时和事件计数，尽管它的计算效率低于加权。

**Multi-Target Strategy**: For systems with multiple detector heads, use the "Copy Source" method. Create N copies of the source, each targeting a different detector. If the angular acceptance cones of the targets **do not overlap**, maintain the full activity A for each copy to ensure correct absolute counts in each detector head. If the cones **do overlap**, another strategy is needed to avoid double counting, such as splitting the activity A across the N copies (A/N) or using a single source with an acceptance cone that encompasses all targets. This is not currently implemented in OpenGATE but is planned for future releases.

> 中文：**多目标策略**：对于具有多个探测器头的系统，请使用“复制Source”方法。创建 source 的 N 个副本，每个副本针对不同的检测器。如果目标的角接受锥**不重叠**，则保持每个副本的完整活动 A 以确保每个探测器头中的正确绝对计数。如果锥体**确实重叠**，则需要另一种策略来避免重复计数，例如将活动 A 拆分到 N 个副本 (A/N) 或使用单个 source 以及包含所有目标的接受锥体。目前，该功能尚未在 OpenGATE 中实现，但计划在未来版本中实现。

<a id="scattersplittingfreeflightactor-scattersplittingfreeflightactor"></a>
### ScatterSplittingFreeFlightActor

**中文：ScatterSplittingFreeFlightActor**

The `ScatterSplittingFreeFlightActor` handles the calculation of scattered radiation contributions. When a photon interacts, this actor "splits" the interaction into multiple analytical paths directed toward the detector, weighted by the physics of the interaction (e.g., Klein-Nishina cross-section).

> 中文：`ScatterSplittingFreeFlightActor` 处理散射辐射贡献的计算。当光子相互作用时，actor将相互作用“分裂”为多个指向探测器的分析路径，并根据相互作用的物理原理进行加权（e.g.，克莱因-仁科截面）。

- **compton_splitting_factor / rayleigh_splitting_factor**: Defines how many analytical photons are generated per interaction.
- **kill_interacting_in_volumes**: Volumes where the original interacting particle should be stopped to avoid double counting.
- **angular_acceptance**: Filters the analytical scattered photons to only those heading toward the detector.

中文：
- **compton_splitting_factor / rayleigh_splitting_factor**：定义每次相互作用生成多少分析光子。
- **kill_interacting_in_volumes**：Volumes，应停止原始相互作用粒子以避免重复计数。
- **angular_acceptance**：Filters 分析散射光子仅传播到那些朝向探测器的光子。

``` python
ff_sc = sim.add_actor("ScatterSplittingFreeFlightActor", "ff_scatter")
ff_sc.attached_to = "world"
ff_sc.exclude_volumes = ["spect_1_crystal"]
ff_sc.kill_interacting_in_volumes = ["spect_1_crystal"]

# Splitting configuration
ff_sc.compton_splitting_factor = 50
ff_sc.rayleigh_splitting_factor = 50

# Direct scattered photons only towards the SPECT head
ff_sc.angular_acceptance.policy = "Rejection"
ff_sc.angular_acceptance.target_volumes = ["spect_1"]
ff_sc.angular_acceptance.angle_tolerance_max = 10 * gate.g4_units.deg
```

<a id="merging-and-uncertainty-calculation-合并和不确定性计算"></a>
### Merging and Uncertainty Calculation

**中文：合并和不确定性计算**

Because Free Flight separates simulations into primary and scatter components, results must be merged offline. To obtain a statistically sound result, one must sum the mean counts per event from each step and propagate the variance.

> 中文：由于 Free Flight 将模拟分为主要部分和分散部分，因此必须离线合并结果。为了获得统计上合理的结果，必须将每个步骤中每个事件的平均计数相加并传播方差。

The helper function `merge_freeflight_uncertainty` automates this by processing the `counts.mhd` and `squared_counts.mhd` files from each subfolder (e.g., primary, scatter).

> 中文：辅助函数`merge_freeflight_uncertainty`通过处理每个子文件夹（e.g.，主要，分散）中的`counts.mhd`和`squared_counts.mhd`文件来自动执行此操作。

**Statistical Equations:**

> 中文：**统计方程：**

- Let \$C_i\$ be the raw counts and \$C2_i\$ the squared counts for step \$i\$ with \$N_i\$ events.
- Mean per event: \$E\[X_i\] = C_i / N_i\$.
- Variance of the mean: \$Var(E\[X_i\]) = (E\[X_i^2\] - (E\[X_i\])^2) / (N_i - 1)\$.
- Total Mean: \$E\[[X](){total}\] = sum E\[X_i\]\$.
- Final Relative Uncertainty: \$R = frac{sqrt{sum Var(E\[X_i\])}}{E\[[X](){total}\]}\$.

中文：
- 令\$C_i\$ 为原始计数，\$C2_i\$ 为步骤\$i\$ 与\$N_i\$ 事件的平方计数。
- 每个事件的平均值：\$E\[X_i\] = C_i / N_i\$。
- 平均值的方差：\$Var(E\[X_i\]) = (E\[X_i^2\] - (E\[X_i\])^2) / (N_i - 1)\$。
- 总平均值：\$E\[[X](){总计}\] = 总和 E\[X_i\]\$。
- 最终相对不确定度：\$R = frac{sqrt{sum Var(E\[X_i\])}}{E\[[X](){total}\]}\$。

**Usage of Helpers:**

> 中文：**助手的使用：**

``` python
from opengate.contrib.spect.spect_freeflight_helpers import merge_freeflight_uncertainty
from pathlib import Path

# Define parameters
folder = Path("./output_simu")
ref_n = 1e8  # Target reference number of events
subfolders = ["primary", "scatter"]
num_events = [1e6, 2e5]  # Number of simulated events in each subfolder

# Merge images and calculate uncertainty for head 0
merge_freeflight_uncertainty(
    folder,
    ref_n,
    subfolders,
    num_events,
    counts_filename="projection_0_counts.mhd",
    squared_counts_filename="projection_0_squared_counts.mhd",
    output_filename="relative_uncertainty_0.mhd"
)
```

<a id="reference-参考-29"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.biasingactors.GammaFreeFlightActor

> 中文：opengate.actors.biasingactors.GammaFreeFlightActor

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.biasingactors.ScatterSplittingFreeFlightActor

> 中文：opengate.actors.biasingactors.ScatterSplittingFreeFlightActor

</div>

> 中文：</div>

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.contrib.spect.spect_freeflight_helpers.merge_freeflight_uncertainty

> 中文：opengate.contrib.spect.spect_freeflight_helpers.merge_freeflight_uncertainty

</div>

> 中文：</div>

<a id="voxelized-prompt-gamma-actors-voxelized-提示伽玛-actors"></a>
## Voxelized Prompt-Gamma Actors

**中文：Voxelized 提示伽玛 Actors**

<a id="description-描述-28"></a>
### Description

**中文：描述**

There are two actors to compute the 4D prompt-gamma (PG) energy and time distributions:

> 中文：有两个 actors 来计算 4D 提示伽玛 (PG) 能量和时间分布：

- **VoxelizedPromptGammaAnalogActor** for the analog Monte Carlo,
- **VoxelizedPromptGammaTLEActor** for the track-length estimator (vpgTLE).

中文：
- **VoxelizedPromptGammaAnalogActor** 对于模拟蒙特卡罗，
- **VoxelizedPromptGammaTLEActor** 用于轨道长度估计器 (vpgTLE)。

Both variations have boolean variables to activate the computation of the energy and/or time distribution for proton and/or neutron particles. For example for the analog:

> 中文：两种变体都具有布尔变量来激活质子和/或中子粒子的能量和/或时间分布的计算。例如对于模拟：

``` python
vpg_analog = sim.add_actor("VoxelizedPromptGammaAnalogActor", "vpg_analog")
vpg_analog.prot_E.active = True
vpg_analog.neutr_E.active = True
vpg_analog.prot_tof.active = True
vpg_analog.neutr_tof.active = True
```

and for the vpgTLE:

> 中文：对于 vpgTLE：

``` python
vpg_tle = sim.add_actor("VoxelizedPromptGammaTLEActor", "vpg_tle")
vpg_tle.prot_E.active = True
vpg_tle.neutr_E.active = True
vpg_tle.prot_tof.active = True
vpg_tle.neutr_tof.active = True
```

In addition, the PG time distribution computed by the vpgTLE actor can be weigthed by a PG emission yield, a 1D vector indexed by the proton or neutron energy. It makes it possible to take into account the fact that when the proton kinetic energy is small (below a few tens of MeV), the prompt gamma yield can be small. These vectors should represent an composition-averaged human material, and they are computed off-line and stored in the PG database (ROOT file).

> 中文：此外，由 vpgTLE actor 计算的PG 时间分布可以通过 PG 发射产量（由质子或中子能量索引的一维矢量）进行加权。它可以考虑这样一个事实：当质子动能较小时（低于几十MeV），瞬发伽马产额可能很小。这些向量应代表成分平均的人类材料，并且它们是离线计算的并存储在PG数据库（ROOT文件）中。

``` python
# Get the 1D PG yield computed for a human-averaged material, for proton and neutron inelastic processes
with uproot.open(paths.data / "test081_pgtle" / "data_merge_proton.root") as root_file:
   histo = root_file["standard_Weight"]["Weight"].to_hist()
   vect_p = histo.to_numpy()[0]
with uproot.open(paths.data / "test081_pgtle" / "data_merge_neutron.root") as root_file:
   histo = root_file["standard_Weight"]["Weight"].to_hist()
   vect_n = histo.to_numpy()[0]

vpg_tle.weight = True
vpg_tle.vect_p = vect_p
vpg_tle.vect_n = vect_n
```

<a id="reference-参考-30"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.pgactors.VoxelizedPromptGammaAnalogActor

> 中文：opengate.actors.pgactors.VoxelizedPromptGammaAnalogActor

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.pgactors.VoxelizedPromptGammaTLEActor

> 中文：opengate.actors.pgactors.VoxelizedPromptGammaTLEActor

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.digitizers.DigitizerBase.authorize_repeated_volumes

> 中文：opengate.actors.digitizers.DigitizerBase.authorize_repeated_volumes

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.actors.digitizers.DigitizerReadoutActor.discretize_volume

> 中文：opengate.actors.digitizers.DigitizerReadoutActor.discretize_volume

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.sources.base.SourceBase.half_life

> 中文：opengate.sources.base.SourceBase.half_life

</div>

> 中文：</div>

<div class="automethod">

> 中文：<div 类=“自动方法”>

opengate.managers.VolumeManager.dump_volume_tree

> 中文：opengate.managers.VolumeManager.dump_volume_tree

</div>

> 中文：</div>


<!-- Source: user_guide_reference_auxiliary_attributes.rst -->


<a id="reference-auxiliary-attributes-参考-辅助属性"></a>
# Reference: Auxiliary Attributes

**中文：参考：辅助属性**

<a id="overview-概述"></a>
## Overview

**中文：概述**

Auxiliary attributes are simulation-level runtime attributes that expose values which may be consumed by ROOT-backed actors such as the `~.opengate.actors.digitizers.PhaseSpaceActor`, by generic filters, and by other actors internally.

> 中文：辅助属性是simulation级运行时属性，它们公开可由ROOT支持的actors（例如`~.opengate.actors.digitizers.PhaseSpaceActor`）、通用filters和其他actors在内部使用的值。

Some auxiliary attributes are stateful and accumulate or propagate information along a track. Others are getter-only attributes that compute their value directly from the current Geant4 step.

> 中文：一些辅助属性是有状态的并且沿着轨道累积或传播信息。其他属性是仅 getter 的属性，直接从当前的 Geant4 步骤计算其值。

In all cases, the user workflow is the same:

> 中文：在所有情况下，用户工作流程都是相同的：

1.  activate the auxiliary attribute in the simulation
2.  configure its parameters
3.  use its name in an actor attribute list and/or a filter

中文：
1. 激活simulation中的辅助属性
2. 配置其参数
3. 在 actor 属性列表和/或 filter 中使用其名称

Example:

> 中文：例子：

``` python
aux = sim.activate_auxiliary_attribute(
    "InteractionCounterAttribute",
    "InteractionCount__compt",
)
aux.process_name = "compt"

phsp = sim.add_actor("PhaseSpaceActor", "phsp")
phsp.attributes = ["KineticEnergy", aux.name]

F = gate.GateFilterBuilder()
phsp.filter = F(aux.name) > 0
```

<a id="interactioncounterattribute-interactioncounterattribute"></a>
## InteractionCounterAttribute

**中文：InteractionCounterAttribute**

<a id="description-描述-29"></a>
### Description

**中文：描述**

Counts how often the current track has undergone a configured Geant4 process.

> 中文：计算当前轨道经历配置的Geant4过程的频率。

The user must provide:

> 中文：用户必须提供：

- `process_name`: name of the Geant4 process to count

中文：
- `process_name`：要计数的Geant4进程的名称

Optional:

> 中文：选修的：

- `propagate_from_parent_track`: if `True`, secondaries inherit the current counter snapshot from their parent at creation time

中文：
- `propagate_from_parent_track`：如果`True`，辅助节点在创建时从其父节点继承当前计数器快照

Example:

> 中文：例子：

``` python
aux = sim.activate_auxiliary_attribute(
    "InteractionCounterAttribute",
    "InteractionCount__compt",
)
aux.process_name = "compt"
```

<a id="reference-参考-31"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.auxiliary_attributes.InteractionCounterAttribute

> 中文：opengate.auxiliary_attributes.InteractionCounterAttribute

</div>

> 中文：</div>

> [!NOTE]
> The `ProcessDefinedStepInVolumeAttribute` "hidden actor" was recently (May 2026) replaced by the `auxiliary` actor. These docs will get corresponding updates soon.

> [!NOTE]
> `ProcessDefinedStepInVolumeAttribute`“隐藏actor”最近（2026 年 5 月）被`auxiliary`actor取代。这些文档很快就会得到相应的更新。

<a id="processdefinedstepinvolumeattributelegacy-processdefinedstepinvolumeattributelegacy-2"></a>
## ProcessDefinedStepInVolumeAttributeLegacy

**中文：ProcessDefinedStepInVolumeAttributeLegacy**

<a id="description-描述-30"></a>
### Description

**中文：描述**

Counts how often a configured process defined a step in a configured volume hierarchy for the current track.

> 中文：计算已配置进程在当前轨道的已配置volume层次结构中定义步骤的频率。

The user must provide:

> 中文：用户必须提供：

- `process_name`
- `volume_name`

中文：
- `process_name`
- `volume_name`

Optional:

> 中文：选修的：

- `propagate_from_parent_track`

中文：
- `propagate_from_parent_track`

This attribute is the auxiliary-attribute replacement for the old actor-based `ProcessDefinedStepInVolumeAttributeLegacy` helper.

> 中文：此属性是旧的基于 actor 的 `ProcessDefinedStepInVolumeAttributeLegacy` 帮助器的辅助属性替代品。

Example:

> 中文：例子：

``` python
aux = sim.activate_auxiliary_attribute(
    "ProcessDefinedStepInVolumeAttribute",
    "ProcessDefinedStep__compt__water_box",
)
aux.process_name = "compt"
aux.volume_name = "water_box"
```

<a id="lastprocessdefinedstepinvolumeattribute-lastprocessdefinedstepinvolumeattribute"></a>
## LastProcessDefinedStepInVolumeAttribute

**中文：LastProcessDefinedStepInVolumeAttribute**

<a id="description-描述-31"></a>
### Description

**中文：描述**

Stores the last non-transportation process that defined a step in the configured volume hierarchy for the current track.

> 中文：存储在当前轨道的已配置volume层次结构中定义步骤的最后一个非传输进程。

The user must provide:

> 中文：用户必须提供：

- `volume_name`

中文：
- `volume_name`

Optional:

> 中文：选修的：

- `propagate_from_parent_track`

中文：
- `propagate_from_parent_track`

Example:

> 中文：例子：

``` python
aux = sim.activate_auxiliary_attribute(
    "LastProcessDefinedStepInVolumeAttribute",
    "LastProcess__water_box",
)
aux.volume_name = "water_box"
```

<a id="reference-参考-32"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.auxiliary_attributes.LastProcessDefinedStepInVolumeAttribute

> 中文：opengate.auxiliary_attributes.LastProcessDefinedStepInVolumeAttribute

</div>

> 中文：</div>

<a id="lastinteractionpositioninvolumeattribute-lastinteractionpositioninvolumeattribute"></a>
## LastInteractionPositionInVolumeAttribute

**中文：LastInteractionPositionInVolumeAttribute**

<a id="description-描述-32"></a>
### Description

**中文：描述**

Stores the last interaction position seen on the current track inside the configured volume hierarchy. The stored position is taken from the pre-step point of a step whose defining process is not `Transportation`. If no qualifying interaction has been seen yet, the attribute returns `(NaN, NaN, NaN)`.

> 中文：存储在配置的volume层次结构内当前轨道上看到的最后一个交互位置。存储的位置取自定义过程不是`Transportation`的步骤的前步骤点。如果尚未看到符合条件的交互，则该属性返回`(NaN, NaN, NaN)`。

The user must provide:

> 中文：用户必须提供：

- `volume_name`

中文：
- `volume_name`

Optional:

> 中文：选修的：

- `propagate_from_parent_track`

中文：
- `propagate_from_parent_track`

Example:

> 中文：例子：

``` python
aux = sim.activate_auxiliary_attribute(
    "LastInteractionPositionInVolumeAttribute",
    "LastInteractionPosition__water_box",
)
aux.volume_name = "water_box"
```

<a id="reference-参考-33"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.auxiliary_attributes.LastInteractionPositionInVolumeAttribute

> 中文：opengate.auxiliary_attributes.LastInteractionPositionInVolumeAttribute

</div>

> 中文：</div>

<a id="unscatteredprimaryattribute-unscatteredprimaryattribute"></a>
## UnscatteredPrimaryAttribute

**中文：UnscatteredPrimaryAttribute**

<a id="description-描述-33"></a>
### Description

**中文：描述**

Exposes a flag indicating whether the current step belongs to an unscattered primary particle.

> 中文：公开一个标志，指示当前步骤是否属于未散射的初级粒子。

Returned values:

> 中文：返回值：

- `1`: unscattered primary
- `0`: otherwise

中文：
- `1`：不分散的初级
- `0`：否则

This attribute is getter-only and does not use persistent track storage.

> 中文：该属性仅具有 getter 属性，不使用持久轨道存储。

Example:

> 中文：例子：

``` python
aux = sim.activate_auxiliary_attribute(
    "UnscatteredPrimaryAttribute",
    "UnscatteredPrimaryAuxFlag",
)

F = gate.GateFilterBuilder()
actor.filter = F(aux.name) == 1
```

<a id="reference-参考-34"></a>
### Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.auxiliary_attributes.UnscatteredPrimaryAttribute

> 中文：opengate.auxiliary_attributes.UnscatteredPrimaryAttribute

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources.rst -->


<a id="details-sources-详细信息-sources"></a>
# Details: Sources

**中文：详细信息：Sources**


<!-- Source: user_guide_reference_sources_common_params.rst -->


<a id="common-parameters-常用参数-2"></a>
# Common parameters

**中文：常用参数**

Sources are the objects that create particles *ex nihilo*. The particles created from sources are called the *Event* in the Geant4 terminology, they got a *EventID* which is unique in a given *Run*.

> 中文：Sources 是创建粒子 *ex nihilo* 的对象。从sources创建的粒子在Geant4术语中被称为*EventID*，它们在给定的*运行*中是唯一的*EventID*。

Several sources can be defined and are managed at the same time. To add a source description to the simulation, you do:

> 中文：可以同时定义和管理多个sources。要将 source 描述添加到 simulation，您需要：

``` python
source1 = sim.add_source('GenericSource', 'source1')
source1.n = 100

source2 = sim.add_source('VoxelSource', 'source2')
source2.activity = 10 * g4_units.Bq
```

There are several source types, each one with different parameter. In this example, `source1.n` indicates that this source will generate 100 Events. The second source manages the time and will generate 10 Events per second, so according to the simulation run timing, a different number of Events will be generated.

> 中文：有多种 source 类型，每种类型都有不同的参数。在此示例中，`source1.n` 表示该source 将生成 100 个事件。第二个source管理时间，每秒生成10个事件，因此根据simulation运行计时，将生成不同数量的事件。

Information about the sources may be displayed with:

> 中文：有关 sources 的信息可能会显示为：

``` python
# Print all types of source
print(sim.dump_source_types())

# Print information about all sources
print(sim.dump_sources())
```

Some of the parameters are common to **all** types of sources, while others are specific to a certain type of source. Given a source `source`, use `print(source)` to display the source's parameters and their default values.

> 中文：一些参数是sources的**所有**类型所共有的，而其他参数则特定于特定类型的source。给定 source `source`，使用 `print(source)` 显示 source 的参数及其默认值。

Common parameters are:

> 中文：常用参数有：

- `attached_to`: the name of the volume to which the source is attached (`world` by default) in the hierarchy of volumes.\

中文：
- `attached_to`：volumes层次结构中source所附加的volume的名称（默认为`world`）。\
  See `volumes-reference-label` for more details.

> 中文：有关详细信息，请参阅`volumes-reference-label`。

- `position.translation`: list of 2 numerical values, e.g. `[0, 2 * cm, 3 * mm]`.\

中文：
- `position.translation`：2 个数值的列表，e.g。 `[0, 2 * cm, 3 * mm]`.\
  It defines the translation of the source with respect to the reference frame of the attached volume.\
  Note: the origin of the reference frame is always at the center of the shape in Geant4.

> 中文：它定义了 source 相对于所附 volume 的参考系的平移。\ 注意：参考系的原点始终位于 Geant4 中形状的中心。

- `rotation`: a 3×3 rotation matrix.\

中文：
- `rotation`: 3×3 旋转矩阵。\
  Rotation of the volume with respect to the attached volume.\
  We advocate the use of <span class="title-ref">scipy.spatial.transform.Rotation</span> to manage the rotation matrix.

> 中文：volume相对于附加的volume的旋转。\我们提倡使用<span class="title-ref">scipy.spatial.transform.Rotation</span>来管理旋转矩阵。

- `n`: the number (integer or a list) of particles to emit (the number of Geant4 Events).

- `activity`: the number (real, in Bq) of particle to emit per second.\

中文：
- `n`：要发射的粒子数量（整数或列表）（Geant4事件的数量）。

- `activity`：每秒发射的粒子数（实数，以 Bq 为单位）。\
  The number of Geant4 Events will depend on the simulation time.

> 中文：Geant4 事件的数量将取决于 simulation 时间。

If you want to start a multi-run simulation using the parameter n, you can provide a list of the number of particles to simulate for each run (see [test096](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source/test096_multi_run_simulation_using_n_generic_source.py))

> 中文：如果您想使用参数 n 启动多次运行 simulation，您可以提供每次运行模拟的粒子数量列表（请参阅 [test096](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source/test096_multi_run_simulation_using_n_generic_source.py)）

A minimal working example would be:

> 中文：一个最小的工作示例是：

``` python
source = sim.add_source("GenericSource", "mySource")
source.n = [10000, 150000, 36]

sim.run_timing_intervals = [[0, 1 * sec], [2 * sec, 2.5 * sec], [4 * sec, 5 * sec]]
```

Please note that sim.run_timing_intervals must have the same length as source.n. By default, all particles of a given run will be emitted at a timestamp equal to the minimum time of the corresponding timing interval.

> 中文：请注意，sim.run_timing_intervals 必须与source.n 具有相同的长度。默认情况下，给定运行的所有粒子将在等于相应计时间隔的最小时间的时间戳处发射。

<a id="coordinate-system-坐标系"></a>
## Coordinate system

**中文：坐标系**

The `~.opengate.sources.base.SourceBase.attached_to` option indicates the coordinate system of the source. By default, it is the world, but it is possible to attach a source to any volume. In that case, the coordinate system of all emitted particles will follow the given volume. Using `source.direction_relative_to_attached_volume = True` will make your source direction change following the rotation of that volume.

> 中文：`~.opengate.sources.base.SourceBase.attached_to`选项表示source的坐标系。默认情况下，它是世界，但可以将source附加到任何volume。在这种情况下，所有发射粒子的坐标系将遵循给定的volume。使用`source.direction_relative_to_attached_volume = True`将使你的source方向随着volume的旋转而改变。

<a id="reference-参考-35"></a>
## Reference

**中文：参考**

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.sources.base.SourceBase.attached_to

> 中文：opengate.sources.base.SourceBase.attached_to

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources_generic_source.rst -->


<a id="generic-source-通用source"></a>
# Generic source

**中文：通用source**

<a id="description-描述-34"></a>
## Description

**中文：描述**

The most commonly used type of source is called ''GenericSource''. It can be used to describe a large range of simple source types. With ‘GenericSource’, user must describe 1) particle type, 2) position, 3) direction and 4) energy, see the following example:

> 中文：最常用的 source 类型称为“GenericSource”。它可用于描述大量简单的source类型。对于“GenericSource”，用户必须描述 1) 粒子类型、2) 位置、3) 方向和 4) 能量，请参见以下示例：

``` python
from scipy.spatial.transform import Rotation  # used to describe a rotation matrix

MeV = gate.g4_units('MeV')
Bq = gate.g4_units('Bq')
source = sim.add_source('GenericSource', 'mysource')
source.attached_to = 'my_volume'
source.particle = 'proton'
source.activity = 10000 * Bq
source.position.type = 'box'
source.position.size = [4 * cm, 4 * cm, 4 * cm]
source.position.translation = [-3 * cm, -3 * cm, -3 * cm]
source.position.rotation = Rotation.from_euler('x', 45, degrees=True).as_matrix()
source.direction.type = 'iso'
source.energy.type = 'gauss'
source.energy.mono = 80 * MeV
source.energy.sigma_gauss = 1 * MeV
```

All parameters are stored into a dict-like structure (a Box). Particle can be ‘gamma’, ‘e+’, ‘e-’, ‘proton’ (all Geant4 names). The number of particles that will be generated by the source can be described by an activity `source.activity = 10 * MBq` or by a number of particle `source.n = 100`.

> 中文：所有参数都存储在类似字典的结构（Box）中。粒子可以是“gamma”、“e+”、“e-”、“质子”（所有 Geant4 名称）。 source 将生成的粒子数量可以通过活动 `source.activity = 10 * MBq` 或粒子数量 `source.n = 100` 来描述。

The positions from where the particles will be generated are defined by a shape (‘box’, ‘sphere’, ‘point’, ‘disc’), defined by several parameters (‘size’, ‘radius’) and orientation (‘rotation’, ‘center’). The direction are defined with ‘iso’, ‘momentum’, ‘focused’ and ‘histogram’. The energy can be defined by a single value (‘mono’) or Gaussian (‘gauss’).

> 中文：生成粒子的位置由形状（“盒子”、“球体”、“点”、“圆盘”）定义，由多个参数（“大小”、“半径”）和方向（“旋转”、“中心”）定义。方向由“iso”、“动量”、“聚焦”和“直方图”定义。能量可以用单个值（“mono”）或高斯（“gauss”）来定义。

Available shapes are: "sphere", "point", "box", "disc" and "cylinder".

> 中文：可用的形状有：“球体”、“点”、“盒”、“盘”和“圆柱”。

<a id="particle-type-颗粒类型"></a>
## Particle type

**中文：颗粒类型**

The particle type can be set to any valid Geant4 name (e.g. `"gamma"`, `"e+"`, `"e-"`", `"proton"`):

> 中文：粒子类型可以设置为任何有效的 Geant4 名称（e.g. `"gamma"`、`"e+"`、`"e-"`"、`"proton"`）：

``` python
source.particle = "gamma"
```

It is also possible to use ions with the key word "ion" followed by Z and A. Source of ion can be set with the following (see `test013`):

> 中文：也可以使用带有关键字“ion”后跟 Z 和 A 的离子。离子的 Source 可以通过以下设置（参见`test013`）：

``` python
source1 = sim.add_source('GenericSource, 'ion1')
source1.particle = 'ion 9 18'  # Fluorine18
source2 = sim.add_source('GenericSource, 'ion2')
source2.particle = 'ion 53 124'  # Iodine 124
```

Source of ion can be set with the following (see `test013`)

> 中文：离子的Source可以通过以下设置（参见`test013`）

``` python
source1 = sim.add_source('GenericSource, 'ion1')
source1.particle = 'ion 9 18'  # Fluorine18
source2 = sim.add_source('GenericSource, 'ion2')
source2.particle = 'ion 53 124'  # Iodine 124
```

Note that the ion will only be simulated if the decay is enabled.

> 中文：请注意，只有启用衰变时才会模拟离子。

``` python
sim.physics_manager.enable_decay = True
```

GATE also provide a `back_to_back` particle, which is an alias for colinear gamma pairs of 511 keV.

> 中文：GATE还提供了`back_to_back`粒子，它是511 keV共线伽马对的别名。

``` python
source.particle = "back_to_back"
```

<a id="particle-initial-position-粒子初始位置"></a>
## Particle initial position

**中文：粒子初始位置**

The positions from were the particles will be generated are defined by a shape (e.g. "point", "box", "sphere", "disc", "cylinder"), defined by several parameters ("size", "radius") and orientation ("rotation", "center"). A translation relative to the `attached_to` volume can also be set.

> 中文：生成粒子的位置由形状（e.g.“点”、“盒子”、“球体”、“圆盘”、“圆柱体”）定义，由多个参数（“大小”、“半径”）和方向（“旋转”、“中心”）定义。还可以设置相对于`attached_to`volume的翻译。

Here are some examples (mostly from `test010_generic_source.py`):

> 中文：以下是一些示例（主要来自`test010_generic_source.py`）：

``` python
source.position.type = "point"
source.position.translation = [0 * cm, 0 * cm, -30 * cm]
```

``` python
source.position.type = "sphere"
source.position.radius = 5 * mm
source.position.translation = [-3 * cm, 30 * cm, -3 * cm]
```

``` python
source.position.type = "disc"
source.position.radius = 5 * mm
source.position.translation = [6 * cm, 5 * cm, -30 * cm]
```

``` python
source.position.type = "box"
source.position.size = [4 * cm, 4 * cm, 4 * cm]
source.position.translation = [8 * cm, 8 * cm, 30 * cm]
```

``` python
source.position.type = "cylinder"
source.position.radius = 5 * mm
source.position.dz = 300 * mm / 2.0
source.position.translation = [8 * cm, 8 * cm, 30 * cm]
```

<a id="source-position-visualization-source位置可视化"></a>
## Source position visualization

**中文：Source位置可视化**

A `GenericSource` can draw a point cloud sampled from its position distribution in the Geant4 visualization scene. This is useful to check the source shape, translation, rotation, or attachment before running a large simulation.

> 中文：`GenericSource`可以绘制从其在Geant4可视化场景中的位置分布采样的点云。这对于在运行大型 simulation 之前检查 source 形状、平移、旋转或附件很有用。

The same method is also available for source classes that inherit from `GenericSource`. See source definitions [here](https://github.com/OpenGATE/opengate/tree/master/opengate/sources) for source inheritance details.

> 中文：同样的方法也适用于从 `GenericSource` 继承的 source 类。有关 source 继承的详细信息，请参阅[此处](https://github.com/OpenGATE/opengate/tree/master/opengate/sources) source 定义。

The following figure is generated from test file `test010_generic_source_visu.py`. It shows the position distribution of 5 different sources with different color:

> 中文：下图是从测试文件`test010_generic_source_visu.py`生成的。它用不同的颜色显示了5个不同的sources的位置分布：

<img src="figures/source_visualization.png" class="align-center" style="width:70.0%" alt="image" />

> 中文：<img src="figures/source_visualization.png" class="align-center" style="width:70.0%" alt="image" />

Enable simulation visualization and set the source visualization parameters before `sim.run()`:

> 中文：启用simulation可视化并在`sim.run()`之前设置source可视化参数：

``` python
sim.visu = True
sim.visu_type = "qt"

source = sim.add_source("GenericSource", "mysource")
source.position.type = "sphere"
source.position.radius = 5 * cm
source.visualization.count = 2000
source.visualization.color = "red"
source.visualization.size = 3
```

The visualization of the source is only available with `"qt"`.

> 中文：source 的可视化仅适用于`"qt"`。

The `count` parameter controls the number of sampled positions. Values larger than 10000 are reduced to 2000. The `size` parameter controls the screen size of the markers and must be in the range `(0, 20)`; otherwise the default value `3` is used.

> 中文：`count`参数控制采样位置的数量。大于 10000 的值将减少到 2000。`size` 参数控制标记的屏幕大小，并且必须在 `(0, 20)` 范围内；否则使用默认值`3`。

The `color` parameter can be one of `"white"`, `"grey"`, `"gray"`, `"black"`, `"brown"`, `"red"`, `"green"`, `"blue"`, `"cyan"`, `"magenta"`, or `"yellow"`. It can also be an RGB or RGBA list with components between 0 and 1:

> 中文：`color`参数可以是`"white"`、`"grey"`、`"gray"`、`"black"`、`"brown"`、`"red"`、`"green"`、`"blue"`、`"cyan"`、`"magenta"`或`"yellow"`之一。它也可以是 RGB 或 RGBA 列表，其组成部分介于 0 和 1 之间：

``` python
source.visualization.color = [0.0, 0.5, 1.0, 0.7]
```

This point cloud only represents the source initial position distribution at initialization time. If the source is attached to a volume that moves during the run, this visualization does not show the updated source distribution after the volume movement.

> 中文：该点云仅代表初始化时的source初始位置分布。如果 source 附加到在运行期间移动的 volume，则此可视化不会显示 volume 移动后更新的 source 分布。

<a id="particle-initial-direction-粒子初始方向"></a>
## Particle initial direction

**中文：粒子初始方向**

- `direction.type = 'iso'` assigns directions to primary particles based on 𝜃 and 𝜙 angles in a [spherical coordinate system](https://en.wikipedia.org/wiki/Spherical_coordinate_system). By default, 𝜃 varies from 0° to 180° and 𝜙 varies from 0° to 360° (such that any direction is possible). You can define the 𝜃 and 𝜙 ranges with minimum and maximum values as follows:

中文：
- `direction.type = 'iso'` 根据 [球坐标系](https://en.wikipedia.org/wiki/Spherical_coordinate_system) 中的 𝜃 和 𝜙 角度为初级粒子指定方向。默认情况下，𝜃 从 0° 到 180° 变化，𝜙 从 0° 到 360° 变化（这样任何方向都是可能的）。您可以定义 𝜃 和 𝜙 范围的最小值和最大值，如下所示：

  ``` python
  source.direction.type = "iso"
  source.direction.theta = [0, 10 * deg]
  source.direction.phi = [0, 90 * deg]
  ```

> 中文：``` python source.direction.type = "iso" source.direction.theta = [0, 10 * deg] source.direction.phi = [0, 90 * deg] ```

Geant4 defines the direction as: - x = -sin𝜃 cos𝜙; - y = -sin𝜃 sin𝜙; - z = -cos𝜃.

> 中文：Geant4 定义方向为： - x = -sin𝜃 cos𝜙； - y = -sin𝜃 sin𝜙; - z = -cos𝜃。

So 𝜃 is the angle in XOZ plane, from -Z to -X; and 𝜙 is the angle in XOY plane from -X to -Y.

> 中文：所以 𝜃 是 XOZ 平面中从 -Z 到 -X 的角度； 𝜙 是 XOY 平面中从 -X 到 -Y 的角度。

<img src="figures/thetaphi.png" class="align-center" style="width:70.0%" alt="image" />

> 中文：<img src="figures/thetaphi.png" class="align-center" style="width:70.0%" alt="image" />

- `direction.type = 'momentum'` specifies a fixed direction for the primary particles using a momentum vector \[x, y, z\].

中文：
- `direction.type = 'momentum'` 使用动量向量 \[x, y, z\] 指定初级粒子的固定方向。

  ``` python
  source.direction.type = "momentum"
  source.direction.momentum = [0,0,1]
  ```

> 中文：``` python source.direction.type = "momentum" source.direction.momentum = [0,0,1] ```

- `direction.type = 'focused'` configures the primary particles to be emitted such that they converge towards a specified focus point. The focus point is set using a coordinate array \[x, y, z\] that defines its position.

中文：
- `direction.type = 'focused'` 配置要发射的初级粒子，使其会聚到指定的焦点。焦点是使用定义其位置的坐标数组 \[x, y, z\] 设置的。

  ``` python
  source.position.type = "disc"
  source.position.radius = 2 * cm
  source.direction.type = "focused"
  source.direction.focus_point = [1 * cm, 2 * cm, 3 * cm]
  ```

> 中文：``` python source.position.type = "disc" source.position.radius = 2 * cm source.direction.type = "focused" source.direction.focus_point = [1 * cm, 2 * cm, 3 * cm] ```

- `direction.type = 'histogram'`, same as `'iso'`, but allows you to emit primary particles with directional distributions weighted by custom-defined histograms for 𝜃 (theta) and 𝜙 (phi) angles.

中文：
- `direction.type = 'histogram'`，与`'iso'`相同，但允许您发射初级粒子，其方向分布由自定义定义的 𝜃 (theta) 和 𝜙 (phi) 角度直方图加权。

  ``` python
  source.direction.type = "histogram"
  source.direction.histogram_theta_weights = [1]
  source.direction.histogram_theta_angles = [80 * deg, 100 * deg]
  source.direction.histogram_phi_weights = [0.3, 0.5, 1, 0.5, 0.3]
  source.direction.histogram_phi_angles = [60 * deg, 70 * deg, 80 * deg, 100 * deg, 110 * deg, 120 * deg]
  ```

> 中文：``` python source.direction.type = "histogram" source.direction.histogram_theta_weights = [1] source.direction.histogram_theta_angles = [80 * deg, 100 * deg] source.direction.histogram_phi_weights = [0.3, 0.5, 1, 0.5, 0.3] source.direction.histogram_phi_angles = [60 * deg, 70 * deg, 80 * deg, 100 * deg, 110 * deg, 120 * deg] ```

See figure below, left:

> 中文：见下图左：

``` python
# Example A
source.direction.type = "histogram"
source.direction.histogram_phi_angles = [70 * deg, 110 * deg]
source.direction.histogram_phi_weights = [1]
```

See figure below, right:

> 中文：见下图右：

``` python
# Example B
source.direction.type = "histogram"
source.direction.histogram_phi_angles = [70 * deg, 80 * deg, 90 * deg, 100 * deg, 110 * deg]
source.direction.histogram_phi_weights = [1, 0, 1, 0]
```

<img src="figures/generic_source_direction_histogram_a.png" style="width:49.6%" alt="image" />

> 中文：<img src="figures/generic_source_direction_histogram_a.png" style="width:49.6%" alt="image" />

<img src="figures/generic_source_direction_histogram_b.png" style="width:49.6%" alt="image" />

> 中文：<img src="figures/generic_source_direction_histogram_b.png" style="width:49.6%" alt="image" />

Using `source.direction_relative_to_attached_volume = True` will make your source direction change following the rotation of that volume.

> 中文：使用`source.direction_relative_to_attached_volume = True`将使你的source方向随着volume的旋转而改变。

<a id="polarization-极化"></a>
## Polarization

**中文：极化**

`polarization = '[1, 0, 0]'` assigns a polarization to primary particles (gamma). The polarization is defined in the particle coordinate system with the [Stokes parameters](https://en.wikipedia.org/wiki/Stokes_parameters) \[Q, U, V\]. Do not forget to use an adequate physics list. You can define the polarization as follows:

> 中文：`polarization = '[1, 0, 0]'` 为初级粒子（伽玛）分配偏振。偏振在粒子坐标系中通过 [斯托克斯参数](https://en.wikipedia.org/wiki/Stokes_parameters) \[Q, U, V\] 定义。不要忘记使用足够的物理列表。您可以按如下方式定义偏振：

> ``` python
> source.polarization = [1, 0, 0] # linear polarization (horizontal)
> source.polarization = [-1, 0, 0] # linear polarization (vertical)
> source.polarization = [0, 1, 0] # linear polarization (45°)
> source.polarization = [0, -1, 0] # linear polarization (-45°)
> source.polarization = [0, 0, 1] # circular polarization (right)
> source.polarization = [0, 0, -1] # circular polarization (left)
> source.polarization = [0, 0, 0] # unpolarized
> sim.physics_manager.physics_list_name = "G4EmLivermorePolarizedPhysics"
> ```

> ```` 蟒蛇
> source.polarization = [1, 0, 0] # 线性偏振（水平）
> source.polarization = [-1, 0, 0] # 线性偏振（垂直）
> source.polarization = [0, 1, 0] # 线性偏振 (45°)
> source.polarization = [0, -1, 0] # 线性偏振 (-45°)
> source.polarization = [0, 0, 1] # 圆偏振（右）
> source.polarization = [0, 0, -1] # 圆偏振（左）
> source.polarization = [0, 0, 0] # 非极化
> sim.physics_manager.physics_list_name =“G4EmLivermorePolarizedPhysics”
> ````

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.sources.generic.GenericSource.polarization

> 中文：opengate.sources.generic.GenericSource.polarization

</div>

> 中文：</div>

<a id="acceptance-angle-接受角"></a>
## Acceptance Angle

**中文：接受角**

It is possible to configure an `angular_acceptance` on the direction of a source. This mechanism controls which particles are accepted based on their direction relative to one or more `target_volumes`. Two checks can be enabled independently and combined:

> 中文：可以在 source 的方向上配置 `angular_acceptance`。这一机制根据粒子相对于一个或多个`target_volumes`的方向来控制哪些粒子被接受。两项检查可以独立启用或组合启用：

- `enable_intersection_check`: accepts the particle only if its trajectory intersects the target volume(s). This is useful for SPECT imaging to limit particle creation to those that have a chance of reaching the detector.
- `enable_angle_check`: accepts the particle only if its direction lies within a given angular tolerance relative to a reference vector.

中文：
- `enable_intersection_check`：仅当粒子的轨迹与目标volume(s)相交时才接受粒子。这对于 SPECT 成像非常有用，可将粒子产生限制为那些有机会到达探测器的粒子。
- `enable_angle_check`：仅当粒子的方向位于相对于参考向量的给定角度公差内时才接受粒子。

The behavior when a particle fails a check is controlled by `policy`:

> 中文：粒子检查失败时的行为由`policy`控制：

- `"Rejection"` with `skip_policy="ZeroEnergy"`: the particle is kept but its energy is set to 0 (not tracked). This preserves consistency with the required activity and timestamps — no solid angle scaling is needed.
- `"Rejection"` with `skip_policy="SkipEvents"`: the event is discarded and retried. Slightly faster but the total number of events becomes unpredictable.
- `"ForceDirection"`: the particle direction is forced toward the target volume.

中文：
- `"Rejection"` 和 `skip_policy="ZeroEnergy"`：保留粒子，但其能量设置为 0（不跟踪）。这可以保持与所需活动和时间戳的一致性——不需要立体角缩放。
- `"Rejection"` 和 `skip_policy="SkipEvents"`：该事件被丢弃并重试。速度稍快一些，但事件总数变得不可预测。
- `"ForceDirection"`：粒子方向被迫朝向目标volume。

Example using intersection check with rejection (ZeroEnergy):

> 中文：使用交叉检查和拒绝的示例（ZeroEnergy）：

``` python
source = sim.add_source("GenericSource", "mysource")
source.direction.angular_acceptance.policy = "Rejection"
source.direction.angular_acceptance.skip_policy = "ZeroEnergy"
source.direction.angular_acceptance.target_volumes = ["spect_detector"]
source.direction.angular_acceptance.enable_intersection_check = True
```

Example combining intersection and angle checks:

> 中文：结合相交和角度检查的示例：

``` python
source = sim.add_source("GenericSource", "mysource")
source.direction.angular_acceptance.policy = "Rejection"
source.direction.angular_acceptance.skip_policy = "SkipEvents"
source.direction.angular_acceptance.target_volumes = ["spect_detector"]
source.direction.angular_acceptance.enable_intersection_check = True
source.direction.angular_acceptance.enable_angle_check = True
source.direction.angular_acceptance.angle_check_reference_vector = [0, 0, -1]
source.direction.angular_acceptance.angle_tolerance_max = 20 * sim.unit.deg
```

See for example `test028` test files for more details (in particular `test028_ge_nm670_spect_4_acc_angle_helpers.py`).

> 中文：有关更多详细信息，请参阅例如`test028`测试文件（特别是`test028_ge_nm670_spect_4_acc_angle_helpers.py`）。

For details on how Geant4 defines particle directions using 𝜃 and 𝜙 angles, see the [Particle initial direction](#particle-initial-direction) section.

> 中文：有关 Geant4 如何使用 𝜃 和 𝜙 角度定义粒子方向的详细信息，请参阅[粒子初始方向](#article-initial-direction) 部分。

> [!NOTE]
> **Historical note:**
>
> - Until **March 2022**, this feature was called `angle_acceptance_volume` with a different structure.
>
> - From **March 2022 to November 2025**, it was called `acceptance_angle` (i.e. `source.direction.acceptance_angle`), with properties `volumes`, `intersection_flag`, `normal_flag`, `normal_vector`, and `normal_tolerance`.
>
> - From **November 2025** onwards, it was renamed to `angular_acceptance` and the properties were refactored:
>
>   | `acceptance_angle` property (pre Nov 2025) | `angular_acceptance` property (current) |
>   |----|----|
>   | `volumes` | `target_volumes` |
>   | `intersection_flag` | `enable_intersection_check` |
>   | `normal_flag` | `enable_angle_check` |
>   | `normal_vector` | `angle_check_reference_vector` |
>   | `normal_tolerance` | `angle_tolerance_max` |
>   | *(implicit)* | `policy` (`"Rejection"` or `"ForceDirection"`) |

> [!NOTE]
> **历史注释：**
>
> - 直到 **2022 年 3 月**，此功能被称为 `angle_acceptance_volume`，具有不同的结构。
>
> - 从**2022年3月到2025年11月**，它被称为`acceptance_angle`（i.e.`source.direction.acceptance_angle`），具有属性`volumes`、`intersection_flag`、`normal_flag`、`normal_vector`和`normal_tolerance`。
>
> - 从**2025年11月**开始，它被重命名为`angular_acceptance`，并且属性被重构：
>
> | `acceptance_angle` 财产（2025 年 11 月之前）| `angular_acceptance` 财产（当前）|
> |----|----|
> | `volumes`| `target_volumes` |
> | `intersection_flag`| `enable_intersection_check` |
> | `normal_flag`| `enable_angle_check` |
> | `normal_vector`| `angle_check_reference_vector` |
> | `normal_tolerance`| `angle_tolerance_max` |
> | *（隐式）* | `policy`（`"Rejection"`或`"ForceDirection"`）|

<a id="half-life-半衰期"></a>
## Half-life

**中文：半衰期**

You can instruct GATE to decrease the activity according to an exponential decay by setting the parameter `~.opengate.sources.base.SourceBase.half_life`. Example:

> 中文：您可以通过设置参数`~.opengate.sources.base.SourceBase.half_life`来指示GATE根据指数衰减来降低活性。例子：

``` python
source = sim.add_source('GenericSource, 'mysource')
source.half_life = 60 * gate.g4_units.s
```

Note1: If you set a run_timing_intervals starting at t \> 0, the activity set in the source is the activity at t=0.

> 中文：注 1：如果设置从 t \> 0 开始的run_timing_intervals，则source中设置的活动是 t=0 时的活动。

Note2: If you do not set the half_life for an ion, G4 will use it's own value. Moreover, if you set a run_timing_intervals, by default you the source will decrease without taking into account the run_timing_intervals. To restrict the decay to the run_timing_intervals, you can set the parameter:

> 中文：注意2：如果您没有为离子设置half_life，G4 将使用它自己的值。此外，如果您设置了run_timing_intervals，默认情况下，source将会减少，而不考虑run_timing_intervals。要将衰减限制在run_timing_intervals，可以设置参数：

``` python
sim.run_timing_intervals = [[18 * sec, 28 * sec]]
source.user_particle_life_time = 0
```

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.sources.generic.GenericSource.half_life

> 中文：opengate.sources.generic.GenericSource.half_life

</div>

> 中文：</div>

<a id="time-activity-curves-tac-时间活动曲线-tac"></a>
## Time Activity Curves (TAC)

**中文：时间活动曲线 (TAC)**

Alternatively, user can provide a TAC (Time Activity Curve) by means of two vectors (times and activities):

> 中文：或者，用户可以通过两个向量（时间和活动）提供TAC（时间活动曲线）：

``` python
starting_activity = 1000 * Bq
half_life = 2 * sec
times = np.linspace(0, 10, num=500, endpoint=True) * sec
decay = np.log(2) / half_life
activities = [starting_activity * np.exp(-decay * t) for t in times]
source.tac_times = times
source.tac_activities = activities
```

During the simulation, the activity of this source will be updated according to the current simulation time with a linear interpolation of this TAC. If the simulation time is before the first time or above the last one in the `times` vector, the activity is considered as zero. The number of elements in the `times` linspace (here 500) defined the accuracy of the TAC. See example `test052`.

> 中文：在simulation期间，该source的活动将根据当前simulation时间以及该TAC的线性插值进行更新。如果simulation时间在`times`向量中的第一个时间之前或最后一个时间之上，则活动被视为零。 `times` linspace 中的元素数量（此处为 500）定义了 TAC 的准确性。参见示例`test052`。

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.sources.generic.GenericSource.tac_times

> 中文：opengate.sources.generic.GenericSource.tac_times

</div>

> 中文：</div>

<div class="autoproperty">

> 中文：<div 类=“自动属性”>

opengate.sources.generic.GenericSource.tac_activities

> 中文：opengate.sources.generic.GenericSource.tac_activities

</div>

> 中文：</div>

<a id="energy-活力"></a>
## Energy

**中文：活力**

<a id="mono-单核细胞增多症"></a>
### Mono

**中文：单核细胞增多症**

`energy.type = "mono"` corresponds to a single energy value to be used for every particle.

> 中文：`energy.type = "mono"` 对应于每个粒子使用的单个能量值。

``` python
source.energy.type = "mono"
source.energy.mono = 1 * MeV
```

<a id="range-范围"></a>
### Range

**中文：范围**

`energy.type = "range"` corresponds to a range of energy values between `min_energy` and `max_energy` with a uniform random distribution.

> 中文：`energy.type = "range"`对应于`min_energy`和`max_energy`之间的能量值范围，具有均匀随机分布。

``` python
source.energy.type = "range"
source.energy.min_energy = 3 * keV
source.energy.max_energy = 57 * keV
```

<a id="gauss-高斯"></a>
### Gauss

**中文：高斯**

`energy.type = "gauss"` allows to produce particles according to a normal distribution with:

> 中文：`energy.type = "gauss"` 允许根据正态分布产生粒子：

- μ = `source.energy.mono`
- σ = `source.energy.sigma_gauss`

中文：
- μ = `source.energy.mono`
- σ = `source.energy.sigma_gauss`

``` python
source.energy.type = "gauss"
source.energy.mono = 140 * MeV
source.energy.sigma_gauss = 10 * MeV
```

<a id="spectra-光谱"></a>
### Spectra

**中文：光谱**

**Discrete energy spectrum**

> 中文：**离散能谱**

One can configure a generic source to produce particles with energies depending on weights. To do so, one must provide two lists of the same size: one for energies, one for weights. Each energy is associated to the corresponding weight. Probabilities are derived from weights simply by normalizing the weights list.

> 中文：人们可以配置通用的source来产生能量取决于权重的粒子。为此，必须提供两个相同大小的列表：一个用于能量，一个用于重量。每个能量都与相应的权重相关联。只需通过标准化权重列表即可从权重导出概率。

1252 isotopes spectra are provided through the <span class="title-ref">get_spectrum</span> function:

> 中文：1252 个同位素光谱通过 <span class="title-ref">get_spectrum</span> 函数提供：

``` python
spectrum = gate.sources.utility.get_spectrum("Lu177", spectrum_type, database="icrp107")
```

where `spectrum_type` is one of "gamma", "beta-", "beta+", "alpha", "X", "neutron", "auger", "IE", "alpha recoil", "annihilation", "fission", "betaD", "b-spectra". From this list, only b-spectra is histogram based (see next section), the rest are discrete. `database` can be "icrp107" or "radar".

> 中文：其中`spectrum_type`是“伽马”、“β-”、“β+”、“α”、“X”、“中子”、“螺旋钻”、“IE”、“α反冲”、“湮灭”、“裂变”、“βD”、“b谱”之一。从这个列表中，只有 b 谱是基于直方图的（参见下一节），其余的都是离散的。 `database` 可以是“icrp107”或“雷达”。

ICRP107 data comes from [\[ICRP, 2008. Nuclear Decay Data for Dosimetric Calculations. ICRP Publication 107. Ann. ICRP 38\]](https://www.icrp.org/publication.asp?id=ICRP%20Publication%20107) with the data from the [\[Supplemental material\]](https://journals.sagepub.com/doi/suppl/10.1177/ANIB_38_3). [\[Direct link to the zipped data\]](https://journals.sagepub.com/doi/suppl/10.1177/ANIB_38_3/suppl_file/P107JAICRP_38_3_Nuclear_Decay_Data_suppl_data.zip)

> 中文：ICRP107 数据来自 [\[ICRP, 2008. 用于剂量计算的核衰变数据。 ICRP 出版物 107。安。 ICRP 38\]](https://www.icrp.org/publication.asp?id=ICRP%20Publication%20107) 以及 [\[补充材料\]](https://journals.sagepub.com/doi/suppl/10.1177/ANIB_38_3) 中的数据。 [\[直接链接到压缩数据\]](https://journals.sagepub.com/doi/suppl/10.1177/ANIB_38_3/suppl_file/P107JAICRP_38_3_Nuclear_Decay_Data_suppl_data.zip)

The source can be configured like this:

> 中文：source 可以这样配置：

``` python
source = sim.add_source("GenericSource", "source")
source.particle = "gamma"
source.energy.type = "spectrum_discrete"
source.energy.spectrum_energies = spectrum.energies
source.energy.spectrum_weights = spectrum.weights
```

For example, using this:

> 中文：例如，使用这个：

``` python
source.energy.spectrum_energies = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8]
source.energy.spectrum_weights = [0.2, 0.4, 0.6, 0.8, 1.0, 0.8, 0.6, 0.4, 0.2]
```

The produced particles will follow this pattern:

> 中文：产生的粒子将遵循以下模式：

<img src="figures/generic_source_spectrum_discrete.png" class="align-center" style="width:70.0%" alt="image" />

> 中文：<img src="figures/generic_source_spectrum_discrete.png" class="align-center" style="width:70.0%" alt="image" />

**Histogram for beta spectrum**

> 中文：**β 谱直方图**

One can configure a generic source to produce particles with energies according to a given histogram. Histograms are defined in the same way as <span class="title-ref">numpy</span>, using bin edges and histogram values.

> 中文：人们可以配置通用的source来根据给定的直方图产生具有能量的粒子。直方图的定义方式与 <span class="title-ref">numpy</span> 相同，使用 bin 边缘和直方图值。

Several spectra are provided through the <span class="title-ref">get_spectrum</span> function. You can use icrp107 data, or radar data. Radar data comes from [\[doseinfo-radar\]](https://www.doseinfo-radar.com/RADARDecay.html) ([\[direct link to the excel file\]](https://www.doseinfo-radar.com/BetaSpec.zip)).

> 中文：通过 <span class="title-ref">get_spectrum</span> 函数提供了多个光谱。您可以使用 icrp107 数据或雷达数据。雷达数据来自 [\[doseinfo-radar\]](https://www.doseinfo-radar.com/RADARDecay.html)（[\[直接链接到 excel 文件\]](https://www.doseinfo-radar.com/BetaSpec.zip)）。

``` python
spectrum = gate.sources.utility.get_spectrum("Lu177", "beta-", database="radar")
```

The source can be configured like this:

> 中文：source 可以这样配置：

``` python
source = sim.add_source("GenericSource", "source")
source.particle = "e-"
source.energy.type = "spectrum_histogram"
source.energy.spectrum_energy_bin_edges = spectrum.energy_bin_edges
source.energy.spectrum_weights = spectrum.weights
```

For example, using this (which is what you get from <span class="title-ref">get_spectrum("Lu177", "beta-", database="radar")</span>):

> 中文：例如，使用这个（这是你从<span class="title-ref">get_spectrum("Lu177", "beta-", database="radar")</span>得到的）：

``` python
source.energy.spectrum_energy_bin_edges = [
 0.0, 0.0249, 0.0497, 0.0746, 0.0994, 0.1243, 0.1491,
 0.174, 0.1988, 0.2237, 0.2485, 0.2734, 0.2983, 0.3231,
 0.348, 0.3728, 0.3977, 0.4225, 0.4474, 0.4722, 0.497,
]
source.energy.spectrum_weights = [
 0.135, 0.122, 0.109, 0.0968, 0.0851, 0.0745, 0.0657,
 0.0588, 0.0522, 0.0456, 0.0389, 0.0324, 0.0261, 0.0203,
 0.015, 0.0105, 0.00664, 0.00346, 0.00148, 0.000297,
]
```

The produced particles will follow this pattern:

> 中文：产生的粒子将遵循以下模式：

<img src="figures/generic_source_spectrum_histogram.png" class="align-center" style="width:70.0%" alt="image" />

> 中文：<img src="figures/generic_source_spectrum_histogram.png" class="align-center" style="width:70.0%" alt="image" />

**Interpolation**

> 中文：**插值**

Not yet available in GATE.

> 中文：GATE 中尚未提供。

<a id="predefined-energy-spectrum-for-beta-的预定义能谱"></a>
### Predefined energy spectrum for beta+

**中文：β+ 的预定义能谱**

There is some predefined energy spectrum of positron (e+):

> 中文：正电子 (e+) 有一些预定义的能谱：

``` python
source = sim.add_source('GenericSource, 'Default')
source.particle = 'e+'
source.energy.type = 'F18'  # F18 or Ga68 or C11 ...
```

It means the positrons will be generated following the (approximated) energy spectrum of the F18 ion. Source code is `GateSPSEneDistribution.cpp`. Energy spectrum for beta+ emitters are available : F18, Ga68, Zr89, Na22, C11, N13, O15, Rb82. See <http://www.lnhb.fr/nuclear-data/module-lara>. One example is available in `test031`.

> 中文：这意味着正电子将按照 F18 离子的（近似）能谱产生。 Source代码是`GateSPSEneDistribution.cpp`。提供 beta+ 发射体的能谱：F18、Ga68、Zr89、Na22、C11、N13、O15、Rb82。参见<http://www.lnhb.fr/nuclear-data/module-lara>。 `test031` 中提供了一个示例。

<a id="confined-source-受限source"></a>
## Confined source

**中文：受限source**

There is a `confine` option that allows to generate particles only if their starting position is within a given volume. See `phantom_nema_iec_body` in the contrib folder. Note that the source volume MUST be larger than the volume it is confined in. Also, note that no particle source will be generated in the daughters of the confine volume.

> 中文：有一个 `confine` 选项，仅当粒子的起始位置位于给定的 volume 内时才允许生成粒子。请参阅 contrib 文件夹中的`phantom_nema_iec_body`。请注意，source volume MUST 大于其所限制的 volume。另外，请注意，在 volume 的子区域中不会生成粒子 source。

All options have a default values and can be printed with `print(source)`.

> 中文：所有选项都有默认值，并且可以打印`print(source)`。

This example confines a Xe133 source within a Trd volume (see `volumes-reference-label`) named "leftLung":

> 中文：此示例将 Xe133 source 限制在名为“leftLung”的 Trd volume（参见`volumes-reference-label`）内：

``` python
myConfSource = sim.add_source("GenericSource", "myConfSource")
myConfSource.attached_to = "leftLung"
myConfSource.particle = "ion 54 133"
myConfSource.position.type = "box"
myConfSource.position.size = sim.volume_manager.volumes[myConfSource.attached_to].bounding_box_size
myConfSource.position.confine = "leftLung"
myConfSource.direction.type = "iso"
myConfSource.activity = 1000 * Bq
```

<a id="reference-参考-36"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.generic.GenericSource

> 中文：opengate.sources.generic.GenericSource

</div>

> 中文：</div>

<a id="confine-source-to-detector-volumes-将-source-限制在探测器-volumes-内"></a>
# Confine Source to Detector Volumes

**中文：将 Source 限制在探测器 Volumes 内**

OpenGATE allows for the simulation of intrinsic radioactivity within detector materials, such as the natural background radiation arising from Lutetium-176 in LSO/LYSO crystals.

> 中文：OpenGATE允许检测器材料内的simulation固有放射性，例如LSO/LYSO晶体中的镥176产生的自然背景辐射。

This functionality is achieved by defining a radioactive source and explicitly **confining** its spatial distribution to specific volumes within the detector geometry (e.g., the `Crystal` volume). Rather than defining a point source, the simulation generates events stochastically throughout the specified physical volume.

> 中文：此功能是通过定义放射性source并明确**限制**其空间分布到探测器几何结构内的特定volumes（e.g.、`Crystal`volume）来实现的。 simulation不是定义点source，而是在指定的物理volume中随机生成事件。

> [!NOTE]
> This strategy relies on defining the final layer of the geometry hierarchy as a single, non-repeated volume. This specific volume is then used as the target for source confinement, allowing the simulation to automatically generate the source within every repeated instance of the detector element throughout the entire scanner.

> [!NOTE]
> 该策略依赖于将几何层次结构的最后一层定义为单个、不重复的volume。然后，这个特定的volume被用作source限制的目标，允许simulation在整个扫描仪中探测器元件的每个重复实例内自动生成source。

<a id="reference-implementation-参考实现"></a>
## Reference Implementation

**中文：参考实现**

For a comprehensive demonstration of how to define a hierarchical PET scanner geometry and confine the source to crystal volumes, please refer to the following test script:

> 中文：如需全面演示如何定义分层PET扫描仪几何形状并将source限制为晶体volumes，请参阅以下测试脚本：

`tests/src/source/testXXX_source_confine_in_the_detector_volume.py`

> 中文：`tests/src/source/testXXX_source_confine_in_the_detector_volume.py`


<!-- Source: user_guide_reference_sources_voxel_source.rst -->


<a id="voxelized-source-voxelizedsource"></a>
# Voxelized source

**中文：Voxelizedsource**

<a id="description-描述-35"></a>
## Description

**中文：描述**

A voxelized source can be created as follows:

> 中文：可以按如下方式创建体素化source：

``` python
source = sim.add_source('VoxelSource', 'vox')
source.particle = 'e-'
source.activity = 4000 * Bq
source.image = 'an_activity_image.mhd'
source.direction.type = 'iso'
source.energy.mono = 100 * keV
source.attached_to = 'my_volume_name'
```

This code create a voxelized source. The 3D activity distribution is read from the given image. This image is internally normalized such that the sum of all pixels values is 1, leading to a 3D probability distribution. Particles will be randomly located somewhere in the image according to this probability distribution. Note that once an activity voxel is chosen from this distribution, the location of the particle inside the voxel is performed uniformly. In the given example, 4 kBq of electrons of 140 keV will be generated.

> 中文：此代码创建体素化的source。 3D 活动分布是从给定图像中读取的。该图像经过内部归一化，使得所有像素值的总和为 1，从而形成 3D 概率分布。粒子将根据此概率分布随机位于图像中的某个位置。请注意，一旦从该分布中选择了活动体素，体素内的粒子的位置就会被均匀地执行。在给定的示例中，将产生 4 kBq 140 keV 的电子。

The voxel image is therefore used as a relative spatial activity distribution for position sampling. Scaling all voxel values by the same constant does not change the total emitted activity; it leaves the same normalized spatial distribution. The total source strength is controlled separately by `activity`, `half_life`, or `n`.

> 中文：因此，体素图像被用作位置采样的相对空间活动分布。按相同常数缩放所有体素值不会改变总发射活动；它留下相同的标准化空间分布。 source 总强度由 `activity`、`half_life` 或 `n` 分别控制。

The activity image can also be made dynamic from one run to the next with `source.add_dynamic_parametrisation(image=[...])`. See `user_guide_dynamic_parametrisations`.

> 中文：还可以使用 `source.add_dynamic_parametrisation(image=[...])` 使活动图像从一次运行到下一次运行都是动态的。参见`user_guide_dynamic_parametrisations`。

Like all objects, by default, the source is located according to the coordinate system of its attached_to volume. For example, if the attached_to volume is a box, it will be the center of the box. If it is a voxelized volume (typically a CT image), it will the **center** of this image: the image own coordinate system (ITK’s origin) is not considered here. If you want to align a voxelized activity with a CT image that have the same coordinate system you should compute the correct translation. This is done by the function `opengate.image.get_translation_between_images_center`. See the contrib example `dose_rate.py`.

> 中文：与所有对象一样，默认情况下，source 根据其 attached_to volume 的坐标系定位。例如，如果attached_tovolume是一个盒子，它将是盒子的中心。如果它是体素化的volume（通常是CT图像），它将是该图像的**中心**：此处不考虑图像自己的坐标系（ITK的原点）。如果您想要将体素化活动与具有相同坐标系的 CT 图像对齐，您应该计算正确的平移。这是由函数`opengate.image.get_translation_between_images_center`完成的。请参阅贡献示例`dose_rate.py`。

![image](../figures/image_coord_system.png)

<a id="reference-参考-37"></a>
## Reference

**中文：参考**

<div class="autofunction">

> 中文：<div 类=“自动功能”>

opengate.image.get_translation_between_images_center

> 中文：opengate.image.get_translation_between_images_center

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources_ion_pencil_beam_source.rst -->


<a id="ion-pencil-beam-source-离子笔束source"></a>
# Ion Pencil Beam Source

**中文：离子笔束Source**

<a id="description-描述-36"></a>
## Description

**中文：描述**

The `~.opengate.sources.beamsources.IonPencilBeamSource` inherits from the `~.opengate.sources.generic.GenericSource` and retains therefore the same input parameters. The main difference consists in the sampling of the position and direction of the particles, which are not sampled independently, but are correlated. In fact, the Pencil Beam source is meant to describe a beam that can converge or diverge. This behaviour is modeled according to the Fermi-Eyges theory (Techniques of Proton Radiotherapy: Transport Theory B. Gottschalk May 1, 2012), that describes the correlated momentum spread of the particle with 4 parameters (each for x and y direction, assuming a beam directed as z):

> 中文：`~.opengate.sources.beamsources.IonPencilBeamSource` 继承自`~.opengate.sources.generic.GenericSource`，因此保留相同的输入参数。主要区别在于粒子位置和方向的采样，它们不是独立采样的，而是相关的。事实上，笔形光束source旨在描述可以会聚或发散的光束。此行为根据 Fermi-Eyges 理论（质子放射治疗技术：传输理论 B. Gottschalk，2012 年 5 月 1 日）建模，该理论描述了具有 4 个参数的粒子的相关动量扩散（每个参数针对 x 和 y 方向，假设光束方向为 z）：

- spot size 𝜎
- divergence 𝜃
- emittance 𝜀
- convergence flag \[1,0\]

中文：
- 光斑尺寸𝜎
- 分歧 𝜃
- 发射度 𝜀
- 收敛标志\[1,0\]

The parameters must satisfy the condition:

> 中文：参数必须满足条件：

``` python
pi * sigma * theta >= epsilon
```

<figure>
<img src="https://github.com/OpenGATE/opengate/assets/74096483/8b3d2077-b9e8-4d39-b027-3fa2089b597d" alt="image" />
<figcaption aria-hidden="true">image</figcaption>
</figure>

> 中文：<figure> <img src="https://github.com/OpenGATE/opengate/assets/74096483/8b3d2077-b9e8-4d39-b027-3fa2089b597d" alt="image" /> <figcaption aria-hidden="true">图像</figcaption> </figure>

The user can set the beam parameters as shown in the example below, for a 120 MeV/n carbon ion beam.

> 中文：用户可以如下例所示设置 120 MeV/n 碳离子束的束参数。

``` python
source = sim.add_source("IonPencilBeamSource", "mysource")
source.energy.mono = 1440 * MeV
source.particle = "ion 6 12"  # carbon
source.position.translation = [100 * mm, 0 * mm, 0 * cm]
source.n = 20000
source.direction.partPhSp_x = [
    2.3335754 * mm,
    2.3335754 * mrad,
    0.00078728 * mm * mrad,
    0,
]
source.direction.partPhSp_y = [
    1.96433431 * mm,
    0.00079118 * mrad,
    0.00249161 * mm * mrad,
    0,
]
```

> [!NOTE]
> The Pencil Beam source is created by default directed as the positive z axis. To rotate the source, use the source.position.rotation option.

> [!NOTE]
> 默认情况下创建笔形光束source，方向为 z 轴正方向。要旋转source，请使用source.position.rotation选项。

Check all test044 for usage examples.

> 中文：检查所有 test044 以获取使用示例。

<a id="reference-参考-38"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.beamsources.IonPencilBeamSource

> 中文：opengate.sources.beamsources.IonPencilBeamSource

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources_treatment_plan_pencil_beam_source.rst -->


<a id="treatment-plan-pencil-beam-source-治疗计划-pencil-beam-source"></a>
# Treatment Plan Pencil Beam source

**中文：治疗计划 Pencil Beam source**

<a id="description-描述-37"></a>
## Description

**中文：描述**

In ion beam therapy, a target’s volume is irradiated by scanning a pencil beam across the transverse plane using steering magnets, while adjusting the beam energy to reach different depths within the target. The Treatment Plan source simulates the delivery of a scanned ion pencil beam treatment plan.

> 中文：在离子束治疗中，通过使用转向磁铁在横向平面上扫描笔形束来照射目标的volume，同时调整束能量以到达目标内的不同深度。治疗计划source模拟扫描离子笔束治疗计划的实施。

The treatment plan specifies, for each beam and each energy layer, the positions (x,y) of the spots to be irradiated and their weight, represented as either the number of particles or monitor units. Here, the (x,y) coordinates indicate where the beam intersects the plane of the room’s isocenter. The plan also includes the gantry angle for each beam.

> 中文：治疗计划为每个光束和每个能量层指定要照射的点的位置 (x,y) 及其权重，以粒子数或监视器单位数表示。这里，(x,y) 坐标表示光束与房间等角点平面的相交位置。该计划还包括每个梁的龙门角度。

The Treatment Plan source reads the treatment plan file provided by the user and generates a Pencil Beam source whose parameters are updated in order to cover the spots described in the plan. To determine the position and orientation of each pencil beam, essential beamline geometrical parameters are required, such as the position of the stearing magnets and the virtual source to isocenter distance. Moreover, the beamline energy dependent optics parameters and the energy spread should be characterized.

> 中文：治疗计划source读取用户提供的治疗计划文件并生成笔形光束source，其参数被更新以覆盖计划中描述的点。为了确定每个笔形光束的位置和方向，需要基本的光束线几何参数，例如转向磁体的位置和虚拟source到等中心距离。此外，还应表征光束线能量相关的光学参数和能量分布。

Note that the Treatment Plan source simulates only a single beam at a time. If the treatment plan includes multiple beams, each must be simulated individually. You can specify the beam to simulate by using the “beam_nr” property of the source, with beam numbering starting at 1.

> 中文：请注意，治疗计划source一次仅模拟单个光束。如果治疗计划包括多个光束，则必须单独模拟每个光束。您可以使用 source 的“beam_nr”属性指定要模拟的梁，梁编号从 1 开始。

<figure>
<img src="https://github.com/user-attachments/assets/6d7b68ec-6ecb-405e-8d6d-4a752ca8a189" alt="image" />
<figcaption aria-hidden="true">image</figcaption>
</figure>

> 中文：<figure> <img src="https://github.com/user-attachments/assets/6d7b68ec-6ecb-405e-8d6d-4a752ca8a189" alt="image" /> <figcaption aria-hidden="true">图像</figcaption> </figure>

To set up a Treatment Plan source, the user shall provide:

> 中文：要制定治疗计划source，用户应提供：

- a **treatment plan file path**: DICOM format or Gate 9 text file format. Alternatively, the user can provide a dictionary with the spots data (see opengate.contrib.tps.ionbeamtherapy -\> spots_info_from_txt).
- a **beamline model**: including geometrical and energy dependent parametrs’ description. (see opengate.contrib.beamlines.ionbeamline -\> BeamlineModel).
- the **gantry rotation axis**. Default is ‘z’.
- the **number of particles** to simulate.
- the **ion type**.

中文：
- a **治疗计划文件路径**：DICOM 格式或 Gate 9 文本文件格式。或者，用户可以提供包含点数据的字典（参见opengate.contrib.tps.ionbeamtherapy -\> spots_info_from_txt）。
- **光束线模型**：包括几何和能量相关参数的描述。 （参见opengate.contrib.beamlines.ionbeamline-\>BeamlineModel）。
- **龙门旋转轴**。默认为“z”。
- 要模拟的**粒子数量**。
- **离子类型**。

<a id="additional-functionality-附加功能"></a>
## Additional functionality

**中文：附加功能**

- `flat_generation` flag: if True, the same number of particles is generated for each spot and the spot weight is applied to the energy deposition instead. Default is False.
- `sorted_spot_generation` flag: if True, the spots are irradiated one by one, following the order in the treatment plan. Otherwise the spots are selected by sampling from a probability density function. Default is False.

中文：
- `flat_generation` 标志：如果为 True，则为每个点生成相同数量的粒子，并且点权重将应用于能量沉积。默认值为 False。
- `sorted_spot_generation` 标志：如果为真，则按照治疗计划中的顺序逐一照射斑点。否则，通过从概率密度函数中采样来选择点。默认值为 False。

Here an example of how to set up a Treatment Plan source in the opengate simulation:

> 中文：以下是如何在 opengate simulation 中设置治疗计划 source 的示例：

``` python
# beamline model
beamline = BeamlineModel()
beamline.name = None
beamline.radiation_types = "proton"

# polinomial coefficients
beamline.energy_mean_coeffs = [1, 0]
beamline.energy_spread_coeffs = [0.4417036946562556]
beamline.sigma_x_coeffs = [2.3335754]
beamline.theta_x_coeffs = [2.3335754e-3]
beamline.epsilon_x_coeffs = [0.00078728e-3]
beamline.sigma_y_coeffs = [1.96433431]
beamline.theta_y_coeffs = [0.00079118e-3]
beamline.epsilon_y_coeffs = [0.00249161e-3]

# tps
n_sim = 80000  # particles to simulate per beam
tps = sim.add_source("TreatmentPlanPBSource", "TPSource")
tps.n = n_sim
tps.beam_model = beamline
tps.plan_path = ref_path / "TreatmentPlan2Spots.txt"
tps.beam_nr = 1
tps.gantry_rot_axis = "x"
tps.sorted_spot_gneration = True
tps.particle = "proton"
```

To see more examples on the Treatment Plan source usage, the user can refer to test_059\*.

> 中文：要查看有关治疗计划source用法的更多示例，用户可以参考test_059\*。

<a id="reference-参考-39"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.beamsources.TreatmentPlanPBSource

> 中文：opengate.sources.beamsources.TreatmentPlanPBSource

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources_gan_source.rst -->


<a id="gan-sources-generative-adversarial-network-gan-sources-生成对抗网络"></a>
# GAN sources (Generative Adversarial Network)

**中文：GAN sources（生成对抗网络）**

<a id="description-描述-38"></a>
## Description

**中文：描述**

A Phase-Space (phsp) source typically uses a large file containing particle properties (e.g., energy, position, direction, time) to generate primary events in a simulation. This traditional phsp source can be replaced by a neural network-based particle generator that replicates similar distribution probabilities in a more compact form. GAN sources utilize Generative Adversarial Networks (GANs) trained to reproduce these particle properties based on an initial phsp. This approach, proposed in [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1), can be applied across various applications:

> 中文：相空间 (phsp) source 通常使用包含粒子属性（e.g.、能量、位置、方向、时间）的大文件来生成 simulation 中的主要事件。这种传统的 phsp source 可以由基于神经网络的粒子生成器取代，该生成器以更紧凑的形式复制类似的分布概率。 GANsources利用生成对抗网络（GANs）训练以基于初始phsp再现这些粒子属性。这种方法在 [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1) 中提出，可以应用于各种应用：

- Linac phsp: [test034](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1)
- SPECT: [test038](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) and [test047](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2021\]](https://doi.org/10.1088/1361-6560/abde9a) and [\[Saporta et al, PMB, 2022\]](https://doi.org/10.1088/1361-6560/aca068)
- PET: [test040](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2023\]](https://doi.org/10.1088/1361-6560/acdfb1)

中文：
- 直线加速器 phsp：[test034](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut 等人，PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1)
- SPECT: [test038](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) 和 [test047](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut 等人, PMB, 2021\]](https://doi.org/10.1088/1361-6560/abde9a) 和 [\[Saporta 等人, PMB, 2022\]](https://doi.org/10.1088/1361-6560/aca068)
- PET: [test040](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2023\]](https://doi.org/10.1088/1361-6560/acdfb1)

<a id="installation-requirements-安装要求"></a>
### Installation Requirements

**中文：安装要求**

To use GAN sources, first install the required <span class="title-ref">torch</span> and <span class="title-ref">gaga_phsp</span> libraries with:

> 中文：要使用GANsources，首先安装所需的<span class="title-ref">torch</span>和<span class="title-ref">gaga_phsp</span>库：

``` bash
pip install torch gaga_phsp
```

The <span class="title-ref">gaga_phsp</span> library provides tools for training and using GAN models: <https://github.com/OpenGATE/gaga-phsp>.

> 中文：<span class="title-ref">gaga_phsp</span> 库提供了用于训练和使用 GAN 模型的工具：<https://github.com/OpenGATE/gaga-phsp>。

<a id="workflow-overview-工作流程概述"></a>
### Workflow Overview

**中文：工作流程概述**

The workflow to use a GAN source involves three main steps:

> 中文：使用 GAN source 的工作流程涉及三个主要步骤：

1.  Generate the training dataset.
2.  Train the GAN model.
3.  Use the GAN model as a source in GATE.

中文：
1. 生成训练数据集。
2. 训练GAN模型。
3. 使用GAN模型作为GATE中的source。

For Linac applications, a conventional Linac phsp can serve as the training dataset. In SPECT or PET applications, a conditional GAN is used to generate particles exiting the patient, conditioned on the activity distribution within the patient. In this case, the training dataset must include not only the particle properties at the patient exit (e.g., position and direction in a spheroid or cylinder around the patient) but also the initial emission point inside the patient (using <span class="title-ref">EventPosition</span> and <span class="title-ref">EventDirection</span>). An example can be found in [test038_gan_phsp_spect_training_dataset_mt.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/source/test038_gan_phsp_spect_training_dataset_mt.py).

> 中文：对于直线加速器应用，传统的直线加速器 phsp 可以作为训练数据集。在SPECT或PET应用中，条件GAN用于生成离开患者的粒子，以患者体内的活动分布为条件。在这种情况下，训练数据集不仅必须包括患者出口处的粒子属性（e.g.，患者周围的球体或圆柱体中的位置和方向），还必须包括患者体内的初始发射点（使用<span class="title-ref">EventPosition</span>和<span class="title-ref">EventDirection</span>）。可以在 [test038_gan_phsp_spect_training_dataset_mt.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/source/test038_gan_phsp_spect_training_dataset_mt.py) 中找到示例。

<a id="training-the-gan-训练gan"></a>
### Training the GAN

**中文：训练GAN**

Once the training data is generated, train the GAN model outside of GATE using <span class="title-ref">gaga_phsp</span>. Example command:

> 中文：生成训练数据后，使用 <span class="title-ref">gaga_phsp</span> 训练 GATE 之外的 GAN 模型。命令示例：

``` bash
gaga_train my_phsp.root gaga_train_options.json -pi epoch 50 -o gan_source.pth
```

A sample JSON file for GAN options, <span class="title-ref">train_gaga_v124.json</span>, can be found in the <span class="title-ref">tests/data/test038</span> folder. Training can be resource-intensive, typically requiring a GPU and several hours. The resulting generator model is saved as a compact <span class="title-ref">.pth</span> file, containing the neural network weights (generally a few tens of MB).

> 中文：可以在 <span class="title-ref">tests/data/test038</span> 文件夹中找到 GAN 选项 <span class="title-ref">train_gaga_v124.json</span> 的示例 JSON 文件。培训可能需要大量资源，通常需要 GPU 和几个小时。生成的生成器模型保存为紧凑的<span class="title-ref">.pth</span>文件，其中包含神经网络权重（通常是几十MB）。

<a id="using-the-gan-source-in-gate-在gate中使用gansource"></a>
### Using the GAN Source in GATE

**中文：在GATE中使用GANSource**

Once trained, the generator can be used as a source in GATE using the `GANSource` type, as in the example below:

> 中文：经过训练后，生成器可以使用 `GANSource` 类型用作 GATE 中的 source，如下例所示：

``` python
gsource = sim.add_source("GANSource", "my_gan_source")
gsource.particle = "gamma"
gsource.activity = 1 * MBq
gsource.pth_filename = "gan_source.pth"

gsource.position_keys = ["PrePosition_X", "PrePosition_Y", "PrePosition_Z"]
gsource.direction_keys = ["PreDirection_X", "PreDirection_Y", "PreDirection_Z"]
gsource.energy_key = "KineticEnergy"
gsource.time_key = None
gsource.weight_key = None

gsource.energy_min_threshold = 10 * keV
gsource.backward_distance = 5 * cm
# Use ZeroEnergy policy to avoid altering event counts
gsource.skip_policy = "ZeroEnergy"

gsource.batch_size = 5e4
gsource.verbose_generator = True
gsource.gpu_mode = "auto"

cond_gen = gate.sources.gansources.VoxelizedSourceConditionGenerator("myactivity.mhd")
cond_gen.compute_directions = True
gen = gate.sources.gansources.GANSourceConditionalGenerator(gsource, cond_gen.generate_condition)
source.generator = gen
```

In this example, the GAN source emits 10 MBq of gamma particles with position and direction distributions learned by the GAN. Each attribute of the particles (e.g., position, direction, energy) corresponds to a key in the GAN file. The <span class="title-ref">energy_min_threshold</span> parameter defines a lower limit for energy; particles with energy below this threshold can either be skipped (<span class="title-ref">skip_policy = "SkipEvents"</span>) or assigned zero energy (<span class="title-ref">skip_policy = "ZeroEnergy"</span>), meaning they are not tracked.

> 中文：在此示例中，GANsource发射 10MBq伽马粒子，其位置和方向分布由GAN获知。粒子的每个属性（e.g.、位置、方向、能量）对应于GAN文件中的一个键。 <span class="title-ref">energy_min_threshold</span>参数定义了能量的下限；能量低于此阈值的粒子可以被跳过（<span class="title-ref">skip_policy = "SkipEvents"</span>）或分配零能量（<span class="title-ref">skip_policy = "ZeroEnergy"</span>），这意味着它们不会被跟踪。

The GAN operates in batches, with the size defined by <span class="title-ref">batch_size</span>. In this case, a conditional GAN is used to control the emitted particles based on an internal activity distribution provided by a voxelized source (<span class="title-ref">myactivity.mhd</span> file). This approach can efficiently replicate complex spatial dependencies in the particle emission process.

> 中文：GAN批量运行，大小由<span class="title-ref">batch_size</span>定义。在这种情况下，条件GAN用于根据体素化source（<span class="title-ref">myactivity.mhd</span>文件）提供的内部活动分布来控制发射的粒子。这种方法可以有效地复制粒子发射过程中复杂的空间依赖性。

The GAN-based source is an experimental feature in GATE. While it offers promising advantages in terms of reduced file size and simulation speed, users are encouraged to approach it cautiously. We strongly recommend thoroughly reviewing the associated publications [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1), [\[Sarrut et al, PMB, 2021\]](https://doi.org/10.1088/1361-6560/abde9a), and [\[Saporta et al, PMB, 2022\]](https://doi.org/10.1088/1361-6560/aca068) to understand the method’s assumptions, limitations, and best practices. This method is best suited for research purposes and may not yet be appropriate for clinical or regulatory applications without extensive validation.

> 中文：基于GAN的source是GATE中的实验性功能。虽然它在减小文件大小和simulation速度方面提供了有希望的优势，但我们鼓励用户谨慎使用它。我们强烈建议彻底阅读相关出版物 [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1)、[\[Sarrut et al, PMB, 2021\]](https://doi.org/10.1088/1361-6560/abde9a) 和 [\[Saporta et al, PMB, 2022\]](https://doi.org/10.1088/1361-6560/aca068) 以了解方法的假设、局限性和最佳实践。该方法最适合研究目的，但未经广泛验证，可能尚不适合临床或监管应用。

<a id="reference-参考-40"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.gansources.GANSource

> 中文：opengate.sources.gansources.GANSource

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.gansources.GANPairsSource

> 中文：opengate.sources.gansources.GANPairsSource

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources_phid_source.rst -->


<a id="phid-source-photon-from-ion-decay-phid-source-离子衰变产生的光子"></a>
# PHID source (Photon from Ion Decay)

**中文：PHID source（离子衰变产生的光子）**

<a id="description-描述-39"></a>
## Description

**中文：描述**

PHID (Photon from Ion Decay) is a virtual source model that generates photons emitted in the complex decay chain process of alpha-emitter radionuclides, typically for use during simulation of SPECT image acquisition. Given an alpha-emitter radionuclide, the model extracts from Geant4 databases the photon emission lines from all decaying daughters for both isometric transition and atomic relaxation processes. According to a given time range, abundances and activities in the decay chain are considered thanks to the Bateman equations, taking into account the decay rates and the initial abundances. It generates photons with the correct energy and temporal distribution, avoiding the costly Monte Carlo simulation of the complete decay chain. Photons emitted from Bremsstrahlung are ignored, but are not significant for SPECT imaging. Also, the model is not expected to be correct for gammas below 20-30 keV.

> 中文：PHID（离子衰变光子）是一个虚拟的source模型，可生成在α发射体放射性核素的复杂衰变链过程中发射的光子，通常在SPECT图像采集的simulation期间使用。给定 α 发射体放射性核素，该模型从 Geant4 数据库中提取等距跃迁和原子弛豫过程的所有衰变子体的光子发射线。根据给定的时间范围，通过贝特曼方程考虑衰变链中的丰度和活动，同时考虑衰变率和初始丰度。它生成具有正确能量和时间分布的光子，避免了完整衰变链的昂贵的蒙特卡洛simulation。从轫致辐射发出的光子被忽略，但对于SPECT成像并不重要。此外，预计该模型对于低于 20-30 keV 的伽玛值是不正确的。

See [Sarrut et al 2024 Phys. Med. Biol.](https://doi.org/10.1088/1361-6560/ad3881).

> 中文：参见 [Sarrut 等人 2024 Phys。医学。生物。](https://doi.org/10.1088/1361-6560/ad3881)。

To use such a source, declare a “PhotonFromIonDecaySource” with an ion as particle name, like the “GenericSource”. Only the gammas emitted by atomic relaxation and isomeric transition will be created and tracked. The timing is taken into account by using a TAC (Time Activity Curve) automatically computed from the start and end time of the simulation. The TAC is then binned and the number of bins can be modified. See [test053](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source/).

> 中文：要使用此类 source，请声明“PhotonFromIonDecaySource”，并以离子作为粒子名称，如“GenericSource”。仅创建和跟踪原子弛豫和异构体转变所发射的伽马。通过使用根据simulation的开始和结束时间自动计算的TAC（时间活动曲线）来考虑计时。然后对TAC进行分箱，并且可以修改分箱的数量。请参阅[测试053](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source/)。

``` python
source = sim.add_source("PhotonFromIonDecaySource", "my_source")
source.particle = f"ion 89 225"
source.position.type = "sphere"
source.position.radius = 1 * nm
source.direction.type = "iso"
source.activity = 10 * kBq
source.atomic_relaxation_flag = True
source.isomeric_transition_flag = True
source.tac_bins = 200
source.dump_log = "phid_log.txt"
source.verbose = True
```

<a id="command-line-tools-命令行工具"></a>
## Command line tools

**中文：命令行工具**

Also, several command lines tools are provided :

> 中文：此外，还提供了几个命令行工具：

``` bash
# print information about a radionuclide bi213, pb212, etc.
phid_info ac225
```

![image](../figures/ac225_info.png)

``` bash
# plot time activity curve of a radionuclide. Options may by set to adapt the timing
phid_tac
```

![image1](../figures/ac225_tac.png)

``` bash
# plot gammas lines from a radionuclide (whatever the time)
phid_gammas ac225
phid_atomic_relaxation ac225
phid_isomeric_transition ac225
```

![image2](../figures/ac225_gammas.png)

<a id="reference-参考-41"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.phidsources.PhotonFromIonDecaySource

> 中文：opengate.sources.phidsources.PhotonFromIonDecaySource

</div>

> 中文：</div>


<!-- Source: user_guide_reference_sources_phase_space_source.rst -->


<a id="phase-space-source-相空间source"></a>
# Phase Space Source

**中文：相空间Source**

<a id="description-描述-40"></a>
## Description

**中文：描述**

The Phase Space source is a source type within GATE that utilizes a prebuilt Phase Space to emit particles. Each particle emitted at the beginning of an event is based on the particle’s state (position, energy, direction, particle type, and weight) stored in the Phase Space file.

> 中文：相空间source是GATE内的source类型，它利用预先构建的相空间来发射粒子。事件开始时发射的每个粒子都基于存储在相空间文件中的粒子状态（位置、能量、方向、粒子类型和重量）。

To use this source, declare a <span class="title-ref">PhaseSpaceSource</span> within the <span class="title-ref">add_source</span> method. The file path of the desired Phase Space source must be provided. Only ROOT files are supported as input for this source.

> 中文：要使用此source，请在<span class="title-ref">add_source</span>方法中声明<span class="title-ref">PhaseSpaceSource</span>。必须提供所需相空间source的文件路径。仅支持 ROOT 文件作为此 source 的输入。

By default, the parameter names corresponding to the particle states align with the ROOT output generated by the `~.opengate.actors.digitizers.PhaseSpaceActor`. However, users can provide custom ROOT files and specify alternative parameter names for the particle state components. The Phase Space file is read sequentially starting from the beginning by default. The <span class="title-ref">entry_start</span> option allows users to specify a custom starting point within the file.

> 中文：默认情况下，与粒子状态对应的参数名称与`~.opengate.actors.digitizers.PhaseSpaceActor`生成的ROOT输出对齐。但是，用户可以提供自定义ROOT文件并指定粒子状态组件的替代参数名称。默认情况下，相空间文件是从头开始顺序读取的。 <span class="title-ref">entry_start</span> 选项允许用户在文件中指定自定义起点。

To optimize performance and reduce computational costs associated with event-by-event file access, a batch of (N) particles is preloaded into the computer’s RAM. The batch size (N) is user-definable, with 100,000 being a recommended trade-off between memory usage and performance.

> 中文：为了优化性能并降低与逐事件文件访问相关的计算成本，一批 (N) 粒子被预加载到计算机的RAM中。批量大小 (N) 是用户可定义的，建议在内存使用和性能之间进行权衡，建议使用 100,000。

Additionally, users can apply positional offsets or rotation matrices to the positions and directions read from the Phase Space file. By default, the positions and directions of particles are defined relative to the coordinates of the parent volume. Setting the <span class="title-ref">global_flag</span> option to <span class="title-ref">True</span> changes this behavior, allowing particles to be emitted according to the world coordinate system.

> 中文：此外，用户可以将位置偏移或旋转矩阵应用于从相空间文件读取的位置和方向。默认情况下，粒子的位置和方向是相对于父代volume的坐标定义的。将 <span class="title-ref">global_flag</span> 选项设置为 <span class="title-ref">True</span> 会更改此行为，允许根据世界坐标系发射粒子。

Below is an example Python script for defining a Phase Space source:

> 中文：下面是定义相空间source的Python脚本示例：

``` python
source = sim.add_source("PhaseSpaceSource", "phsp_source_global")
source.attached_to = user_plane_source.name
source.position_key = "PrePositionLocal"
source.direction_key = "PreDirectionLocal"
source.PDGCode_key = "PDGCode"
source.energy_key = "KineticEnergy"
source.weight_key = "Weight"
source.entry_start = np.random.randint(0, 10**9, 1)[0]
source.batch_size = 100000
source.global_flag = False
source.translate_position = False
source.rotate_direction = False
```

This macro works in single-threaded mode. To enable multithreading, the <span class="title-ref">entry_start</span> parameter must be defined as a list of indices, where the length of the list corresponds to the number of allocated threads. For example:

> 中文：该宏工作在单线程模式下。要启用多线程，必须将<span class="title-ref">entry_start</span>参数定义为索引列表，其中列表的长度对应于分配的线程数。例如：

``` python
source.entry_start = np.random.randint(0, 10**9, sim.number_of_threads)
```

If any of the provided <span class="title-ref">entry_start</span> indices exceed the size of the Phase Space file, the index will be adjusted automatically using the modulo operator relative to the file size.

> 中文：如果提供的任何 <span class="title-ref">entry_start</span> 索引超过相空间文件的大小，则将使用相对于文件大小的模运算符自动调整索引。

<a id="reference-参考-42"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.sources.phspsources.PhaseSpaceSource

> 中文：opengate.sources.phspsources.PhaseSpaceSource

</div>

> 中文：</div>


<!-- Source: user_guide_reference_fields.rst -->


<a id="details-electromagnetic-fields-详细信息-电磁场"></a>
# Details: Electromagnetic fields

**中文：详细信息：电磁场**

\[TO BE COMPLETED\]

> 中文：\[TOBECOMPLETED\]

<a id="base-class-reference-基类参考"></a>
## Base class reference

**中文：基类参考**

<div class="autoclass" members="" show-inheritance="">

> 中文：<div class="autoclass" Members="" show-inheritance="">

opengate.geometry.fields.FieldBase

> 中文：opengate.geometry.fields.FieldBase

</div>

> 中文：</div>

<div class="autoclass" members="" show-inheritance="">

> 中文：<div class="autoclass" Members="" show-inheritance="">

opengate.geometry.fields.MagneticField

> 中文：opengate.geometry.fields.MagneticField

</div>

> 中文：</div>

<div class="autoclass" members="" show-inheritance="">

> 中文：<div class="autoclass" Members="" show-inheritance="">

opengate.geometry.fields.ElectroMagneticField

> 中文：opengate.geometry.fields.ElectroMagneticField

</div>

> 中文：</div>

<div class="autoclass" members="" show-inheritance="">

> 中文：<div class="autoclass" Members="" show-inheritance="">

opengate.geometry.fields.ElectricField

> 中文：opengate.geometry.fields.ElectricField

</div>

> 中文：</div>

> [!NOTE]
> The class documention of G4FieldManager is incomplete (lacking method signatures and descriptions of what they actually do). It's kind of a place holder and helps to get the number of Sphinx warnings to be zero.

> [!NOTE]
> G4FieldManager 的类文档不完整（缺少方法签名和它们实际用途的描述）。它是一种占位符，有助于使 Sphinx 警告的数量为零。

<a id="g4-field-manager-class-reference-g4-现场管理器类参考"></a>
## G4 Field Manager class reference

**中文：G4 现场管理器类参考**

>

>


<!-- Source: user_guide_reference_filters.rst -->


<a id="details-filters-详细信息-filters"></a>
# Details: Filters

**中文：详细信息：Filters**

<a id="overview-概述-2"></a>
## Overview

**中文：概述**

Filters are objects attached to **Actors** that accept or reject a particle, track, or step based on specific criteria. If a filter rejects a step, the actor will ignore it (e.g., a `PhaseSpaceActor` will not record the particle, or a `KillActor` will not kill it).

> 中文：Filters 是附加到 **Actors** 的对象，它们根据特定标准接受或拒绝粒子、轨迹或步骤。如果filter拒绝一个步骤，actor将忽略它（e.g.，`PhaseSpaceActor`不会记录粒子，或者`KillActor`不会杀死它）。

Gate provides a "Pythonic" syntax to create and combine filters naturally using logical operators.

> 中文：Gate 提供了一种“Pythonic”语法，可以使用逻辑运算符自然地创建和组合 filters。

``` python
from opengate.actors.filters import GateFilterBuilder

# 1. Initialize the filter factory
F = GateFilterBuilder()

# 2. Create a complex filter logic
# Example: Keep only gammas with Energy > 100 keV AND (Time < 10 ns OR Unscattered)
my_filter = (F.ParticleName == "gamma") & (F.KineticEnergy > 100 * keV) & \
            ((F.GlobalTime < 10 * ns) | F.Unscattered)

# 3. Attach to an actor
actor.filter = my_filter
```

You can attach the same filter to multiple actors.

> 中文：您可以将相同的 filter 附加到多个 actors。

<a id="syntax-and-logic-语法和逻辑"></a>
## Syntax and Logic

**中文：语法和逻辑**

The `GateFilterBuilder` factory (conveniently abbreviated as `F` in a user script) allows you to build filters based on simulation attributes.

> 中文：`GateFilterBuilder`工厂（在用户脚本中方便地缩写为`F`）允许您基于simulation属性构建filters。

<a id="attribute-comparison-属性比较"></a>
### Attribute Comparison

**中文：属性比较**

You can compare attributes (like Energy, Time, Position) using standard Python comparison operators: `<`, `<=`, `>`, `>=`, `==`, `!=`. The results of the comparison statement is the actual filter to be attached to the actor.

> 中文：您可以使用标准Python比较运算符来比较属性（如能量、时间、位置）：`<`、`<=`、`>`、`>=`、`==`、`!=`。比较语句的结果是要附加到actor的实际filter。

``` python
# Energy filter
f1 = F.KineticEnergy > 10 * MeV

# Position filter (X coordinate)
f2 = F.PostPosition_X < 0 * mm

# String/Particle filter
f3 = F.ParticleName == "proton"

# String "contains" filter (e.g., matches "proton", "anti_proton")
f4 = F.ParticleName.contains("proton")
```

<a id="logical-combination-逻辑组合"></a>
### Logical Combination

**中文：逻辑组合**

Filters can be combined using bitwise operators:

> 中文：Filters 可以使用按位运算符组合：

- **AND** (`&`): Both conditions must be true.
- **OR** (`|`): At least one condition must be true.
- **NOT** (`~`): Invert the condition.

中文：
- **AND** (`&`)：两个条件都必须为真。
- **OR** (`|`)：至少有一个条件必须为真。
- **NOT** (`~`)：反转条件。

> [!WARNING]
> **Parentheses are mandatory!** Due to Python's operator precedence, you must wrap every comparison in parentheses when combining them.
>
> - **Correct:** `(F.KineticEnergy > 10) & (F.ParticleName == "gamma")`
> - **Wrong:** `F.KineticEnergy > 10 & F.ParticleName == "gamma"` (Raises a syntax error)

> [!WARNING]
> **括号是强制性的！** 由于 Python 的运算符优先级，您在组合它们时必须将每个比较括在括号中。
>
> - **正确：** `(F.KineticEnergy > 10) & (F.ParticleName == "gamma")`
> - **错误：** `F.KineticEnergy > 10 & F.ParticleName == "gamma"`（引发语法错误）

<a id="available-attributes-可用属性"></a>
### Available Attributes

**中文：可用属性**

You can filter on any attribute available in the `GateDigiAttributeManager` (C++ class). Common attributes include:

> 中文：您可以对 `GateDigiAttributeManager`（C++ 类）中可用的任何属性进行filter。常见属性包括：

- `KineticEnergy`, `TotalEnergyDeposit`
- `GlobalTime`, `LocalTime`
- `PostPosition_X`, `PostPosition_Y`, `PostPosition_Z`
- `PreDirection_X`, `PreDirection_Y`, `PreDirection_Z`
- `ParticleName`, `CreatorProcess`
- `TrackID`, `ParentID`, `RunID`, `EventID`

中文：
- `KineticEnergy`，`TotalEnergyDeposit`
- `GlobalTime`，`LocalTime`
- `PostPosition_X`、`PostPosition_Y`、`PostPosition_Z`
- `PreDirection_X`、`PreDirection_Y`、`PreDirection_Z`
- `ParticleName`，`CreatorProcess`
- `TrackID`、`ParentID`、`RunID`、`EventID`

<a id="special-filters-特别filters"></a>
## Special Filters

**中文：特别Filters**

<a id="unscattered-primary-filter-不分散的初级filter"></a>
### Unscattered Primary Filter

**中文：不分散的初级Filter**

This filter accepts particles that are primary particles and have not yet undergone any interaction (scattering).

> 中文：该filter接受初级粒子且尚未经历任何相互作用（散射）的粒子。

``` python
# Syntax 1: Using the property directly
f = F.UnscatteredPrimaryFlag

# Syntax 2: Explicit comparison
f = (F.UnscatteredPrimaryFlag == True)

# Syntax 3: Reject unscattered (keep only scattered)
f = ~F.UnscatteredPrimaryFlag
```

<a id="reference-参考-43"></a>
## Reference

**中文：参考**

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.filters.GateFilterBuilder

> 中文：opengate.actors.filters.GateFilterBuilder

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.filters.FilterBase

> 中文：opengate.actors.filters.FilterBase

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.filters.AttributeComparisonFilter

> 中文：opengate.actors.filters.AttributeComparisonFilter

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.filters.BooleanFilter

> 中文：opengate.actors.filters.BooleanFilter

</div>

> 中文：</div>

<div class="autoclass">

> 中文：<div class="autoclass">

opengate.actors.filters.UnscatteredPrimaryFilter

> 中文：opengate.actors.filters.UnscatteredPrimaryFilter

</div>

> 中文：</div>


<!-- Source: user_guide_advanced.rst -->


<a id="details-physics-详细信息-物理"></a>
# Details: Physics

**中文：详细信息：物理**

<a id="physics-lists-物理列表"></a>
## Physics lists

**中文：物理列表**

The names of the Geant4 physics lists are composed of a first part concerning hadronic physics:

> 中文：Geant4物理列表的名称由有关强子物理的第一部分组成：

``` text
FTFP_BERT
FTFP_BERT_TRV
FTFP_BERT_ATL
FTFP_BERT_HP
FTFQGSP_BERT
FTFP_INCLXX
FTFP_INCLXX_HP
FTF_BIC
LBE
QBBC
QGSP_BERT
QGSP_BERT_HP
QGSP_BIC
QGSP_BIC_HP
QGSP_BIC_AllHP
QGSP_FTFP_BERT
QGSP_INCLXX
QGSP_INCLXX_HP
QGS_BIC
Shielding
ShieldingLEND
ShieldingM
NuBeam
```

and a second part concerning electromagnetic interactions:

> 中文：第二部分涉及电磁相互作用：

``` text
_EMV
_EMX
_EMY
_EMZ
_LIV
_PEN
__GS
__SS
_EM0
_WVI
__LE
```

The second part in the name instructs let's Geant4 know which set of processes it should use for electromagnetic processes.

> 中文：名称中的第二部分指示让我们Geant4知道应该将哪一组过程用于电磁过程。

In GATE, you can also select the electromagnetic part of a physics list only, e.g.

> 中文：在GATE中，您还可以仅选择物理列表e.g的电磁部分。

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics_option4"
```

The simulation will then not consider any hadronic (nuclear) interactions. For the seasoned Geant4 users: Technically speaking, G4EmStandardPhysics_option4 is not a physics list in Geant4, but a PhysicsConstructor. GATE is implemented in a way that you can use it as if it were a phsyics list, which makes usage much easier.

> 中文：simulation 将不考虑任何强子（核）相互作用。对于经验丰富的Geant4用户：从技术上讲，G4EmStandardPhysics_option4不是Geant4中的物理列表，而是PhysicsConstructor。 GATE 的实现方式使您可以像使用物理列表一样使用它，这使得使用更加容易。

Have a look at the [Geant4 guide](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html) for more details. Note that the Geant4 physics lists can change according to the Geant4 version (those above are for Geant4 10.7).

> 中文：请参阅 [Geant4 指南](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html) 了解更多详细信息。请注意，Geant4 物理列表可能会根据 Geant4 版本进行更改（上述内容适用于 Geant4 10.7）。

<a id="radioactive-decay-放射性衰变-2"></a>
## Radioactive Decay

**中文：放射性衰变**

Under the hood, the setting `sim.physics_manager.enable_decay = True` will add two processes to the Geant4 list of processes: G4DecayPhysics and G4RadioactiveDecayPhysics. These processes are required particularly if a decaying generic ion (such as F18) is used as a source. Additional information can be found here:

> 中文：在幕后，设置 `sim.physics_manager.enable_decay = True` 会将两个进程添加到 Geant4 进程列表中：G4DecayPhysics 和 G4RadioactiveDecayPhysics。如果使用衰变的通用离子（例如 F18）作为 source，则尤其需要这些过程。更多信息可以在这里找到：

- [Geant4 Particle Decay Process](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/physicsProcess.html#particle-decay-process)
- [Geant4 Decay Physics](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsReferenceManual/html/decay/decay.html)
- [Physics List](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html)
- [Nuclear Data Table](http://www.lnhb.fr/nuclear-data/nuclear-data-table/)

中文：
- [Geant4粒子衰变过程](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/physicsProcess.html#particle-decay-process)
- [Geant4衰变物理学](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsReferenceManual/html/decay/decay.html)
- [物理列表](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html)
- [核数据表](http://www.lnhb.fr/nuclear-data/nuclear-data-table/)

<a id="production-cuts-减产-2"></a>
## Production cuts

**中文：减产**

[Geant4 User Guide: Tracking and Physics](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/thresholdVScut.html)

> 中文：[Geant4 用户指南：跟踪和物理](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/thresholdVScut.html)

[Cuts per Region](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/cutsPerRegion.html)

> 中文：[每个区域的削减](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/cutsPerRegion.html)

<a id="user-limits-用户限制"></a>
## User limits

**中文：用户限制**

[User Limits](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/userLimits.html)

> 中文：[用户限制](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/userLimits.html)

<a id="acollinearity-of-annihilation-photons-apa-湮灭光子的共线性-apa"></a>
## Acollinearity of Annihilation Photons (APA)

**中文：湮灭光子的共线性 (APA)**

Without modifications, most annihilation photon pairs from positron-electron annihilation will be collinear. For water between 20–30°C, the deviation of APA follows a 2D Gaussian distribution with a FWHM of 0.5° ([Colombino et al. 1965](https://link.springer.com/article/10.1007/BF02748591)).

> 中文：如果不进行修改，来自正电子-电子湮灭的大多数湮灭光子对将是共线的。对于 20–30°C 之间的水，APA 的偏差遵循 2D 高斯分布，FWHM 为 0.5°（[Colombino et al. 1965](https://link.springer.com/article/10.1007/BF02748591)）。

<a id="ion-or-e-source-离子或-e-source"></a>
### Ion or e+ source

**中文：离子或 e+ source**

To enable this behavior in a simulation, the user needs to set the <span class="title-ref">MeanEnergyPerIonPair</span> of all the materials where APA is desired to 0.5 eV ([Geant4 Release note](https://www.geant4.org/download/release-notes/notes-v10.7.0.html)). This is done differently depending on whether the material is defined by Geant4, in <span class="title-ref">GateMaterials.db</span> or created dynamically. Note: not all physics lists simulate APA (em_standard does but not Penelope).

> 中文：要在 simulation 中启用此行为，用户需要将需要 APA 的所有材料的 <span class="title-ref">MeanEnergyPerIonPair</span> 设置为 0.5 eV（[Geant4 发行说明](https://www.geant4.org/download/release-notes/notes-v10.7.0.html)）。根据材料是由 Geant4、<span class="title-ref">GateMaterials.db</span> 定义还是动态创建，执行方式有所不同。注意：并非所有物理列表都模拟APA（em_standard可以模拟，但佩内洛普不会）。

<a id="geant4-default-material-geant4默认材质"></a>
#### Geant4 default material

**中文：Geant4默认材质**

``` python
# First, get a reference to the material where APA is to be simulated.
# This is done by providing the name of the materials, e.g., "G4_WATER", to the volume manager.
mat = sim.volume_manager.find_or_build_material(material_of_interest)

# Second, get a reference to the material ionisation property.
# You can get the value of MeanEnergyPerIonPair of the materials with the command 'ionisation.GetMeanExcitationEnergy() / eV'
# By default, MeanEnergyPerIonPair of a material is 0.0 eV
ionisation = mat.GetIonisation()

# Set the value of MeanEnergyPerIonPair to the desired value. Here, we use the recommended 5.0 eV.
ionisation.SetMeanEnergyPerIonPair(5.0 * eV)
```

<a id="material-defined-in-gatematerials-db-gatematerials-db-中定义的材料"></a>
#### Material defined in <span class="title-ref">GateMaterials.db</span>

**中文：<span class="title-ref">GateMaterials.db</span> 中定义的材料**

``` python
# Provide the location of GateMaterials.db to the volume manager.
sim.volume_manager.add_material_database(path_to_gate_materials_db)

# Set the MeanEnergyPerIonPair of the material in the physics manager
# material_of_interest is the name of the material of interest, which should be defined in GateMaterials.db located at path_to_gate_materials_db
sim.physics_manager.mean_energy_per_ion_pair[material_of_interest] = 5.0 * eV
```

<a id="material-created-dynamically-动态创建的材质"></a>
#### Material created dynamically

**中文：动态创建的材质**

``` python
# Provide a description of the material to the volume manager
# material_of_interest is the name of the material of interest
sim.volume_manager.material_database.add_material_nb_atoms(material_of_interest, ex_elems, ex_nbAtoms, ex_density)

# Set the MeanEnergyPerIonPair of the material in the physics manager
# material_of_interest is the name of the material of interest, which should be defined in GateMaterials.db located at path_to_gate_materials_db
sim.physics_manager.mean_energy_per_ion_pair[material_of_interest] = 5.0 * eV
```

**Further considerations**

> 中文：**进一步考虑**

The property needed to simulate APA, as expected in PET imaging, is defined at the level of materials, not at the volume level. In other words, if one needs a water volume where annihilation photons will have acollinearity and another water volume without it in the simulation, two materials (e.g., water_aco and water_colin) need to be defined, with only the former using the code previously shown.

> 中文：正如 PET 成像中预期的那样，模拟 APA 所需的属性是在材料级别定义的，而不是在 volume 级别定义的。换句话说，如果需要一种水volume（其中湮灭光子具有共线性）和另一种水volume而simulation中没有水，则需要定义两种材料（e.g.、water_aco和water_colin），仅前者使用前面所示的代码。

More recently, [\[Shibuya et al. 2007\]](https://iopscience.iop.org/article/10.1088/0031-9155/52/17/010) have shown that the deviation of APA in a human subject follows a double Gaussian distribution with a combined FWHM of 0.55°. While the double Gaussian distribution currently cannot be reproduced in GATE, setting the <span class="title-ref">MeanEnergyPerIonPair</span> of the material to 6.0 eV results in a 2D Gaussian with a FWHM of 0.55°.

> 中文：最近，[\[涩谷等人。 2007\]](https://iopscience.iop.org/article/10.1088/0031-9155/52/17/010) 表明，人类受试者的 APA 偏差遵循双高斯分布，FWHM 的组合为 0.55°。虽然双高斯分布目前无法在 GATE 中再现，但将材料的 <span class="title-ref">MeanEnergyPerIonPair</span> 设置为 6.0 eV 会产生 FWHM 为 0.55° 的 2D 高斯分布。

**WARNING:** Currently, it is unknown if setting the <span class="title-ref">MeanEnergyPerIonPair</span> parameter to a non-zero value has an impact on other facets of Geant4 physics and thus on the GATE simulation.

> 中文：**WARNING:** 目前，尚不清楚将<span class="title-ref">MeanEnergyPerIonPair</span>参数设置为非零值是否会对Geant4物理的其他方面产生影响，从而影响GATEsimulation。

<a id="back-to-back-source-背靠背source"></a>
### Back-to-back source

**中文：背靠背source**

For a source defined as a <span class="title-ref">back_to_back</span> particle, activation of APA is straightforward: .. code-block:: python

> 中文：对于定义为 <span class="title-ref">back_to_back</span> 粒子的 source，激活 APA 很简单：.. code-block:: python

> \# Assuming that 'your_source' is a source defined as a 'back_to_back' particle your_source.direction.accolinearity_flag = True

> \# 假设 'your_source' 是定义为 'back_to_back' 粒子的 source your_source.direction.accolinearity_flag = True

By default, the deviation of APA is defined as a 2D Gaussian distribution with a FWHM of 0.5°. If the user desire to modify the FWHM of the APA deviation, it can be done with the following: .. code-block:: python

> 中文：默认情况下，APA 的偏差定义为 FWHM 为 0.5° 的二维高斯分布。如果用户希望修改APA偏差中的FWHM，可以使用以下命令完成：.. code-block:: python

> \# Assuming that 'your_source' is a source defined as a 'back_to_back' particle your_source.direction.accolinearity_flag = True \# Assuming that a FWHM of 0.55 deg is desired your_source.direction.accolinearity_fwhm = 0.55 \* deg

> \# 假设 'your_source' 是定义为 'back_to_back' 粒子的 source your_source.direction.accolinearity_flag = True \# 假设需要 0.55 度的 FWHM your_source.direction.accolinearity_fwhm = 0.55 \* 度

**WARNING:** The implementation of APA for <span class="title-ref">back_to_back</span> sources is based on assuming that its deviation follows a 2D Gaussian distribution. This is a simplification of the true physical process.

> 中文：**WARNING:** <span class="title-ref">back_to_back</span> sources 的APA 的实现基于假设其偏差遵循二维高斯分布。这是真实物理过程的简化。

<a id="material-ionisation-potential-材料电离势"></a>
## Material Ionisation Potential

**中文：材料电离势**

The ionisation potential is the energy required to remove an electron to an atom or a molecule. By default, the ionization potential is calculated thanks to the Bragg’s additivity rule. Users can modify the <span class="title-ref">MeanExcitationEnergy</span> of a material, and therefore the material's ionisation potential, similarly to how described for the <span class="title-ref">MeanEnergyPerIonPair</span>. **WARNING:** changing this value for G4_WATER will not affect the simulation, as the default value will be used.

> 中文：电离势是将电子移至原子或分子所需的能量。默认情况下，电离势是根据布拉格加和性规则计算的。用户可以修改材料的<span class="title-ref">MeanExcitationEnergy</span>，从而修改材料的电离势，类似于<span class="title-ref">MeanEnergyPerIonPair</span>的描述。 **WARNING:** 更改 G4_WATER 的此值不会影响 simulation，因为将使用默认值。

``` python
# Provide the location of GateMaterials.db to the volume manager.
sim.volume_manager.add_material_database(path_to_gate_materials_db)

# Set the MeanExcitationEnergy of the material in the physics manager
# material_of_interest is the name of the material of interest, which should be defined in GateMaterials.db located at path_to_gate_materials_db
sim.physics_manager.material_ionisation_potential[material_of_interest] =  75.0 * eV
```

<a id="background-information-on-physics-lists-in-geant4-and-gate-geant4-和-gate-中物理列表的背景信息"></a>
## Background information on physics lists in Geant4 and GATE

**中文：Geant4 和 GATE 中物理列表的背景信息**

This section provides you with background information on the way GATE and Geant4 handle physics lists. To go in depth, you can also read the \[guide from Geant4\](<https://geant4.web.cern.ch/documentation/dev/plg_html/PhysicsListGuide/physicslistguide.html>).

> 中文：本节为您提供有关GATE和Geant4处理物理列表的方式的背景信息。要深入了解，您还可以阅读\[来自Geant4\的指南](<https://geant4.web.cern.ch/documentation/dev/plg_html/PhysicsListGuide/physicslistguide.html>)。

Geant4 knows "processes" as the basic concept (C++ class) that handles physics interactions. It groups processes that describe logically related interactions into so-called Physics Constructors. G4EmStandardPhysics is such a constructor. It groups processes that describe electromagnetic interactions. G4OpticalPhysics is another such grouping. There are also constructors related to hadron physics, or nuclear decay, etc.

> 中文：Geant4 知道“过程”是处理物理交互的基本概念（C++ 类）。它将描述逻辑相关交互的过程分组为所谓的物理构造函数。 G4EmStandardPhysics就是这样一个构造函数。它对描述电磁相互作用的过程进行分组。 G4OpticalPhysics 是另一个这样的分组。还有与强子物理或核衰变等相关的构造函数。

A physics list is a grouping at yet another logical level. It combines physics constructors, and it provides the user with functionality to combine them while attempting to keep to whole list coherent. There can only be 1 physics list per simulation. Internally, Geant4 distinguishes between physics constructors in terms of physics type and mutually excludes constructors with the same physics type. For example: a physics list can only contain physics constructor for elastic hadron physics (physics type 5). There are, however, physics constructors that can be added to a list without requiring another constructor to be removed, e.g. Optical physics, because the processes grouped in the constructor do not compete with processes from another constructor. Constructors that do not impose a compatibility check have physics type 0. Mutually exclusive constructors have physics type \>0, e.g. bHadronElastic = 5, bHadronInelastic = 6, etc.

> 中文：物理列表是另一个逻辑级别的分组。它结合了物理构造函数，并为用户提供了组合它们的功能，同时尝试保持整个列表的连贯性。每个 simulation 只能有 1 个物理列表。在内部，Geant4 根据物理类型区分物理构造函数，并相互排除具有相同物理类型的构造函数。例如：物理列表只能包含弹性强子物理（物理类型 5）的物理构造函数。但是，可以将物理构造函数添加到列表中，而无需删除另一个构造函数，e.g。光学物理，因为构造函数中分组的进程不会与另一个构造函数中的进程竞争。不进行兼容性检查的构造函数的物理类型为 0。互斥构造函数的物理类型为 \>0, e.g。 bHadronElastic = 5，bHadronInelastic = 6，等等。

Now to GATE: Geant4 pre-implements reference physics lists with different hadron physics constructors, and with and without additional electronic magnetic constructors (see above). It does not, however, pre-implement pure electromagnetic physics lists. To allow users to say:

> 中文：现在到GATE：Geant4预实现具有不同强子物理构造函数的参考物理列表，以及带有和不带有附加电子磁构造函数的参考物理列表（见上文）。然而，它并没有预先实施纯电磁物理列表。让用户说：

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
```

GATE dynamically creates a physics list class around the G4EmStandardPhysics physics constructor. Additionally, GATE allows users to add other physics constructors to the physics list, e.g. "G4OpticalPhysics". So technically, when you write:

> 中文：GATE围绕G4EmStandardPhysics物理构造函数动态创建物理列表类。此外，GATE允许用户将其他物理构造函数添加到物理列表e.g中。 “G4OpticalPhysics”。所以从技术上来说，当你写：

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
sim.physics_manager.special_physics_constructors = ["G4OpticalPhysics"],
```

You get a physics list created based on G4EmStandardPhysics extended by the processes from the G4OpticalPhysics constructor.

> 中文：您将获得基于 G4EmStandardPhysics 创建的物理列表，该列表由 G4OpticalPhysics 构造函数中的进程扩展。

If you write

> 中文：如果你写

``` python
sim.physics_manager.physics_list_name = "G4OpticalPhysics"
```

You get a physics list created based on G4OpticalPhysics, that's it. No process from G4EmStandardPhysics, unless also present in the G4OpticalPhysics constructor.

> 中文：您会得到一个基于 G4OpticalPhysics 创建的物理列表，仅此而已。 G4EmStandardPhysics 中没有任何进程，除非也出现在 G4OpticalPhysics 构造函数中。


<!-- Source: user_guide_optical_photons.rst -->


<a id="details-optical-photons-详细信息-光学光子"></a>
# Details: Optical photons

**中文：详细信息：光学光子**

Before discussing how to use the optical photon tracking, it has to be mentioned that there are a few disadvantages in using optical transport. First, the simulation time will increase dramatically. For example, most scintillators used in PET generate in the order of 10,000 optical photons at 511 keV, which means that approximately 10,000 more particles have to be tracked for each annihilation photon that is detected. Although the tracking of optical photons is relatively fast, a simulation with optical photon tracking can easily be a factor thousand slower than one without. Finally, in order to perform optical simulations, many parameters are needed for the materials and surfaces, some of which may be difficult to determine.

> 中文：在讨论如何使用光学光子跟踪之前，必须提到使用光学传输有一些缺点。首先，simulation时间将急剧增加。例如，PET中使用的大多数闪烁体在511 keV处产生大约10,000个光学光子，这意味着对于检测到的每个湮灭光子，必须跟踪大约10,000个以上的粒子。尽管光学光子的跟踪速度相对较快，但带有光学光子跟踪的simulation很容易比不带有光学光子跟踪的§0002慢千倍。最后，为了进行光学模拟，材料和表面需要许多参数，其中一些参数可能难以确定。

<a id="optical-photon-generation-光学光子产生"></a>
## Optical Photon Generation

**中文：光学光子产生**

Optical photon source can be implemented as any particle source using the GenericSource class. The particle type should be set to <span class="title-ref">opticalphoton</span>. Optical photon polarization is not yet implemented. A random polarization is therefore assumed.

> 中文：光学光子source可以使用GenericSource类实现为任何粒子source。粒子类型应设置为<span class="title-ref">opticalphoton</span>。光学光子偏振尚未实现。因此假设随机极化。

``` python
source = sim.add_source('GenericSource', 'OpticalPhotonSource')
source.particle = 'opticalphoton'
source.position.type = 'point'
source.position.translation = [0, 0, 0]
source.n = 100
source.energy.mono = 1.9*eV
source.mother = 'world
source.direction.type = "iso"
```

<a id="optical-photon-physics-光学光子物理"></a>
## Optical photon physics

**中文：光学光子物理**

To enable optical physics in Gate10, one must add the following line:

> 中文：要在 Gate10 中启用光学物理，必须添加以下行：

``` python
sim.physics_manager.special_physics_constructors.G4OpticalPhysics = True
```

This allows the following processes:

> 中文：这允许以下过程：

- OpticalAbsorption
- OpticalRayleigh
- OpticalBoundary
- OpticalMie
- OpticalWLS
- Scintillation
- Cerenkov

中文：
- OpticalAbsorption
- OpticalRayleigh
- OpticalBoundary
- OpticalMie
- OpticalWLS
- 闪烁
- 切连科夫

<a id="defining-material-properties-定义材料属性"></a>
## Defining material properties

**中文：定义材料属性**

The optical properties of materials are stored in a material property table. In this table each of the properties of a material is identified by a name. There are two kinds of properties. The first are constant properties, these contain only one value. The second are property vectors, these contain properties that depend on the energy of the optical photon. Such a vector is a list of energy-value pairs.

> 中文：材料的光学特性存储在材料特性表中。在此表中，材料的每个属性均由名称标识。有两种属性。第一个是常量属性，它们仅包含一个值。第二个是属性向量，它们包含取决于光学光子能量的属性。这样的向量是能量值对的列表。

The property tables for the materials used in a simulation are to be stored in a file separate from the material database. This makes it easier to change the properties without having to change the material database. This file should be named *Materials.xml*. When GATE reads in a material from the materials database, it also checks if the Materials.xml file contains a property table for this material. If so, this table is read in and coupled to the material.

> 中文：simulation中使用的材料的属性表将存储在与材料数据库分开的文件中。这使得更改属性变得更加容易，而无需更改材料数据库。该文件应命名为*Materials.xml*。当GATE从材料数据库中读入材料时，它还会检查Materials.xml文件是否包含该材料的属性表。如果是这样，则读入该表并将其与材料结合起来。

This file can be imported in your Python script using the following line:

> 中文：可以使用以下行将该文件导入到您的Python脚本中：

``` python
sim.physics_manager.optical_properties_file = "path_to_file/Materials.xml"
```

The following sections describe the properties that can be defined in the *Materials.xml* file for the various optcial processes.

> 中文：以下部分描述了可以在 *Materials.xml* 文件中为各种光学工艺定义的属性。

<a id="scintillation-闪烁"></a>
## Scintillation

**中文：闪烁**

A scintillator is characterized by its photon emission spectrum. The scintillation follows an exponential decay with up to three time constants. The relative strength of the components as a fraction of the total scintillation yield is given by <span class="title-ref">SCINTILLATIONYIELD1</span>, <span class="title-ref">SCINTILLATIONYIELD2</span> and <span class="title-ref">SCINTILLATIONYIELD3</span>. The emission spectra of the decays are given by the property vectors <span class="title-ref">SCINTILLATIONCOMPONENT1</span>, <span class="title-ref">SCINTILLATIONCOMPONENT2</span> and <span class="title-ref">SCINTILLATIONCOMPONENT3</span> and the time constants <span class="title-ref">SCINTILLATIONTIMECONSTANT1</span>, <span class="title-ref">SCINTILLATIONTIMECONSTANT2</span> and <span class="title-ref">SCINTILLATIONTIMECONSTANT3</span>. These vectors specify the probability that a photon with the given energy is emitted. The sum of each of the vectors should therefore be one.

> 中文：闪烁体的特征在于其光子发射光谱。闪烁遵循最多三个时间常数的指数衰减。各组分相对强度占总闪烁产额的比例由<span class="title-ref">SCINTILLATIONYIELD1</span>、<span class="title-ref">SCINTILLATIONYIELD2</span>和<span class="title-ref">SCINTILLATIONYIELD3</span>给出。衰变的发射光谱由属性向量<span class="title-ref">SCINTILLATIONCOMPONENT1</span>、<span class="title-ref">SCINTILLATIONCOMPONENT2</span>和<span class="title-ref">SCINTILLATIONCOMPONENT3</span>以及时间常数<span class="title-ref">SCINTILLATIONTIMECONSTANT1</span>、<span class="title-ref">SCINTILLATIONTIMECONSTANT2</span>和<span class="title-ref">SCINTILLATIONTIMECONSTANT3</span>给出。这些向量指定发射具有给定能量的光子的概率。因此，每个向量的总和应该为 1。

In order to have scintillation in a material, the first parameter that has to be specified is the <span class="title-ref">SCINTILLATIONYIELD</span> (1/Mev, 1/keV), which gives the number of photons that is emitted per amount of energy absorbed, or, more precisely, it gives the expectation value of this number, since the real number of emitted photons follows a normal distribution. The variance of this normal distribution is <span class="title-ref">RESOLUTIONSCALE</span> times this expectation value. Thus, for example, when a gamma photon deposits amount of energy in the scintillator, optical photons are emitted with an expectation value of:

> 中文：为了在材料中产生闪烁，必须指定的第一个参数是<span class="title-ref">SCINTILLATIONYIELD</span>（1/Mev，1/keV），它给出了每吸收能量所发射的光子数，或者更准确地说，它给出了该数字的期望值，因为发射的光子的实际数量遵循正态分布。此正态分布的方差是此期望值的 <span class="title-ref">RESOLUTIONSCALE</span> 倍。因此，例如，当伽马光子在闪烁体中沉积大量能量时，会发射光学光子，其期望值为：

``` math
\mu_N = E \cdot SCINTILLATIONYIELD
```

...

> 中文：...

and a standard deviation of :

> 中文：标准差为：

``` math
\sigma_N = RESOLUTIONSCALE \cdot \sqrt{E \cdot SCINTILLATIONYIELD}.
```

The parameters <span class="title-ref">RESOLUTIONSCALE</span> can be calculated from the energy resolution of the scintillator. The energy resolutions specified in the literature may contain contributions of electronic noise. The energy resolution needed to calculate the RESOLUTIONSCALE should be the intrinsic energy resolution of the scintillator.

> 中文：参数<span class="title-ref">RESOLUTIONSCALE</span>可以根据闪烁体的能量分辨率计算出来。文献中指定的能量分辨率可能包含电子噪声的贡献。计算RESOLUTIONSCALE所需的能量分辨率应该是闪烁体的固有能量分辨率。

``` math
RESOLUTIONSCALE = \frac{R}{2 \sqrt{2 \cdot \log(2)}} \cdot \sqrt{E \cdot SCINTILLATIONYIELD},
```

where <span class="title-ref">R</span> is the energy resolution (FWHM - Full width at half maximum) at energy \`E\`:

> 中文：其中 <span class="title-ref">R</span> 是能量 \`E\` 处的能量分辨率（FWHM - 半峰全宽）：

``` XML
<material name="BGO">
    <propertiestable>
        <property name="SCINTILLATIONYIELD" value="8500" unit="1/MeV"/>
        <property name="RESOLUTIONSCALE" value="1.0"/>
        <property name="SCINTILLATIONTIMECONSTANT1" value="300" unit="ns"/>
        <property name="SCINTILLATIONTIMECONSTANT2" value="60" unit="ns"/>
        <property name="SCINTILLATIONYIELD1" value="0.9"/>
        <property name="SCINTILLATIONYIELD2" value="0.1"/>
        <propertyvector name="SCINTILLATIONCOMPONENT1" energyunit="eV">
            <ve energy="2.5" value="1"/>
            <ve energy="2.5" value="1"/>
        </propertyvector>
        <propertyvector name="SCINTILLATIONCOMPONENT2" energyunit="eV">
            <ve energy="2.5" value="1"/>
            <ve energy="2.5" value="1"/>
        </propertyvector>
    </propertiestable>
</material>
```

In the above example the scintillation of BGO (Bismuth Germanate) is set to have a scintillation yield of 8500 optical photons per MeV, with a resolution scale of 1.0. Two scintillation time constants are defined and set to 300 ns and 60 ns. Their corresponding light yield are set to 0.9 for the first component and 0.1 for the second component. For simplification, the emission spectra of are set to a single energy of 2.5 eV with a relative intensity of 1.

> 中文：在上面的示例中，BGO（德国铋）的闪烁设置为每MeV 8500 个光学光子的闪烁产量，分辨率比例为 1.0。定义两个闪烁时间常数并将其设置为 300 ns 和 60 ns。第一个组件相应的光输出设置为 0.9，第二个组件相应的光输出设置为 0.1。为了简化，发射光谱设置为单一能量 2.5 eV，相对强度为 1。

<a id="cerenkov-photons-切伦科夫光子"></a>
## Cerenkov photons

**中文：切伦科夫光子**

The radiation of Cerenkov light occurs when a charged particle moves through a dispersive medium faster than the group velocity of light in that medium. Photons are emitted on the surface of a cone, whose opening angle with respect to the particle’s instantaneous direction decreases as the particle slows down. To generate Cerenkov optical photons in a material, refractive index must be specified using the material property name <span class="title-ref">RINDEX</span>.

> 中文：当带电粒子穿过色散介质的速度快于该介质中光的群速度时，就会发生切伦科夫光的辐射。光子在圆锥体表面发射，圆锥体相对于粒子瞬时方向的张角随着粒子减速而减小。要在材料中生成切伦科夫光学光子，必须使用材料属性名称<span class="title-ref">RINDEX</span>指定折射率。

``` XML
<material name="PWO">
    <propertiestable>
        <propertyvector name="RINDEX" energyunit="eV">
            <ve energy="1.84" value="2.16"/>
            <ve energy="4.08" value="2.16"/>
        </propertyvector>
    </propertiestable>
</material>
```

In this example, the refractive index of PWO (Lead Tunstate) is set to a constant value of 2.16 on the optical photon energy range of 1.84 eV to 4.08 eV.

> 中文：在此示例中，在 1.84 eV 至 4.08 eV 的光学光子能量范围内，PWO（铅钨态）的折射率设置为恒定值 2.16。

**Warning about Cherenkov process:** Only activating the Cherenkov process is not enough to add the Cerenkov process in a volume. One also need to define an appropriate physics cut in the volume of interest, for the particule type of interest. For instance a cut in the order of 0.1 mm is required for electrons in order to generate Cerenkov photons.

> 中文：**有关切伦科夫进程的警告：** 仅激活切伦科夫进程不足以将切伦科夫进程添加到volume中。还需要针对感兴趣的粒子类型在感兴趣的volume中定义适当的物理切割。例如，电子需要 0.1 毫米左右的切口才能产生切伦科夫光子。

``` python
sim.physics_manager.set_production_cut(my_volume.name, "e-", 0.1*mm)
```

<a id="absorption-吸收"></a>
## Absorption

**中文：吸收**

This process kills the particle. It requires the Material.xml properties filled by the user with the Absorption length ABSLENGTH (average distance traveled by a photon before being absorbed by the medium):

> 中文：这个过程杀死了粒子。它需要用户用吸收长度ABSLENGTH（光子在被介质吸收之前行进的平均距离）填充Material.xml属性：

``` XML
<material name="LSO">
    <propertiestable>
        <propertyvector name="ABSLENGTH" unit="m" energyunit="eV">
            <ve energy="1.84" value="50"/>
            <ve energy="4.08" value="50"/>
        </propertyvector>
    </propertiestable>
</material>
```

In this example the absorption length of LSO (Lutetium Oxyorthosilicate) is set to a constant value of 50 m on the optical photon energy range of 1.84 eV to 4.08 eV.

> 中文：在此示例中，LSO（氧原硅酸镥）的吸收长度在 1.84 eV 至 4.08 eV 的光学光子能量范围内设置为 50 m 的恒定值。

<a id="mie-scattering-米氏散射"></a>
## Mie Scattering

**中文：米氏散射**

Mie Scattering is an analytical solution of Maxwell’s equations for scattering of optical photons by spherical particles. It is significant only when the radius of the scattering object is of order of the wave length.The analytical expressions for Mie Scattering are very complicated. One common approximation (followed by Geant4) made is called Henyey-Greenstein (HG).

> 中文：米氏散射是球形粒子散射光学光子的麦克斯韦方程组的解析解。仅当散射物体的半径为波length.The量级时，它才有意义。米氏散射的解析表达式非常复杂。一种常见的近似（后跟 Geant4）称为 Henyey-Greenstein (HG)。

The Geant4 implementation of this model defines the differential cross section by:

> 中文：该模型的Geant4实现通过以下方式定义微分横截面：

``` math
\frac{d\sigma}{d\Omega} = r\frac{d\sigma(\theta_f, g_f)}{d\Omega} + (1-r)\frac{d\sigma(\theta_b, g_b)}{d\Omega},
```

where the forward (repectively backward) anisotropy is defined by the parameter $`g_f`$ (respectively $`g_b`$). It corresponds to:

> 中文：其中前向（分别为后向）各向异性由参数 $`g_f`$（分别为 $`g_b`$）定义。它对应于：

``` math
g_{f,b} = <\cos[\theta_{f, b}]>,
```

the average cosine of the forward and backward scatterings angle $`\theta_{f,b}`$. These forward and backward anisotropies are defined in GATE in the *Materials.xml* file as the parameters <span class="title-ref">MIEHG_FORWARD</span> and <span class="title-ref">MIEHG_BACKWARD</span>. The parameter $`r`$ is the ratio of forward to total scattering. It is defined in GATE in the *Materials.xml* file as the parameter <span class="title-ref">MIEHG_FORWARD_RATIO</span>. Finally the energy-dependant scattering length is defined in the *Materials.xml* file as the parameter <span class="title-ref">MIEHG</span>.

> 中文：前向和后向散射角的平均余弦$`\theta_{f,b}`$。这些前向和后向各向异性在*Materials.xml* 文件的GATE 中定义为参数<span class="title-ref">MIEHG_FORWARD</span> 和<span class="title-ref">MIEHG_BACKWARD</span>。参数 $`r`$ 是前向散射与总散射的比率。它在*Materials.xml* 文件的GATE 中定义为参数<span class="title-ref">MIEHG_FORWARD_RATIO</span>。最后，能量相关的散射长度在 *Materials.xml* 文件中定义为参数<span class="title-ref">MIEHG</span>。

``` XML
<material name="Epidermis">
    <propertiestable>
        <property name="MIEHG_FORWARD" value="0.8" />
        <property name="MIEHG_BACKWARD" value="0.8" />
        <property name="MIEHG_FORWARD_RATIO" value="1.0" />
        <propertyvector name="MIEHG" unit="mm" energyunit="eV">
            <ve energy="1.8" value="0.07326"/>
            <ve energy="1.87" value="0.07326"/>
            <ve energy="2.0" value="0.07326"/>
        </propertyvector>
    </propertiestable>
</material>
```

In the above example, the Mie scattering of the epidermis is set to have a forward and backward anisotropy of 0.8, with a forward ratio of 1.0. The energy-dependant scattering length is set to aconstant value of 0.07326 mm on the optical photon energy range of 1.8 eV to 2.0 eV.

> 中文：在上面的例子中，表皮的米氏散射设置为前后各向异性为0.8，前向比为1.0。在1.8 eV至2.0 eV的光学光子能量范围内，能量相关的散射长度被设置为0.07326 mm的恒定值。

<a id="rayleigh-scattering-瑞利散射"></a>
## Rayleigh Scattering

**中文：瑞利散射**

Rayleigh scattering is the scattering of light by particles much smaller than the wavelength of the light. It is implemented in Geant4 as a special case of Mie scattering. It is defined in GATE as a energy-dependant scattering length vector in the *Materials.xml* file with the parameter <span class="title-ref">RAYLEIGH</span>.

> 中文：瑞利散射是远小于光波长的粒子对光的散射。它作为米氏散射的特例在Geant4中实现。它在GATE中定义为*Materials.xml*文件中的能量相关散射长度向量，参数为<span class="title-ref">RAYLEIGH</span>。

``` XML
<material name="Water">
    <propertiestable>
        <propertyvector name="RAYLEIGH" unit="mm" energyunit="eV">
            <ve energy="1.0" value="10.8"/>
            <ve energy="1.97" value="10.8"/>
            <ve energy="2.34" value="10.3"/>
            <ve energy="4.0" value="10.4"/>
        </propertyvector>
    </propertiestable>
</material>
```

In the above example the Rayleigh scattering length of a turbid water is set to values of 10.8 mm to 10.3 mm on the optical photon energy range of 1 eV to 4 eV.

> 中文：在上面的示例中，在1 eV至4 eV的光学光子能量范围内，浊水的瑞利散射长度被设置为10.8 mm至10.3 mm的值。

<a id="fluorescence-wavelength-shifting-wls-荧光-波长偏移-wls"></a>
## Fluorescence / Wavelength shifting (WLS)

**中文：荧光/波长偏移 (WLS)**

Fluorescence is a 3 step process: The fluorophore is in an excited state after the absorption of an optical photon provided by an external source (laser, lamp). The life time of the excited state is of order of 1-10ns during which the fluorophore interacts with its environment and ends-up in a relaxed-excited state. The last step is the emission of a fluorescent photon which energy/wave length is smaller(larger) than the one of the excitation optical photon.

> 中文：荧光是一个 3 步过程：荧光团在吸收外部source（激光、灯）提供的光学光子后处于激发态。激发态的寿命约为 1-10ns，在此期间荧光团与其环境相互作用并最终处于松弛激发态。最后一步是发射能量/波长小于（大于）激发光学光子的荧光光子。

![image](../figures/optical_fluorescence.gif)

Gate user needs to provide four parameters/properties to define the fluorescent material: <span class="title-ref">RINDEX</span>, <span class="title-ref">WLSABSLENGTH</span>, <span class="title-ref">WLSCOMPONENT</span> and <span class="title-ref">WLSTIMECONSTANT</span>. The <span class="title-ref">WLSABSLENGTH</span> defines the fluorescence absorption length which is the average distance travelled by a photon before it is absorbed by the fluorophore. This distance could be very small but probably not set to 0 otherwise the photon will be absorbed immediately upon entering the fluorescent volume and fluorescent photon will appear only from the surface. The <span class="title-ref">WLSCOMPONENT</span> describes the emission spectrum of the fluorescent volume by giving the relative strength between different photon energies. Usually these numbers are taken from measurements (i.e. emission spectrum). The <span class="title-ref">WLSTIMECONSTANT</span> defines the time delay between the absorption and re-emission. The WLS process has an absorption spectrum and an emission spectrum. If these overlap then a WLS photon may in turn be absorpted and emitted again. If you do not want that you need to avoid such overlap. The WLS process does not distinguish between "original" photons and WLS photons:

> 中文：门用户需要提供四个参数/属性来定义荧光材料：<span class="title-ref">RINDEX</span>、<span class="title-ref">WLSABSLENGTH</span>、<span class="title-ref">WLSCOMPONENT</span>和<span class="title-ref">WLSTIMECONSTANT</span>。 <span class="title-ref">WLSABSLENGTH</span>定义了荧光吸收长度，它是光子在被荧光团吸收之前行进的平均距离。该距离可能非常小，但可能不会设置为 0，否则光子在进入荧光volume后将立即被吸收，并且荧光光子将仅从表面出现。 <span class="title-ref">WLSCOMPONENT</span> 通过给出不同光子能量之间的相对强度来描述荧光volume的发射光谱。通常这些数字取自测量结果（i.e.发射光谱）。 <span class="title-ref">WLSTIMECONSTANT</span>定义了吸收和再发射之间的时间延迟。 WLS过程具有吸收光谱和发射光谱。如果这些重叠，则WLS光子可能会被吸收并再次发射。如果您不希望这样，则需要避免这种重叠。 WLS过程不区分“原始”光子和WLS光子：

``` XML
<material name="Fluorescein">
    <propertiestable>
        <propertyvector name="RINDEX" energyunit="eV">
            <ve energy="1.0" value="1.4"/>
            <ve energy="4.13" value="1.4"/>
        </propertyvector>
        <propertyvector name="WLSABSLENGTH" unit="cm" energyunit="eV">
            <ve energy="3.19" value="2.81"/>
            <ve energy="3.20" value="2.82"/>
            <ve energy="3.21" value="2.81"/>
        </propertyvector>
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
```

In this example fluorescence propoerties of [fluorescein](https://en.wikipedia.org/wiki/Fluorescein) in a solution (water or alcohol) is defined with aconstant refractive index of 1.4, a fluorescence absorption length of 2.81 cm to 2.82 cm on the optical photon energy range of 3.19 eV to 3.21 eV. The fluorescence emission spectrum is defined with relative intensities over the 1.771 eV to 3.099 eV range. The time constant of the fluorescence is set to 1.7 ns.

> 中文：在此示例中，[荧光素](https://en.wikipedia.org/wiki/Fluorescein) 在溶液（水或酒精）中的荧光特性被定义为恒定折射率为 1.4，在光学光子能量范围为 3.19 eV 至 3.21 eV 上，荧光吸收长度为 2.81 cm 至 2.82 cm。荧光发射光谱定义为 1.771 eV 至 3.099 eV 范围内的相对强度。荧光时间常数设置为 1.7 ns。

<a id="boundary-processes-边界过程"></a>
## Boundary Processes

**中文：边界过程**

When a photon arrives at a medium boundary its behavior depends on the nature of the two materials that join at that boundary.

> 中文：当光子到达介质边界时，其行为取决于在该边界处连接的两种材料的性质。

In the case of two dielectric materials, the photon can undergo total internal reflection, refraction or reflection, depending on the photon’s wavelength, angle of incidence, and the refractive indices on both sides of the boundary. In the case of an interface between a dielectric and a metal, the photon can be absorbed by the metal or reflected back into the dielectric. When simulating a perfectly smooth surface, the user doesn’t have to provide a G4Surface. The only relevant property is the refractive index (RINDEX) of the two materials on either side of the interface. Geant4 will calculate from Snell’s Law the probabilities of refraction and reflections.

> 中文：在两种介电材料的情况下，光子可以经历全内反射、折射或反射，具体取决于光子的波长、入射角和边界两侧的折射率。在电介质和金属之间的界面的情况下，光子可以被金属吸收或反射回电介质中。当模拟完美光滑的表面时，用户不必提供G4Surface。唯一相关的属性是界面两侧两种材料的折射率 (RINDEX)。 Geant4 将根据斯涅尔定律计算折射和反射的概率。

<a id="defining-surfaces-定义表面"></a>
### Defining surfaces

**中文：定义表面**

![image](../figures/surface-definition.png)

The photon travels through the surface between the two volumes Volume1 and Volume2. The surface between Volume1 and Volume2 is NOT the same surface as that between Volume2 and Volume1; the surface definition is directional. When there is optical transport in both directions, two surfaces should be created.

> 中文：光子穿过两个 volumes Volume1 和 Volume2 之间的表面。 Volume1 和 Volume2 之间的表面与 Volume2 和 Volume1 之间的表面NOT相同；表面定义是有方向的。当两个方向上都有光传输时，应创建两个表面。

To create optical surfaces from Volume1 to Volume2 and *vice versa*, the following commands should be used:

> 中文：要创建从 Volume1 到 Volume2 以及*反之亦然*的光学表面，应使用以下命令：

``` python
sim.physics_manager.add_optical_surface(
    volume_from="name_of_volume 1",
    volume_to="name_of_volume 2",
    g4_surface_name="surface_name"
)

sim.physics_manager.add_optical_surface(
    volume_from="name_of_volume 2",
    volume_to="name_of_volume 1",
    g4_surface_name="surface_name"
)
```

While the <span class="title-ref">volume_from</span> and <span class="title-ref">volume_to</span> arguments must reference a volume defined in the Python simulation script, <span class="title-ref">surface_name</span> can be any surface defined in the *SurfaceProperties.xml* file. This external file must be loaded with the following command:

> 中文：虽然 <span class="title-ref">volume_from</span> 和 <span class="title-ref">volume_to</span> 参数必须引用 Python simulation 脚本中定义的 volume，但 <span class="title-ref">surface_name</span> 可以是 *SurfaceProperties.xml* 文件中定义的任何曲面。必须使用以下命令加载此外部文件：

``` python
sim.physics_manager.surface_properties_file = "path_to/SurfaceProperties.xml"
```

*Note: a \`SurfaceProperties.xml \<https://github.com/OpenGATE/opengate/blob/master/opengate/data/SurfaceProperties.xml\>\`\_ file already containing many surfaces type is loaded by default when imortint the opengate module. It is located in the Gate installation directory in the \`data\` folder.*

> 中文：*注意：当 imortint opengate 模块时，默认情况下会加载已包含许多表面类型的 \`SurfaceProperties.xml \<https://github.com/OpenGATE/opengate/blob/master/opengate/data/SurfaceProperties.xml\>\`\_ 文件。它位于 Gate 安装目录的 \`data\` 文件夹中。*

Surfaces can be defined in this file in two ways corresponding to two boundary models: - The **LUT_Davis model** ; - The **Unified model**.

> 中文：在此文件中可以通过两种方式定义曲面，对应于两个边界模型： - **LUT_Davis模型**； - **统一模型**。

<a id="lut-davis-model-lut-davis型号"></a>
### LUT_Davis model

**中文：LUT_Davis型号**

This is a model for optical transport called the LUT Davis model \[Roncali& Cherry(2013)\]. The model is based on measured surface data and allows the user to choose from a list of available surface finishes. Provided are a rough and a polished surface that can be used without reflector, or in combination with a specular reflector (e.g. ESR) or a Lambertian reflector (e.g. Teflon). The specular reflector can be coupled to the crystal with air or optical grease. Teflon tape is wrapped around the crystal with 4 layers.

> 中文：这是一个称为 LUT Davis 模型 \[Roncali& Cherry(2013)\] 的光传输模型。该模型基于测量的表面数据，并允许用户从可用表面光洁度列表中进行选择。 Provided are a rough and a polished surface that can be used without reflector, or in combination with a specular reflector (e.g. ESR) or a Lambertian reflector (e.g. Teflon).镜面反射器可以通过空气或光学油脂耦合到晶体。特氟龙胶带缠绕在水晶周围 4 层。

``` XML
<surface model="DAVIS" name="RoughTeflon_LUT" type="dielectric_LUTDAVIS" finish="RoughTeflon_LUT">
</surface>
```

The above example show how the <span class="title-ref">RoughTeflon_LUT</span> surface name is defined. Surface names of available LUTs are:

> 中文：上面的示例显示了如何定义<span class="title-ref">RoughTeflon_LUT</span>表面名称。可用LUTs的表面名称为：

<table style="width:97%;">
<colgroup>
<col style="width: 12%" />
<col style="width: 16%" />
<col style="width: 22%" />
<col style="width: 19%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr>
<th></th>
<th><blockquote>
<p>BARE</p>
</blockquote></th>
<th><blockquote>
<p>TEFLON</p>
</blockquote></th>
<th><blockquote>
<p>ESR AIR</p>
</blockquote></th>
<th><blockquote>
<p>ESR GREASE</p>
</blockquote></th>
</tr>
</thead>
<tbody>
<tr>
<td>POLISHED</td>
<td>Polished_LUT</td>
<td>PolishedTeflon_LUT</td>
<td>PolishedESR_LUT</td>
<td>PolishedESRGrease_LUT</td>
</tr>
<tr>
<td>ROUGH</td>
<td>Rough_LUT</td>
<td>RoughTeflon_LUT</td>
<td><blockquote>
<p>RoughESR_LUT</p>
</blockquote></td>
<td><blockquote>
<p>RoughESRGrease_LUT</p>
</blockquote></td>
</tr>
</tbody>
</table>

> 中文：<table style="width:97%;"> <colgroup> <col style="width: 12%" /> <col style="width: 16%" /> <col style="width: 22%" /> <col style="width: 19%" /> <col style="width: 25%" /> </colgroup> <thead> <tr> <th></th> <th><blockquote> <p>BARE</p> </blockquote></th> <th><blockquote> <p>TEFLON</p> </blockquote></th> <th><blockquote> <p>ESR AIR</p> </blockquote></th> <th><blockquote> <p>ESR GREASE</p> </blockquote></th> </tr> </thead> <tbody> <tr> <td>POLISHED</td> <td>Polished_LUT</td> <td>PolishedTeflon_LUT</td> <td>PolishedESR_LUT</td> <td>PolishedESRGrease_LUT</td> </tr> <tr> <td>ROUGH</td> <td>Rough_LUT</td> <td>RoughTeflon_LUT</td> <td><blockquote> <p>RoughESR_LUT</p> </blockquote></td> <td><blockquote> <p>RoughESRGrease_LUT</p> </blockquote></td> </tr> </tbody> </table>

The user can extend the list of finishes with custom measured surface data. In GATE, this can be achieved by utilising [this](https://github.com/LUTDavisModel/Standalone-Application-Installers) tool to calculate LUTs. In the LUT database, typical roughness parameters obtained from the measurements are provided to characterize the type of surface modelled:

> 中文：用户可以使用自定义测量的表面数据来扩展饰面列表。在GATE中，这可以通过利用[this](https://github.com/LUTDavisModel/Standalone-Application-Installers)工具计算LUTs来实现。在LUT数据库中，提供了从测量中获得的典型粗糙度参数来表征建模表面的类型：

- ROUGH: $`Ra=0.48 µm`$, $`\sigma=0.57 µm`$, $`Rpv=3.12 µm`$
- POLISHED: $`Ra=20.8 nm`$, $`\sigma=26.2 nm`$, $`Rpv=34.7 nm`$

中文：
- ROUGH：$`Ra=0.48 µm`$、$`\sigma=0.57 µm`$、$`Rpv=3.12 µm`$
- POLISHED：$`Ra=20.8 nm`$、$`\sigma=26.2 nm`$、$`Rpv=34.7 nm`$

with $`Ra`$ the average roughness ; $`\sigma`$ the roughness rms and $`Rpv`$ the peak-to-valley ratio.

> 中文：$`Ra`$ 为平均粗糙度； $`\sigma`$ 粗糙度 rms 和 $`Rpv`$ 峰谷比。

In addition, the detector surface, called **Detector_LUT**, defines a polished surface coupled to a photodetector with optical grease or a glass interface (similar index of refraction 1.5). Any surface can be used as a detector surface when the Efficiency is set according to the following example:

> 中文：此外，探测器表面称为 **Detector_LUT**，定义了一个抛光表面，通过光学油脂或玻璃界面（类似折射率 1.5）与光电探测器耦合。当根据以下示例设置效率时，任何表面都可以用作检测器表面：

``` XML
<surface model="DAVIS" name="Detector_LUT" type="dielectric_LUTDAVIS" finish="Detector_LUT">
<propertiestable>
   <propertyvector name="EFFICIENCY" energyunit="eV">
       <ve energy="1.84" value="1"/>
       <ve energy="4.08" value="1"/>
   </propertyvector>
</propertiestable>
</surface>
```

<a id="background-背景-2"></a>
#### Background

**中文：背景**

The crystal topography is obtained with atomic force microscopy (AFM). From the AFM data, the probability of reflection (1) and the reflection directions (2) are computationally determined, for incidence angles ranging from 0° to 90°. Each LUT is computed for a given surface and reflector configuration. The reflection probability in the LUT combines two cases: directly reflected photons from the crystal surface and photons that are transmitted to the reflector surface and later re-enter the crystal. The key operations of the reflection process are the following: The angle between the incident photon (Old Momentum) and the surface normal are calculated. The probability of reflection is extracted from the first LUT. A Bernoulli test determines whether the photon is reflected or transmitted. In case of reflection two angles are dcoden from the reflection direction LUT.

> 中文：晶体形貌通过原子力显微镜 (AFM) 获得。根据AFM数据，通过计算确定反射概率 (1) 和反射方向 (2)，入射角范围为 0° 到 90°。每个LUT都是针对给定的表面和反射器配置计算的。 LUT中的反射概率结合了两种情况：从晶体表面直接反射的光子和传输到反射器表面然后重新进入晶体的光子。反射过程的关键操作如下： 计算入射光子（旧动量）与表面法线之间的角度。反射概率是从第一个LUT中提取的。伯努利测试确定光子是反射还是透射。在反射的情况下，两个角度从反射方向LUT开始编码。

![image](../figures/flowchart_lut_model.png)

Old Momentum to New Momentum. The old momentum is the unit vector that describes the incident photon. The reflected/transmitted photon is the New Momentum described by two angles $`\phi`$, $`\theta`$.

> 中文：旧动力到新动力。旧动量是描述入射光子的单位矢量。反射/透射光子是由两个角度 $`\phi`$、$`\theta`$ 描述的新动量。

<a id="unified-model-unified型号"></a>
### UNIFIED Model

**中文：UNIFIED型号**

The UNIFIED model allows the user to control the radiant intensity of the surface: Specular lobe, Specular spike, Backscatter spike (enhanced on very rough surfaces) and Reflectivity (Lambertian or diffuse distribution). The sum of the four constants is constrained to unity. In that model, the micro-facet normal vectors follow a Gaussian distribution defined by sigmaalpha ($`\sigma_{\alpha}`$) given in degrees. This parameter defines the standard deviation of the Gaussian distribution of micro-facets around the average surface normal. In the case of a perfectly polished surface, the normal used by the G4BoundaryProcess is the normal to the surface.

> 中文：UNIFIED模型允许用户控制表面的辐射强度：镜面波瓣、镜面尖峰、反向散射尖峰（在非常粗糙的表面上增强）和反射率（朗伯分布或漫反射分布）。四个常数的总和被限制为统一。在该模型中，微面法向量遵循由 sigmaalpha ($`\sigma_{\alpha}`$) 定义的高斯分布，以度为单位。该参数定义围绕平均表面法线的微面高斯分布的标准偏差。在完美抛光表面的情况下，G4BoundaryProcess 使用的法线是表面的法线。

![image](../figures/reflection_types-and-microfacets.png)

An example of a surface definition looks like:

> 中文：表面定义的示例如下：

``` XML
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
```

The attribute type can be either dielectric_dielectric or dielectric_metal, to model either a surface between two dielectrica or between a dielectricum and a metal. The attribute sigma-alpha models the surface roughness and is discussed in the next section. The attribute finish can have one of the following values: ground, polished, ground-back-painted, polished-back-painted, ground-front-painted and polished-front-painted. It is therefore possible to cover the surface on the inside or outside with a coating that reflects optical photons using Lambertian reflection. In case the finish of the surface is polished, the surface normal is used to calculate the probability of reflection. In case the finish of the surface is ground, the surface is modeled as consisting of small micro-facets. When an optical photon reaches a surface, a random angle

> 中文：属性类型可以是dielectric_dielectric或dielectric_metal，以模拟两个电介质之间或电介质和金属之间的表面。属性 sigma-alpha 对表面粗糙度进行建模，并将在下一节中讨论。属性 finish 可以具有以下值之一：磨光、抛光、磨光背漆、抛光背漆、磨光正面漆和抛光正面漆。因此，可以使用朗伯反射来反射光学光子的涂层覆盖内侧或外侧的表面。如果表面光洁度被抛光，则使用表面法线来计算反射概率。如果表面的光洁度被研磨，则表面被建模为由小微面组成。当光学光子到达表面时，随机角度

is dcoden for the micro facet that is hit by the optical photon. Using the angle of incidence of the optical photon with respect to this micro facet and the refractive indices of the two media, the probability of reflection is calculated.

> 中文：是光学光子撞击的微面的 dcoden。使用光学光子相对于该微面的入射角和两种介质的折射率，可以计算反射概率。

In case the optical photon is reflected, four kinds of reflection are possible. The probabilities of the first three are given by the following three property vectors: - SPECULARSPIKECONSTANT gives the probability of specular reflection about the average surface normal - SPECULARLOBECONSTANT gives the probability of specular reflection about the surface normal of the micro facet - BACKSCATTERCONSTANT gives the probability of reflection in the direction the optical photon came from

> 中文：如果光学光子被反射，可能有四种反射。前三个概率由以下三个属性向量给出： - SPECULARSPIKECONSTANT 给出关于平均表面法线的镜面反射的概率 - SPECULARLOBECONSTANT 给出关于微面表面法线的镜面反射的概率 - BACKSCATTERCONSTANT 给出沿光学光子来源方向反射的概率

LAMBERTIAN (diffuse) reflection occurs when none of the other three types of reflection happens. The probability of Lambertian reflection is thus given by one minus the sum of the other three constants.

> 中文：当其他三种类型的反射都没有发生时，就会发生LAMBERTIAN（漫反射）反射。因此，朗伯反射的概率由一减去其他三个常数之和得出。

![image](../figures/reflections_specular_diffuse_spread.gif)

When the photon is refracted, the angle of refraction is calculated from the surface normal (of the average surface for polished and of the micro facet for rough) and the refractive indices of the two media.

> 中文：当光子折射时，折射角是根据表面法线（抛光的平均表面和粗糙的微面）和两种介质的折射率计算的。

When an optical photon reaches a painted layer, the probability of reflection is given by the property vector <span class="title-ref">REFLECTIVITY</span>. In case the paint is on the inside of the surface, the refractive indices of the media are ignored, and when the photon is reflected, it undergoes Lambertian reflection.

> 中文：当光学光子到达涂漆层时，反射概率由属性向量<span class="title-ref">REFLECTIVITY</span>给出。如果涂料位于表面内部，则忽略介质的折射率，并且当光子被反射时，它会发生朗伯反射。

When the paint is on the outside of the surface, whether the photon is reflected on the interface between the two media is calculated first, using the method described in the previous section. However, in this case the refractive index given by the property vector RINDEX of the surface is used. When the photon is refracted, it is reflected using Lambertian reflection with a probability <span class="title-ref">REFLECTIVITY</span>. It then again has to pass the boundary between the two media. For this, the method described in the previous section is used again and again, until the photon is eventually reflected back into the first medium or is absorbed by the paint.

> 中文：当油漆位于表面外侧时，首先使用上一节中描述的方法计算光子是否在两种介质之间的界面上反射。然而，在这种情况下，使用由表面的属性向量RINDEX给出的折射率。当光子被折射时，它会使用朗伯反射以<span class="title-ref">REFLECTIVITY</span>的概率进行反射。然后它必须再次穿过两种介质之间的边界。为此，一次又一次地使用上一节中描述的方法，直到光子最终反射回第一介质或被油漆吸收。

A dielectric_dielectric surface may have a wavelength dependent property <span class="title-ref">TRANSMITTANCE</span>. If this is specified for a surface it overwrites the Snell’s law’s probability. This allows the simulation of anti-reflective coatings.

> 中文：dielectric_dielectric表面可以具有波长相关属性<span class="title-ref">TRANSMITTANCE</span>。如果为表面指定此值，则会覆盖斯涅尔定律的概率。这允许simulation抗反射涂层。

<a id="detection-of-optical-photons-光学光子的检测"></a>
#### Detection of optical photons

**中文：光学光子的检测**

Optical photons can be detected by using a dielectric-metal boundary. In that case, the probability of reflection should be given by the <span class="title-ref">REFLECTIVITY</span> property vector. When the optical photon is reflected, the UNIFIED model is used to determine the reflection angle. When it is absorbed, it is possible to detect it. The property vector <span class="title-ref">EFFICIENCY</span> gives the probability of detecting a photon given its energy and can therefore be considered to give the internal quantum efficiency. Note that many measurements of the quantum efficiency give the external quantum efficiency, which includes the reflection: $`external quantum efficiency = EFFICIENCY \cdot(1-REFLECTIVITY)`$.

> 中文：光学光子可以通过使用电介质-金属边界来检测。在这种情况下，反射概率应由<span class="title-ref">REFLECTIVITY</span>属性向量给出。当光学光子被反射时，UNIFIED模型用于确定反射角。当它被吸收时，就可以检测到它。属性向量<span class="title-ref">EFFICIENCY</span>给出了在给定能量的情况下检测光子的概率，因此可以被认为给出了内部量子效率。请注意，量子效率的许多测量给出了外部量子效率，其中包括反射：$`external quantum efficiency = EFFICIENCY \cdot(1-REFLECTIVITY)`$。

The hits generated by the detection of the optical photons are generated in the volume from which the optical photons reached the surface. This volume should therefore contain a digitizer.

> 中文：光学光子检测产生的命中是在光学光子到达表面的volume处产生的。因此，volume 应包含一个数字转换器。

<a id="optigan-optigan"></a>
##### OptiGAN

**中文：OptiGAN**

Refer to this [testcase](https://github.com/OpenGATE/opengate/blob/6cd98d3f7d76144889b1615e28a00873ebc28f81/opengate/tests/src/source/test081_simulation_optigan_with_random_seed.py) for a simulation example.

> 中文：有关 simulation 示例，请参阅此[测试用例](https://github.com/OpenGATE/opengate/blob/6cd98d3f7d76144889b1615e28a00873ebc28f81/opengate/tests/src/source/test081_simulation_optigan_with_random_seed.py)。

In the default optical simulations of Gate v10, each optical photon generated is treated as a separate track, which can be quite resource-intensive. For instance, approximately one second is required to simulate the spatial distribution of optical photons detected from a single 511 keV gamma ray interaction in a 20 mm thick layer of bismuth germanate (BGO), which has a light yield of about 8500 photons per MeV. Recent advancements in Monte Carlo simulations using deep learning, particularly with Generative Adversarial Networks (GANs), have shown significant potential in reducing simulation times. We have adopted a specific type of GAN known as Wasserstein GAN to enhance the efficiency of generating optical photons in scintillation crystals, which we have named OptiGAN. For more detailed information, you can refer to this [research paper](https://iopscience.iop.org/article/10.1088/2632-2153/acc782).

> 中文：在 Gate v10 的默认光学模拟中，生成的每个光学光子都被视为一个单独的轨道，这可能非常消耗资源。例如，大约需要一秒来模拟从 20 毫米厚的锗酸铋层 (BGO) 中的单个 511 keV 伽马射线相互作用检测到的光学光子的空间分布，该层的光产量约为每MeV 8500 个光子。使用深度学习的蒙特卡罗模拟的最新进展，特别是生成对抗网络（GANs），在减少simulation时间方面显示出了巨大的潜力。我们采用了一种特定类型的GAN，称为 Wasserstein GAN，以提高闪烁晶体中产生光学光子的效率，我们将其命名为OptiGAN。欲了解更多详细信息，您可以参考这篇[研究论文](https://iopscience.iop.org/article/10.1088/2632-2153/acc782)。

The OptiGAN model trained with 3 x 3 x 3 mm<sup>3</sup> BGO crystal is already included with Gate 10. More models will be added in the future.

> 中文：Gate 10 中已包含使用 3 x 3 x 3 mm<sup>3</sup> BGO 晶体训练的 OptiGAN 模型。未来将添加更多模型。

Users can utilize OptiGAN in two ways: they can integrate it into the simulation file, or they can use it after running the simulation.

> 中文：用户可以通过两种方式使用OptiGAN：可以将其集成到simulation文件中，或者可以在运行simulation后使用它。

<a id="method-1-running-optigan-with-simulation-方法-1-运行-optigan-和-simulation"></a>
## Method 1 - Running OptiGAN with Simulation

**中文：方法 1 - 运行 OptiGAN 和 Simulation**

``` python
optigan = OptiGAN(input_phsp_actor=phsp_actor)
```

<a id="method-2-running-optigan-after-simulation-方法-2-在-simulation-之后运行-optigan"></a>
## Method 2 - Running OptiGAN After Simulation

**中文：方法 2 - 在 Simulation 之后运行 OptiGAN**

``` python
optigan = OptiGAN(root_file_path=hc.get_output_path())
```

Method 1 can be used when a user wants to run OptiGAN within the same simulation file. The `input_phsp_actor` parameter must be set to the phase space actor attached to the crystal in the simulation. The output will then be saved in the folder specified by `sim.output_dir`.

> 中文：当用户想要在同一个 simulation 文件中运行 OptiGAN 时，可以使用方法 1。 `input_phsp_actor`参数必须设置为与simulation中的晶体相连的相空间actor。然后输出将保存在`sim.output_dir`指定的文件夹中。

Method 2 can be used when a user wants to use OptiGAN in a file outside their main simulation file. In this case, the `root_file_path` must be set to the path of the root file obtained from the simulation.

> 中文：当用户想要在主 simulation 文件之外的文件中使用 OptiGAN 时，可以使用方法 2。在这种情况下，`root_file_path`必须设置为从simulation获得的根文件的路径。

<a id="workflow-of-optigan-module-in-gate-10-gate-10-optigan模块的工作流程"></a>
## Workflow of OptiGAN module in Gate 10

**中文：Gate 10 OptiGAN模块的工作流程**

![image](../figures/optigan_working.png)

OptiGAN requires two pieces of input information: the position of gamma interaction in the crystal and the number of optical photons emitted. This information is automatically parsed from the root files when users utilize OptiGAN.

> 中文：OptiGAN需要两条输入信息：晶体中伽马相互作用的位置和发射的光学光子的数量。当用户使用OptiGAN时，会自动从根文件中解析此信息。

- **Position of gamma interaction:** This refers to the coordinate information of gamma interaction with the scintillation crystal.
- **Number of optical photons emitted:** This indicates the total number of optical photons emitted per gamma event.

中文：
- **伽玛相互作用的位置：**这是指伽玛与闪烁晶体相互作用的坐标信息。
- **发射的光学光子数量：** 这表示每个伽马事件发射的光学光子总数。

Obtaining the number of optical photons emitted without modifying Geant4 is challenging. As a workaround for now, we ask users to use a kill actor and add a filter in the test case to eliminate optical photons.

> 中文：在不修改Geant4的情况下获得发射的光学光子的数量是具有挑战性的。作为目前的解决方法，我们要求用户使用kill actor并在测试用例中添加filter来消除光学光子。

``` python
# filter : remove opticalphoton
fe = sim.add_filter("ParticleFilter", "fe")
fe.particle = "opticalphoton"
fe.policy = "reject"

# add a kill actor to the crystal
ka = sim.add_actor("KillActor", "kill_actor2")
ka.attached_to = crystal
ka.filters.append(fe)
```

> [!NOTE]
> Using a kill actor still creates optical photons, but it terminates the track after the first step. This approach provides us with the required information (number of optical photons emitted) as an input for OptiGAN, while also saving tracking time by terminating the photons early.

> [!NOTE]
> 使用kill actor仍然会产生光学光子，但它会在第一步后终止轨道。这种方法为我们提供了所需的信息（发射的光学光子的数量）作为OptiGAN的输入，同时还通过提前终止光子来节省跟踪时间。

![image](../figures/kill_actor.png)

The analysis of computation time gained by using OptiGAN in GATE 10 is still under investigation by the team at UC Davis.

> 中文：UC Davis 团队仍在对 GATE 10 中使用 OptiGAN 所获得的计算时间进行分析。


<!-- Source: user_guide_voxelization.rst -->


<a id="details-volume-and-source-voxelization-详细信息-volume-和-source-体素化"></a>
# Details: Volume and source voxelization

**中文：详细信息：Volume 和 source 体素化**

Voxelization refers to converting Geant4 volumes, composed of analytical shapes such as boxes, spheres, and cylinders, into a 3D image represented as a matrix of voxels. Although particle tracking is generally slower in voxelized volumes (images), voxelization is valuable in several scenarios, such as computing the attenuation map of volumes for image reconstruction.

> 中文：体素化是指将由长方体、球体和圆柱体等分析形状组成的Geant4volumes转换为表示为体素矩阵的3D图像。尽管粒子跟踪在体素化volumes（图像）中通常较慢，但体素化在多种情况下很有价值，例如计算volumes的衰减图以进行图像重建。

The example <span class="title-ref">test015_iec_phantom_voxelize_5</span> illustrates the different steps with complete voxelization of the NEMA IEC 6 spheres phantom.

> 中文：示例<span class="title-ref">test015_iec_phantom_voxelize_5</span>说明了NEMAIEC6球体模型的完整体素化的不同步骤。

<a id="from-volumes-to-voxels-从volumes到体素"></a>
## From volumes to voxels

**中文：从volumes到体素**

To voxelize a specified volume, including all its sub-volumes, use the function call <span class="title-ref">voxelize_geometry</span>. This function requires as input a simulation object that contains the volumes to be voxelized. The second parameter, <span class="title-ref">extent</span>, defines the sub-portion of the scene to be voxelized. By default, it is set to <span class="title-ref">auto</span>, in which case GATE automatically determines the sub-portion to include all volumes within the simulation. Alternatively, <span class="title-ref">extent</span> can be specified as either a tuple of two 3-vectors indicating the diagonally opposite corners of a box-shaped sub-portion of the geometry to be extracted, or as a volume or list of volumes. In the latter scenario, the box is automatically adjusted to encompass the specified volume(s). The third parameter is <span class="title-ref">spacing</span>, which defines the resolution of the output image in millimeters. Additionally, an optional parameter <span class="title-ref">margin</span> can be set to add extra padding (in pixels) around the extracted box-shaped sub-portion specified by <span class="title-ref">extent</span>.

> 中文：要体素化指定的volume，包括其所有子volumes，请使用函数调用<span class="title-ref">voxelize_geometry</span>。此函数需要包含要体素化的volumes的simulation对象作为输入。第二个参数<span class="title-ref">extent</span>定义了要体素化的场景的子部分。默认情况下，它设置为<span class="title-ref">auto</span>，在这种情况下，GATE自动确定子部分以包含simulation内的所有volumes。或者，<span class="title-ref">extent</span>可以指定为两个3向量的元组，指示要提取的几何形状的盒形子部分的对角对角，或者指定为volume或volumes的列表。在后一种情况下，该框会自动调整以包含指定的volume(s)。第三个参数是<span class="title-ref">spacing</span>，它定义输出图像的分辨率（以毫米为单位）。此外，可以设置可选参数<span class="title-ref">margin</span>以在由<span class="title-ref">extent</span>指定的提取的盒形子部分周围添加额外的填充（以像素为单位）。

This algorithm creates an empty image corresponding to the defined <span class="title-ref">extent</span>, iterates over all the voxels within this image, and checks which volume is located at the center of each voxel within the simulation scene. For each distinct volume encountered, a label (an integer) is assigned to the voxel. The correspondence between each label and its associated volume along with its material is recorded.

> 中文：该算法创建与定义的<span class="title-ref">extent</span>对应的空图像，迭代该图像内的所有体素，并检查哪个volume位于simulation场景内每个体素的中心。对于遇到的每个不同的volume，都会为该体素分配一个标签（整数）。记录每个标签与其相关的volume及其材料之间的对应关系。

``` python
# voxelize
volume_labels, image = voxelize_geometry(sim, extent=my_phantom, spacing=(3*mm, 3*mm, 3*mm, margin=1)

# write all output
filenames = write_voxelized_geometry(sim, volume_labels, image, "voxelized_scene.mhd")
```

The output of <span class="title-ref">voxelize_geometry</span> is an image in ITK format and <span class="title-ref">volume_labels</span>, a dictionary structure that describes the correspondence between image voxel values (or labels), the volume name in the scene, and the corresponding material. The second helper function, named <span class="title-ref">write_voxelized_geometry</span>, will write all necessary files for subsequent reading and usage of the voxelized image as a volume in GATE (see the next section). There are four different written files:

> 中文：<span class="title-ref">voxelize_geometry</span>的输出是ITK格式的图像和<span class="title-ref">volume_labels</span>，这是一个字典结构，描述图像体素值（或标签）、场景中的volume名称和相应材质之间的对应关系。第二个辅助函数名为 <span class="title-ref">write_voxelized_geometry</span>，将写入所有必要的文件，以便后续读取和使用体素化图像作为 GATE 中的 volume（请参阅下一节）。有四种不同的写入文件：

- \`volume_labels\`: A JSON file containing label, volume names, and material correspondence.
- \`image\`: The voxelized image in MHD file format.
- \`labels\`: A list of labels with material correspondence (3 values
- \`material_database\`: A list of all materials used.

中文：
- \`volume_labels\`：包含标签、volume名称和材料对应关系的JSON文件。
- \`image\`：MHD文件格式的体素化图像。
- \`labels\`：具有材料对应关系的标签列表（3 个值
- \`material_database\`：使用的所有材料的列表。

The <span class="title-ref">filenames</span> parameter will contain the automatically generated filenames for these four elements (alternatively, the user can set their own filenames).

> 中文：<span class="title-ref">filenames</span>参数将包含这四个元素自动生成的文件名（或者，用户可以设置自己的文件名）。

<a id="from-voxelization-to-imagevolumes-从体素化到imagevolumes"></a>
## From voxelization to ImageVolumes

**中文：从体素化到ImageVolumes**

Once created, the image can be used in a simulation just like any other <span class="title-ref">ImageVolume</span> object. The previously written files are used to retrieve the correspondence between voxels and materials.

> 中文：创建后，图像可以在 simulation 中使用，就像任何其他 <span class="title-ref">ImageVolume</span> 对象一样。先前编写的文件用于检索体素和材料之间的对应关系。

``` python
sim.volume_manager.add_material_database("voxelized_materials.db")
vox = sim.add_volume("ImageVolume", "my_vox")
vox.image = "voxelized_image.mhd"
vox.read_label_to_material("voxelized_labels.json")
```

Here, the three files "voxelized_materials.db", "voxelized_image.mhd" and "voxelized_labels.json" are the ones stored in the previous section.

> 中文：这里，“voxelized_materials.db”、“voxelized_image.mhd”和“voxelized_labels.json”这三个文件是上一节中存储的文件。

<a id="from-activity-source-to-voxelized-source-从活动source到体素化source"></a>
## From activity source to voxelized source

**中文：从活动source到体素化source**

We also provide a convenient function for creating a voxelized source. This function requires the following inputs: - An image - A dictionary that describes the correspondence between labels and volumes (like in previous version) - A dictionary that maps volumes to activity values

> 中文：我们还提供了一个方便的功能来创建体素化source。此函数需要以下输入： - 图像 - 描述标签和 volumes 之间对应关系的字典（如之前的版本） - 将 volumes 映射到活动值的字典

The function generates an image in which each voxel is assigned an activity value.

> 中文：该函数生成一个图像，其中每个体素都被分配了一个活动值。

``` python
activities = {
    "volume1": 1,
    "volume2": 2,
}
img = itk.imread("voxelized_image.mhd")
volume_labels = json.loads(open("voxelized_volumes_labels.json").read())
img_source = voxelized_source(img, volume_labels, activities)
itk.imwrite(img_source, "voxelized_source.mhd")
```

<a id="complete-example-with-the-neam-iec-volume-command-line-使用neamiecvolume-命令行的完整示例"></a>
## Complete example with the NEAM IEC volume + command line

**中文：使用NEAMIECvolume+命令行的完整示例**

The example <span class="title-ref">test015_iec_phantom_voxelize_5</span> demonstrates the complete voxelization process of the NEMA IEC 6-sphere phantom. Additionally, a specific command line facilitates generating various versions of the IEC phantom, as shown below:

> 中文：示例<span class="title-ref">test015_iec_phantom_voxelize_5</span>演示了NEMAIEC6球体模型的完整体素化过程。此外，特定的命令行有助于生成IEC幻像的各种版本，如下所示：

``` bash
voxelize_iec_phantom --spacing 1 -a 1 2 3 4 5 6.6 --bg 0.1 --cyl 0.5  --no_shell -o iec_1mm.mhd --output_source iec_1mm_activity.mha
```

This command will generate a voxelized version of the IEC phantom with a resolution of 1mm, saved in the <span class="title-ref">iec_1mm.mhd</span> file. Additionally, three other files related to volumes, labels, and material properties will be generated. In this example, a voxelized source of activity is also stored, with specified activities in the six spheres (1, 2, 3, 4, 5, and 6.6), background (0.1), and the central cylinder (0.5). The specified activities will then be normalized when used as a voxel source.

> 中文：此命令将生成分辨率为 1mm 的 IEC 模型的体素化版本，保存在 <span class="title-ref">iec_1mm.mhd</span> 文件中。此外，还将生成与volumes、标签和材料属性相关的其他三个文件。在此示例中，还存储了体素化的source活动，其中指定的活动位于六个球体（1、2、3、4、5和6.6）、背景（0.1）和中心圆柱体（0.5）中。当用作体素source时，指定的活动将被标准化。


<!-- Source: user_guide_attenuation.rst -->


<a id="details-attenuation-image-详细信息-衰减图像"></a>
# Details: Attenuation image

**中文：详细信息：衰减图像**

An attenuation map image can be generated from a voxelized volume and its associated materials using the <span class="title-ref">AttenuationImageActor</span>. The example below illustrates how to insert an image as a Geant4 volume and establish a correspondence between pixels and materials. Using this image, the actor creates an attenuation image that matches the dimensions of the <span class="title-ref">ImageVolume</span>, where each pixel is replaced by the linear attenuation coefficient of the respective material. This coefficient, referred to as mu, is derived from the NIST or EPDL database for a specified energy.

> 中文：可以使用<span class="title-ref">AttenuationImageActor</span>从体素化volume及其相关材料生成衰减图图像。下面的示例说明了如何将图像插入为 Geant4 volume 并建立像素和材质之间的对应关系。使用此图像，actor 创建与<span class="title-ref">ImageVolume</span> 尺寸相匹配的衰减图像，其中每个像素都由相应材料的线性衰减系数替换。该系数（称为 mu）源自指定能量的NIST或EPDL数据库。

``` python
# image
patient = sim.add_volume("Image", "patient")
patient.image = paths.data / "patient-4mm.mhd"
patient.material = "G4_AIR"  # material used by default
patient.voxel_materials = [
    [-2000, -900, "G4_AIR"],
    [-900, -100, "Lung"],
    [-100, 0, "G4_ADIPOSE_TISSUE_ICRP"],
    [0, 300, "G4_TISSUE_SOFT_ICRP"],
    [300, 800, "G4_B-100_BONE"],
    [800, 6000, "G4_BONE_COMPACT_ICRU"],
]

# mu map actor (process at the first begin of run only)
mumap = sim.add_actor("AttenuationImageActor", "mumap")
mumap.image_volume = patient  # FIXME volume for the moment, not the name
mumap.output_filename = "mumap.mhd"
mumap.energy = 140.511 * keV
mumap.database = "NIST"  # EPDL
mumap.attenuation_image.write_to_disk = True
mumap.attenuation_image.active = True
```

Upon running the simulation, the "mumap.mhd" file is generated and written to disk.

> 中文：运行simulation后，将生成“mumap.mhd”文件并将其写入磁盘。

There is a corresponding command line tools:

> 中文：有相应的命令行工具：

``` bash
opengate_photon_attenuation_image -i my_image.mhd -l labels.json --mdb materials.db -o mumap.mhd
```

The inputs of the command line are: 1) the image, 2) the label to material correspondance, 3) a database of material.

> 中文：命令行的输入是：1）图像，2）材料对应的标签，3）材料数据库。


<a id="preconfigured-complex-components-预配置的复杂组件"></a>
## Preconfigured complex components

**中文：预配置的复杂组件**



<!-- Source: user_guide_contrib.rst -->


<a id="contributions-贡献"></a>
# Contributions

**中文：贡献**

The [contrib folder](https://github.com/OpenGATE/opengate/tree/master/opengate/contrib) contains additional utilities and functionalities that extend the core capabilities of OpenGATE. These contributions include commonly used tools and configurations, such as:

> 中文：[contrib 文件夹](https://github.com/OpenGATE/opengate/tree/master/opengate/contrib) 包含扩展OpenGATE 核心功能的附加实用程序和功能。这些贡献包括常用的工具和配置，例如：

- Standard imaging phantoms (e.g., NEMA, IEC)
- Linac models
- Predefined SPECT and PET imaging systems

中文：
- 标准成像模型（e.g.、NEMA、IEC）
- 直线加速器模型
- 预定义SPECT和PET成像系统

Several tests within OpenGATE make use of these contributions to facilitate specific applications.

> 中文：OpenGATE 内的多项测试利用这些贡献来促进特定应用。

If you would like to propose a new contribution, please contact the development team. Your additions can help enhance the functionality of OpenGATE for the entire community.

> 中文：如果您想提出新的贡献，请联系开发团队。您的添加可以帮助增强整个社区的 OpenGATE 的功能。


<!-- Source: user_guide_contrib_dose_rate.rst -->


<a id="dose-rate-computation-剂量率计算"></a>
# Dose rate computation

**中文：剂量率计算**

Dose rate computations can be performed using Monte Carlo simulations, especially in the context of dosimetry for targeted radionuclide therapy. To run the simulations, you need to use the following command:

> 中文：剂量率计算可以使用蒙特卡罗模拟进行，特别是在靶向放射性核素治疗的剂量测定背景下。要运行模拟，您需要使用以下命令：

``` bash
dose_rate dose_rate_test1.json -o outputFolder/
```

The <span class="title-ref">dose_rate_test1.json</span> file contains the input parameters for the simulation: SPECT image, CT image, activity to simulate, radionuclide used, number of threads, and visualization settings.

> 中文：<span class="title-ref">dose_rate_test1.json</span> 文件包含simulation 的输入参数：SPECT 图像、CT 图像、要模拟的活动、使用的放射性核素、线程数和可视化设置。

``` json
{
  "# Input CT image": "",
  "ct_image": "./dose_rate_data/29_CT_5mm.mhd",
  "table_mat": "./dose_rate_data/Schneider2000MaterialsTable.txt",
  "table_density": "./dose_rate_data/Schneider2000DensitiesTable.txt",
  "density_tolerance_gcm3": 0.2,

  "# Input activity image": "",
  "activity_image": "./dose_rate_data/385_NM_5mm.mhd",

  "# Input radionuclide": "",
  "radionuclide": "Lu177",

  "# Input total simulated activity in the whole image, in Bq": "",
  "activity_bq": 1e6,

  "# Option: number of threads": "",
  "number_of_threads": 1,

  "# Option: visualisation (for debug)": "",
  "visu": false,

  "# verbosity": "",
  "verbose": true
}
```

The SPECT and CT images provide information on the bio-distribution of the source as well as the density of the different materials. The simulated activity can be relatively low compared to the actual administered activity to reduce simulation times. For example, 10 MBq can be simulated, and then the dose rates can be scaled according to the actual injected activity. However, be aware that the choice of simulated activity affects the uncertainties, which may be acceptable at the organ level but not at the voxel level. In the latter case, the activity should be increased. By default, the simulation times are set to 1 second. They can be modified by adding the time interval corresponding to the duration of the acquisition with the following line. More details in the section “Run and timing” of the page “Description of the simulation object”.

> 中文：SPECT和CT图像提供了source的生物分布以及不同材料的密度的信息。与实际管理的活动相比，模拟的活动可以相对较低，以减少simulation倍。例如，可以模拟 10MBq，然后可以根据实际注射活动调整剂量率。然而，请注意，模拟活动的选择会影响不确定性，这在器官水平上可能是可以接受的，但在体素水平上则不然。在后一种情况下，应增加活动量。默认情况下，simulation 时间设置为 1 秒。可以通过使用以下行添加与采集持续时间相对应的时间间隔来修改它们。更多详细信息，请参见“simulation对象的描述”页面的“运行和计时”部分。

``` python
sim.run_timing_intervals = [[0, 3600 * sec]] for a total duration of one hour.
```

An alternative option is to account for radioactive decay by providing the radionuclide’s half-life. If the simulation starts at t=4s, with 10 MBq simulated, and the half-life of 4s, the simulation will consider 5 MBq instead of 10. The half-life can be added with the following line. More details in the section “Half-life and Time Activity Curve (TAC)” of the page “Source”.

> 中文：另一种选择是通过提供放射性核素的半衰期来解释放射性衰变。如果 simulation 从 t=4s 开始，模拟 10 MBq，半衰期为 4s，则 simulation 将考虑 5 MBq 而不是 10。可以使用以下行添加半衰期。更多详细信息，请参见“Source”页面的“半衰期和时间活性曲线（TAC）”部分。

``` python
source.half_life = 60 * sec
```

At present, only four radionuclides can be used in these simulations: 177Lu, 90Y, 111In, and 131I. To speed up the calculations, it is possible to increase the number of threads used. More information in the section “Multithreading” in the page “Description of the simulation object”. However, you can look at the source code of this tool, the file [doserate.py](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/dose/doserate.py) to create your own simulation.

> 中文：目前，这些模拟中只能使用四种放射性核素：177Lu、90Y、111In 和 131I。为了加快计算速度，可以增加使用的线程数。更多信息请参见“simulation对象的描述”页面的“多线程”部分。但是，您可以查看此工具的source代码，文件[doserate.py](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/dose/doserate.py)来创建您自己的simulation。

The simulation generates five files: the dose rate map (<span class="title-ref">dose_edep.mhd</span>), the energy deposition map (<span class="title-ref">edep.mhd</span>), the uncertainties (<span class="title-ref">edep_uncertainty.mhd</span>), the labels of the CT image to material correspondance (labels.mhd), and the statistics from the simulation (<span class="title-ref">stats.txt</span>, simulation time, number of tracks, number of events, etc.).

> 中文：simulation生成五个文件：剂量率图（<span class="title-ref">dose_edep.mhd</span>）、能量沉积图（<span class="title-ref">edep.mhd</span>）、不确定性（<span class="title-ref">edep_uncertainty.mhd</span>）、CT图像与材料对应的标签（labels.mhd）以及simulation的统计数据（<span class="title-ref">stats.txt</span>、simulation时间、轨道数、事件数等）。


<!-- Source: user_guide_contrib_phantom.rst -->


<a id="phantoms-幻影"></a>
# Phantoms

**中文：幻影**

<a id="phantom-iec-6-spheres-nema-phantom-幻影-iec-6-个球体-nema-幻影"></a>
## Phantom: IEC 6 spheres NEMA phantom

**中文：幻影：IEC 6 个球体 NEMA 幻影**

An analytical model of the 6 spheres IEC NEMA phantom is provided. It can be used as follows:

> 中文：提供了 6 个球体IECNEMA体模的分析模型。它可以按如下方式使用：

``` python
import opengate as gate
import opengate.contrib.phantoms.nemaiec as gate_iec

sim = gate.Simulation()
iec_phantom = gate_iec.add_iec_phantom(sim, 'iec_phantom')
activities = [3 * BqmL, 4 * BqmL, 5 * BqmL, 6 * BqmL, 9 * BqmL, 12 * BqmL]
iec_source = gate_iec.add_spheres_sources(sim, 'iec_phantom', 'iec_source', 'all', activities)
iec_bg_source = gate_iec.add_background_source(sim, 'iec_phantom', 'iec_bg_source', 0.1 * BqmL)
```

The rotation should be adapted according to your need. The order of the 6 spheres can be changed with the parameter <span class="title-ref">sphere_starting_angle</span> of the <span class="title-ref">add_iec_phantom</span> command.

> 中文：旋转应根据您的需要进行调整。 6 个球体的顺序可以使用<span class="title-ref">add_iec_phantom</span>命令的参数<span class="title-ref">sphere_starting_angle</span>来改变。

![image](../figures/iec_6spheres.png)

Examples can be found in [test015](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test015_iec_phantom_1.py) (and others).

> 中文：示例可以在 [test015](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test015_iec_phantom_1.py)（和其他）中找到。

<a id="phantom-cylinder-phantom-for-pet-necr-模型-petnecr的圆柱体模型"></a>
## Phantom: cylinder phantom for PET NECR

**中文：模型：PETNECR的圆柱体模型**

An analytical model of the simple NECR phantom (cylinder and linear source) is provided. It can be used as follows:

> 中文：提供了简单NECR体模（圆柱体和线性source）的分析模型。它可以按如下方式使用：

``` python
import opengate as gate
import opengate.contrib.phantoms.necr as gate_necr

sim = gate.Simulation()
necr_phantom = gate_necr.add_necr_phantom(sim, 'necr_phantom')
necr_source = gate_necr.add_necr_source(sim, 'necr_phantom')
necr_source.activity = 1000 * Bq
```

Example can be found in [test049](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test049_pet_digit_blurring_v1.py) (and others).

> 中文：示例可以在 [test049](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test049_pet_digit_blurring_v1.py)（和其他）中找到。


<!-- Source: user_guide_contrib_linac.rst -->


<a id="radiation-therapy-linac-放射治疗直线加速器"></a>
# Radiation therapy linac

**中文：放射治疗直线加速器**

**Important Notice**: Please be aware that the models provided within the OpenGate toolkit are based on approximate simulations. Users are strongly encouraged to independently verify these models against empirical data to ensure their applicability and accuracy for specific use cases.

> 中文：**重要通知**：请注意，OpenGate 工具包中提供的模型基于近似模拟。强烈鼓励用户根据经验数据独立验证这些模型，以确保其对特定用例的适用性和准确性。

<a id="elekta-synergy-no-collimator-elekta-synergy-无准直器"></a>
## Elekta Synergy (no collimator)

**中文：Elekta Synergy（无准直器）**

This example comes without a patient-specific collimation system.

> 中文：该示例没有患者特定的准直系统。

``` python
import opengate as gate
import opengate.contrib.linacs.elektasynergy as synergy

sim = gate.Simulation()
linac = synergy.add_linac(sim)
```

<a id="elekta-versa-hd-elekta-versa-hd"></a>
## Elekta Versa HD

**中文：Elekta Versa HD**

This linac is with the Agility multileaf collimator (160 leaves) and back-up jaws.

> 中文：该直线加速器配有 Agility 多叶准直器（160 个叶片）和支撑钳口。

``` python
import opengate as gate
import opengate.contrib.linacs.elektaversa as versa

sim = gate.Simulation()
linac = versa.add_linac(sim)
```

Each LINAC head is simulated with a z-axis translation relative to the world center. This translation aligns the machine's isocenter with the world center, with a user-defined Source-Axis Distance (SAD). The "translation_from_sad" function (example in [test019_linac_elekta_versa.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test019_linac_elekta_versa.py)) can be used to move the LINAC head with a translation relative to the SAD.

> 中文：每个 LINAC 头部均通过相对于世界中心的 z 轴平移进行模拟。此转换将机器的等角点与世界中心对齐，并具有用户定义的Source轴距离（SAD）。 “translation_from_sad”函数（[test019_linac_elekta_versa.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test019_linac_elekta_versa.py)中的示例）可用于移动LINAC头，并相对于SAD进行平移。

![image](../figures/linac_versa_reference.png)

The "rotation_around_user_point" function enables LINAC head rotation around either the world center (i.e., the isocenter) or a user-defined point. Axis and angle lists for each axis must be defined in a way consistent with [Rotation.from_euler](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_euler.html). An example illustrating how to use this function is available in [test019_elekta_versa.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test019_linac_elekta_versa.py).

> 中文：“rotation_around_user_point”功能允许围绕世界中心（i.e.，等中心）或用户定义点进行LINAC头部旋转。每个轴的轴和角度列表必须以与 [Rotation.from_euler](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_euler.html) 一致的方式定义。 [test019_elekta_versa.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test019_linac_elekta_versa.py) 中提供了说明如何使用此功能的示例。


<!-- Source: user_guide_contrib_spect.rst -->


<a id="spect-imaging-systems-spect成像系统"></a>
# SPECT imaging systems

**中文：SPECT成像系统**

**Important Notice**: Please be aware that the models provided within the OpenGate toolkit are based on approximate simulations. Users are strongly encouraged to independently verify these models against empirical data to ensure their applicability and accuracy for specific use cases.

> 中文：**重要通知**：请注意，OpenGate 工具包中提供的模型基于近似模拟。强烈鼓励用户根据经验数据独立验证这些模型，以确保其对特定用例的适用性和准确性。

<a id="ge-discovery-670-spect-ge发现670spect"></a>
## GE Discovery 670 SPECT

**中文：GE发现670SPECT**

The GE Discovery NM670 SPECT system can be simulated using the following commands:

> 中文：GE Discovery NM670 SPECT 系统可以使用以下命令进行模拟：

``` python
import opengate as gate
import opengate.contrib.spect.ge_discovery_nm670 as discovery

sim = gate.Simulation()
spect, colli, crystal = discovery.add_spect_head(sim, "discovery1", collimator_type="lehr")
discovery.add_digitizer(sim, crystal.name, "digit_tc99m")

spect, colli, crystal = discovery.add_spect_head(sim, "discovery12", collimator_type="megp", rotation_deg=15 , crystal_size="5/8")
discovery.add_digitizer(sim, crystal.name, "digit_lu177")
```

This configuration allows the simulation of two SPECT heads with different collimators (LEHR and MEGP) and digitizers optimized for Tc99m and Lu177, respectively. There are three collimator types: "lehr", "megp" and "hegp". There are two crystal size "3/8" and "5/8". Also the collimator can be rotated by few degrees, usually 15 deg like in reality.

> 中文：此配置允许两个 SPECT 头的 simulation 具有不同的准直器（LEHR 和 MEGP）以及分别针对 Tc99m 和 Lu177 进行优化的数字化仪。准直器共有三种类型：“lehr”、“megp”和“hegp”。晶体尺寸有“3/8”和“5/8”两种。准直器也可以旋转几度，通常是 15 度，就像现实中一样。

Detail of the head description is [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/spect/ge_discovery_nm670.py#L53)

> 中文：头部描述的详细信息[可在此处找到](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/spect/ge_discovery_nm670.py#L53)

**Note**: the digitizer is still a very simple one, validation are still in progress.

> 中文：**注意**：数字化仪仍然是一个非常简单的数字化仪，验证仍在进行中。

<a id="siemens-symbia-intevo-bold-spect-西门子-symbia-intevo-bold-spect"></a>
## Siemens Symbia Intevo Bold SPECT

**中文：西门子 Symbia Intevo Bold SPECT**

The Siemens Symbia Intevo Bold SPECT system can be simulated with the following commands:

> 中文：可以使用以下命令模拟西门子 Symbia Intevo Bold SPECT 系统：

``` python
import opengate as gate
import opengate.contrib.spect.siemens_intevo as intevo

sim = gate.Simulation()
spect, colli, crystal = intevo.add_spect_head(sim, "intevo1", collimator_type="lehr")
crystal = sim.volume_manager.get_volume(f"{spect.name}_crystal")
intevo.add_digitizer_tc99m(sim, crystal.name, "digit_tc99m")

spect, colli, crystal = discovery.add_spect_head(sim, "intevo2", collimator_type="melp")
crystal = sim.volume_manager.get_volume(f"{spect.name}_crystal")
intevo.add_digitizer_lu177(sim, crystal.name, "digit_lu177")
```

There are three collimators: LEHR - Low Energy High Resolution for Tc99m with 1.11 mm holes; MELP - Medium Energy Low Penetration for In111 and Lu177 with 2.94 mm holes and HE - High Energy General Purpose for I131 with 4 mm holes.

> 中文：共有三种准直器： LEHR - Tc99m 的低能量高分辨率，带 1.11 mm 孔； MELP - 中等能量低渗透，适用于带 2.94 毫米孔的 In111 和 Lu177；HE - 高能量通用型，适用于带 4 毫米孔的 I131。

Detail of the head description is [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/spect/siemens_intevo.py#L19)

> 中文：头部描述的详细信息[可在此处找到](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/spect/siemens_intevo.py#L19)

**Note**: the digitizer is still a very simple one, validation are still in progress.

> 中文：**注意**：数字化仪仍然是一个非常简单的数字化仪，验证仍在进行中。

<a id="gate-to-pytomography-reconstruction-pytomography重建之门"></a>
## Gate to PyTomography Reconstruction

**中文：PyTomography重建之门**

OpenGate provides a dedicated interface to reconstruct simulated SPECT projection data using the **PyTomography** library. This is achieved via the <span class="title-ref">GateToPyTomographyAdapter</span>, which handles the coordinate transformations, unit conversions (mm to cm), and grid alignments.

> 中文：OpenGate 提供专用接口，使用 **PyTomography** 库重建模拟SPECT 投影数据。这是通过<span class="title-ref">GateToPyTomographyAdapter</span>实现的，它处理坐标转换、单位转换（毫米到厘米）和网格对齐。

The integration is demonstrated in the <span class="title-ref">test094</span> series of scripts, which simulates a NEMA IEC phantom with primary and scatter estimates.

> 中文：该集成在<span class="title-ref">test094</span>系列脚本中进行了演示，该系列脚本模拟了带有主要和分散估计的NEMAIEC模型。

<a id="part-1-quick-start-第-1-部分-快速入门"></a>
### Part 1: Quick Start

**中文：第 1 部分：快速入门**

A complete simulation and reconstruction pipeline is typically split into four stages:

> 中文：完整的simulation和重建流程通常分为四个阶段：

1.  **Primary Simulation** (<span class="title-ref">test094a_spect_simu_prim.py</span>): Simulate the unscattered photons (with FFAA)
2.  **Scatter Simulation** (<span class="title-ref">test094b_spect_simu_scatter.py</span>): Simulate the scattered photons (with FFAA)
3.  **Sinogram Generation** (<span class="title-ref">test094c_build_sinogram.py</span>): Merge the primary and scatter data, and organize the raw detector projections into continuous, energy-separated sinograms using `build_sinograms_from_files()`.
4.  **Reconstruction** (<span class="title-ref">test094d_reconstruction.py</span>): Feed the sinograms into PyTomography.

中文：
1. **主要Simulation** (<span class="title-ref">test094a_spect_simu_prim.py</span>)：模拟未散射的光子（带有FFAA）
2. **散射Simulation** (<span class="title-ref">test094b_spect_simu_scatter.py</span>)：模拟散射光子（使用FFAA）
3. **正弦图生成**（<span class="title-ref">test094c_build_sinogram.py</span>）：合并主要数据和散射数据，并使用`build_sinograms_from_files()`将原始探测器投影组织成连续的、能量分离的正弦图。
4. **重建** (<span class="title-ref">test094d_reconstruction.py</span>)：将正弦图输入PyTomography。

Here is a minimal example of how to configure the adapter and run the reconstruction:

> 中文：以下是如何配置适配器和运行重建的最小示例：

``` python
from opengate.contrib.spect.pytomography_helpers import GateToPyTomographyAdapter
from opengate.image import get_image_physical_center
import SimpleITK as sitk
import numpy as np

# 1. Initialize the adapter
ad = GateToPyTomographyAdapter()

# 2. Acquisition Parameters
ad.acquisition.filenames = [f"sinogram_{c}.mhd" for c in range(6)]
ad.acquisition.angles = np.linspace(0, 360, 120, endpoint=False)
ad.acquisition.radii = np.ones(120) * 250.0 # in mm
ad.acquisition.index_peak = 4

# Calculate the physical center of the phantom to align the rotation axis
ad.acquisition.isocenter = get_image_physical_center("iec_phantom.mhd")

# 3. Target Reconstruction Grid (Output space)
ad.reconstruction.template_filename = "iec_phantom.mhd"

# 4. Corrections (Attenuation, PSF, Scatter)
ad.mumap.filename = "iec_mu_208kev.mhd"

# 3-Parameter PSF fit
ad.psf.sigma_fit_params = np.array((0.01788, 0.5158, 0.0022))
ad.psf.sigma_fit = "3_param"

# TEW Scatter Correction
ad.scatter_correction.mode = "TEW"
ad.scatter_correction.index_upper = 5
ad.scatter_correction.index_lower = 3
ad.scatter_correction.w_peak_kev = 41.6
ad.scatter_correction.w_lower_kev = 41.6
ad.scatter_correction.w_upper_kev = 41.6

# 5. Validate and Reconstruct
ad.initialize_and_validate()
img = ad.reconstruct_osem(iterations=4, subsets=6, device="auto", verbose=True)

sitk.WriteImage(img, "reconstructed.mha")
```

<a id="part-2-under-the-hood-第-2-部分-幕后花絮"></a>
### Part 2: Under the Hood

**中文：第 2 部分：幕后花絮**

**Coordinate Systems & Unit Conversion** Gate and SimpleITK operate in **millimeters**, while PyTomography natively computes in **centimeters**. Furthermore, the array axes (Z, Y, X) and rotation directions differ. The adapter automatically intercepts all data (spacings, radii, PSF distances) and transforms it to PyTomography's expected format, before rotating the final output array back to the standard Gate physical space.

> 中文：**坐标系和单位转换** Gate 和 SimpleITK 以 **毫米** 为单位进行计算，而 PyTomography 则以 **厘米** 为单位进行计算。此外，阵列轴（Z、Y、X）和旋转方向不同。适配器自动拦截所有数据（间距、半径、PSF距离）并将其转换为PyTomography的预期格式，然后将最终输出阵列旋转回标准门物理空间。

**The "Working Grid" vs. "Final Grid"** Running OSEM reconstruction on an anisotropic or mismatched voxel grid with PyTomography can introduce mathematical artifacts. The adapter decouples the physics from the output: \* **Working Grid:** During the OSEM iterations, the adapter forces PyTomography to reconstruct the object on an isotropic "physics grid" that matches the physical spacing of the detector pixels. \* **Final Grid:** Once reconstruction is complete, the adapter uses `sitk.ResampleImageFilter` (with B-Spline interpolation) to cast the result onto the final geometry defined by `ad.reconstruction.template_filename`.

> 中文：**“工作网格”与“最终网格”** 使用 PyTomography 在各向异性或不匹配的体素网格上运行 OSEM 重建可能会引入数学伪影。适配器将物理与输出解耦： \* **工作网格：** 在OSEM迭代期间，适配器强制PyTomography在与探测器像素的物理间距相匹配的各向同性“物理网格”上重建对象。 \* **最终网格：** 重建完成后，适配器使用`sitk.ResampleImageFilter`（使用 B 样条插值）将结果投射到由`ad.reconstruction.template_filename`定义的最终几何体上。

**Physical Isocenter Alignment**

> 中文：**物理等中心对齐**

PyTomography operates under the mathematical assumption that the scanner's axis of rotation (the isocenter) is located at the coordinate origin `(0,0,0)` of the image. Gate, however, allows for flexible configurations where the phantom and the gantry's rotation axis can be placed anywhere in the simulated world space.

> 中文：PyTomography 在扫描仪的旋转轴（等中心）位于图像的坐标原点`(0,0,0)` 的数学假设下运行。然而，Gate 允许灵活的配置，其中模型和龙门架的旋转轴可以放置在模拟世界空间中的任何位置。

To resolve this discrepancy, the data must be mathematically aligned. By providing the physical coordinates of the Gate rotation axis via `ad.acquisition.isocenter`, the adapter dynamically shifts the origin of the PyTomography "Working Grid." This guarantees that the attenuation maps (mu-maps) and the emission projections are co-registered to the mechanical axis of rotation, without requiring the user to manually translate the raw image arrays.

> 中文：为了解决这种差异，数据必须在数学上对齐。通过`ad.acquisition.isocenter`提供门旋转轴的物理坐标，适配器动态地移动PyTomography“工作网格”的原点。这保证了衰减图（mu-map）和发射投影共同配准到机械旋转轴，而不需要用户手动平移原始图像阵列。

- **Coordinate System Transformations (The Axis Swap)**

中文：
- **坐标系变换（轴交换）**

Gate and SimpleITK operate in **millimeters**, while PyTomography natively computes in **centimeters**. Furthermore, the array axes and directional conventions differ. The adapter manages these spatial conversions automatically during the data hand-off:

> 中文：Gate 和 SimpleITK 以 **毫米** 为单位进行计算，而 PyTomography 则以 **厘米** 为单位进行计算。此外，阵列轴和方向约定也不同。适配器在数据传递期间自动管理这些空间转换：

- **Memory Mapping (ITK to NumPy):** SimpleITK defines images using continuous spatial coordinates ordered as (X, Y, Z). When converted to a NumPy array, the data is mapped into C-contiguous memory (from slowest-varying to fastest-varying dimension), resulting in a shape of (Z, Y, X).
- **The Transposition:** PyTomography requires the input object tensors to be ordered by their spatial dimensions: (X, Y, Z). The adapter applies a standard transposition to convert the (Z, Y, X) arrays back into (X, Y, Z).
- **The Y-Axis Inversion:** GATE and PyTomography use opposite conventions for the orientation of the anterior-posterior axis relative to the gantry's center of rotation. The adapter inverts the data along the new Y-axis. This ensures the physical geometries align correctly during the forward and back-projection mathematical steps.

中文：
- **内存映射（ITK至NumPy）：**SimpleITK使用连续空间坐标（X、Y、Z）定义图像。当转换为 NumPy 数组时，数据将映射到 C 连续内存（从变化最慢的维度到变化最快的维度），从而形成 (Z, Y, X) 的形状。
- **转置：** PyTomography 要求输入对象张量按其空间维度排序：(X, Y, Z)。适配器应用标准转置将 (Z, Y, X) 数组转换回 (X, Y, Z)。
- **Y 轴反转：** GATE 和 PyTomography 对于前后轴相对于龙门旋转中心的方向使用相反的约定。适配器沿新的 Y 轴反转数据。这确保了物理几何形状在正向和反向投影数学步骤期间正确对齐。

**Serialization** The adapter state can be saved to JSON using `ad.dump("recon_param.json")`. This is useful for debugging or cluster-based reconstruction, as it captures the exact geometries, scaling factors, and energy window widths passed to PyTomography. Warning : sigma_fit custom lambda function cannot be serialized.

> 中文：**序列化** 适配器状态可以使用`ad.dump("recon_param.json")`保存到JSON。这对于调试或基于集群的重建非常有用，因为它捕获传递到PyTomography的精确几何形状、缩放因子和能量窗口宽度。警告：sigma_fit自定义 lambda 函数无法序列化。


<!-- Source: user_guide_contrib_pet.rst -->


<a id="pet-imaging-systems-pet成像系统"></a>
# PET imaging systems

**中文：PET成像系统**

**Important Notice**: Please be aware that the models provided within the OpenGate toolkit are based on approximate simulations. Users are strongly encouraged to independently verify these models against empirical data to ensure their applicability and accuracy for specific use cases.

> 中文：**重要通知**：请注意，OpenGate 工具包中提供的模型基于近似模拟。强烈鼓励用户根据经验数据独立验证这些模型，以确保其对特定用例的适用性和准确性。

<a id="philips-vereos-digital-pet-飞利浦-vereos-数码pet"></a>
## Philips Vereos Digital PET

**中文：飞利浦 Vereos 数码PET**

The Philips Vereos Digital PET model can be included in your simulation using the following command:

> 中文：可以使用以下命令将 Philips Vereos Digital PET 型号包含在您的 simulation 中：

``` python
import opengate as gate
import opengate.contrib.pet.philipsvereos as pet_vereos
sim = gate.Simulation()
pet = pet_vereos.add_pet(sim, "my_pet")
```

This command will include the whole PET head as described in [\[Salvadori2020, EJNMMI\]](http://doi.org/10.1186/s40658-020-00288-w). It comprises 18 modules, each containing 4x5 stacks of 4x4 die, with each die consisting of 2x2 crystals.

> 中文：此命令将包括整个 PET 头，如 [\[Salvadori2020, EJNMMI\]](http://doi.org/10.1186/s40658-020-00288-w) 中所述。它由 18 个模块组成，每个模块包含 4x5 堆叠的 4x4 芯片，每个芯片由 2x2 晶体组成。

Details of the head description are [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/pet/philipsvereos.py#L39)

> 中文：头部描述的详细信息[可在此处找到](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/pet/philipsvereos.py#L39)

> [!NOTE]
> A validated digitizer for this PET model is not yet available. Development is ongoing. For examples, refer to the test037 test case.

> [!NOTE]
> 此 PET 型号的经过验证的数字化仪尚未推出。开发正在进行中。示例请参考test037测试用例。

<a id="siemens-biograph-vision-pet-西门子传记愿景pet"></a>
## Siemens Biograph Vision PET

**中文：西门子传记愿景PET**

To include the Siemens Biograph Vision PET model in your simulation, use the following commands:

> 中文：要将Siemens Biograph Vision PET模型包含在simulation中，请使用以下命令：

``` python
import opengate as gate
import opengate.contrib.pet.siemensbiograph as pet_biograph
sim = gate.Simulation()
pet = pet_biograph.add_pet(sim, "my_pet")
singles = pet_biograph.add_digitizer(sim, pet.name, "singles.root", hits_name="Hits", singles_name="Singles")
```

This command will include the whole PET head as described in [\[Salvadori2024, PMB\]](http://doi.org/10.1088/1361-6560/ad638c) or [\[O'Briain 2022 MedPhys\]](http://doi.org/10.1002/mp.16032).

> 中文：此命令将包括整个 PET 头，如 [\[Salvadori2024, PMB\]](http://doi.org/10.1088/1361-6560/ad638c) 或 [\[O'Briain 2022 MedPhys\]](http://doi.org/10.1002/mp.16032) 中所述。

Detail of the head description is [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/pet/siemensbiograph.py#L15)

> 中文：头部描述的详细信息[可在此处找到](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/pet/siemensbiograph.py#L15)

**Note**: The provided digitizer is an illustrative example and has not yet been validated. For additional context, refer to the test049 test case.

> 中文：**注意**：提供的数字化仪只是一个说明性示例，尚未经过验证。有关其他上下文，请参阅 test049 测试用例。


<a id="how-to-migrate-from-gate-9-to-10-如何从gate9迁移到10"></a>
## How to migrate from GATE 9 to 10

**中文：如何从GATE9迁移到10**



<!-- Source: user_guide_how_to_convert_intro.rst -->


<a id="from-gate-9-to-10-intro-从gate9到10-简介"></a>
# From GATE 9 to 10: Intro

**中文：从GATE9到10：简介**

If you are a long standing user of GATE, you will likely have multiple nicely set up simulations with several mac files and scripts working together to make your simulation work. And you will likely sit there and say to yourself: How on earth will I convert all this stuff to GATE 10?

> 中文：如果您是 GATE 的长期用户，您可能会拥有多个设置良好的模拟，其中多个 mac 文件和脚本一起工作，以使您的 simulation 发挥作用。您可能会坐在那里对自己说：我到底如何将所有这些东西转换为 GATE 10？

The feedback from people who have switched to GATE 10 over a year ago already is: It's easier than it seems and actually quite enjoyable. This part of the user guide is supposed to help you with the migration task. The idea is simple: We (as a GATE community) collect examples of simulations that have been converted from GATE 9 to 10. The longer the collection, the more likely you will find something familiar. And while you convert your simulation, you automatically learn how to use GATE 10 - nice.

> 中文：一年前切换到 GATE 10 的人们的反馈是：它比看起来更容易，而且实际上非常令人愉快。用户指南的这一部分旨在帮助您完成迁移任务。这个想法很简单：我们（作为GATE社区）收集从GATE9转换为10的模拟示例。收集的时间越长，您就越有可能找到熟悉的东西。当您转换 simulation 时，您会自动学习如何使用 GATE 10 - 很好。

So once you have tackled your first conversion, please give back to the community and share your set of mac files and python script to let this collection grow.

> 中文：因此，一旦您完成了第一次转换，请回馈社区并分享您的一组 mac 文件和 python 脚本，以让这个集合不断增长。

Ah, one last remark: Many have asked us if there will be a conversion tool to migrate from GATE 9 to GATE 10. Probably not. It is pretty tricky to get such a tool to work properly and frustrating if it doesn't. Therefore, we think that a good collection of examples is actually more helpful. And who knows, maybe some LLM will learn how to convert our simulations at some point.

> 中文：啊，最后一点：很多人问我们是否有一个转换工具可以从GATE9迁移到GATE10。可能不会。要让这样的工具正常工作是相当棘手的，如果不能正常工作也会令人沮丧。因此，我们认为收集好的示例实际上更有帮助。谁知道呢，也许某些LLM会在某个时候学习如何转换我们的模拟。


<!-- Source: user_guide_how_to_convert_example_1.rst -->


<a id="from-gate-9-to-10-example-proton-ct-从-gate-9-到-10-例如质子-ct"></a>
# From GATE 9 to 10 - Example Proton CT

**中文：从 GATE 9 到 10 - 例如质子 CT**

This is an example of a proton beam with a spiral phantom placed in between two proton detectors. The spiral phantom was used in the article [Filtered backprojection proton CT reconstruction along most likely paths by Rit et al](https://doi.org/10.1118/1.4789589). A complete example of GATE proton CT simulation can be found [here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/protonct/protonct.py), which can be run using the [protonct](https://github.com/OpenGATE/opengate/blob/master/opengate/bin/protonct.py) executable. The data generated by this simulation can be processed by the [PCT software](https://github.com/RTKConsortium/PCT).

> 中文：这是质子束的示例，其中螺旋模型放置在两个质子探测器之间。螺旋模型在文章 [Rit 等人沿最可能路径的过滤反投影质子CT重建](https://doi.org/10.1118/1.4789589)中使用。 GATE质子CTsimulation的完整示例可以在[此处](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/protonct/protonct.py)找到，它可以使用[protonct](https://github.com/OpenGATE/opengate/blob/master/opengate/bin/protonct.py)可执行文件运行。此simulation生成的数据可以由[PCT软件](https://github.com/RTKConsortium/PCT)处理。

![image](../figures/proton_ct.png)

<a id="initialization-初始化"></a>
## Initialization

**中文：初始化**

<a id="gate-9-gate9"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/run/initialize

/gate/random/setEngineName MersenneTwister
/gate/random/setEngineSeed auto

/gate/application/setTimeSlice              1 s
/gate/application/setTimeStart              0 s
/gate/application/setTimeStop               360 s

/gate/application/setTotalNumberOfPrimaries 720000
```

<a id="gate-10-gate10"></a>
### GATE 10

**中文：GATE10**

``` python
n = 360

# Units
nm = gate.g4_units.nm
mm = gate.g4_units.mm
cm = gate.g4_units.cm
m = gate.g4_units.m
sec = gate.g4_units.second
MeV = gate.g4_units.MeV
Bq = gate.g4_units.Bq

# Simulation
sim = gate.Simulation()

sim.random_engine = "MersenneTwister"
sim.random_seed = "auto"
sim.run_timing_intervals = [[i * sec, (i + 1) * sec] for i in range(n)]
sim.check_volumes_overlap = False
sim.visu = True
sim.visu_type = "qt"
sim.g4_verbose = False
sim.progress_bar = True
sim.number_of_threads = 1
sim.output_dir = "output"

# Misc
yellow = [1, 1, 0, 1]
```

<a id="geometry-几何学"></a>
## Geometry

**中文：几何学**

<a id="gate-9-gate9-2"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/geometry/setMaterialDatabase  data/GateMaterials.db
/gate/world/setMaterial             Air
/gate/world/geometry/setXLength     4 m
/gate/world/geometry/setYLength     4 m
/gate/world/geometry/setZLength     4 m
```

<a id="gate-10-gate10-2"></a>
### GATE 10

**中文：GATE10**

``` python
sim.volume_manager.add_material_database(path_to_gate_materials)
sim.world.material = "Air"
sim.world.size = [4 * m, 4 * m, 4 * m]
```

<a id="phantom-幻影"></a>
## Phantom

**中文：幻影**

<a id="gate-9-gate9-3"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/world/daughters/name              Spiral
/gate/world/daughters/insert            cylinder
/gate/Spiral/geometry/setRmin           0 cm
/gate/Spiral/geometry/setRmax           10 cm
/gate/Spiral/geometry/setHeight         40 cm
/gate/Spiral/setMaterial                Water
/gate/Spiral/vis/setColor               yellow
/gate/Spiral/vis/setVisible             1
/gate/Spiral/vis/forceSolid

# Insert at radius 0.00 mm and angle 0.00 degree
/gate/Spiral/daughters/name             SpiralInsert01
/gate/Spiral/daughters/insert           cylinder
/gate/SpiralInsert01/geometry/setRmin         0 mm
/gate/SpiralInsert01/geometry/setRmax         1 mm
/gate/SpiralInsert01/geometry/setHeight       40 cm
/gate/SpiralInsert01/setMaterial              Aluminium
/gate/SpiralInsert01/placement/setTranslation 0.0000 0.0000 0 mm
/gate/SpiralInsert01/vis/setColor             yellow
/gate/SpiralInsert01/vis/setVisible           1
/gate/Spiral/vis/forceSolid

# ...
# 24 additional inserts, omitted for brevity
# ...

/gate/Spiral/moves/insert       rotation
/gate/Spiral/rotation/setSpeed  1 deg/s
/gate/Spiral/rotation/setAxis   0 0 0
```

<a id="gate-10-gate10-3"></a>
### GATE 10

**中文：GATE10**

``` python
def add_spiral_insert(sim, mother, name, rmin=0 * mm, rmax=1 * mm, dz=20 * cm, material="Aluminium", translation=[0 * mm, 0 * mm, 0 * mm], color=yellow):
  spiral_insert = sim.add_volume("Tubs", name=name)
  spiral_insert.mother = mother.name
  spiral_insert.rmin = rmin
  spiral_insert.rmax = rmax
  spiral_insert.dz = dz
  spiral_insert.material = material
  spiral_insert.translation = translation
  spiral_insert.color = color
  spiral_insert.style = "solid"

def add_spiral(sim):
  # Mother of all
  spiral = sim.add_volume("Tubs", name="Spiral")
  spiral.rmin = 0 * cm
  spiral.rmax = 10 * cm
  spiral.dz = 20 * cm
  spiral.material = "Water"
  spiral.color = yellow
  spiral.style = "solid"

  # Spiral inserts
  sradius = 4
  radius = list(range(0, 100 - sradius // 2, sradius))
  sangle = 139
  angles = [math.radians(a) for a in range(0, sangle * len(radius), sangle)]
  posx = [radius[i] * math.cos(angles[i]) for i in range(len(radius))]
  posy = [radius[i] * math.sin(angles[i]) for i in range(len(radius))]

  for i in range(len(radius)):
       add_spiral_insert(sim, spiral, f"SpiralInsert{i:02d}", translation=[posx[i] * mm, posy[i] * mm, 0])

  # Spiral rotation
  tr, rot = gate.geometry.utility.volume_orbiting_transform("z", 0, 360, n, spiral.translation, spiral.rotation)
  spiral.add_dynamic_parametrisation(translation=tr, rotation=rot)

add_spiral(sim)
```

<a id="beam-光束"></a>
## Beam

**中文：光束**

<a id="gate-9-gate9-4"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/source/addSource mybeam gps
/gate/source/mybeam/gps/particle       proton
/gate/source/mybeam/gps/ene/mono       200 MeV
/gate/source/mybeam/gps/ene/type       Mono
/gate/source/mybeam/gps/pos/halfx      8 mm
/gate/source/mybeam/gps/pos/halfy      1 mm
/gate/source/mybeam/gps/pos/centre     1060 0 0 mm
/gate/source/mybeam/gps/pos/rot1       0 1 0
/gate/source/mybeam/gps/pos/rot2       0 0 1
/gate/source/mybeam/gps/pos/type       Plane
/gate/source/mybeam/gps/pos/shape      Rectangle
/gate/source/mybeam/gps/direction      -1 0 0
/gate/source/mybeam/gps/ang/type       focused
/gate/source/mybeam/gps/ang/rot1       0 1 0
/gate/source/mybeam/gps/ang/rot2       0 0 1
/gate/source/mybeam/gps/ang/focuspoint 1000 0 0 mm
/gate/source/mybeam/visualize 2000 red 5
```

<a id="gate-10-gate10-4"></a>
### GATE 10

**中文：GATE10**

``` python
source = sim.add_source("GenericSource", "mybeam")
source.particle = "proton"
source.energy.mono = 200 * MeV
source.energy.type = "mono"
source.position.type = "box"
source.position.size = [1 * nm, 16 * mm, 1 * nm]
source.position.translation = [1060 * mm, 0 * mm, 0 * mm]
source.direction.type = "focused"
source.direction.focus_point = [1000 * mm, 0 * mm, 0 * mm]
source.n = 720000 / sim.number_of_threads
source.visualization.count = 2000
source.visualization.color = "red"
source.visualization.size = 5
```

<a id="physics-list-物理列表"></a>
## Physics list

**中文：物理列表**

<a id="gate-9-gate9-5"></a>
### GATE 9

**中文：GATE9**

``` 
/control/execute mac/physicslist_EM_std.mac
/control/execute mac/physicslist_HAD_std.mac
```

<a id="gate-10-gate10-5"></a>
### GATE 10

**中文：GATE10**

``` python
sim.physics_manager.physics_list_name = "QGSP_BIC_EMZ"
```

<a id="phase-spaces-相空间"></a>
## Phase spaces

**中文：相空间**

<a id="gate-9-gate9-6"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/world/daughters/name                          PlanePhaseSpaceIn
/gate/world/daughters/insert                        box
/gate/PlanePhaseSpaceIn/geometry/setXLength         1 nm
/gate/PlanePhaseSpaceIn/geometry/setYLength         400 mm
/gate/PlanePhaseSpaceIn/geometry/setZLength         400 mm
/gate/PlanePhaseSpaceIn/setMaterial                 Air
/gate/PlanePhaseSpaceIn/vis/setVisible              1
/gate/PlanePhaseSpaceIn/vis/setColor                yellow

/gate/actor/addActor PhaseSpaceActor                PhaseSpaceIn
/gate/actor/PhaseSpaceIn/save                       output/PhaseSpaceIn.root
/gate/actor/PhaseSpaceIn/attachTo                   PlanePhaseSpaceIn
/gate/actor/PhaseSpaceIn/enableEkine                true
/gate/actor/PhaseSpaceIn/enableXPosition            false
/gate/actor/PhaseSpaceIn/enableYPosition            true
/gate/actor/PhaseSpaceIn/enableZPosition            true
/gate/actor/PhaseSpaceIn/enableXDirection           true
/gate/actor/PhaseSpaceIn/enableYDirection           true
/gate/actor/PhaseSpaceIn/enableZDirection           true
/gate/actor/PhaseSpaceIn/enableProductionVolume     false
/gate/actor/PhaseSpaceIn/enableProductionProcess    false
/gate/actor/PhaseSpaceIn/enableParticleName         false
/gate/actor/PhaseSpaceIn/enableWeight               false
/gate/actor/PhaseSpaceIn/enableTime                 true
/gate/actor/PhaseSpaceIn/storeSecondaries           true
/gate/actor/PhaseSpaceIn/useVolumeFrame             false
/gate/actor/PhaseSpaceIn/storeOutgoingParticles     false               particleFilter
/gate/actor/PhaseSpaceIn/particleFilter/addParticle proton
0 0 mm

/gate/world/daughters/name                           PlanePhaseSpaceOut
/gate/world/daughters/insert                         box
/gate/PlanePhaseSpaceOut/geometry/setXLength         1 nm
/gate/PlanePhaseSpaceOut/geometry/setYLength         400 mm
/gate/PlanePhaseSpaceOut/geometry/setZLength         400 mm
/gate/PlanePhaseSpaceOut/setMaterial                 Air
/gate/PlanePhaseSpaceOut/vis/setVisible              1
/gate/PlanePhaseSpaceOut/vis/setColor                yellow

/gate/actor/addActor PhaseSpaceActor                 PhaseSpaceOut
/gate/actor/PhaseSpaceOut/save                       output/PhaseSpaceOut.root
/gate/actor/PhaseSpaceOut/attachTo                   PlanePhaseSpaceOut
/gate/actor/PhaseSpaceOut/enableEkine                true
/gate/actor/PhaseSpaceOut/enableXPosition            false
/gate/actor/PhaseSpaceOut/enableYPosition            true
/gate/actor/PhaseSpaceOut/enableZPosition            true
/gate/actor/PhaseSpaceOut/enableXDirection           true
/gate/actor/PhaseSpaceOut/enableYDirection           true
/gate/actor/PhaseSpaceOut/enableZDirection           true
/gate/actor/PhaseSpaceOut/enableProductionVolume     false
/gate/actor/PhaseSpaceOut/enableProductionProcess    false
/gate/actor/PhaseSpaceOut/enableParticleName         false
/gate/actor/PhaseSpaceOut/enableWeight               false
/gate/actor/PhaseSpaceOut/enableTime                 true
/gate/actor/PhaseSpaceOut/storeSecondaries           true
/gate/actor/PhaseSpaceOut/useVolumeFrame             false
/gate/actor/PhaseSpaceOut/storeOutgoingParticles     false
/gate/actor/PhaseSpaceOut/particleFilter/addParticle proton
```

<a id="gate-10-gate10-6"></a>
### GATE 10

**中文：GATE10**

``` python
def add_detector(sim, name, translation):
    plane = sim.add_volume("Box", "PlanePhaseSpace" + name)
    plane.size = [1 * nm, 400 * mm, 400 * mm]
    plane.translation = translation
    plane.material = "Air"
    plane.color = yellow

    phase_space = sim.add_actor("PhaseSpaceActor", "PhaseSpace" + name)
    phase_space.attached_to = plane.name
    phase_space.attributes = [
        "RunID",
        "EventID",
        "TrackID",
        "TrackCreatorProcess",
        "KineticEnergy",
        "Position",
        "Direction",
        "GlobalTime"
    ]
    filter = sim.add_filter("ParticleFilter", "Filter" + name)
    filter.particle = "proton"
    phase_space.filters.append(filter)
    return phase_space

phsp_actor_in = add_detector(sim, "In", [110 * mm, 0 * mm, 0 * mm])
phsp_actor_out = add_detector(sim, "Out", [-110 * mm, 0 * mm, 0 * mm])
phsp_actor_in.output_filename = "PhaseSpaceIn.root"
phsp_actor_out.output_filename = "PhaseSpaceOut.root"
```

<a id="particles-stats-粒子统计"></a>
## Particles stats

**中文：粒子统计**

<a id="gate-9-gate9-7"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/actor/addActor  SimulationStatisticActor stat
/gate/actor/stat/save output/protonct.txt
```

<a id="gate-10-gate10-7"></a>
### GATE 10

**中文：GATE10**

``` python
stat = sim.add_actor("SimulationStatisticsActor", "stat")
stat.output_filename = "protonct.json"
```

<a id="main-主要的"></a>
## Main

**中文：主要的**

<a id="gate-9-gate9-8"></a>
### GATE 9

**中文：GATE9**

``` 
/gate/application/start
```

<a id="gate-10-gate10-8"></a>
### GATE 10

**中文：GATE10**

``` python
sim.run()
```


<!-- Source: user_guide_how_to_convert_example_2.rst -->


<a id="from-gate-9-to-10-example-optical-physics-从-gate-9-到-10-光学物理示例"></a>
# From GATE 9 to 10 - Example Optical Physics

**中文：从 GATE 9 到 10 - 光学物理示例**

This section walks you through Gate 9 and Gate 10 versions of a simulation file used to create optical transport dataset for training OptiGAN.

> 中文：本部分将引导您了解用于创建用于训练 OptiGAN 的光传输数据集的 simulation 文件的 Gate 9 和 Gate 10 版本。

<a id="geometry-几何学-2"></a>
# Geometry

**中文：几何学**

<a id="gate-9-9号登机口"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/world/geometry/setXLength       10. cm
/gate/world/geometry/setYLength       10. cm
/gate/world/geometry/setZLength       15. cm
/gate/world/setMaterial               Air
```

<a id="gate-10-10号登机口"></a>
## Gate 10

**中文：10号登机口**

``` python
sim.world.size = [10 * cm, 10 * cm, 15 * cm]
```

The material of the world volume is set to 'Air' by default.

> 中文：世界volume的材质默认设置为“空气”。

<a id="gate-9-9号登机口-2"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/world/daughters/name                      OpticalSystem
/gate/world/daughters/insert                    box
/gate/OpticalSystem/geometry/setXLength         10. cm
/gate/OpticalSystem/geometry/setYLength         10. cm
/gate/OpticalSystem/geometry/setZLength         14.0 cm
/gate/OpticalSystem/placement/setTranslation    0 0 0.0 cm
/gate/OpticalSystem/setMaterial                 Air
```

<a id="gate-10-10号登机口-2"></a>
## Gate 10

**中文：10号登机口**

``` python
optical_system = sim.add_volume("Box", "optical_system")
optical_system.size = [10 * cm, 10 * cm, 14 * cm]
optical_system.material = "G4_AIR"
optical_system.translation = [0 * cm, 0 * cm, 0 * cm]
```

<a id="gate-9-9号登机口-3"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/OpticalSystem/daughters/name              crystal
/gate/OpticalSystem/daughters/insert            box
/gate/crystal/geometry/setXLength               3.0 mm
/gate/crystal/geometry/setYLength               3.0 mm
/gate/crystal/geometry/setZLength               3.0 mm
/gate/crystal/placement/setTranslation          0 0 10 mm
/gate/crystal/setMaterial                       BGO
```

<a id="gate-10-10号登机口-3"></a>
## Gate 10

**中文：10号登机口**

``` python
crystal = sim.add_volume("Box", "crystal")
crystal.mother = optical_system.name
crystal.size = [3 * mm, 3 * mm, 20 * mm]
crystal.translation = [0 * mm, 0 * mm, 10 * mm]
crystal.material = "BGO"
```

<a id="gate-9-9号登机口-4"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/OpticalSystem/daughters/name              grease
/gate/OpticalSystem/daughters/insert            box
/gate/grease/geometry/setXLength                3.0 mm
/gate/grease/geometry/setYLength                3.0 mm
/gate/grease/geometry/setZLength                0.015 mm
/gate/grease/setMaterial                        Epoxy
/gate/grease/placement/setTranslation           0 0 20.0075 mm
```

<a id="gate-10-10号登机口-4"></a>
## Gate 10

**中文：10号登机口**

``` python
grease = sim.add_volume("Box", "grease")
grease.mother = optical_system.name
grease.size = [3 * mm, 3 * mm, 0.015 * mm]
grease.material = "Epoxy"
grease.translation = [0 * mm, 0 * mm, 20.0075 * mm]
```

<a id="gate-9-9号登机口-5"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/OpticalSystem/daughters/name              pixel
/gate/OpticalSystem/daughters/insert            box
/gate/pixel/geometry/setXLength                 3 mm
/gate/pixel/geometry/setYLength                 3 mm
/gate/pixel/geometry/setZLength                 0.1 mm
/gate/pixel/setMaterial                         SiO2
/gate/pixel/placement/setTranslation            0 0 20.065 mm
```

<a id="gate-10-10号登机口-5"></a>
## Gate 10

**中文：10号登机口**

``` python
pixel = sim.add_volume("Box", "pixel")
pixel.mother = optical_system.name
pixel.size = [3 * mm, 3 * mm, 0.1 * mm]
pixel.material = "SiO2"
pixel.translation = [0 * mm, 0 * mm, 20.065 * mm]
```

<a id="physics-物理"></a>
# Physics

**中文：物理**

<a id="gate-9-9号登机口-6"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/physics/addPhysicsList emstandard_opt4
/gate/physics/addPhysicsList optical

/gate/physics/addProcess Scintillation
/gate/physics/addProcess Cerenkov e+
/gate/physics/addProcess Cerenkov e-

/gate/physics/Electron/SetCutInRegion   world 10 mm
/gate/physics/Positron/SetCutInRegion   world 10 um
/gate/physics/Electron/SetCutInRegion   crystal 10 um
/gate/physics/Positron/SetCutInRegion   crystal 10 um

/gate/physics/processList Enabled
/gate/physics/processList Initialized
```

<a id="gate-10-10号登机口-6"></a>
## Gate 10

**中文：10号登机口**

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics_option4"

# This also includes Scintillation and Cerenkov processes.
sim.physics_manager.special_physics_constructors.G4OpticalPhysics = True

sim.physics_manager.set_production_cut("world", "electron", 10 * mm)
sim.physics_manager.set_production_cut("world", "positron", 10 * um)
sim.physics_manager.set_production_cut("crystal", "electron", 10 * um)
sim.physics_manager.set_production_cut("crystal", "positron", 10 * um)

# In Gate 10, enery range limits should be set like this for scintillation.
# Reason for this is unknown.
sim.physics_manager.energy_range_min = 10 * eV
sim.physics_manager.energy_range_max = 1 * MeV
```

<a id="optical-surfaces-光学表面"></a>
# Optical Surfaces

**中文：光学表面**

<a id="gate-9-9号登机口-7"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/crystal/surfaces/name                        surface1
/gate/crystal/surfaces/insert                      OpticalSystem
/gate/crystal/surfaces/surface1/setSurface         Customized3_LUT
```

<a id="gate-10-10号登机口-7"></a>
## Gate 10

**中文：10号登机口**

``` python
opt_surf_optical_system_to_crystal = sim.physics_manager.add_optical_surface(
    volume_from="optical_system",
    volume_to="crystal",
    g4_surface_name="Customized3_LUT",
)
```

<a id="gate-9-9号登机口-8"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/OpticalSystem/surfaces/name                  surface2
/gate/OpticalSystem/surfaces/insert                crystal
/gate/OpticalSystem/surfaces/surface2/setSurface   Customized3_LUT
```

<a id="gate-10-10号登机口-8"></a>
## Gate 10

**中文：10号登机口**

``` python
opt_surf_crystal_to_optical_system = sim.physics_manager.add_optical_surface(
    "crystal", "optical_system", "Customized3_LUT"
)
```

<a id="gate-9-9号登机口-9"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/crystal/surfaces/name                  surface5
/gate/crystal/surfaces/insert                grease
/gate/crystal/surfaces/surface5/setSurface   Customized2_LUT
```

<a id="gate-10-10号登机口-9"></a>
## Gate 10

**中文：10号登机口**

``` python
opt_surf_grease_to_crystal = sim.physics_manager.add_optical_surface("grease", "crystal", "Customized2_LUT")
```

<a id="gate-9-9号登机口-10"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/grease/surfaces/name                   surface6
/gate/grease/surfaces/insert                 crystal
/gate/grease/surfaces/surface6/setSurface    Customized2_LUT
```

<a id="gate-10-10号登机口-10"></a>
## Gate 10

**中文：10号登机口**

``` python
opt_surf_crystal_to_grease = sim.physics_manager.add_optical_surface("crystal", "grease", "Customized2_LUT")
```

<a id="gate-9-9号登机口-11"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/grease/surfaces/name                     Detection1
/gate/grease/surfaces/insert                   pixel
/gate/grease/surfaces/Detection1/setSurface    Customized4_LUT
```

<a id="gate-10-10号登机口-11"></a>
## Gate 10

**中文：10号登机口**

``` python
opt_surface_pixel_to_grease = sim.physics_manager.add_optical_surface("pixel", "grease", "Customized4_LUT")
```

<a id="gate-9-9号登机口-12"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/pixel/surfaces/name                       Detection2
/gate/pixel/surfaces/insert                     grease
/gate/pixel/surfaces/Detection2/setSurface      Customized4_LUT
```

<a id="gate-10-10号登机口-12"></a>
## Gate 10

**中文：10号登机口**

``` python
opt_surf_grease_to_pixel = sim.physics_manager.add_optical_surface("grease", "pixel", "Customized4_LUT")
```

<a id="electron-source-电子source"></a>
# Electron Source

**中文：电子Source**

<a id="gate-9-9号登机口-13"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/source/addSource                   Mysource
/gate/source/Mysource/gps/particle       e-
/gate/source/Mysource/gps/energytype       Mono
/gate/source/Mysource/gps/type             Volume
/gate/source/Mysource/gps/shape            Sphere
/gate/source/Mysource/gps/radius           0. mm
/gate/source/Mysource/setActivity          1000 becquerel
/gate/source/Mysource/gps/monoenergy       420 keV
/gate/source/Mysource/gps/centre           0 0 19 mm

/gate/source/Mysource/gps/ang/type iso
/gate/source/Mysource/gps/ang/mintheta 163. deg
/gate/source/Mysource/gps/ang/maxtheta 165. deg
```

<a id="gate-10-10号登机口-13"></a>
## Gate 10

**中文：10号登机口**

``` python
source = sim.add_source("GenericSource", "my_source")
source.particle = "e-"
source.energy.type = "mono"
source.energy.mono = 420 * keV
source.position.type = "sphere"
source.position.radius = 0 * mm
source.activity = 1000 * Bq
source.direction.type = "iso"
source.direction.theta = [163 * deg, 165 * deg]
source.direction.phi = [100 * deg, 110 * deg]
source.position.translation = [0 * mm, 0 * mm, 19 * mm]
```

<a id="actor-actor"></a>
# Actor

**中文：Actor**

<a id="gate-9-9号登机口-14"></a>
## Gate 9

**中文：9号登机口**

``` 
/gate/actor/addActor PhaseSpaceActor MyActor
/gate/actor/MyActor/attachTo pixel

/gate/actor/MyActor/enableTime true
/gate/actor/MyActor/enableLocalTime true
/gate/actor/MyActor/enableTimeFromBeginOfEvent true
/gate/actor/MyActor/enableTProd true
/gate/actor/MyActor/enableTOut true
/gate/actor/MyActor/enableTrackLength true
/gate/actor/MyActor/enableEmissionPoint true
/gate/actor/MyActor/enableElectronicDEDX true
/gate/actor/MyActor/save ./output/{NameOutputSimu}/MyActorPixel_In.root
```

<a id="gate-10-10号登机口-14"></a>
## Gate 10

**中文：10号登机口**

``` python
phase = sim.add_actor("PhaseSpaceActor", "Phase")
phase.attached_to = pixel.name
phase.output_filename = "test075_optigan_create_dataset_first_phase_space_with_track_volume.root"
phase.attributes = [
    "EventID",
    "ParticleName",
    "Position",
    "TrackID",
    "ParentID",
    "Direction",
    "KineticEnergy",
    "PreKineticEnergy",
    "PostKineticEnergy",
    "TotalEnergyDeposit",
    "LocalTime",
    "GlobalTime",
    "TimeFromBeginOfEvent",
    "StepLength",
    "TrackCreatorProcess",
    "TrackLength",
    "TrackVolumeName",
    "PDGCode",
]
```


<a id="command-line-tools-命令行工具-2"></a>
## Command line tools

**中文：命令行工具**



<!-- Source: user_guide_addons.rst -->


<a id="additional-functionalities-附加功能"></a>
# Additional Functionalities

**中文：附加功能**

The command line tool `opengate_info` prints information about the current installation (Geant4 version, ITK version, etc.).

> 中文：命令行工具`opengate_info`打印有关当前安装的信息（Geant4版本、ITK版本等）。

The command line tool `opengate_tests` runs all GATE tests. With the option `-r`, only the last 10 tests and 1/4 of the remaining tests are run. With the option `-i XX`, it runs the tests from XX. Each test dumps logs in the <span class="title-ref">tests/log</span> folder.

> 中文：命令行工具`opengate_tests`运行所有GATE测试。使用选项`-r`，仅运行最后 10 个测试和剩余测试的 1/4。使用选项`-i XX`，它从XX开始运行测试。每个测试都会将日志转储到<span class="title-ref">tests/log</span>文件夹中。
