# GATE 9 用户指南

本文件为中文译本。代码块、命令、API 名称、链接和图片路径保持原样，便于复制与核对。

## 目录

- [GATE9 用户指南](#gate9-用户指南)
- [欢迎来到GATE的文档！](#欢迎来到gate的文档)
- [索引和表格](#索引和表格)
- [介绍](#介绍)
  - [作者](#作者)
  - [前言](#前言)
  - [概述](#概述)
  - [GATE 邮件列表](#gate-邮件列表)
  - [GitHub上的GATE项目](#github上的gate项目)
  - [GateRT](#gatert)
- [入门](#入门)
- [安装指南V9.4.2](#安装指南v9-4-2)
  - [如何检索GATE](#如何检索gate)
  - [无需编译](#无需编译)
    - [使用 MacPorts 安装（仅限 macOS 用户）](#使用-macports-安装-仅限-macos-用户)
    - [使用 Docker](#使用-docker)
    - [通过虚拟机](#通过虚拟机)
  - [编译GATE（macOS、unix 和 linux 用户）](#编译gate-macos-unix-和-linux-用户)
  - [验证安装](#验证安装)
  - [其他网站](#其他网站)
- [编译GATEV9.4.2](#编译gatev9-4-2)
  - [GATE的直接依赖](#gate的直接依赖)
  - [编译依赖项所需的包和GATE](#编译依赖项所需的包和gate)
  - [CLHEP](#clhep)
  - [Geant4](#geant4)
  - [ROOT](#root)
  - [GATEV9.4.2](#gatev9-4-2)
  - [环境配置及启动GATE](#环境配置及启动gate)
  - [ITK](#itk)
  - [ECAT7](#ecat7)
  - [LMF3](#lmf3)
  - [集群工具安装](#集群工具安装)
    - [工作分配者](#工作分配者)
    - [文件合并](#文件合并)
- [验证安装](#验证安装-2)
  - [基准测试](#基准测试)
    - [放射治疗应用基准测试](#放射治疗应用基准测试)
    - [成像应用基准测试](#成像应用基准测试)
    - [如何运行测试](#如何运行测试)
- [启用LUT戴维斯模型](#启用lut戴维斯模型)
  - [手动修改Geant4](#手动修改geant4)
- [教程](#教程)
- [一般概念](#一般概念)
- [入门](#入门-2)
  - [Simulation 成像应用架构](#simulation-成像应用架构)
  - [Simulation 剂量测定和放射治疗应用架构](#simulation-剂量测定和放射治疗应用架构)
  - [用户界面：宏语言](#用户界面-宏语言)
  - [步骤 1：定义扫描仪几何形状](#步骤-1-定义扫描仪几何形状)
  - [第二步：定义幻影几何体](#第二步-定义幻影几何体)
  - [第三步：设置物理过程](#第三步-设置物理过程)
  - [第四步：初始化](#第四步-初始化)
  - [第五步：设置数字化仪](#第五步-设置数字化仪)
  - [第六步：设置source](#第六步-设置source)
  - [第七步：定义数据输出](#第七步-定义数据输出)
  - [第八步：开始收购](#第八步-开始收购)
    - [常规时间片方法](#常规时间片方法)
    - [具有可变时间的切片](#具有可变时间的切片)
  - [冗长](#冗长)
- [定义几何图形](#定义几何图形)
  - [世界](#世界)
    - [定义](#定义)
    - [使用](#使用)
    - [说明及修改](#说明及修改)
  - [创建volume](#创建volume)
    - [通用性 - 树的创建](#通用性-树的创建)
    - [单位](#单位)
    - [轴](#轴)
    - [建立volume](#建立volume)
      - [示例](#示例)
  - [重复volume](#重复volume)
    - [线性中继器](#线性中继器)
    - [环形中继器](#环形中继器)
    - [立方阵列中继器](#立方阵列中继器)
    - [象限中继器](#象限中继器)
    - [球体中继器](#球体中继器)
    - [通用中继器](#通用中继器)
  - [放置 volume](#放置-volume)
    - [翻译](#翻译)
    - [旋转](#旋转)
    - [结盟](#结盟)
    - [特殊示例：Wedge volume 和 OPET 扫描仪](#特殊示例-wedge-volume-和-opet-扫描仪)
  - [移动volume](#移动volume)
    - [翻译](#翻译-2)
    - [旋转](#旋转-2)
    - [轨道运行](#轨道运行)
    - [摇晃](#摇晃)
    - [偏心旋转](#偏心旋转)
    - [通用动作](#通用动作)
    - [通用中继器移动](#通用中继器移动)
  - [更新几何图形](#更新几何图形)
- [材料](#材料)
  - [Gate材料数据库](#gate材料数据库)
    - [元素](#元素)
    - [材料](#材料-2)
  - [修改Gate材料数据库](#修改gate材料数据库)
    - [新元素](#新元素)
    - [新材料](#新材料)
      - [元素作为材料](#元素作为材料)
      - [化合物作为材料](#化合物作为材料)
      - [混合物作为材料](#混合物作为材料)
      - [材料混合物作为材料](#材料混合物作为材料)
  - [电离势](#电离势)
- [设置物理](#设置物理)
  - [新的物理列表机制](#新的物理列表机制)
  - [物理列表选择](#物理列表选择)
    - [颗粒](#颗粒)
    - [添加进程](#添加进程)
    - [删除进程](#删除进程)
    - [模型和数据集](#模型和数据集)
  - [物理过程](#物理过程)
    - [电磁过程](#电磁过程)
      - [光电效应](#光电效应)
      - [康普顿散射](#康普顿散射)
      - [瑞利散射](#瑞利散射)
      - [配对生产](#配对生产)
      - [电离](#电离)
      - [轫致辐射](#轫致辐射)
      - [正电子和电子湮灭](#正电子和电子湮灭)
      - [单次和多次散射](#单次和多次散射)
      - [μ介子电磁过程](#介子电磁过程)
      - [电磁选项](#电磁选项)
    - [强子过程](#强子过程)
      - [主要Geant4型号](#主要geant4型号)
      - [弹性散射](#弹性散射)
      - [质子的非弹性过程](#质子的非弹性过程)
      - [离子的非弹性过程](#离子的非弹性过程)
      - [介子](#介子)
      - [中子](#中子)
      - [粒子衰变](#粒子衰变)
      - [放射性衰变](#放射性衰变)
    - [光学物理过程](#光学物理过程)
      - [大量吸收](#大量吸收)
      - [瑞利散射](#瑞利散射-2)
      - [米氏散射](#米氏散射)
      - [边界处的流程](#边界处的流程)
      - [波长移动或荧光](#波长移动或荧光)
    - [DNA物理过程](#dna物理过程)
    - [边界处的 X 射线](#边界处的-x-射线)
  - [磁场](#磁场)
  - [电磁场](#电磁场)
- [削减和方差减少技术](#削减和方差减少技术)
  - [生产阈值、步数限制器和特殊切割](#生产阈值-步数限制器和特殊切割)
    - [生产门槛](#生产门槛)
    - [光电过程中的 X 射线切割和螺旋电子](#光电过程中的-x-射线切割和螺旋电子)
    - [步数限制器](#步数限制器)
    - [特别剪裁](#特别剪裁)
  - [方差减少](#方差减少)
    - [分裂和俄罗斯轮盘赌](#分裂和俄罗斯轮盘赌)
      - [分裂](#分裂)
      - [俄罗斯轮盘赌](#俄罗斯轮盘赌)
    - [选择性分裂和俄罗斯轮盘赌](#选择性分裂和俄罗斯轮盘赌)
    - [TLE 和 setTLE（轨道长度估计器）](#tle-和-settle-轨道长度估计器)
- [Source](#source)
  - [创建source](#创建source)
    - [添加source](#添加source)
    - [定义 source 的类型](#定义-source-的类型)
    - [定义能量](#定义能量)
    - [定义发射的角分布](#定义发射的角分布)
    - [定义 source 的形状](#定义-source-的形状)
    - [定义 source 的位置](#定义-source-的位置)
    - [source的移动](#source的移动)
      - [附加到volume](#附加到volume)
      - [限制source](#限制source)
      - [示例：两个伽玛](#示例-两个伽玛)
    - [定义感冒source](#定义感冒source)
    - [可视化source](#可视化source)
    - [强度](#强度)
  - [笔形光束source](#笔形光束source)
  - [TPS笔形光束source](#tps笔形光束source)
  - [快速Y90source](#快速y90source)
  - [ExtendedVSource](#extendedvsource)
    - [创建source](#创建source-2)
    - [其他命令](#其他命令)
    - [专设分支机构](#专设分支机构)
- [Voxelizedsource和幻影](#voxelizedsource和幻影)
  - [介绍](#介绍-2)
  - [Voxelized幻影](#voxelized幻影)
    - [体素化几何描述](#体素化几何描述)
      - [常规参数化方法](#常规参数化方法)
      - [嵌套参数化方法](#嵌套参数化方法)
      - [区域化参数化方法](#区域化参数化方法)
      - [虚拟互动](#虚拟互动)
    - [体素化模型的描述](#体素化模型的描述)
      - [转换为材料定义](#转换为材料定义)
      - [体素化模型描述宏示例](#体素化模型描述宏示例)
      - [仅适用于RT应用：自动HU化学计量校准](#仅适用于rt应用-自动hu化学计量校准)
  - [Voxelizedsources](#voxelizedsources)
    - [转换为活动值](#转换为活动值)
    - [位置](#位置)
    - [体素化source描述宏示例](#体素化source描述宏示例)
  - [剂量收集](#剂量收集)
  - [体素source和体模的实时运动管理](#体素source和体模的实时运动管理)
  - [示例](#示例-2)
- [与Simulation交互的工具：Actors](#与simulation交互的工具-actors)
  - [通用型](#通用型)
    - [添加actor](#添加actor)
    - [附加到volume](#附加到volume-2)
    - [保存输出](#保存输出)
    - [3D 矩阵actor（图像actor）](#3d-矩阵actor-图像actor)
  - [可用Actors列表](#可用actors列表)
    - [Simulation统计](#simulation统计)
    - [电磁 (EM) 特性](#电磁-em-特性)
    - [剂量测量 (DoseActor)](#剂量测量-doseactor)
      - [各地区剂量](#各地区剂量)
      - [剂量计算算法](#剂量计算算法)
    - [Tet-Mesh 剂量Actor](#tet-mesh-剂量actor)
    - [生物剂量测量 (BioDoseActor)](#生物剂量测量-biodoseactor)
    - [杀戮轨迹](#杀戮轨迹)
    - [停止在脚本上](#停止在脚本上)
    - [轨道长度](#轨道长度)
    - [能谱](#能谱)
    - [生产及停止颗粒位置](#生产及停止颗粒位置)
    - [二次生产](#二次生产)
    - [动能增量](#动能增量)
    - [进入volume的粒子数](#进入volume的粒子数)
    - [Q值](#q值)
    - [CrossSectionProductionActor](#crosssectionproductionactor)
    - [WashOutActor](#washoutactor)
    - [Fluence Actor（粒子计数）](#fluence-actor-粒子计数)
    - [TLE 和 setTLE（轨道长度估计器）](#tle-和-settle-轨道长度估计器-2)
    - [固定强制检测CT](#固定强制检测ct)
    - [固定强制检测CT与菲涅耳相衬](#固定强制检测ct与菲涅耳相衬)
    - [固定强制检测SPECT](#固定强制检测spect)
    - [PromptGammaTLEActor](#promptgammatleactor)
    - [LETActor](#letactor)
    - [组织当量正比计数器Actor](#组织当量正比计数器actor)
    - [相空间Actor](#相空间actor)
    - [热Actor](#热actor)
    - [合并VolumeActor](#合并volumeactor)
    - [质子核信息Actor](#质子核信息actor)
    - [MuMapActor](#mumapactor)
  - [Filters](#filters)
    - [Filter 关于粒子类型](#filter-关于粒子类型)
    - [粒子 Filter ID](#粒子-filter-id)
    - [Filter 于 volume](#filter-于-volume)
    - [Filter 关于能源](#filter-关于能源)
    - [Filter 方向](#filter-方向)
    - [Filter 关于材料类型](#filter-关于材料类型)
- [如何运行门](#如何运行门)
  - [交互模式](#交互模式)
  - [在 Qt 模式下运行GATE](#在-qt-模式下运行gate)
  - [运行参数化宏](#运行参数化宏)
  - [如何启动 *DigiGate*](#如何启动-digigate)
  - [如何分离体模和探测器跟踪 - 相空间方法](#如何分离体模和探测器跟踪-相空间方法)
    - [在跟踪器模式下使用 Gate：幻象跟踪](#在跟踪器模式下使用-gate-幻象跟踪)
    - [在探测器模式下使用 Gate：探测器跟踪](#在探测器模式下使用-gate-探测器跟踪)
    - [探测器模式下的新命令](#探测器模式下的新命令)
  - [批处理模式](#批处理模式)
- [可视化](#可视化)
  - [介绍](#介绍-3)
  - [重要提示](#重要提示)
  - [命令行](#命令行)
    - [OpenGL 可视化](#opengl-可视化)
  - [图像可视化](#图像可视化)
  - [立即模式](#立即模式)
  - [存储模式](#存储模式)
    - [DAWN 可视化](#dawn-可视化)
    - [VRML 可视化](#vrml-可视化)
    - [轴](#轴-2)
- [影像应用](#影像应用)
- [定义一个系统](#定义一个系统)
  - [定义](#定义-2)
  - [系统的选择](#系统的选择)
    - [几何约束](#几何约束)
    - [与 DAQ 电子器件的 simulation 相关的限制](#与-daq-电子器件的-simulation-相关的限制)
  - [如何将几何图形连接到系统](#如何将几何图形连接到系统)
  - [不同类型的系统](#不同类型的系统)
    - [扫描器](#扫描器)
      - [描述](#描述)
      - [使用](#使用-2)
    - [CTscanner](#ctscanner)
      - [使用](#使用-3)
    - [CylindricalPET](#cylindricalpet)
      - [描述](#描述-2)
      - [使用](#使用-4)
    - [CPET](#cpet)
      - [描述](#描述-3)
      - [使用](#使用-5)
    - [埃卡特](#埃卡特)
      - [描述](#描述-4)
      - [使用](#使用-6)
    - [ecat加速器](#ecat加速器)
      - [描述](#描述-5)
      - [使用](#使用-7)
    - [OPET](#opet)
      - [描述](#描述-6)
      - [使用](#使用-8)
    - [SPECTHead](#specthead)
      - [描述](#描述-7)
      - [使用](#使用-9)
      - [准直器建模](#准直器建模)
      - [参数化针孔准直器建模](#参数化针孔准直器建模)
      - [隔膜穿透](#隔膜穿透)
    - [OpticalSystem](#opticalsystem)
      - [描述](#描述-8)
      - [使用](#使用-10)
  - [如何定义多系统探测器](#如何定义多系统探测器)
    - [定义系统](#定义系统)
    - [如何将几何图形连接到系统](#如何将几何图形连接到系统-2)
    - [多系统示例](#多系统示例)
    - [笔记](#笔记)
- [连接敏感探测器](#连接敏感探测器)
  - [通用](#通用)
    - [水晶SD](#水晶sd)
    - [幻影SD](#幻影sd)
- [数字化仪和读出参数](#数字化仪和读出参数)
  - [通用型](#通用型-2)
    - [从粒子检测到GATE中的巧合](#从粒子检测到gate中的巧合)
      - [Geant4 中的命中定义](#geant4-中的命中定义)
    - [Gate New 数字化仪的命令（自 Gate 9.3 起）](#gate-new-数字化仪的命令-自-gate-9-3-起)
    - [禁用数字化仪](#禁用数字化仪)
  - [工具](#工具)
    - [发行版](#发行版)
  - [单打数字转换器](#单打数字转换器)
    - [数字化仪模块](#数字化仪模块)
      - [加法器](#加法器)
      - [阿德·康普顿](#阿德-康普顿)
      - [读出](#读出)
      - [能量分辨率](#能量分辨率)
      - [时间分辨率](#时间分辨率)
      - [空间分辨率](#空间分辨率)
      - [能量框架](#能量框架)
      - [聚类](#聚类)
      - [效率](#效率)
      - [堆积](#堆积)
      - [死区时间](#死区时间)
      - [噪音](#噪音)
      - [固有分辨率](#固有分辨率)
      - [相声](#相声)
      - [内存缓冲区和带宽](#内存缓冲区和带宽)
      - [网格离散化模块](#网格离散化模块)
      - [理想加法器模块](#理想加法器模块)
      - [DoI建模](#doi建模)
      - [延时](#延时)
      - [多重剔除模块](#多重剔除模块)
      - [虚拟分割](#虚拟分割)
    - [多个单一数字化仪的示例](#多个单一数字化仪的示例)
  - [巧合排序器](#巧合排序器)
    - [延迟的巧合](#延迟的巧合)
    - [多重巧合](#多重巧合)
    - [命令行](#命令行-2)
  - [重合处理和过滤](#重合处理和过滤)
    - [重合死区时间](#重合死区时间)
    - [重合缓冲区](#重合缓冲区)
    - [多重重合去除](#多重重合去除)
  - [数字化仪设置示例](#数字化仪设置示例)
  - [角度响应函数可加速平面或SPECT模拟](#角度响应函数可加速平面或spect模拟)
    - [计算导出 ARF 表所需的数据](#计算导出-arf-表所需的数据)
    - [根据模拟数据计算ARF表](#根据模拟数据计算arf表)
    - [ARF 表的使用](#arf-表的使用)
  - [多系统方法：如何在一个模拟设置中使用多个系统？](#多系统方法-如何在一个模拟设置中使用多个系统)
    - [如何使用多个系统管理符合排序机：三重符合排序机方法](#如何使用多个系统管理符合排序机-三重符合排序机方法)
- [数据输出](#数据输出)
  - [ASCII 和 **二进制** 输出](#ascii-和-二进制-输出)
    - [ASCII(**二进制**)文件内容的描述](#ascii-二进制-文件内容的描述)
      - [点击文件：gateHits.dat(**.bin**)](#点击文件-gatehits-dat-bin)
      - [单打文件：gateSingles.dat(**.bin**)](#单打文件-gatesingles-dat-bin)
      - [巧合文件：gateCoincidences.dat(**.bin**)](#巧合文件-gatecoincidences-dat-bin)
    - [选择 Singles/Coincidences ASCII 中的变量和二进制输出](#选择-singles-coincidences-ascii-中的变量和二进制输出)
    - [大文件：自动文件交换](#大文件-自动文件交换)
    - [文件gateRun.dat(**.bin**)是什么？](#文件gaterun-dat-bin-是什么)
  - [根输出](#根输出)
    - [使用TBrowser浏览ROOT对象](#使用tbrowser浏览root对象)
    - [如何合并根文件？](#如何合并根文件)
    - [如何分析 Root 输出](#如何分析-root-输出)
    - [在ROOT中写入一个计数器](#在root中写入一个计数器)
    - [在 postscript 文件中绘制所有 ROOT 树枝](#在-postscript-文件中绘制所有-root-树枝)
    - [将 ROOT 文件转换为文本文件](#将-root-文件转换为文本文件)
    - [ROOT在线绘图仪](#root在线绘图仪)
  - [投影集的文件间输出](#投影集的文件间输出)
    - [使用 ImageJ 读取文件间图像](#使用-imagej-读取文件间图像)
    - [使用 IDL 读取文件间图像](#使用-idl-读取文件间图像)
  - [正弦图输出](#正弦图输出)
  - [Ecat7输出](#ecat7输出)
    - [安装](#安装)
    - [数据缩减](#数据缩减)
    - [正弦图文件](#正弦图文件)
  - [LMF输出](#lmf输出)
    - [局限性](#局限性)
  - [图像CT输出](#图像ct输出)
  - [新的统一树输出（ROOT、numpy 等）](#新的统一树输出-root-numpy-等)
    - [介绍](#介绍-4)
    - [实现的输出格式](#实现的输出格式)
    - [选择集合输出格式](#选择集合输出格式)
    - [选择要保存的变量](#选择要保存的变量)
    - [多个处理器链](#多个处理器链)
    - [多系统探测器](#多系统探测器)
    - [附加输出摘要](#附加输出摘要)
- [生成和跟踪光学光子](#生成和跟踪光学光子)
  - [Geant4 10.7 及更新版本的重要说明](#geant4-10-7-及更新版本的重要说明)
  - [介绍](#介绍-5)
  - [在GATE中启用光学过程](#在gate中启用光学过程)
    - [手动添加每个进程](#手动添加每个进程)
    - [来自geant4的`G4OpticalPhysics`物理列表：](#来自geant4的g4opticalphysics物理列表)
  - [光学光子产生](#光学光子产生)
  - [光学系统](#光学系统)
  - [定义材料属性](#定义材料属性)
    - [闪烁](#闪烁)
    - [吸收](#吸收)
    - [米氏/瑞利散射](#米氏-瑞利散射)
    - [荧光](#荧光)
    - [边界过程](#边界过程)
  - [定义表面](#定义表面)
    - [LUT戴维斯模型](#lut戴维斯模型)
    - [UNIFIED型号](#unified型号)
  - [数字化仪](#数字化仪)
  - [光学成像Simulation输出](#光学成像simulation输出)
    - [根输出](#根输出-2)
    - [新的统一树输出（ROOT、numpy 等）](#新的统一树输出-root-numpy-等-2)
    - [投影集的二进制输出](#投影集的二进制输出)
  - [光学成像示例Simulation](#光学成像示例simulation)
  - [参考书目](#参考书目)
- [介绍](#介绍-6)
- [定义系统](#定义系统-2)
- [分拣机](#分拣机)
- [重合处理](#重合处理)
- [数据输出](#数据输出-2)
  - [可选的附加source信息](#可选的附加source信息)
- [离线处理](#离线处理)
- [第三方重建软件](#第三方重建软件)
- [放射治疗和剂量测定应用](#放射治疗和剂量测定应用)
- [放射治疗一般概念](#放射治疗一般概念)
  - [一般概念](#一般概念-2)
  - [在治疗simulation中插入CT图像](#在治疗simulation中插入ct图像)
    - [步骤1：将Dicom图像转换为Analyze图像文件格式](#步骤1-将dicom图像转换为analyze图像文件格式)
    - [步骤2：定义HU到材料转换](#步骤2-定义hu到材料转换)
    - [步骤3：插入图像作为volume](#步骤3-插入图像作为volume)
  - [剂量分布（剂量测定）](#剂量分布-剂量测定)
- [梁建模](#梁建模)
  - [光子束：LINAC](#光子束-linac)
  - [强子治疗应用](#强子治疗应用)
  - [光束内PET建模](#光束内pet建模)
- [热疗应用](#热疗应用)
- [纳米粒子介导的热疗](#纳米粒子介导的热疗)
  - [先决条件](#先决条件)
  - [理论](#理论)
    - [光学光子沉积能量图](#光学光子沉积能量图)
    - [Pennes生物热模型及解析解](#pennes生物热模型及解析解)
    - [混合蒙特卡罗和分析simulation：动态过程](#混合蒙特卡罗和分析simulation-动态过程)
  - [ThermalActor 获得的热扩散 3D 图的图示](#thermalactor-获得的热扩散-3d-图的图示)
  - [命令行](#命令行-3)
- [并行计算](#并行计算)
- [如何在集群上使用 Gate](#如何在集群上使用-gate)
  - [安装作业分配器 (gjs)](#安装作业分配器-gjs)
  - [安装文件合并（gjm）](#安装文件合并-gjm)
  - [准备你的宏](#准备你的宏)
  - [使用作业分配器](#使用作业分配器)
  - [使用文件合并](#使用文件合并)
  - [文件合并的替代方案](#文件合并的替代方案)
  - [错误怎么办？](#错误怎么办)
- [如何在 GPU 上使用 Gate](#如何在-gpu-上使用-gate)
- [GateTools](#gatetools)
- [vGate（虚拟门）](#vgate-虚拟门)
  - [一般性](#一般性)
    - [什么是vGate？](#什么是vgate)
    - [现在如何获得vGATE？](#现在如何获得vgate)
    - [现在如何使用vGATE？](#现在如何使用vgate)
    - [如何在 vGate 中找到并启动 GATE？](#如何在-vgate-中找到并启动-gate)
  - [各种各样的](#各种各样的)
    - [如何共享文件夹？](#如何共享文件夹)
    - [如何让我的键盘正常工作？](#如何让我的键盘正常工作)
    - [如何让网络在我的虚拟机中正常工作？](#如何让网络在我的虚拟机中正常工作)
    - [如何将文件从虚拟机传输到我的实际机器？](#如何将文件从虚拟机传输到我的实际机器)
    - [如何最小化VDI（虚拟磁盘映像）的大小？](#如何最小化vdi-虚拟磁盘映像-的大小)
    - [如何将我的 VDI 的最大允许大小更新为更大的大小？](#如何将我的-vdi-的最大允许大小更新为更大的大小)
- [GATE 使用 Docker](#gate-使用-docker)
  - [GATE 9.2 在 docker 上](#gate-9-2-在-docker-上)
- [在某些特定平台上安装所需的依赖项](#在某些特定平台上安装所需的依赖项)
  - [Ubuntu 18.04.2 LTS（适用于 GATE v8.2 和 Geant4 10.5 p01）](#ubuntu-18-04-2-lts-适用于-gate-v8-2-和-geant4-10-5-p01)
  - [Ubuntu 16.04.2 LTS（适用于 GATE v8.0 和 Geant4 10.3 p01）和 Ubuntu 16.04 LTS（适用于 GATE v7.2 和 Geant4 10.2 p01）](#ubuntu-16-04-2-lts-适用于-gate-v8-0-和-geant4-10-3-p01-和-ubuntu-16-04-lts-适用于-gate-v7-2-和-geant4-10-2-p01)
  - [Ubuntu 14.04.3 LTS（适用于 GATE v7.1 和 Geant4 10.1 p02）和 Ubuntu 12.04.5 LTS（适用于 GATE v7.0 和 Geant4 9.6 p04）](#ubuntu-14-04-3-lts-适用于-gate-v7-1-和-geant4-10-1-p02-和-ubuntu-12-04-5-lts-适用于-gate-v7-0-和-geant4-9-6-p04)
  - [软呢帽](#软呢帽)
  - [科学Linux 6](#科学linux-6)

<a id="gate9-用户指南"></a>
# GATE9 用户指南

在线source：https://opengate.readthedocs.io/en/latest/visualization.htmlSource存储库：https://github.com/OpenGATE/Gate/tree/develop/docsSource提交：`0435c61ac2637dde949f29b4370baada4ae28c30`

合并顺序：`index.rst`目录树条目的递归扩展。

<!-- Source: index.rst -->

<a id="欢迎来到gate的文档"></a>
# 欢迎来到GATE的文档！

<a id="索引和表格"></a>
# 索引和表格

- `genindex`
- `modindex`
- `search`

<!-- Source: introduction.rst -->

<a id="介绍"></a>
# 介绍

![Figure 1: GoldGate](../figures/gate_logo.png)

<div class="contents" 深度="15" local="">

目录

</div>

GATE 用于医学物理应用的 Monte-Carlo simulation 工具包

<a id="作者"></a>
## 作者

- OpenGATE 协作：<http://www.opengatecollaboration.org>
- OpenGATE 发言人：L. Maigne（LPC UMR 6533 CNRS/IN2P3，法国克莱蒙费朗）
- OpenGATE技术协调员：D. Sarrut（CREATISUMRCNRS5220，里昂，法国）
- 门作者：[作者](https://github.com/OpenGATE/Gate/blob/develop/AUTHORS)
- OpenGATE 协作成员：[成员](http://www.opengatecollaboration.org/Members)
- 特别感谢：[Geant4 合作](https://geant4.web.cern.ch/) 和 LOW 能量 WG

<a id="前言"></a>
## 前言

Monte Carlo simulation 是发射断层扫描中的重要工具，可帮助设计新的医学成像设备、评估图像重建算法和/或散射校正技术的新实现以及优化扫描协议。尽管已经为正电子发射断层扫描 (PET) 和单光子发射计算机断层扫描 (SPECT) 开发了专用蒙特卡罗代码，但这些工具在验证、准确性和/或支持 (Buvat) 方面存在各种缺点和限制。另一方面，精确且通用的simulation代码，例如GEANT3(G3)、EGS4、MCNP和GEANT4是为高能物理编写的。它们都包括经过充分验证的物理模型、几何建模工具和高效的可视化实用程序。然而，这些包非常复杂，需要一个陡峭的学习曲线。

GATE、*GEANT4断层扫描发射应用*（MIC02、Siena02、ITBS02、GATE）封装了GEANT4库，以实现适用于核医学领域的模块化、多功能、脚本化simulation工具包。特别是，GATE提供了对时间相关现象（例如探测器移动或source衰减动力学，从而允许在实际采集条件下的simulation时间曲线。

GATE是在OpenGATE合作中开发的，目的是为学术界提供一个免费软件、通用的、基于GEANT4的simulation发射断层扫描平台。该合作目前包括 21 个实验室，完全致力于针对 PET 和 SPECT（Staelens、Lazaro）中的大多数商用成像系统彻底改进、记录和测试 GATE。

特别注意为simulation软件包提供有意义的文档，包括安装和用户指南以及FAQs列表。这有望使GATE的长期支持和连续性成为可能，我们打算将其提议为核医学领域蒙特卡罗simulation的新标准。

以 OpenGATE 合作的名义

克里斯蒂安MORELCPPMCNRS/IN2P3，马赛，2004年

<a id="概述"></a>
## 概述

GATE 结合了GEANT4 simulation 工具包的优点：经过充分验证的物理模型、复杂的几何描述、强大的可视化和 3D 渲染工具以及发射断层扫描的原始功能。它由数百个 C++ 类组成。用于管理时间、几何和放射性sources的机制形成了靠近GEANT4内核`GATE_layers`的C++类核心层。应用层允许实现从核心层类e.g派生的用户类。构建特定的几何volume形状和/或指定这些volumes上的操作，例如旋转或平移。由于应用层实现了所有适当的功能，因此使用GATE不需要C++编程：专用脚本机制（以下称为宏语言）扩展了GEANT4的本机命令解释器，使得执行和控制实际设置的蒙特卡洛模拟成为可能。

![Figure 2: GATE_layers](../figures/GATE_layers.jpg)

*GATE*的结构

GATE 最具创新性的功能之一是它能够同步所有与时间相关的组件，以便对采集过程进行连贯的描述。至于几何定义，可以通过脚本将几何元素设置为运动。几何元素的所有运动都与source活动的演变保持同步。为此，采集被细分为多个时间步长，在此期间几何元素被认为是静止的。衰变时间是在这些时间步长内生成的，因此事件数量从一个时间步长到另一个时间步长呈指数减少，并且根据每种放射性同位素的衰变动力学，在每个时间步长内也减少。这允许对依赖于时间的过程进行建模，例如逐个事件的计数率、随机巧合或检测器死区时间。此外，GEANT4交互历史可用于模拟真实的探测器输出。在GATE中，探测器电子响应被建模为用户设计的线性处理链，以重现e.g。探测器串扰、其能量分辨率或其触发效率。

第一份用户指南的组织方式如下：本文档的第 1 章指导您开始使用 GATE。宏语言在第 2 章中详细介绍。可视化工具在第 3 章中描述。然后，第 4 章说明如何使用宏语言定义几何体，第 5 章如何定义系统，第 6 章如何连接敏感探测器，第 7 章如何设置用于 simulation 的物理场。第 8 章讨论了不同的放射性 source 定义。第 9 章介绍了数字化仪，它允许您将 simulation 调整到设置的实验参数。第 10 章绘制了 simulation 的架构。数据输出在第 11 章中描述。最后，第 12 章给出了GATE中可用的主要材料定义。第 13 章说明了运行 GATE 的交互、bathc 或集群模式。

<a id="gate-邮件列表"></a>
## GATE 邮件列表

我们鼓励您参与对话并在 Gate-users 邮件列表（用户的 GATE 邮件列表）上发布您的建议甚至实施。您可以通过[注册 Gate-users 邮件列表](https://listserv.in2p3.fr/cgi-bin/wa?A0=OPENGATE-L) 订阅 Gate-users 邮件列表。

如果您有疑问，可能以前已被问过并回答过，并存储在[档案](https://listserv.in2p3.fr/cgi-bin/wa?A0=OPENGATE-L)或[旧档案](https://lists.opengatecollaboration.org/pipermail/gate-users/)中。这些档案是公开的，并由常用搜索引擎编制索引。通过以 *site:lists.opengatecollaboration.org* 开头您的 Google 搜索字符串，您将获得门用户邮件列表 e.g 上所有搜索匹配项的列表。 [站点：lists.opengatecollaboration.org铅笔束](https://www.google.com/search?q=site%3Alists.opengatecollaboration.org+pencilbeam)。

<a id="github上的gate项目"></a>
## GitHub上的GATE项目

GATE 项目现已在 [GitHub](https://github.com/OpenGATE/Gate) 上公开发布。您可以使用它来：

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
  - 对于下一个错误修复或新功能，您不需要创建新的分叉，您可以使用现有的分叉。但在进行任何新工作之前，您应该确保将分叉中的 *develop* 分支与“上游”（主）*develop* 分支[同步](https://help.github.com/articles/syncing-a-fork/)：
    1)  Check your "remote repositories" with *git remote -v*
    2)  The "origin" repository should be your own fork on GitHub, *https://github.com/YOUR_USERNAME/Gate*.
    3)  The "upstream" repository should be the main Gate one, that is *https://github.com/OpenGATE/Gate*.
    4)  If your clone does not yet have an "upstream", then add it with *git remote add upstream https://github.com/OpenGATE/Gate*.
    5)  Run *git status* to make sure that you checked out the *develop* branch, and *git pull* to make sure that it is in sync with your fork on GitHub and that there no uncommitted edits.
    6)  Then run *git fetch upstream*, followed by *git merge upstream/develop*.
    7)  Now you are ready to create new branches for new bugfixes and features.
- 有关 git 的更详细的参考、食谱和教程：请查看网络。复制粘贴命令时，请记住，在 Gate 中，“develop”分支当前扮演“master”分支的角色。我们的“master”分支用于跟踪版本。您不会在上面找到最新的前沿代码。我们可能会在不久的将来更改此政策，以更加符合主要惯例。

\<!-- Source 包括：gatert.rst --\>

<a id="gatert"></a>
## GateRT

一些示例可以在这里找到：<https://davidsarrut.pages.in2p3.fr/gate-exercices-site/>

**免责声明**：*本GATE版本中提供的专用于放射治疗模拟的工具是“按原样”并在“可用”的基础上提供的，没有任何陈述或认可，也没有任何形式的保证。*

**位置**：示例位于文件夹中的source代码中：*Gate/examples/example_Radiotherapy/*。

**质子治疗示例**：

- 示例 4：真空中的光束光学器件simulation，用于笔形光束 + 水中的深度剂量分布。提供根宏来分析生成的相空间文件（PhS-Analysis.C）。
- 示例 5：质子主动扫描束传输的治疗计划simulation（TPSPencilBeamsource）。提供根宏来分析生成的相空间文件（PhS-Analysis.C）。
- 示例 6：使用笔形束扫描source在异质体模（水、骨头、肺）中质子笔形束的示例：水剂量与介质剂量之间的比较。

**碳离子疗法示例**：

- 示例 1：水箱或患者 CT 图像中的碳束示例。输出是 3D 剂量分布图（具有相关的统计不确定性）和生成的 C11 的图。

**光子/电子疗法示例**：

- 示例 2：患者 CT 图像中的光子束示例。输出是 3D 剂量分布图（具有相关的不确定性）。两个不同的导航器经过NestedParameterized和区域化测试，使用两种材料）。 （此示例与 Gate V6.1 wiki 网站上提供的 example1 类似）
- 示例 3：使用 IMRT 照射的患者 CT 图像中的光子束示例。 100 个具有不同 MLC 位置的切片。 （此示例与 Gate V6.1 wiki 网站上提供的 example2 类似）
- 示例 7：同时使用中继器/移动器和两者的示例。 （此示例与 Gate V6.1 wiki 网站上提供的 example5 类似）
- 示例 8：光子束从直线加速器射入装有水/铝/肺的盒子。请参见“[Jan et al PMB 2011\]”中的图 4。
- 示例 9：电子束从直线加速器射入装有水/铝/肺的盒子中。请参见“[Jan et al PMB 2011\]”中的图 5。

**射线照相示例**：

- 示例10：胸部模型的射线照相。输出是使用经典方法和加速 (TLE) 方法计算的 3D 剂量分布图。

<!-- Source: general.rst -->

<a id="入门"></a>
# 入门

<!-- Source: installation.rst -->

<a id="安装指南v9-4-2"></a>
# 安装指南V9.4.2

<div class="contents" 深度="15" local="">

目录

</div>

<a id="如何检索gate"></a>
## 如何检索GATE

有多种方法可以根据您的系统和需求在您的计算机上安装有效的GATE。

对于 macOS 用户，您可以安装预编译版本的GATE（通过MacPorts），也可以编译它（`compilation_instructions-label`）。

对于linux用户，可以使用docker版本（无需编译）、singularity（来自docker，无需编译）或者可以编译。

对于 Windows，我们提供 vGATE，这是一个完整的虚拟机，可运行已安装 GATE 的 ubuntu。

<a id="无需编译"></a>
## 无需编译

<a id="使用-macports-安装-仅限-macos-用户"></a>
### 使用 MacPorts 安装（仅限 macOS 用户）

GATE 可以按照之前在 Linux 上的安装说明安装在 Mac OS X 上。另一种方法是通过 MacPorts (<http://www.macports.org/>) 安装 Gate：

    sudo port install gate

除了 <span class="title-ref">Gate</span> 命令之外，它还会安装一个独立的应用程序：

    /Applications/MacPorts/Gate.app

（感谢 Mojca Miklavec 的贡献）。

<a id="使用-docker"></a>
### 使用 Docker

参见`docker_gate-label`

<a id="通过虚拟机"></a>
### 通过虚拟机

参见`vgate-label`

<a id="编译gate-macos-unix-和-linux-用户"></a>
## 编译GATE（macOS、unix 和 linux 用户）

请参阅专用页面：`compilation_instructions-label`

<a id="验证安装"></a>
## 验证安装

如果您能够在安装后运行 Gate，请键入：

    Gate

这表明您的安装成功。

**但是，在进行任何研究之前，强烈建议您验证安装。**

有关基准和更多信息，请参阅`validating_installation-label`。

<a id="其他网站"></a>
## 其他网站

- G4 Agostinelli S 等人 2003 GEANT4 - simulation 工具包 Institute Nucl。仪器。方法。 A506 250-303 GEANT4 网站：<http://geant4.web.cern.ch/geant4/>
- CLHEP - 高能物理类库：<http://proj-clhep.web.cern.ch>
- OGLOpenGL主页：<http://www.opengl.org>
- DAWN 发布：<http://geant4.kek.jp/>
- ROOT Brun R, Rademakers F 1997 ROOT - 面向对象的数据分析框架 Institute Nucl。仪器。方法。 A389 81-86 ROOT 网站：<http://root.cern.ch>
- libxml 网站：<http://www.libxml.org>

<!-- Source: compilation_instructions.rst -->

<a id="编译gatev9-4-2"></a>
# 编译GATEV9.4.2

<div class="contents" 深度="15" local="">

目录

</div>

本节介绍GATE的安装过程。这包括三个步骤：

- 安装Geant4
- 安装ROOT
- 安装GATE

本节首先简要概述推荐的配置，然后简要介绍Geant4的安装，然后解释GATE本身在Linux上的安装。

应该强调的是，依赖于外部组件（库或包）的功能只有在安装了相应的组件后才可能被激活。用户有责任在激活功能之前检查这些组件是否已安装。除与GATE密切相关的Geant4外，用户应参考外部组件的安装指南。

此外，您还应该在安装Geant4本身之前安装您想要使用的任何Geant4帮助程序，特别是*OpenGL*（如果需要）。您可以下载source代码并编译库，也可以下载可用于许多平台编译器的预编译包。如果您选择或必须编译软件包，您将需要：

- C++ 编译器（足够新，可以使用 C++11 标准编译代码）
- *make* 的 GNU 版本
- [CMAKE](https://www.cmake.org) 工具（3.3 或更高版本）

后处理或使用GATE在线绘图仪（实现各种simulation参数和结果的实时可视化）可能还需要ROOT数据分析包。 ROOT 适用于许多平台，并且可以在 [ROOT 主页](http://root.cern.ch/) 上找到各种预编译包。如果您的 gcc 编译器是版本 6 或更高版本，那么您应该使用最新的 ROOT 6 版本。

[LMF](http://opengatecollaboration.org/sites/default/files/lmf_v3_0.tar.gz) 和 [ecat7](http://www.opengatecollaboration.org/ECAT) 软件包也在 [GATE](http://www.opengatecollaboration.org) 网站上提供。它们为您的模拟提供了不同输出格式的可能性。请注意，此代码非常旧，并且不受 Gate 协作支持，仅“按原样”提供。对于较新的编译器，您可能需要进行一些小的修改（例如，对于ECAT，您可能需要添加编译器标志来选择 C90 标准）。

<a id="gate的直接依赖"></a>
## GATE的直接依赖

为了编译GATEV9.4.2，所需的依赖项是

- Geant4 11.4.0（在 <http://geant4.web.cern.ch/geant4/support/download.shtml> 中提供）。
- ROOT (ROOT 6.xx) \# 仍需

Geant4需要编译。 ROOT 在某些平台上可以作为二进制文件使用（或者必须编译）

可选套餐：

    CLHEP 2.3.4.3  # by default the one provided in Geant4 is used
    ITK (version 5.xx or later)
    ECAT
    LMF
    libTorch # see section below

<a id="编译依赖项所需的包和gate"></a>
## 编译依赖项所需的包和GATE

编译软件通常需要一定的系统库和编译工具。此外，GATE和Geant4有各种软件包要求，安装或编译时必须满足BEFORE。

请在此处查找说明：`package_requirements-label`。根据您的平台调整说明。

<a id="clhep"></a>
## CLHEP

自GATE V7.0 版本以来，用户可以使用每个Geant4 发行版中嵌入的CLHEP。在这种情况下，CMAKE标志GEANT4_USE_SYSTEM_CLHEP（默认为OFF）必须保留OFF。

但是，用户可以通过将标志 GEANT4_USE_SYSTEM_CLHEP ON 并遵循CLHEP 安装过程来使用外部CLHEP 版本 (2.3.4.3)： <http://proj-clhep.web.cern.ch/proj-clhep>

<a id="geant4"></a>
## Geant4

首先，在以下地址下载 Geant sources：<http://geant4.web.cern.ch/>

在 cmake 期间：QT 和 OPENGL 是可选的。我们建议设置 GEANT4_INSTALL_DATA。

最后，使用以下命令行更新环境变量文件：

- bash 或 zsh：

> source /PATH_TO/geant4.11-install/bin/geant4.sh

- \[t\]csh:

> source /PATH_TO/geant4.11-install/bin/geant4.csh

有关详细信息，请阅读官方GEANT4安装过程。

<a id="root"></a>
## ROOT

您可以在以下地址下载ROOT：<https://root.cern.ch/downloading-root>

建议直接安装ROOT二进制文件。仅在必要时用户才必须编译ROOTsources。

根据您的环境，您需要如下sourceROOT（本文档第 5 项中总结了最后一步）：

- bash 或 zsh：

      source /PATH_TO/root_v6.xx/bin/thisroot.sh

- \[t\]csh:

      source /PATH_TO/root_v6.xx/bin/thisroot.csh

<div id="geant4-label">

<div id="门标签">

libtorch（可选）---------

</div>

</div>

我们的目标是让 Gate 使用 torch 库，这是一个开放的 source 机器学习框架：<https://pytorch.org>

Pytorch 通常通过 Python 模块使用，但这里我们需要一个名为“libtorch”的附加库，Gate 在编译期间将使用它。

要下载“libtorch”，请转至 QUICK START LOCALLY 部分的 <https://pytorch.org>，然后选择 PyTorch 构建稳定版、您的 OS、libtorch 软件包、C++ 语言、您的 CUDA 版本（如果您的计算机上安装了 CUDA）或“无”（如果您只想使用您的 CPU）（注意： GATE 目前仅将 CPU 与 libtorch 一起使用）。然后下载 zip 存档。对于 Linux 平台，您可以根据您的 gcc 版本选择 Pre-cxx11 ABI 或 cxx11 ABI 版本。如果您无法使用前一个版本编译（或链接）Gate，请尝试后一个版本。最后解压缩到磁盘上的某个位置。这里不需要编译。

然后，在安装 Gate（下一节）期间，使用以下选项设置 libtorch 的路径：

    GATE_USE_TORCH     ON
    Torch_DIR          /home/YOURNAME/libtorch-1.10.1/share/cmake/Torch

在某些配置中，还应该设置以下路径：

    CUDNN_INCLUDE_DIR  /home/YOURNAME/cuda/include
    CUDNN_LIBRARY      /home/YOURNAME/cuda/lib64/libcudnn.so          

我们建议您使用 libtorch 版本 1.10.1，但其他版本也可能有效。您可以从 (pytorch)\[<https://pytorch.org/get-started/locally>\] 下载 libtorch，在矩阵中选择“LibTorch”。

<a id="gatev9-4-2"></a>
## GATEV9.4.2

首先，在以下地址下载GATEsources：<https://github.com/OpenGATE/Gate/archive/v9.4.2.zip>解压下载的文件：

    unzip Gate-9.4.2.zip

或者，如果您熟悉 git，那么您也可以从 github 克隆 sources 并查看 *v9.4.2* 发布标签，而不是下载并解压 tar 文件。

> git clone <https://github.com/OpenGATE/Gate.git> Gate cd Gate git checkout v9.4.2

创建两个目录来构建和安装GATE：

    mkdir gate-build
    mkdir gate-install

进入GATE构建目录：

    cd gate-build

运行 ccmake 如下：

    ccmake ../Gate-9.4.2

您需要更改*CMAKE_INSTALL_PREFIX*，它应该设置为安装目录（上面定义）。 CMake给出的默认值是*/usr/local*；如果您的计算机上有 root/sudo 权限，则可以在那里安装 Gate，但不建议这样做，特别是如果您需要使用多个版本的 Gate（例如，如果您想在 Gate 上进行开发，或者如果您想验证新版本是否与您一直使用的旧版本兼容）。你应该得到这样的结果（屏幕截图取自 8.0 版本，唯一的区别是版本号）：

![Figure 2: CMakeGATE8.0](../figures/CMakeGATE8.0.png)

有关以下环境变量的警告信息：

    BUILD_TESTING                      OFF: by default, set to ON if you want to perform build testing
    GATE_USE_ECAT7                     OFF: by default, set to ON if you want to use this library
    GATE_USE_ITK                       OFF: by default, set to ON if you want to access DICOM reader and thermal therapy capabilities
    GATE_USE_LMF                       OFF: by default, set to ON if you want to use this library
    GATE_USE_OPTICAL                   OFF: by default, set to ON if you want to perform simulation for optical imaging applications
    GATE_USE_RTK                       OFF: by default, set to ON if you want to use this toolkit
    GATE_USE_DAVIS                     OFF: by default, set to ON if you want to use the Davis LUT model
    GEANT4_USE_SYSTEM_CLHEP            OFF: by default, set to ON if you want to use an external CLHEP version

与Geant4的情况一样，按“c”进行配置（您可能需要多次执行此操作），然后按“g”生成编译环境。

最后：

    make -jN (N is the number of processor(s) in your PC)
    make install

最后，使用以下命令行更新您的环境变量文件：（这部分内容在本文档的第 5 项中进行了总结）

- bash 或 zsh：

> 导出PATH=/PATH_TO/gate-install/bin:\$PATH

- \[t\]csh

> setenv PATH /PATH_TO/gate-install/bin:\${PATH}

<a id="环境配置及启动gate"></a>
## 环境配置及启动GATE

我们强烈建议创建 *gate_env.sh*（或 *gate_env.csh*，如果您是 \[t\]csh 用户）文件来设置执行完整GATEsimulation所必需的所有环境变量，并将该文件保存在 Gate 安装的 bin 目录中。 （在 Gate 的未来版本中，我们希望自动提供这样的环境设置文件。）

该文件应定义如下：

- bash 或 zsh：

      source /PATH_TO/root_v6.XX/bin/thisroot.sh
      source /PATH_TO/geant4.11-install/bin/geant4.sh
      export PATH=$PATH:/PATH_TO/gate-install/bin
      # the following lines only if you are using an external CLHEP library (and similar for ITK, if you enabled it):
      export PATH=$PATH:/PATH_TO/2.3.4.3/CLHEP/bin
      export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:/PATH_TO/2.3.4.3/CLHEP/lib

- csh 或 tcsh：

      source /PATH_TO/root_v6.XX/bin/thisroot.csh
      source /PATH_TO/geant4.11-install/bin/geant4.csh
      setenv PATH ${PATH}:$/PATH_TO/gate-install/bin
      # the following lines only if you are using an external CLHEP library (and similar for ITK, if you enabled it):
      setenv PATH ${PATH}:/PATH_TO/2.3.4.3/CLHEP/bin
      setenv LD_LIBRARY_PATH ${LD_LIBRARY_PATH}:/PATH_TO/2.3.4.3/CLHEP/lib

将此文件保存在 */PATH_TO/gate_v9.4.2-install/bin* 中。最后，在开始 GATE 会话之前：

    source /PATH_TO/gate-install/bin/gate_env.sh

为了节省输入，您可能需要为其定义一个别名：在 *\$HOME/.bashrc* 或 *\$HOME/.bash_aliases* 文件中包含以下行：

    alias gate92='source /PATH_TO/gate-install/bin/gate_env.sh'

（对于 csh 和 tcsh，语法不同，但思想是相同的。）

正确设置 shell 环境后，您应该能够运行 Gate。要尝试一下，只需启动它而不带任何参数：

    Gate

**!** 如果您在非英语语言环境中使用 Qt 界面，则必须强制 Qt 使用带有点作为小数分隔符的语言环境：

    LC_NUMERIC=C Gate --qt

<a id="itk"></a>
## ITK

请参阅：<https://itk.org> 并按照说明进行操作。

以下是一些额外的 cmake 选项：

    ccmake -DITK_USE_REVIEW=ON ..

您将看到以下屏幕，您需要配置不同的选项，如下所示：

    BUILD_EXAMPLES                   OFF
    BUILD_TESTING                    OFF
    ITKV3_COMPATIBILITY              OFF
    ITK_BUILD_DEFAULT_MODULES        ON
    ITK_WRAP_PYTHON                  OFF

<a id="ecat7"></a>
## ECAT7

首先，创建并进入ecat7子目录：

    mkdir /PATH_TO/ecat7
    cd /PATH_TO/ecat7

在此地址下载ECAT库sources：

<http://www.opengatecollaboration.org/ECAT>

解压缩并解压下载的文件：

    tar -xzf ecat.tar.gz

**WARNING:** 如果您想使用ECAT7输出模块，请不要忘记将CMake选项GATE_USE_ECAT7设置为ON并提供ECAT7source目录的路径(i.e/PATH_TO/ecat7)

将正确的 Makefile.\<os\> 复制到 Makefile。如果 Makefile 存在，则不需要此步骤：

    cp Makefile.unix Makefile

编译：

    make

这将构建库

转到 utils 目录 将正确的 Makefile.\<os\> 复制到 Makefile 如果 Makefile 存在则不需要此步骤：

    cp Makefile.unix Makefile

编译（不要使用 make -j4！！！）：

    make

这将创建一些实用程序

编译完成后，创建以下文件夹：include/：

    mkdir /PATH_TO/ecat7/include

在此文件夹中复制所有 \*.h 文件：

    cp *.h /PATH_TO/ecat7/include

检查文件libecat.a是否位于lib/中。如果没有将其复制到那里：

    mkdir lib
    cp libecat.a lib/

<a id="lmf3"></a>
## LMF3

（免责声明：LMF代码和构建指令“按原样”提供，我们不保证其正确性或用于任何目的的有用性，并且不正式支持LMF。）

进入source目录：

    /PATH_TO/lmf_3_0

配置LMF

> ./配置

确保您的环境中有ROOT。如果还不是这种情况，请运行 *source /PATH/TO/ROOT/bin/thisroot.sh* （根据本地ROOT安装更改“根目录路径”）。然后编辑 *makefile* 以通知您机器上的现代编译器该代码是古董：

    obj/%.o : src/%.c
            gcc $(CFLAGS) -std=c99 -c -o $@ $<

    obj/outputRootMgr.o : src/outputRootMgr.cc
            gcc $(CFLAGS) $(ROOTCFLAGS) -std=c++98 -c -o $@ $<

    obj/%.o : src/%.cc
            gcc $(CFLAGS) -std=c++98 -c -o $@ $<

（并且要小心，重要的是每个 *gcc* 前面的空格是 TAB；如果您使用普通空格，那么它将不起作用！）

编译（不要使用 make -j4！！！）：

    make clean
    make

如果不存在，编译后创建以下文件夹：includes：

    mkdir /PATH_TO/lmf_3_0/includes

在此文件夹中复制所有 \*.h 文件（如果它们尚不存在）：

    cp *.h /PATH_TO/lmf_3_0/includes

检查文件libLMF.a是否在lib/中，如果没有则将其复制到那里

<a id="集群工具安装"></a>
## 集群工具安装

<a id="工作分配者"></a>
### 工作分配者

转到/PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter：

    cd /PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter

确保设置了ROOT和Geant4环境变量：

    source /PATH_TO/root_v6.XX/bin/thisroot.sh
    source /PATH_TO/geant4.11-install/bin/geant4.sh

编译：

    make

将gjs可执行文件复制到正确的位置：

    cp /PATH_TO/gate_v9.4.2/cluster_tools/jobsplitter/gjs /PATH_TO/gate_v9.4.2-install/bin

<a id="文件合并"></a>
### 文件合并

转到 /PATH_TO/gate_v9.4.2/cluster_tools/filemerger 确保设置了ROOT和Geant4环境变量：

    source /PATH_TO/root_v6.XX/bin/thisroot.sh
    source /PATH_TO/geant4.11-install/bin/geant4.sh

编译：

    make

将gjs可执行文件复制到正确的位置：

    cp /PATH_TO/gate_v9.4.2/cluster_tools/filemerger/gjm /PATH_TO/gate_v9.4.2-install/bin

<!-- Source: validating_installation.rst -->

<a id="验证安装-2"></a>
# 验证安装

<div class="contents" 深度="15" local="">

目录

</div>

<a id="基准测试"></a>
## 基准测试

**警告：仅针对使用 Geant 10.3 发行版编译的 Gate 提供基准测试**

为了确保要开发的修订版 Gate 软件模块的定期更新并确保更快的公开发布，我们在 Gate V8.0 中包含了一个新的基准测试系统。它提供 3 个专门针对放射治疗应用的基准测试和 4 个专门针对成像应用的基准测试。

<a id="放射治疗应用基准测试"></a>
### 放射治疗应用基准测试

所有这些测试都位于 benchmarks/benchRT 文件夹中。

它们均由一个水箱组成，通过该水箱发射伽马 (*gamma.mac*)、质子 (*proton.mac*) 和碳 (*carbon.mac*) 束。

它们的持续时间都不到 10 秒。

![Figure 1: BenchRT6](../figures/BenchRT6.png)

<a id="成像应用基准测试"></a>
### 成像应用基准测试

所有这些测试都位于 benchmarks/benchImaging 文件夹中。

**光学**测试使用光学光子作为source分布（*optical.mac*）模拟生物发光实验

![Figure 2: BenchImaging9](../figures/BenchImaging9.png)

**CT** 测试由 CTScanner 系统和使用直方图定义的 X 射线source 分布组成 (*ct.mac*)

![Figure 3: BenchImaging10](../figures/BenchImaging10.png)

**SPECT**测试由轨道运动的SPECTHead系统和140 keV伽马射线source分布组成（*spect.mac*）

![Figure 4: BenchImaging11](../figures/BenchImaging11.png)

**PET** 测试由 ECAT 系统以及人脑体素化模型和 source 18-F 分布 (*pet.mac*) 组成

![Figure 5: BenchImaging12](../figures/BenchImaging12.png)

它们的持续时间都不到 1 分钟。

<a id="如何运行测试"></a>
### 如何运行测试

所有基准测试都可以使用 3 种不同的方法运行：

1\) **自动**，每天晚上在仪表板中查看：<http://my.cdash.org/index.php?project=GATE>

2) **手动**，完成构建过程后执行*make test*

请小心，它需要事先对 CMake 配置进行一些调整

![Figure 6: RunBenchmarks](../figures/RunBenchmarks.png)

在 *make* 和 *make install* 之后，您只需键入 *make test* 即可自动运行所有测试

在 make test 过程结束时，您应该看到：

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

3\) **手动**，通过为每个测试运行相同的 shell 脚本在 /PATH_TO/benchmarks 文件夹中，键入：

    ./gate_run_test.sh <folder>  <testname>

例如：

    ./gate_run_test.sh benchRT gamma

该脚本将执行以下操作：

- 健全性检查
- 执行Gate，生成日志
- 获取参考结果（由CMake下载）
- 执行一些 diff 命令
- 返回结果（成功/失败）

该脚本需要数据和宏文件（分别位于 /data 和 /mac 文件夹中）+参数：*testname.txt*

- 包含要比较的文件列表
- 执行比较的工具：*diff*、*diff_stat*、*diff_dose* ...

如果一切顺利，您应该在每次测试结束时看到：

    -----------------------
    exit_status_final is:
    0
    -----------------------
    (Gate output in gate_simulation_log.txt)

<!-- Source: enabling_lut_davis_model.rst -->

<a id="启用lut戴维斯模型"></a>
# 启用LUT戴维斯模型

<div class="contents" 深度="15" local="">

目录

</div>

<a id="手动修改geant4"></a>
## 手动修改Geant4

（在 2017 年夏季 Geant4 发布之前必需）

为了使用 Davis LUT 模型，Geant4 必须被扩展。本文档提供了详细的分步编译说明。

1) 按照此处的编译说明进行操作：`geant4-label` 在运行 ccmake 之前停止，继续执行步骤 2。

2) 获取修改后的代码和查找表：分别在 Geant4 10.2 或 10.3 中替换的 5 个 [Geant4 类](https://github.com/OpenGATE/GateContrib/tree/master/misc/ModifiedG4Classes) 和作为 tar.gz 存档提供的 18 [LUTs](https://midas3.kitware.com/midas/download/item/321835/Davis_LUTs.tar.gz)

3) 替换本地Geant4目录中的头文件
    - Go to /PATH_TO_yourGEANT4Directory/source/materials/include  
      - Replace the "G4SurfaceProperty.hh" file with the provided file
      - Replace the "G4OpticalSurface.hh" file with the provided file

    - Go to /PATH_TO_yourGEANT4Directory/source/materials/src  
      - Replace the "G4OpticalSurface.cc" file with the provided file

    - Go to /PATH_TO_yourGEANT4Directory/source/processes/optical/include  
      - Replace the "G4OpBoundaryProcess.hh" file with the provided file

    - Go to /PATH_TO_yourGEANT4Directory/source/processes/optical/src  
      - Replace the "G4OpBoundaryProcess.cc" file with the provided file

4) 打开 /PATH_TO_yourGEANT4Directory/source/materials/include 中的“G4OpticalSurface.hh”
    - In line 270 set the path of the Davis_LUTs-folder that was downloaded in step 2
    - *G4String PathToLUT="/home/…/Davis_LUTs";*

5) 继续步骤 1 中的 ccmake 过程并按照记录完成。

6) 要启用GATE中的Geant4的修改：遵循编译指令：`gate-label`

7) 在 ccmake 进程中，将CMake选项GATE_USE_OPTICAL和GATE_USE_DAVIS设置为ON。 （运行提供的示例来验证 LUT Davis 模型的安装，并与提供的输出文件进行比较。）

<!-- Source: tutoriels.rst -->

<a id="教程"></a>
# 教程

这些教程由布莱根妇女医院临床核医学物理学家 Benjamin Auer 博士开发和管理（联系人：\<bauer@bwh.harvard.edu\>）。马萨诸塞大学陈医学院博士后研究员 Sophia Pells 博士和加州大学戴维斯分校副教授 Emilie Roncali 博士是本教程的副主编。

为 \[GATE\](<http://www.opengatecollaboration.org>) (SPECT/PET 成像和内部剂量测定) 和 \[CASToR\](<https://castor-project.org>) (SPECT 重建) 创建了多个教程，可在 GitHub 上获取。

GATE 和 CASToR 宏和分步指南可通过以下链接访问。我们还提供用于质量控制和现实临床研究的数字模型库。所描述和免费分发的数字模型可以合并到GATE中以模拟核医学采集。我们提供用于质量控制程序的 Defrise、Derenzo 和 Jaszczak 体模。此外，我们还提供模拟临床 \<sup\>177\</sup\>Lu-DOTATATE、脑灌注、多巴胺转运蛋白和胶质母细胞瘤放射性示踪剂分布的数字模型。

基于 4D 扩展心脏躯干数字拟人 (\[XCAT\](<https://otc.duke.edu/industry-investors/available-technologies/xcat/>)) 人体模型的开放式source mesh50_XCAT 模型可在\[此处\](<https://github.com/BenAuer2021/Mesh-based-Human-Phantom-for-Simulation/edit/main/README.md>)下载。我们提供模拟临床骨骼、甲状腺、大脑DaT和脑灌注放射性示踪剂分布的数字活动模型。此外，我们还提供了通过 ROOT 和 Python 进行 GATE 数据分析的教程以及示例代码。

教程涵盖以下方面， - 使用开放source模型和软件（GATE）构建和运行真实模拟。 - 使用开放source软件（ROOT和Python）分析模拟数据。 - 使用开放source软件（CASToR）重建模拟数据。 - 下载并使用模拟临床采集的基准示例。

教程链接，- 教程内容的演示 à <https://github.com/BenAuer2021/SNMMI_2023_Session>

- 数字模型库 à <https://github.com/BenAuer2021/Phantoms-For-Nuclear-Medicine-Imaging-Simulation>
- XCAT 模型的基于网格的真实版本 à <https://github.com/BenAuer2021/Mesh-based-Human-Phantom-for-Simulation>
- GATE Simulation SPECT 成像示例 à <https://github.com/BenAuer2021/Simulation-Of-Nuclear-Medicine-Imaging-Systems-Scintigraphy-SPECT>
- GATE Simulation 内部剂量测定示例 à <https://github.com/BenAuer2021/Simulation-Of-Nuclear-Medicine-Imaging-Systems-For-Internal-Dosimetry>
- GATE Simulation PET 成像示例 à <https://github.com/BenAuer2021/Simulation-And-Reconstruction-Of-Nuclear-Medicine-Imaging-Systems-PET>
- CASToR GATE SPECT Simulation à <https://github.com/BenAuer2021/Reconstruction-Of-Simulated-Nuclear-Medicine-Acquisition-Scintigraphy-SPECT> 的重构示例
- 分析工具和代码 GATE Simulation à <https://github.com/BenAuer2021/Tools-To-Analyze-Simulation-Output>

由奥尔·本杰明和佩尔斯·索菲亚提供。

<!-- Source: general_concept.rst -->

<a id="一般概念"></a>
# 一般概念

<!-- Source: getting_started.rst -->

<a id="入门-2"></a>
# 入门

<div class="contents" 深度="15" local="">

目录

</div>

本节概述了使用 Gate 执行 simulation 时必须执行的主要步骤。它以简单示例的形式呈现，鼓励用户在阅读本节时尝试一下。本用户指南的以下部分给出了不同步骤的更详细说明。 Gate 的使用不需要任何 C++ 编程，这要归功于扩展Geant4本机命令解释器的专用脚本机制。该接口允许用户仅使用命令脚本来运行 Gate 程序。第一部分的目标是简要描述用户界面，并通过完成 simulation 的不同步骤来理解 Gate 的基本原理。

<a id="simulation-成像应用架构"></a>
## Simulation 成像应用架构

在每个simulation中，用户必须：

1. 定义扫描仪几何形状

2. 定义幻影几何体

3. 设置物理过程

4. 初始化simulation：

        /gate/run/initialize

5. 设置探测器模型

6. 定义 source(s)

7. 指定数据输出格式

8. 开始收购

步骤 1) 到 4) 涉及simulation的初始化。初始化后，几何形状将无法再更改。

<a id="simulation-剂量测定和放射治疗应用架构"></a>
## Simulation 剂量测定和放射治疗应用架构

在每个simulation中，用户必须：

1. 定义梁几何形状

2. 定义幻影几何体

3. 指定输出（actor剂量图等概念...）

4. 设置物理过程

5. 初始化simulation：

        /gate/run/initialize

6. 定义 source(s)

7. 使用以下命令行启动simulation：

        /gate/application/setTotalNumberOfPrimaries [particle_number]
        /gate/application/start

<a id="用户界面-宏语言"></a>
## 用户界面：宏语言

Gate，就像GEANT4一样，是一个用户界面基于脚本的程序。要执行操作，用户必须在交互模式下输入命令，或者构建包含有序命令集合的宏文件。

每个命令执行特定的功能，并且可能需要一个或多个参数。门命令按照其代表的功能按照树结构进行组织。例如，所有几何控制命令都以*geometry* 开头，并且它们都可以在树结构的*geometry* 分支下找到。

Gate 运行时，出现 **Idle\>** 提示符。在此阶段，命令解释器处于活动状态； i.e。所有输入的门命令都将被在线解释和处理。 Gate 中的所有功能都可以使用命令行访问。系统的几何形状、放射性source(s)的描述、考虑的物理相互作用等，可以使用命令行进行参数化，由命令解释器将其转换为 Gate 内核。通过这种方式，simulation一次一步地被定义，并且可以在线看到simulation的实际几何结构和定义。如果效果不符合预期，用户可以通过重新在线输入适当的命令来决定重新调整所需的参数。尽管当用户试验软件或不确定如何构建几何图形时逐步输入命令可能很有用，但仍然需要存储导致成功simulation的命令集。

宏是ASCII文件（带有“.mac”扩展名），其中每一行都包含一个命令或注释。命令是 GEANT4 或 Gate 脚本命令；注释以字符“#”开头。可以从 Gate 中的命令解释器内部执行宏，或者将其作为命令行参数传递给 Gate，或者从另一个宏调用它。一个宏或一组宏必须包括以正确顺序描述simulation的不同组件的所有命令。通常这些组件是可视化、volumes（几何）的定义、系统、数字化仪、物理、初始化、source、输出和启动。这些步骤将在下一节中描述。单个simulation可以分成多个宏，例如一个用于几何，一个用于物理，等等。通常，有一个主宏调用更具体的宏。拆分宏允许用户在几个其他模拟中重复使用这些宏中的一个或多个，和/或组织一组所有命令。完整宏的示例可以在上面引用的网站上找到。要从 Linux 提示符执行宏（本例中为mymacro.mac），只需键入：

    Gate mymacro.mac

要从 Gate 环境内部执行宏，请在“Idle\>”提示符后键入：

    Idle>/control/execute mymacro.mac

最后，要从另一个宏内部执行宏，只需在主宏中写入：

    /control/execute mymacro.mac

在以下部分中，详细介绍了使用 Gate 对成像应用执行 simulation 的主要步骤。要尝试此示例，用户可以运行 Gate 并逐行执行所有建议的命令。

<a id="步骤-1-定义扫描仪几何形状"></a>
## 步骤 1：定义扫描仪几何形状

![Figure 1: chap2-f1](../figures/chap2-f1.jpg)

*世界volume.*

用户需要根据volumes定义simulation的几何形状。所有volumes按照树形结构链接在一起，其中每个分支代表一个volume。每个volume都有形状、尺寸、位置和材料成分的特征。分配给新volume的默认材料是空气。可用材料列表在GateMaterials.db文件中定义。 （参见`materials-label`）。需要使用以下命令指定材料数据库的位置：

    /gate/geometry/setMaterialDatabase MyMaterialDatabase.db

树的基础由世界volume（`chap2-f1`）代表，它设定了simulation的实验框架。与几何构造相关的所有门命令在`defining_a_geometry-label`中详细描述。世界volume是一个以原点为中心的盒子。它可以是任何尺寸，并且必须足够大以包含整个simulation几何形状。任何粒子在逃离世界volume时都会停止追踪。此处给出的示例模拟了一个可装入 40 x 40 x 40 cm3 盒子的系统。因此，世界volume可以定义如下：

    # W O R L D
    /gate/world/geometry/setXLength 40. cm
    /gate/world/geometry/setYLength 40. cm
    /gate/world/geometry/setZLength 40. cm

世界包含一个或多个子volumes，称为子volumes：

    /gate/world/daughters/name vol_name

世界第一女儿vol_name这个名字有着特定的含义和名字。它指定要模拟的扫描仪的类型。 `defining_a_system-label` 给出了每种类型扫描仪（也称为系统）的详细信息。在当前示例中，系统是CylindricalPET系统。该系统假设扫描仪基于块的圆柱形配置（`chap2-f2`），每个块包含一组晶体：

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

*圆柱形扫描仪*

这七个命令行描述了扫描仪的全局几何结构。扫描仪的形状是一个充满水的圆柱体，外半径为100毫米，内半径为86毫米。圆柱体的长度为18毫米。最后一个命令行将可视化设置为线框。

创建几何体时您可能会看到以下消息：

    G4PhysicalVolumeModel::Validate() called.
    Volume of the same name and copy number ("world_phys", copy 0) still exists and is being used.
    WARNING: This does not necessarily guarantee it's the same
    volume you originally specified in /vis/scene/add/.

此消息是正常的，您可以放心地忽略它。

用户可以随时列出所有可能的命令。例如，列出可视化命令的命令行是：

    Idle> ls /gate/cylindricalPET/vis/

我们假设扫描仪由 30 个块 (box1) 组成，每个块包含 8 个 8 LSO 晶体 (box2)。

以下命令行描述了此扫描仪（请参阅`defining_a_geometry-label`以查找这些命令的详细说明）。首先，每个块的几何形状需要定义为系统的子系统（这里是圆柱形PET系统）：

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

*扫描仪的第一级*

一旦创建了块（`chap2-f3`），晶体就可以被定义为块（`chap2-f4`）的子体

脚本中的缩放命令行允许用户缩放几何体，并且 panTo 命令将查看器窗口水平平移 60 毫米，垂直方向平移 40 毫米（默认为世界原点 (0,0,0)）。

为了获得完整的晶体矩阵，需要在 Y 和 Z 方向上重复volume box2 (`chap2-f5`)。为了获得完整的环形检测器，原始块重复 30 次 (`chap2-f6`)：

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

*水晶，街区的女儿*

![Figure 5: chap2-f5](../figures/chap2-f5.jpg)

*晶体基质*

这个简单的PET扫描仪的几何形状现已确定。下一步是将这个几何体连接到系统，以便存储代表探测器（敏感探测器或物理volume）的volumes内的粒子相互作用（称为命中）的数据。 Gate 仅存储连接到敏感探测器的volumes的点击。有关非敏感 volumes 中发生的交互的命中将丢失。 volume 必须属于某个系统才能连接到敏感探测器。如果volume未连接到系统，则无法在输出文件中对volume中发生的命中进行评分，因为该volume无法连接到敏感检测器。系统和敏感探测器的概念分别在`defining_a_system-label`和`attaching_the_sensitive_detectors-label`中更详细地讨论。

以下命令用于将 volumes 连接到系统：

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

*完整的 30 个块探测器环*

名称 rsector 和 module 是专用名称，对应于CylindricalPET系统的第一级和第二级（参见`defining_a_system-label`）。

为了将命中（参见`digitizer_and_readout_parameters-label`）保存在与晶体相对应的volumes中，在本例中，适当的命令是：

    # D E F I N E   A   S E N S I T I V E   D E T E C T O R
    /gate/box2/attachCrystalSD

Sinse Gate9.3 可以在没有系统定义的情况下连接敏感探测器：

    # D E F I N E   A   S E N S I T I V E   D E T E C T O R   W I T H O U T   A   S Y S T E M   D E F I N E D
    /gate/box2/attachCrystalSDnoSystem

在宏文件的这一层，用户可以实现探测器移动。 Gate 最显着的功能之一是对与时间相关的现象的管理，例如探测器移动和source衰减，从而对采集过程进行连贯的描述。为简单起见，本教程中描述的simulation没有考虑探测器或体模的运动。 `defining_a_geometry-label`详细描述了volumes的运动。

<a id="第二步-定义幻影几何体"></a>
## 第二步：定义幻影几何体

要扫描的volume是根据与构建扫描仪相同的原理构建的。幻影的外部外壳是*世界*的女儿。以下命令行描述了半径为 10 毫米、长度为 30 毫米的圆柱体。圆柱体充满水并显示为灰色。该对象代表体模的衰减介质：

    # P H A N T O M
    /gate/world/daughters/name my_phantom
    /gate/world/daughters/insert cylinder
    /gate/my_phantom/setMaterial Water
    /gate/my_phantom/vis/setColor grey
    /gate/my_phantom/geometry/setRmax   10. mm
    /gate/my_phantom/geometry/setHeight 30. mm

![Figure 7: chap2-f7](../figures/chap2-f7.jpg)

*圆柱形模型*

为了检索有关体模内康普顿和瑞利相互作用的信息，使用以下命令行将敏感探测器 (*phantomSD*) 与 volume 关联：

    # P H A N T O M   D E F I N E D   A S   S E N S I T I V E
    /gate/my_phantom/attachPhantomSD

现在将为命中集合中的每个命中记录两种类型的信息：

- 在附加到 *phantomSD* 的所有物理 volumes 中生成的散射相互作用的数量。
- 附加到最后一次交互发生的 *phantomSD* 的物理 volume 的名称。

这些概念将在`attaching_the_sensitive_detectors-label`中进一步讨论。

<a id="第三步-设置物理过程"></a>
## 第三步：设置物理过程

一旦描述了volumes和相应的敏感探测器，就必须指定simulation中感兴趣的相互作用过程。 Gate 使用 GEANT4 模型进行物理过程。用户必须为每个粒子在这些过程中进行选择。然后，用户可以通过设置生产阈值、切割、电磁选项来自定义simulation...

一些典型的物理列表可在目录 *examples/PhysicsLists* 中找到：

- egammaStandardPhys.mac（光子、e-和e+的物理列表，采用标准流程和推荐的Geant4“选项3”）
- egammaLowEPhys.mac（低能量过程的光子、e-和e+物理列表）
- egammaStandardPhysWithSplitting.mac（具有选择性轫致辐射分裂的替代方案egammaStandardPhys.mac）
- hadrontherapyStandardPhys.mac（采用标准流程的强子治疗物理列表和推荐的Geant4“选项3”）
- hadrontherapyLowEPhys.mac（低能量过程强子治疗的物理列表）

Gate 中可用的交互过程、剪切和选项的详细信息在`setting_up_the physics-label`中描述。

<a id="第四步-初始化"></a>
## 第四步：初始化

当前面描述的 3 个步骤完成后，对应于GEANT4的预初始化模式，simulation应使用以下命令进行初始化：

    # I N I T I A L I Z E
    /gate/run/initialize

这个初始化实际上触发了横截面表的计算。此步骤之后，物理列表无法再修改，并且新的volumes无法插入到几何中。

<a id="第五步-设置数字化仪"></a>
## 第五步：设置数字化仪

Gate 的基本输出是一个“命中”集合，其中存储了每次命中的位置、时间和能量等数据。因此，粒子的历史记录是通过沿其轨道生成的所有“命中”来记录的。 *数字化仪*的目标是从*命中*构建物理可观测值，并对读出方案和触发逻辑进行建模。多个功能分组在 Gate *digitizer* 对象下，该对象由可以插入线性信号处理序列的不同模块组成。作为示例，以下命令行插入一个*加法器*来对每个基本volume（在我们的示例中定义为 box2 的单晶）生成的命中求和：

    /gate/digitizer/Singles/insert adder

另一个模块可以描述simulation的读出方案。除了当一个晶体由一个光电探测器读出时之外，读出分段可以与探测器的基本几何结构不同。读出几何结构是一种人工几何结构，通常与一组敏感探测器相关联。在此示例中，该组是 box1：

    /gate/digitizer/Singles/insert readout
    /gate/digitizer/Singles/readout/setDepth 1

在此示例中，读出模块将块内所有晶体中沉积的能量相加，并确定沉积能量最高的晶体的位置（“赢者通吃”）。 setDepth 命令指定在哪个几何级别（称为“深度”）执行读出功能。在当前示例中：

- 基准面 (CylindricalPET) = 深度 0
- 系统的 1srt 子系统 (box1) = 深度 1
- 系统的下一个子系统 (box2) = 深度 2
- 等等 ....

为了考虑探测器的能量分辨率并仅在预定义的能量窗口内收集单个信号，可以使用其他模块：

    # E N E R G Y   B L U R R I N G
    /gate/digitizer/Singles/insert blurring
    /gate/digitizer/Singles/blurring/setResolution 0.19
    /gate/digitizer/Singles/blurring/setEnergyOfReference 511. keV 
    # E N E R G Y   W I N D O W
    /gate/digitizer/Singles/insert thresholder
    /gate/digitizer/Singles/thresholder/setThreshold 350. keV
    /gate/digitizer/Singles/insert upholder
    /gate/digitizer/Singles/upholder/setUphold 650. keV 

此处，考虑 551 KeV 处的能量分辨率为 19%。

此外，能量窗口设置为350 keV至600 keV。

对于PET模拟，重合分类器也在*数字化仪*级别实现：

    # C O I N C I D E N C E   S O R T E R
    /gate/digitizer/Coincidences/setWindow 10. ns

Gate 中提供了其他*数字化仪*模块，并在`digitizer_and_readout_parameters-label`中进行了描述。

<a id="第六步-设置source"></a>
## 第六步：设置source

在 Gate 中，source 由 volume 表示，其中发射粒子（正电子、伽玛、离子、质子……）。用户可以定义source的几何形状及其特征，例如发射方向、能量分布和活动。不稳定的sources（放射性离子）的寿命通常从GEANT4数据库中获得，但也可以由用户设置。

体素化模型或患者数据集也可用于定义source，以模拟真实的采集。有关定义 sources 的所有函数的完整说明，请参阅`voxelized_source_and_phantom-label`。

在当前示例中，source 是 1 MBq 行source。线source被定义为半径为0.5毫米、长度为50毫米的圆柱体。 source 生成“背对背”发射的 511 keV 伽玛粒子对（对于更真实的source模型，还可以考虑正电子的范围和两个伽玛的非共线性）：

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

<a id="第七步-定义数据输出"></a>
## 第七步：定义数据输出

默认情况下，Gate 使用的所有系统的数据输出格式为 ASCII 和 ROOT，如以下命令行中所述：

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

根据此脚本，将创建几个ASCII文件（.dat扩展名）和一个ROOT文件（test.root）。 `data_output-label` 解释了如何读取结果文件。

对于某些扫描仪配置，事件可能以正弦图格式或列表模式格式 (LMF) 存储。正弦图输出模块根据用户设置的参数（径向箱数和角位置）将来自圆柱形扫描仪系统的重合事件存储在一组二维正弦图中。为每对晶体环创建一个二维正弦图。正弦图以原始格式或 ecat7 格式存储。列表模式格式是由 Crystal Clear Collaboration（LGPL 许可证）开发的格式。 Gate 中已集成一个库来读取、写入和分析LMF 格式。 `data_output-label` 中给出了所有可用输出的完整描述。

<a id="第八步-开始收购"></a>
## 第八步：开始收购

在下一步也是最后一步中，定义了收购。采集的开始和结束的定义与现实生活中的实验相同。此外，Gate 还需要一个时间片参数，该参数定义了假设模拟系统处于静态的时间段。在每个时间片的开始，几何形状根据请求的运动进行更新。在每个时间片期间，几何形状保持静态，并且粒子传输和数据采集的simulation继续进行。每个切片对应于Geant4运行。

如果simulation中涉及的sources不具有放射性或者未定义活动，则用户可以确定事件总数。在这种情况下，粒子数量根据每个切片时间的函数在切片之间划分：

    /gate/application/setTotalNumberOfPrimaries [N]

用户还可以修复每个切片相同数量的事件。在这种情况下，每个事件按时间片与总 simulation 时间之间的比率进行加权：

    /gate/application/setNumberOfPrimariesPerRun [N]

为每次运行设置不同数量的初选也很有用。这可以使用包含初选数量的文件并使用以下命令来完成：

    /gate/application/readNumberOfPrimariesInAFile [path/to/filename]

[使用示例](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/Radiotherapy/example11) 可以在GateContrib中找到

<a id="常规时间片方法"></a>
### 常规时间片方法

这是成像应用的标准门方法（PET、SPECT和CT）。用户必须使用命令 setTimeStart 和 setTimeStop 定义采集的开始和结束。每个切片具有相同的持续时间。用户必须定义​​切片持续时间（setTimeSlice）：

    /gate/application/setTimeSlice     1.  s
    /gate/application/setTimeStart     0.  s
    /gate/application/setTimeStop      1.  s

生成器种子的选择也极其重要。有 3 种方法可以做出选择：

- “默认”选项。在这种情况下，采用默认的CLHEP内部种子。这个种子总是一样的。
- “自动”选项。在这种情况下，每次运行GATE时都会自动生成一个新种子。

为了随机生成种子，使用自 1970 年 1 月 1 日以来的毫秒时间和GATE实例的进程ID（i.e.正在运行的GATE进程的系统ID）。因此，每次运行 GATE 时，都会使用一个新种子。

- “手动”选项。在这种情况下，用户可以手动设置种子。种子是一个无符号整数值，建议包含在区间\[0,900000000\]中。

与具有 3 个不同选项的种子选择相关的命令如下：

    /gate/random/setEngineSeed default
    /gate/random/setEngineSeed auto
    /gate/random/setEngineSeed 123456789

还可以通过使用以下命令选择包含种子的文件来直接控制引擎的初始化：

    /gate/random/resetEngineFrom fileName

    # S T A R T  the A C Q U I S I T I O N
    /gate/application/startDAQ

因此，simulation 的投影或游程的数量由下式定义：

$`N run = \frac {setTimeStop-setTimeStart} {setTimeSlice}`$

![Figure 8: chap2-f8](../figures/chap2-f8.jpg)

*Simulation已开始*

在当前示例中，没有运动，采集时间等于 1 秒，投影数量等于 1。

如果您想在simulation时间超过持续时间时退出Gate程序，则程序的最后一行必须是**exit**。

作为蒙特卡罗工具，GATE 需要一个随机生成器。 CLHEP 库提供了各种库。目前，GATE、Ranlux64、James Random、MixMaxRng（Geant4中的默认随机引擎）和 Mersenne Twister 提供四种不同的随机引擎。 GATE 中的默认随机引擎是 James Random，但可以使用以下命令轻松更改：

    /gate/random/setEngineName aName    (where aName can be: Ranlux64, JamesRandom, MixMaxRng, or MersenneTwister)

**NB** 一些用户在使用 Ranlux64 生成器时报告了 PET 数据中的伪影。这些用户表示，使用 Mersenne Twister 生成器生成的数据中不存在这些伪影。

<a id="具有可变时间的切片"></a>
### 具有可变时间的切片

在这种方法中，每个切片都有特定的持续时间。用户必须定义​​每个切片的时间。第一种方法是使用时间片文件：

    /gate/application/readTimeSlicesIn [File Name]

第二种方法是使用以下命令添加每个切片：

    /gate/application/addSlice [value] [unit]

用户必须使用命令 setTimeStart 定义采集的开始。采集结束是通过对每个时间片求和来计算的。 simulation 由以下命令开始：

    /gate/application/start

或者：

    /gate/application/startDAQ

<a id="冗长"></a>
## 冗长

可以选择随机引擎的详细程度。它包括根据所使用的发电机类型打印随机引擎状态。与详细程度相关的命令是：

    /gate/random/verbose 1

允许使用 0 到 2 之间的值，较高的值将被解释为 2。值 0 表示根本不打印，值 1 表示在采集开始时打印一次，值 2 表示在每次运行开始时打印一次。

![Figure 9: Simtree](../figures/Simtree.jpg)

*GATEsimulation架构*

<!-- Source: defining_a_geometry.rst -->

<a id="定义几何图形"></a>
# 定义几何图形

<div class="contents" 深度="15" local="">

目录

</div>

几何形状的定义是设计simulation的关键步骤，因为通过几何形状定义来描述成像设备和要扫描的物体。然后通过几何体的组件跟踪粒子。本节介绍如何定义几何体的不同组成部分。

<a id="世界"></a>
## 世界

<a id="定义"></a>
### 定义

*world* 是启动宏时已在 GATE 中定义的唯一volume。所有volumes都被定义为*世界*的女儿或孙女。 *世界* volume 是GATE volume 的典型示例，并且具有预定义的属性。 *世界* volume 是一个以原点为中心的盒子。对于任何粒子，当它逃离*世界*volume时，跟踪就会停止。 *世界*volume可以是任何大小，并且必须足够大以包含simulation中涉及的所有volumes。

<a id="使用"></a>
### 使用

第一个可以创建的volume必须是*世界*volume的女儿。任何volume必须包含在*世界*volume中。几何体是根据*世界*volume构建的。

<a id="说明及修改"></a>
### 说明及修改

*世界*volume具有默认参数：形状、尺寸、材质、可见性属性和子级数量。可以使用以下GATE命令编辑这些参数：

    /gate/world/describe

该命令的输出显示在`World-updated`中。与*世界*volume相关的参数可以修改以适应特定的simulation配置。只有*世界*volume（一个盒子）的形状无法更改。例如，可以使用以下命令将 X 长度从 50 cm 更改为 2 m：

    /gate/world/geometry/setXLength 2. m

![Figure 1: World-updated](../figures/World-updated.jpg)

*与世界相关的默认参数的描述*

修改 *world* volume 属性所需的其他命令将在下一节中给出。

<a id="创建volume"></a>
## 创建volume

<a id="通用性-树的创建"></a>
### 通用性 - 树的创建

当使用 GATE 创建volume 时，它会自动出现在 GATE 树中。所有适用于新volume的命令都可以从此GATE树中获得。例如，如果创建的volume的名称是*Volume_Name*，则所有适用于该volume的命令都以：

    /gate/Volume_Name/

该树包含以下命令：

- setMaterial：将材质分配给volume
- AttachCrystalSD：将晶体SensitiveDetector附加到volume
- AttachPhantomSD：将模型-SensitiveDetector附加到volume
- 启用：启用volume
- 禁用：禁用volume
- 描述：描述volume

该树包括与volume*Volume_Name*的不同属性相关的子树。可用的子树是：

- 女儿：在volume中插入一个新的“女儿”
- 几何形状：控制volume的几何形状
- vis：控制volume的显示属性
- 中继器：将新的“中继器”应用于volume
- 移动：“移动”volume
- 放置：控制volume的放置

每个子树中可用的命令将在`building_a_volume-label`、`repeating_a_volume-label`、`placing_a_volume-label`、`moving_a_volume-label`中描述。

<a id="单位"></a>
### 单位

GATE 中预定义了不同的单位（参见`units_tab`），并应使用相应的缩写来引用。在GATE环境中，GATE中可用的单位列表可以使用以下命令进行编辑：

    /units/list

<a id="轴"></a>
### 轴

*世界*中的任何位置都是相对于三轴系统定义的：X、Y 和 Z。可以使用以下命令在显示窗口中看到这三个轴：

    /vis/scene/add/axes

![Figure 2: axis_figure](../figures/axis_figure.jpg)

*GATE中定义的三轴系统。红、绿、蓝轴分别是 X、Y 和 Z 轴*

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

GATE 中可用的单位列表和相应的缩写

<a id="建立volume"></a>
### 建立volume

任何新的volume必须被创建为另一个volume（i.e.、*世界*volume或之前创建的另一个volume）的子代。

创建新的 volume 时必须遵守三项规则：

- 位于另一个内部的 volume 必须是其女儿
- 女儿必须完全融入母亲的怀抱
- Volumes 不得重叠

构建几何结构时的错误会产生错误的粒子传输，从而产生误导性的结果！

**创建新的volume**

要创建新的volume，第一步是使用以下命令为其命名和母亲：

    /gate/mother_Volume_Name/daughters/name Volume_Name

此命令准备创建一个名为 *Volume_Name* 的新volume，它是 *mother_Volume_Name.* 的女儿。

有些名称不应使用，因为它们在门中具有精确的含义。这些名称是当前在 GATE 中定义的 GATE 系统（参见 `defining_a_system-label`）的名称：*scanner*、*PETscanner*、*cylindricalPET*、*SPECTHead*、*ecat*、*CPET*、*OPET* 和 *OpticalSystem*。

仅当为新volume分配形状时，新volume的创建才完成。树：

    /gate/Volume_Name/

然后生成，并且树和子树中的所有命令都可用于新的volume。

提供不同的volume形状，即：**盒子、球体、圆柱体、圆锥体、六边形、普通或挤压梯形、楔形、椭圆管、棋盘形和TetMeshBox.**

列出可用形状的命令行是：

    /gate/world/daughters/info

将形状分配给volume的命令行是：

    /gate/mother_Volume_Name/daughters/insert Volume_shape

其中*Volume_shape*是新volume的形状。

*Volume_shape* 必须是可用名称之一：

**box** 表示盒子 - **sphere** 表示球体 - **cylindrical** 表示圆柱体 - **ellipsoid** 表示椭球体 - **cone** 表示圆锥体 - **eltub** 表示带椭圆底座的管 - **hexagone** 表示六边形 - **polycone** 表示多边形 - **trap** 表示一般梯形 - **trpd** 表示挤压梯形 - **wedge** 表示楔形 - **棋盘格化**对于包含四面体网格的盒子，细分为 volume 和 **TetMeshBox**。

命令行将形状分配给已命名的最后一个volume。

以下命令列出了 volume 的子代：

    /gate/Volume_Name/daughters/list

- 例子：

      /gate/world/daughters/name Phantom
      /gate/world/daughters/insert box

具有盒子形状的新volume *幻影* 被插入到 *世界* volume 中。

**定义尺寸**

使用形状创建 volume 后，其尺寸是与该形状关联的默认尺寸。可以使用子树 /geometry/ 修改这些默认尺寸

子树中可用的命令取决于形状。 `shape_tab` 中列出了每种形状的不同命令

这些命令可以在目录中找到：

    /gate/Volume_Name/geometry   (Some volumes visualisation are available here: http://gphysics.net/geant4/geant4-gdml-format.html )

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

不同形状的子树几何命令

对于名为 *Phantom* 的框 volume，X、Y 和 Z 尺寸可以通过以下方式定义：

    /gate/Phantom/geometry/setXLength 20. cm
    /gate/Phantom/geometry/setYLength 10. cm
    /gate/Phantom/geometry/setZLength 5. cm

*Phantom* volume 沿 X、Y 和 Z 轴的尺寸分别为 20 厘米、10 厘米和 5 厘米。

**定义材料**

材料必须与每个volume相关联。分配给新volume的默认材质是真空。可用材料列表在GateMaterials.db文件中定义。 （参见`materials-label`）。

以下命令使用名为 *Material* 的材质填充 volume *Volume_Name*：

    /gate/Volume_Name/setMaterial Material

- 例子：

      /gate/Phantom/setMaterial Water

*幻影* volume 充满了水。

**定义颜色或外观**

为了使几何图形易于可视化，可以使用子树 /vis/ 设置一些显示选项

该子树中可用的命令有：setColor、setVisible、setDaughtersInvisible、setLineStyle、setLineWidth、forceSolid 和forceWireframe（参见`geometry_tab`）

| 命令 | 行动 | 争论 |
|----|----|----|
| 设置颜色 | 选择当前volume的颜色 | 白色、灰色、黑色、红色、绿色、蓝色、青色、品红色和黄色 |
| 设置可见 | 显示或隐藏当前volume |  |
| 设置DaughtersInvisible | 显示或隐藏当前的volume女儿 |  |
| 设置线条样式 | 设置当前volume线型 | 虚线、点线和连续线 |
| 设置线宽 | 设置当前volume线宽 |  |
| 力固体 | 强制实心显示当前volume |  |
| 力线框 | 强制显示当前volume的线框 |  |

GATE子树几何体的命令列表

这些命令可以在树 /gate/Volume_Name/vis 中找到。

- 例子：

      /gate/Phantom/vis/setColor blue
      /gate/Phantom/vis/forceWireframe

*Phantom* volume 将显示为蓝色且透明。

**启用或禁用 volume**

volume 无法被销毁。唯一可能的操作是禁用它：这会使 volume 从显示窗口中消失，但不会从几何图形中消失。

只有 *world* volume 无法禁用。

要禁用 volume *Volume_Name*，命令为：

    /gate/Volume_Name/disable

volume *Volume_Name* 可以使用以下命令再次启用：

    /gate/Volume_Name/enable

- 例子：

      /gate/Phantom/disable

*Phantom* volume 被禁用。

**描述 volume**

与 volume *Volume_name* 相关的参数可以使用以下方式列出：

    /gate/Volume_Name/describe

- 例子：

      /gate/Phantom/describe

列出了与 *Phantom* volume 相关的参数。

<a id="示例"></a>
#### 示例

<a id="如何制作nai晶体"></a>
##### 如何制作NaI晶体

命名为 volume 的晶体被创建为 volume 的子代，其形状定义为盒子：

    /gate/mother_Volume_Name/daughters/name     crystal 
    /gate/mother_Volume_Name/daughters/insert   box 

volume晶体的X、Y和Z尺寸分别设置为1厘米、40厘米和54厘米：

    /gate/crystal/geometry/setXLength           1. cm 
    /gate/crystal/geometry/setYLength           40. cm
    /gate/crystal/geometry/setZLength           54. cm

新的volume晶体充满了NaI：

    /gate/crystal/setMaterial                   NaI

新的volume晶体呈黄色：

    /gate/crystal/vis/setColor                  yellow

下一个命令列出与晶体volume相关的参数：

    /gate/crystal/describe

晶体volume被禁用：

    /gate/crystal/disable

<a id="如何构建-trpd-volume"></a>
##### 如何构建“trpd”volume

描述复杂几何形状的另一种方法是使用所谓的“布尔”volume，以便使用单个volume而不是使用母子对来描述一件作品。这可以使描述更容易、更综合。下面的示例描述了如何使用 trpd 形状来定义 `trapeze_name` 中所示的形状，该形状基于由梯形“减去”方框组成的“布尔”volume：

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

*基于布尔实体的挤压梯形的侧视图。蓝色和红色虚线的轮廓分别代表梯形和盒子的轮廓*

新的volume称为*trapeze_name*，它是*Volume_Name*volume的子代，用5+6个参数描述。前 5 个参数与梯形相关，而后 6 个参数描述使用盒子形状的挤压volume。

<a id="如何建立-楔子-volume"></a>
##### 如何建立“楔子”volume

Gate 提供了类**GateTrapCreator**来创建梯形volumes并将其插入到几何图形中。要创建梯形，用户需要指定十一个参数（除了名称和材质之外），这并不容易使用。

为了模拟“倾斜”晶体，一个名为 **GateWedgeCreator**（派生自 **G4Trap**）的新类构建了直角楔形。如`wedge2`所示，楔形仅由三个易于理解的参数定义：

1. XLength：是 X 方向上楔块的长度。
2. NarrowerXLength：是 X 方向上楔块短边的长度。
3. YLength：是Y方向的长度。
4. ZLength：是Z方向的长度。

![Figure 4: wedge2](../figures/wedge2.jpg)

*插入楔子后，其方向如图所示*

例如，以下宏行插入楔形晶体作为模块的子模块：

    /gate/module/daughters/name                wedge0 
    /gate/module/daughters/insert              wedge 
    /gate/wedge0/geometry/setXLength           10 mm 
    /gate/wedge0/geometry/setNarrowerXLength   8.921 mm 
    /gate/wedge0/geometry/setYLength           2.1620 mm 
    /gate/wedge0/geometry/setZLength           2.1620 mm 
    /gate/wedge0/setMaterial                   LSO 
    /gate/wedge0/vis/setColor                  yellow

<a id="如何构建-镶嵌-volume"></a>
##### 如何构建“镶嵌”volume

在GATE中，您可以从STL文件创建细分的volume。 STL 是一种常见的文件格式，它使用三角形面来定义三维对象的表面。这允许模拟从CAD软件导入的复杂几何形状。 STL 文件中描述的曲面用于使用 Geant4 G4TessellatedSolid 类在 GATE 中创建 volume。值得注意的是，只有一种材质与镶嵌的 volume 相关联。您可以使用ASCII或二进制STL文件。

/!\\ STL 文件导入到GATE 中，单位定义为 mm。

以下是从 GATE 宏中的 STL 文件创建细分的 volume 的示例：

    /gate/world/daughters/name                                        kidneyLeft
    /gate/world/daughters/insert                                      tessellated
    /gate/kidneyLeft/placement/setTranslation                         -265.3625 -121.5875 -842.16 mm
    /gate/kidneyLeft/geometry/setPathToSTLFile                        data/Label89.stl
    /gate/kidneyLeft/setMaterial                                      Kidney

Label89.stl 是包含三角形面的STL 文件。

声明其他细分的volumes（包括子代），可以创建复杂的几何形状（例如肾脏）以进行精确的剂量测定：

![Figure 5: kidneys_STL](../figures/kidneys_STL.png)

用于生成该图的完整代码可以在[misc/geometry_STL/kidneys](https://github.com/OpenGATE/GateContrib/tree/master/misc/geometry_STL/kidneys)下的GateContribGitHub存储库中找到。

<a id="如何构建-tetmeshbox-volume"></a>
##### 如何构建“TetMeshBox”volume

**TetMeshBox** volume 是一个包含四面体网格的框 volume。四面体网格可以从“.ele/.node”文件对加载，该文件对可以由 [TetGen](http://www.tetgen.org)（一个开放式source四面体网格生成器）生成。请参阅[TetGen手册](http://wias-berlin.de/software/tetgen/1.5/doc/manual/manual006.html)以获取“.ele”和“.node”文件结构的全面说明。 TetMeshBox 的用法示例如下：

    /gate/world/daughters/name                    meshPhantom
    /gate/world/daughters/insert                  TetMeshBox
    /gate/meshPhantom/setMaterial                 Air
    /gate/meshPhantom/reader/setPathToELEFile     data/BodyHasHeart.ele
    /gate/meshPhantom/reader/setUnitOfLength      1.0 mm
    /gate/meshPhantom/setPathToAttributeMap       data/RegionAttributeTable.dat

此处，GATE 将隐式假设存在两个文件，即“data/BodyHasHeart.node”和“data/BodyHasHeart.ele”。这些文件中定义的数值根据“setUnitOfLength”命令进行解释。 GATE 假设“.ele”输入文件为每个四面体定义了一个区域属性——一个整数属性，它在逻辑上对形成网格子结构的四面体进行分组。用户必须提供“属性图”，它定义四面体网格内每个区域的材质和颜色。属性映射是一个 txt 文件，如下所示：

    # [first region,    last region]    material    visible   r       g       b      alpha
    # ------------------------------------------------------------------------------------
    1                   1               Heart       true      1.00    0.0     0.0    1.0
    2                   3               Adipose     true      1.00    0.89    0.77   1.0

前两列引用“.ele”文件中定义的区域属性。

边界框的大小将适应四面体网格的范围，并且边界框的材料可以通过“setMaterial”设置。这里是 TetMeshBox volume 的直观示例：

![Figure 6: tet_mesh_box](../figures/tet_mesh_box.png)

*tet_mesh_box.png*

用于生成该图的完整代码可以在 Github 上的GateContrib存储库中的[misc/TetrahedralMeshGeometry](https://github.com/OpenGATE/GateContrib/tree/master/misc/TetrahedralMeshGeometry)下找到。

<a id="重复volume"></a>
## 重复volume

要创建 X 个相同的volumes，无需创建 X 个不同的volumes。仅需创建并重复一个volume。有四种不同的方式来重复volume：线性中继器、环形中继器、立方阵列中继器和象限中继器。

要列出为 volume *Name_Volume* 定义的中继器，请使用：

    /gate/Name_Volume/repeaters/info

<a id="线性中继器"></a>
### 线性中继器

线性中继器适合沿一个方向（X、Y或Z轴）重复volume。要使用线性中继器，首先使用以下方法选择此类中继器：

    /gate/Name_Volume/repeaters/insert linear

然后定义 volume *Name_Volume* 必须重复的次数 N：

    /gate/Name_Volume/linear/setRepeatNumber N

最后，使用以下命令定义重复的步骤和方向：

    /gate/Name_Volume/linear/setRepeatVector 0. 0. dZ. mm

沿 Z 方向定义 dZ mm 的步长。

“autoCenter”命令允许用户设置重复volumes的位置：

    /gate/Name_Volume/linear/autoCenter true or false

“true”选项将重复的volumes组以已重复的初始volume的位置为中心。

“false”选项将第一个副本以已重复的初始volume的位置为中心。其他副本是通过偏移量创建的。默认选项为 true。

![Figure 7: avant_linear](../figures/avant_linear.jpg)

*线性直放站应用图解*

![Figure 8: apres_linear](../figures/apres_linear.jpg)

*线性直放站应用图解*

- 例子：

      /gate/hole/repeaters/insert          linear
      /gate/hole/linear/setRepeatNumber    12
      /gate/hole/linear/setRepeatVector    0. 4. 0. cm

*孔*volume沿 Y 轴每 4 厘米重复 12 次。该线性中继器的应用如`avant_linear`所示。

<a id="环形中继器"></a>
### 环形中继器

环形中继器可以沿着环形重复volume。在 PET 中构建一个探测器环很有用。

要选择响铃中继器，请使用：

    /gate/Name_Volume/repeaters/insert ring

要定义 volume *Name_Volume* 必须重复的 *N* 次数，请使用：

    /gate/Name_Volume/ring/setRepeatNumber N

最后，必须通过使用以下命令指定两个点来定义重复 volume *Name_Volume* 所围绕的轴：

    /gate/Name_Volume/ring/setPoint1 0. 1. 0. mm
    /gate/Name_Volume/ring/setPoint2 0. 0. 0. mm

默认旋转轴为 Z 轴。请注意，默认铃声重复是逆时针方向的。

这三个命令足以沿 360° 的环重复 volume。但是，可以使用以下一个或多个命令进一步自定义重复操作。要设置第一个副本的旋转角度，请使用：

    /gate/Name_Volume/ring/setFirstAngle x deg

默认角度为 0 度。

要设置第一个副本和最后一个副本之间的旋转角度差，请使用：

    /gate/Name_Volume/ring/setAngularSpan x deg

默认角度为 360 度。

AngularSpan、FirstAngle和RepeatNumber允许定义两个相邻副本（AngularPitch）之间的旋转角度差。

$`\frac{AngularSpan-FirstAngle}{RepeatNumber-1} = AngularPitch`$

要设置周期性结构中的对象数量，即周期性，请使用：

    /gate/Name_Volume/ring/setModuloNumber M

当启用volume自动旋转选项时，volume本身会旋转，使其轴保持与环相切（参见`autorotenable`）。如果禁用此选项，所有重复的volumes将保持相同的方向（参见`autorotdisable`）。启用或禁用自动旋转选项的命令是：

    /gate/Name_Volume/ring/enableAutoRotation
    /gate/Name_Volume/ring/disableAutoRotation

volume也可以沿着Z周期性地移动。序列中的每个元素根据其在序列*内部*的位置进行移位，定义为下面的“j”。在由 $`M_{ModuloNumber}`$ 元素组成的序列中，移位值定义为 $`Zshift_{i} \quad \equiv \quad Zshift_{j}`$，其中：

- i 是在全环中的位置
- j =(i % $`M_{ModuloNumber}`$)+1 是序列中的位置，从 1 开始。

要设置班次和该班次的值，请使用：

    /gate/Name_Volume/ring/setModuloNumber 1
    /gate/Name_Volume/ring/setZShift1 Z mm

最多可以定义 8 个移位和不同的移位值（setZShift1 到 setZShift8）。

备注：此几何描述符合文档“列表模式格式实现：扫描仪几何描述版本 4.1 M.Krieguer 等”，并在 LMF 输出中完整描述，特别是在 ASCII 头文件条目中：

z 平移扇区 j mod $`M_{ModuloNumber}`$ : Zshift_j 单位

这里 j（j 从 0 开始）代表 $`n^{th.}`$ 对象被移动到每个 $`M_{ModuloNumber}`$ 对象。下面命令行中引入的每个移位值对应于 .cch 文件中的新行。

LMF 版本 22.10.03 支持圆柱对称的几何形状。例如，LMF 输出不支持从 0 度开始并以 90 度（四分之一环）结束的中继器。

![Figure 9: autorotenable](../figures/autorotenable.jpg)

*自动旋转选项的应用说明*

![Figure 10: autorotdisable](../figures/autorotdisable.jpg)

*禁用自动旋转选项时环形中继器的应用说明*

- 示例1：

      /gate/hole/repeaters/insert          ring
      /gate/hole/ring/setRepeatNumber      10
      /gate/hole/ring/setPoint1            0. 1. 0. mm
      /gate/hole/ring/setPoint2            0. 0. 0. mm

*孔*volume围绕 Y 轴重复 10 次。该环形中继器的应用如`avant_ring`所示。

![Figure 11: avant_ring](../figures/avant_ring.jpg)

*环形中继器应用图解*

![Figure 12: apres_ring](../figures/apres_ring.jpg)

*环形中继器应用图解*

- 示例2：

      /gate/rsector/repeaters/insert       ring
      /gate/rsector/ring/setRepeatNumber   20
      /gate/rsector/ring/setModuloNumber   2
      /gate/rsector/ring/setZShift1        -3500 mum
      /gate/rsector/ring/setZShift2        +3500 mum
      /gate/rsector/ring/enableAutoRotation

*rsector* volume 沿环重复 20 次。序列长度为 2，第一个和第二个 volume 分别移位 -3500 µ m 和 3500 µ m。 *rsector* volume 本身还可以包含多个volumes，每个volumes 都是重复的，如`3ringscaps` 所示。

<a id="立方阵列中继器"></a>
### 立方阵列中继器

立方阵列重复器适合沿一个、两个或三个轴重复volume。构建用于 SPECT 模拟的准直器非常有用。

要选择立方阵列中继器，请使用：

    /gate/Name_Volume/repeaters/insert cubicArray

要定义 volume *Name_Volume* 必须分别沿 X、Y 和 Z 轴重复的 *Nx、Ny 和 Nz* 次数，请使用：

    /gate/hole/cubicArray/setRepeatNumberX Nx
    /gate/hole/cubicArray/setRepeatNumberY Ny
    /gate/hole/cubicArray/setRepeatNumberZ Nz

![Figure 13: 3ringscaps](../figures/3ringscaps.jpg)

*带移位的环形中继器示例。 3 个晶体​​矩阵的阵列已重复 20 次，模数 N=2 移位*

要分别定义沿 X、Y 和 Z 轴的重复步骤 *X mm*、*Y mm* 和 *Z mm*，请使用：

    /gate/hole/cubicArray/setRepeatVector X Y Z mm

自动居中选项可用于立方阵列中继器。如果 volume 最初位于位置 P，并且 autoCenter 为 true（默认），则应用中继器后的 volumes 集合将以 P 为中心。如果 autoCenter 为 false，则组的第一个副本以 P 为中心。

- 例子：

      /gate/hole/repeaters/insert               cubicArray
      /gate/hole/cubicArray/setRepeatNumberX    1
      /gate/hole/cubicArray/setRepeatNumberY    5
      /gate/hole/cubicArray/setRepeatNumberZ    2
      /gate/hole/cubicArray/setRepeatVector     0. 5. 15. cm

*孔*volume沿 Y 轴每 5 厘米重复 5 次，沿 Z 轴每 15 厘米重复两次。该立方阵列中继器的应用如图`avant_cubic`所示。

![Figure 14: avant_cubic](../figures/avant_cubic.jpg)

*立方阵列中继器应用图解*

![Figure 15: apres_cubic](../figures/apres_cubic.jpg)

*立方阵列中继器应用图解（后）*

<a id="象限中继器"></a>
### 象限中继器

象限重复器适合以类似于 Derenzo 分辨率模型的三角形图案重复 volume。

要选择象限中继器，请使用：

    /gate/Name_Volume/repeaters/insert quadrant

要定义重复行数，请使用：

    /gate/hole/quadrant/setLineNumber X

要定义象限的方向（线重复的方向），请使用：

    /gate/hole/quadrant/setOrientation N deg

要定义相邻副本之间的距离，请使用：

    /gate/hole/quadrant/setCopySpacing xx cm

要定义中继器的最大范围（即副本与原始 volume 之间的最大距离），请使用：

    /gate/hole/quadrant/setMaxRange xx cm

此命令可用于删除位于模型之外的角落副本

- 例子：

      /gate/hole/repeaters/insert           quadrant
      /gate/hole/quadrant/setLineNumber     5
      /gate/hole/quadrant/setOrientation    90 deg
      /gate/hole/quadrant/setCopySpacing    6 cm
      /gate/hole/quadrant/setMaxRange       30 cm

*孔*volume以类似三角形的图案重复。该象限中继器的应用如`avant_linear`所示。

![Figure 16: avant_quadrant](../figures/avant_quadrant.jpg)

*立方阵列中继器应用图解*

![Figure 17: apres_quadrant](../figures/apres_quadrant.jpg)

*立方阵列中继器应用图解（后）*

备注：适用于 *Name_Volume* volume 的中继器可以使用以下方式列出：

    /gate/Name_Volume/repeaters/list

<a id="球体中继器"></a>
### 球体中继器

球体中继器可以沿着球环重复volume。为具有球形龙门架的 PET 扫描仪构建探测器环非常有用（e.g. SIEMENS Ecat Accel、Hi-Rez，...）

要选择球体中继器，请使用：

    /gate/Name_Volume/repeaters/insert sphere

然后，可以使用以下命令设置球体的半径 R：

    /gate/Name_Volume /sphere/setRadius X cm

要定义 volume *Name_Volume* 必须分别在横轴平面和轴向平面中重复的 N1 和 N2 次数，请使用：

    /gate/Name_Volume/sphere/setRepeatNumberWithTheta N1
    /gate/Name_Volume/sphere/setRepeatNumberWithPhi N2

要设置两个相邻副本在横轴方向上的旋转角度差，请使用：

    /gate/Name_Volume/sphere/setThetaAngle x deg

要设置轴向方向上两个相邻副本之间的旋转角度差，请使用：

    /gate/Name_Volume/sphere/setPhiAngle y deg

![Figure 18: sphere_lazaro_0](../figures/sphere_lazaro_0.jpg)

*球体中继器应用图解*

volume *Name_Volume* 的复制品将被放置，使其轴保持与环相切。

示例`sphere_lazaro_0`：

    /gate/block/repeaters/insert                   sphere
    /gate/block/sphere/setRadius                   25. cm
    /gate/block/sphere/setRepeatNumberWithTheta    10
    /gate/block/sphere/setRepeatNumberWithPhi      3
    /gate/block/setThetaAngle                      36 deg
    /gate/block/setThetaAngle                      20 deg

块volume沿着横轴平面重复10次，两个相邻块之间的旋转角度为36度，并且沿着轴向方向重复3次，两个相邻块之间的旋转角度为20度。此处定义的球体半径为 25 厘米。

<a id="通用中继器"></a>
### 通用中继器

还可以根据变换列表（旋转和平移）重复volume。通用中继器会忽略时间列。

以下宏将转换读取到简单的文本文件中：

    /gate/myvolume/repeaters/insert                       genericRepeater
    /gate/myvolume/genericRepeater/setPlacementsFilename  data/myvolume.placements
    /gate/myvolume/genericRepeater/useRelativeTranslation 1

文本文件“myvolume.placements”的组成如下：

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

- 带有 \# 的行将被忽略
- 第一个单词必须是时间，后跟单位
- 接下来的单词必须是“旋转”，然后是“平移”，后跟单位（此处为度和毫米）
- 旋转用 4 列描述，第一列表示角度，其他三列表示旋转轴
- 翻译用 X Y Z 描述。
- 使用“useRelativeTranslation 1”（默认）允许根据初始volume翻译来组合转换。如果设置为 0，则变换按原样设置（在母体volume的坐标系中）。

参见示例`gatert-label`

<a id="放置-volume"></a>
## 放置 volume

几何中volume的位置是使用子树定义的：

    /placement/

可以使用三种放置类型：平移、旋转和对齐。

<a id="翻译"></a>
### 翻译

要将 *Name_Volume* volume 沿 X 方向平移 x 厘米，命令为：

    /gate/Name_Volume/placement/setTranslation x. 0. 0. cm

该位置始终相对于母亲volume的中心给出。

要设置平移向量的 Phi 角（在 XY 平面中），请使用：

    /gate/Name_Volume/placement/setPhiOfTranslation N deg

要设置平移向量的 Theta 角（相对于 Z 轴），请使用：

    /gate/Name_Volume/placement/setThetaOfTranslation N deg

要设置平移向量的大小，请使用：

    /gate/Name_Volume/placement/setMagOfTranslation xx cm

- 例子：

      /gate/Phantom/placement/setTranslation           1. 0. 0. cm
      /gate/Phantom/placement/setMagOfTranslation      10. cm

*幻影* volume 放置在距母亲volume（此处为*世界*volume）中心 10 厘米、0 厘米和 0 厘米处。 `avant_place` 中说明了此翻译位置的应用。

![Figure 19: avant_place](../figures/avant_place.jpg)

*翻译位置说明*

![Figure 20: place_transl](../figures/place_transl.jpg)

*翻译位置说明*

<a id="旋转"></a>
### 旋转

要将 *Name_Volume* volume 绕 *X* 轴旋转 *N* 度，命令为：

    /gate/Name_Volume/placement/setRotationAxis    X 0 0
    /gate/Name_Volume/placement/setRotationAngle   N deg
    /gate/Name_Volume/placement/setAxis            0 1 0

默认旋转轴为 Z 轴。

- 例子：

      /gate/Phantom/placement/setRotationAxis        0 1 0 
      /gate/Phantom/placement/setRotationAngle       90 deg

*Phantom* volume 绕 Y 轴旋转 90 度。 `Avant_rot`中说明了这种旋转放置的应用。

![Figure 21: Avant_rot](../figures/Avant_rot.jpg)

*旋转放置图示*

![Figure 22: apres_rot](../figures/place_rot.jpg)

*旋转放置图示*

<a id="结盟"></a>
### 结盟

使用对齐命令，具有对称轴（圆柱、椭圆、圆锥和六边形）的volume可以平行于轴系的三个轴之一对齐。

要沿 X 轴对齐 *Name_Volume* volume，请使用：

    /gate/Name_Volume/placement/alignToX

然后将 *Name_Volume* volume 的旋转参数设置为绕 Y 轴 +90 度。

要沿 Y 轴对齐 *Name_Volume* volume，请使用：

    /gate/Name_Volume/placement/alignToY

然后将 *Name_Volume* volume 的旋转参数设置为绕 X 轴 -90 度。

要沿 Z 轴（默认旋转轴）对齐 *Name_Volume* volume，请使用：

    /gate/Name_Volume/placement/alignToZ

然后将 *Name_Volume* volume 的旋转参数设置为 0 度。

<a id="特殊示例-wedge-volume-和-opet-扫描仪"></a>
### 特殊示例：Wedge volume 和 OPET 扫描仪

楔形始终按`wedge2`所示创建，即倾斜平面朝向正 X 方向。例如，如果需要将其定向为不同的方向，则可以旋转它：

    /gate/wedge0/placement/setRotationAxis 0 1 0
    /gate/wedge0/placement/setRotationAngle 180 deg

楔形在 Y 和 Z 方向上的中心很简单

$`\frac{setYLength}{2}, \frac{setZLength}{2}`$

分别。对于 X 方向，中心的位置使得

$`2 \Delta = \frac{setXLength + setNarrowerXLength}{2}`$

其中 Delta 是楔形穿过 Y 方向中部的长度，如`wedge2d`中所示。

![Figure 23: wedge2d](../figures/wedge2d.jpg)

*楔形中心*

楔形晶体用于构建OPET扫描仪，其中扫描仪环的几何形状近似于真正的圆环。

通过了解机架半径 R 和最长晶体的长度，可以排列一系列具有不同长度的 8 个晶体，如`opetblock`所示。

![Figure 24: opetblock](../figures/opetblock.jpg)

*近似真实圆形几何形状的块*

首先需要手工制作第一排晶体。这是通过首先创建一个足够大以包含一排楔形晶体的模块来完成的：

    /gate/rsector/daughters/name        module
    /gate/rsector/daughters/insert      box
    /gate/module/geometry/setXLength    10 mm
    /gate/module/geometry/setYLength    17.765 mm
    /gate/module/geometry/setZLength    2.162 mm
    /gate/module/setMaterial            Air

![Figure 25: OPET2](../figures/OPET2.jpg)

*OPET扫描仪*

然后，包含第一个楔形晶体的盒子位于模块内部：

    /gate/module/daughters/name                  crystal0
    /gate/module/daughters/insert                box
    /gate/crystal0/geometry/setXLength           10 mm
    /gate/crystal0/geometry/setYLength           2.1620 mm
    /gate/crystal0/geometry/setZLength           2.1620 mm
    /gate/crystal0/placement/setTranslation      0. -7.8015 0. mm
    /gate/crystal0/setMaterial                   Air
    /gate/crystal0/vis/setColor                  black
    /gate/crystal0/vis/setVisible                false

最后，将实际的水晶放入盒子内：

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

有必要将每个晶体放置在单独的“层”中。

对模块内的每个晶体重复最后两个步骤。然后模块沿 Z 轴重复，块围绕扫描仪中心重复 6 次。

`OPET2` 显示最终的OPET 扫描仪。

<a id="移动volume"></a>
## 移动volume

GEANT几何架构要求几何在simulation期间保持静态。然而，与要建模的大多数几何变化（*e.g.* 体模或探测器或生物动力学的运动）相比，单个事件的典型持续时间（*e.g.* ps 用于粒子传输，μs 用于闪烁，或 ms 用于电子设备响应）非常短。因此，几何元素在每个时间步长期间被认为是静止的。在每个时间步之间，子volumes的子集的位置和方向可以改变以模仿诸如旋转或平移之类的运动。这些位移由它们的速度参数化。因此，volume位移的幅度是根据时间步长乘以位移速度得出的。

考虑到几何体组件的速度，用户有责任将时间步持续时间设置得足够短，以便产生平滑的变化。

volume可以在simulation期间使用五种运动类型来移动：旋转、平移、绕轨道运行、摆动和偏心旋转，如下所述。

<a id="翻译-2"></a>
### 翻译

要在 simulation 期间翻译 *Name_Volume* volume，命令为：

    /gate/Name_Volume/moves/insert translation
    /gate/Name_Volume/translation/setSpeed x 0 0 cm/s

其中 x 是平移速度，平移沿 X 轴执行。例如，这些命令可用于模拟扫描期间的工作台运动。

- 例子：

      /gate/Table/moves/insert           translation
      /gate/Table/translation/setSpeed   0 0 1 cm/s

*表* volume 沿 Z 轴以每秒 1 厘米的速度平移。

<a id="旋转-2"></a>
### 旋转

要在 simulation 期间以每秒 N 度的速度绕轴旋转 *Name_Volume* volume，命令为：

    /gate/Name_Volume/moves/insert rotation
    /gate/Name_Volume/rotation/setSpeed N deg/s
    /gate/Name_Volume/rotation/setAxis 0 y 0

- 例子：

      /gate/Phantom/moves/insert         rotation
      /gate/Phantom/rotation/setSpeed    1 deg/s
      /gate/Phantom/rotation/setAxis     0 1 0

*Phantom* volume 绕 Y 轴以每秒 1 度的速度旋转。

<a id="轨道运行"></a>
### 轨道运行

在simulation期间可以使用轨道运动使volume围绕任何轴旋转。需要此运动来模拟SPECT中的摄像头旋转。要以每秒 N 度的速度绕 X 轴旋转 *Name_Volume* volume，命令为：

    /gate/SPECThead/moves/insert orbiting
    /gate/SPECThead/orbiting/setSpeed N. deg/s
    /gate/SPECThead/orbiting/setPoint1 0 0 0 cm
    /gate/SPECThead/orbiting/setPoint2 1 0 0 cm

最后两个命令定义旋转轴。

可以使用以下命令启用或禁用volume自动旋转选项：

    /gate/Name_Volume/orbiting/enableAutoRotation
    /gate/Name_Volume/orbiting/disableAutoRotation

例子：

    /gate/camera_head/moves/insert            orbiting
    /gate/camera_head/orbiting/setSpeed       1. deg/s
    /gate/camera_head/orbiting/setPoint1      0 0 0 cm
    /gate/camera_head/orbiting/setPoint2      0 0 1 cm

*camera_head* volume在simulation期间绕Z轴以每秒1度的速度旋转。

<a id="摇晃"></a>
### 摇晃

摆动运动可以实现到volume的振荡平移运动。

需要这种运动来模仿某些 PET 扫描仪的行为，这些扫描仪会摆动以增加采集过程中数据的空间采样。

建模的运动由 $`dM(t) = A . sin (2.PI.f.t + phi)`$ 定义，其中 dM(t) 是时间 t 时的平移向量，A 是最大位移向量，f 是运动频率，phi 是 t=0 时的相位，t 是时间。

要设置该方程的参数，请使用：

    /gate/Name_Volume/moves/insert osc-trans

要设置振荡平移的幅度矢量：

    /gate/Name_Volume/osc-trans/setAmplitude x. 0. 0. cm

要设置振荡平移的频率：

    /gate/Name_Volume/osc-trans/setFrequency N Hz

要设置振荡平移的周期：

    /gate/Name_Volume/osc-trans/setPeriod N s

要将振荡平移的相位设置为 t=0：

    /gate/Name_Volume/osc-trans/setPhase N deg

- 例子：

      /gate/crystal/moves/insert               osc-trans
      /gate/crystal/osc-trans/setAmplitude     10. 0. 0. cm
      /gate/crystal/osc-trans/setFrequency     50 Hz
      /gate/crystal/osc-trans/setPeriod        1 s
      /gate/crystal/osc-trans/setPhase         90 deg

在此示例中，建模的运动由 $`dM(t) = 10 . sin (100.PI.t + 90)`$ 定义

<a id="偏心旋转"></a>
### 偏心旋转

偏心旋转运动使得volume能够进行偏心旋转运动。这是轨道运动的一个特例。要将对象设置在偏心位置 (X-Y-Z) 并绕 OZ 实验室框架轴旋转，请使用：

    /gate/Name_Volume/moves/insert eccent-rot

要设置 X-Y-Z 方向的平移：

    /gate/Name_Volume/eccent-rot/setShiftXYZ x y z cm

设置轨道角速度：

    /gate/Name_Volume/eccent-rot/setSpeed N deg/s

备注：此特定移动与 LMF 定义密切相关，因为移动参数（所有 3 个方向上的移动和角速度）在 .cch 标头中传播。

- 例子：

      /gate/crystal/moves/insert                 eccent-rot
      /gate/crystal/eccent-rot/setShiftXYZ       5. 0. 0. cm
      /gate/crystal/eccent-rot/setSpeed          10 deg/s

*晶体* volume 放置在距其母体volume 中心 10 厘米、0 厘米和 0 厘米处，并在simulation 期间绕 Z 轴以每秒 10 度的速度旋转。

<a id="通用动作"></a>
### 通用动作

由于以下宏，volume 可以在给定时间值移动：

    /gate/myvolume/moves/insert                       genericMove
    /gate/myvolume/genericMove/setPlacementsFilename  data/myvolume.placements

与 `generic_repeater-label` 的想法相同，放置文件包含变换（旋转、平移）以及应用此变换的时间值：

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

*WARNING*。此处给出的时间值不一定对应于simulation的*run*。实际运行是用时间片定义的（例如参见`eighth_step_starting_an_acquisition-label`）。在每次新的运行中，GATE都会查看时间安排列表并选择与运行开始时间相对应的列表。这会导致某些放置无法应用（如果一次运行在放置时间之前开始，而下一次运行在下一个放置时间之后开始）。如果运行时间晚于列表中的最后一个放置时间，则应用最后一个放置。

参见示例`gatert-label`

<a id="通用中继器移动"></a>
### 通用中继器移动

您可以将通用中继器和通用移动结合起来，以允许根据时间进行不同的重复配置。例如，这对于描述单叶的多叶准直器非常有用，该多叶准直器在不同位置重复，并且根据每个光束移动：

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

需要“NumberOfPlacements”来指示每个动作执行了多少次不同的重复。

<a id="更新几何图形"></a>
## 更新几何图形

需要更新几何图形以考虑几何图形的任何变化。它还会刷新显示窗口。可以使用以下命令更新几何图形：

    /gate/geometry/rebuild

<!-- Source: materials.rst -->

<a id="材料"></a>
# 材料

<div class="contents" 深度="15" local="">

目录

</div>

<a id="gate材料数据库"></a>
## Gate材料数据库

定义 Gate 中使用的材料属性的主要方法是通过材料数据库。该文件包含 Gate 从 Geant4 数据集中分配核属性所需的所有信息，并且用户可以轻松修改。 OpenGate 协作在此文件中提供了相当广泛的材料列表，作为 Gate 的一部分。本章详细介绍如何修改此数据库。

正如上一段提到的，存在另一种材料定义方法。如前几章所述，Gate 脚本是从 Geant4 C++ 数据类开发的，以便简化和标准化 Geant4 的输入。因此，可以使用Geant4工具直接用 C++ 编写和编译材料定义。以这种方式指定材料超出了本文档的范围。对于那些有兴趣直接访问 Geant4 材料的人，请参阅 *Geant4 用户指南：针对应用程序开发人员* 和 *Geant4 用户指南：针对工具包开发人员* 了解更多详细信息。

材料数据库包含两个称为元素和材料的Geant4结构，用于定义原子、分子和化合物的物理属性。与Geant4相比，Gate 不使用同位素丰度。这一遗漏对门应用影响不大，因为同位素丰度在中低能量光子和带电粒子相互作用中并不重要。事实上，这种区别仅对于与中子或高能（\>5 MeV）光子或带电粒子相互作用的富集或贫化材料才重要。

可以使用多个材料数据库。如果材料在多个数据库中定义，Gate 会将材料保留在最后调用的数据库中（带有警告消息）。调用数据库：

    /gate/geometry/setMaterialDatabase MyMaterialDatabase.db

<a id="元素"></a>
### 元素

元素是门模拟中使用的所有材料的构建块。 Gate 中的元素定义与元素周期表中相同。 Gate 存储元素名称、符号、原子序数和摩尔质量。如上所述，未引用或使用同位素丰度。提供的文件 *GateMaterials.db* 包含最常用的元素及其在自然界中发现的摩尔质量。

一些元素，特别是那些具有用于中子吸收的大截面同位素的元素，具有同位素丰度，因此摩尔质量根据其source而变化。表现出这种行为的元素之一是硼。实际上，这种行为对于 Gate 应用程序并不重要。

<a id="材料-2"></a>
### 材料

在 Gate 中，材料被定义为元素的组合，并且是 Gate 用于在 simulation 期间发生的所有粒子相互作用的重要参数。这些元素组合需要定义四个附加参数。这些是材料的名称、密度、组成元素及其各自的丰度。

材料内元素的组成可以用两种不同的方式定义。如果材料是化合物，则其元素的相对量由化合物化学式中的原子数指定。例如，甲烷 [CH](){4} 将被定义为具有 1 个碳原子和 4 个氢原子。如果将材料更好地描述为混合物，例如 304 不锈钢，则元素的相对组合以质量分数给出。对于 304 不锈钢，各种质量分数为 0.695 铁、0.190 铬、0.095 镍和 0.020 锰。请注意，元素的质量分数之和必须全部为 1。

不同sources之间的材料密度通常差异很大，必须根据具体应用仔细选择。还必须定义密度单位。这些通常以 g/cm3 为单位，但在极端情况下可以以更方便的单位给出。例如，真空的密度可以以 mg/cm3 为单位表示。

<a id="修改gate材料数据库"></a>
## 修改Gate材料数据库

<a id="新元素"></a>
### 新元素

定义新元素是一个简单而直接的过程。只需使用您选择的文本编辑器打开 *GateMaterials.db* 文件即可。文件顶部是名为 **\[Elements\]** 的标头，文件中间的某个位置是另一个名为 **\[Materials\]** 的标头。应用程序所需的所有元素定义必须包含在这两个标头之间。输入元素的格式由元素名称、符号、原子序数和摩尔质量给出。下面是一个例子：

    Element Example GateMaterials.db:

    [Elements]
    Hydrogen:   S= H   ; Z=  1. ; A=   1.01  g/mole  
    Helium:     S= He  ; Z=  2. ; A=   4.003 g/mole
    Lithium:    S= Li  ; Z=  3. ; A=   6.941 g/mole
    Beryllium:  S= Be  ; Z=  4. ; A=   9.012 g/mole
    Boron:      S= B   ; Z=  5. ; A=  10.811 g/mole
    Carbon:     S= C   ; Z=  6. ; A=  12.01  g/mole

在此示例中，首先给出元素的名称，后跟冒号。接下来，元素的标准符号由 S=符号名称后跟分号给出。原子序数和摩尔质量遵循*Z=原子序数*（带分号）和*A=摩尔质量单位*（摩尔质量及其单位）给出的符号名称。

<a id="新材料"></a>
### 新材料

材料的定义方式与元素类似，但包含一些附加参数来说明其密度和成分。定义密度很简单，并且对于所有材料都以相同的方式执行。然而，材料成分根据其形式需要不同的定义。这些组成形式是纯物质、化合物和元素混合物。

要在材料数据库中添加或修改材料，应使用文本编辑器打开 *GateMaterials.db* 文件。新条目应插入名为 *Materials* 的标题下方。应用程序所需的所有材料定义必须包含在第二个标题下方。材质定义需要多行。第一行指定它们的名称、密度、成分数量以及描述材料状态（固体、液体或气体）的可选参数。第二行及后续行指定了构成该材料的各个成分及其相对丰度。

Gate使用的材料的组成形式有纯物质、化合物、元素混合物和材料混合物。 Gate 对每种情况的定义略有不同，下面将分别处理每种情况。在每种情况下，材料定义中使用的元素都必须事先定义为元素。

<a id="元素作为材料"></a>
#### 元素作为材料

由纯元素制成的物质是最容易定义的材料。在第一行中，输入材料的名称（材料的名称可以与元素的名称相同）、密度、成分数量（在本例中为一个）以及可选的状态（固体、液体或气体）。 The default state is gaseous.在第二行输入组成它的元素以及该元素的原子数（在元素作为材料的情况下，该数字为 1）。例如：

    Elements as materials example GateMaterials.db:

    [Materials]
    Vacuum: d=0.000001 mg/cm3 ; n=1 
           +el: name=Hydrogen ; n=1
    Aluminium: d=1.350 g/cm3 ; n=1 ; state=solid
           +el: name=auto ; n=1
    Uranium: d=18.90 g/cm3 ; n=1 ; state=solid
           +el: name=auto ; n=1

在第一行，密度（带单位）由 *d=材料密度单位* 定义，并用分号与由 *n=元素数量* 定义的材料成分数量分隔。如果使用可选的材料形式参数，则也用分号分隔。可用的形式有气体、液体和固体。在第二行，各个元素及其丰度由 *+el 定义： name=元素名称*； *n=原子数*。如果元素名称与材质相同，则可以通过*+el:name=auto*命令定义元素名称。

<a id="化合物作为材料"></a>
#### 化合物作为材料

化合物是根据其组成元素及其化学式来定义的。第一行与纯物质的第一行相同，只是组成元素的数量现在大于一个。在第二行及后续行中，各个元素及其丰度由 *+el 定义：name=元素名称*;\*n=原子数\*。

例如：

    Compounds as materials example GateMaterials.db:

    [Materials]
    NaI: d=3.67 g/cm3; n=2;  state=solid
           +el: name=Sodium ; n=1
           +el: name=Iodine ; n=1

    PWO: d=8.28 g/cm3; n=3 ; state=Solid
           +el: name=Lead; n=1
           +el: name=Tungsten; n=1
           +el: name=Oxygen; n=4

<a id="混合物作为材料"></a>
#### 混合物作为材料

元素混合物通过指示组成混合物的元素的质量分数来定义。该定义的第一行与化合物定义的第一行相同。在第二行及后续行中，各个元素及其质量分数由 *+el 定义：name=元素名称*;\*f=质量分数\*。

对于材料混合物，质量分数之和应为 1。例如：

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

<a id="材料混合物作为材料"></a>
#### 材料混合物作为材料

材料的另一种定义方式是其他材料和元素的混合物。举个例子：

    Mixtures of mixtures as materials example GateMaterials.db:

    [Materials]
    Aerogel:  d=0.200 g/cm3 ; n=3
            +mat: name=SiO2     ; f=0.625
            +mat: name=Water    ; f=0.374
            +el:  name=Carbon   ; f=0.001

在此示例中，材料气凝胶被定义为由两种材料（二氧化硅和水）以及一种元素（碳）组成。当与气凝胶的密度相关时，给出二氧化硅、水和碳的质量分数以指定材料的原子密度。当指定材料而不是元素时，必须使用 *+mat: name=identifier*。

<a id="电离势"></a>
## 电离势

电离势是将电子移至原子或分子所需的能量。默认情况下，电离势是根据布拉格加和性规则计算的。可以定义门中定义的每种材料的电离势。例如：

    /gate/geometry/setIonisationPotential Water 75 eV

<!-- Source: setting_up_the_physics.rst -->

<a id="设置物理"></a>
# 设置物理

<div class="contents" 深度="15" local="">

目录

</div>

<a id="新的物理列表机制"></a>
## 新的物理列表机制

**WARNING：与 Gate V7.0 相比的巨大变化**

到目前为止，物理列表根据包含添加物理进程的命令列表的宏文件设置在GATE中。从GATE版本7.0开始，我们强烈建议切换到“物理列表生成器”机制。物理列表构建器由Geant4社区提供。要使用构建器，请使用“addPhyslicsList”命令，如下所示：

    /gate/physics/addPhysicsList QGSP_BERT_EMV

构建者的名称是电磁物理列表的以下名称之一：

- 恩标准
- emstandard_opt1
- emstandard_opt2
- emstandard_opt3
- 埃姆利弗莫尔
- emlivermore_polar
- 埃梅内洛普

对于强子物理列表构建者：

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

请参阅[Geant4物理参考手册](http://geant4-userdoc.web.cern.ch/geant4-userdoc/UsersGuides/PhysicsListGuide/html/index.html)中的更多详细信息。可以在[此处](http://geant4.in2p3.fr/IMG/pdf_PhysicsLists.pdf)找到另一个（简短的、旧的）指南。

生产削减特殊削减仍然可以使用，如下所示：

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

<a id="物理列表选择"></a>
## 物理列表选择

进程具有三种可能的状态：“可用”、“启用”和“初始化”。在simulation、GATE中使用初始化的进程。默认情况下，所有进程仅“可用”。要初始化要使用的进程，您必须在可用进程列表中选择它们，并使用 *addProcess*/\*removeProcess\* 命令将它们放入“已启用”进程列表中。然后，如果有必要，您必须定义模型、数据集或能量范围。当调用命令 */gate/run/initialize* 时，启用的进程将被初始化。初始化后，物理列表无法修改。进程必须在source定义之前初始化。

要获取可用、启用或初始化的进程列表：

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

用户可以打印每个粒子的初始化进程列表以及包含所有信息（粒子、模型、数据集和能量范围）的启用进程列表：

    /gate/physics/print [File name]

    Parameter : File Name
    Parameter type  : s
    Omittable       : False

<a id="颗粒"></a>
### 颗粒

要在物理宏命令中指定粒子，您必须使用粒子的Geant4名称。命令“/article/list”给出GATE中可用的粒子列表。请注意，为原子核定义了 5 个粒子：“deuteron”、“triton”、“alpha”、“He3”以及所有离子的通用粒子，称为“GenericIon”。有关Geant4中粒子的更多信息，请参阅Geant4用户支持。

用户还可以使用粒子组名称。例如，“带电”表示所有带电粒子，或“EM”表示 gamma、e+ 和 e-。这里是GATE中可用的粒子组列表：

- 默认值：为进程定义的默认粒子（有关更多信息，请参阅前面的“processList”命令）
- EM：e+、e-、伽玛
- 带电：所有带电粒子

**\<！ \> 非物理宏命令中的粒子名称可能略有不同，特别是对于离子！**

<a id="添加进程"></a>
### 添加进程

要将进程添加到一个粒子或一组粒子的“已启用”进程列表中：

    /gate/physics/addProcess [Process] [Particle]

    Parameter : Process
    Parameter type  : s
    Omittable       : False

    Parameter : Particle 
    Parameter type  : s
    Omittable       : True
    Default value   : Default

<a id="删除进程"></a>
### 删除进程

要删除“已启用”进程列表中的进程：

    /gate/physics/removeProcess [Process] [Particle]

    Parameter : Process
    Parameter type  : s
    Omittable       : False

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : Default

<a id="模型和数据集"></a>
### 模型和数据集

有些过程有多个模型或多个可用数据集。要了解是否可以为流程选择模型或数据集，请使用以下命令：

    /gate/physics/processes/[Process Name]/modelList [Particle]
    /gate/physics/processes/[Process Name]/dataSetList [Particle]

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : Default

要选择或取消选择模型或数据集，请使用以下命令：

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

可以针对能量范围或特定材料或元素选择模型。为此，请使用命令：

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

参数“选项”允许定义该模型的材料或元件（有关材料和元件的更多信息，请参阅探测器构造章节）。例如：

    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 100 keV
    /gate/physics/processes/IonInelastic/G4BinaryLightIonReaction/setEmin 200 keV GenericIon Water

命令允许清除为模型定义的能量范围：

    /gate/physics/[Process Name]/[Model Name]/clearEnergyRange [Particle]

    Parameter : Particle
    Parameter type  : s
    Omittable       : True
    Default value   : All

<a id="物理过程"></a>
## 物理过程

<a id="电磁过程"></a>
### 电磁过程

电磁过程用于模拟粒子与物质的电磁相互作用。过程的平均自由程 $`\lambda`$，也称为相互作用长度，可以用总横截面给出：

$`\lambda(E) =  \left( \sum_{i} \left[n_{i} \cdot \sigma(Z_{i},E) \right] \right)^{-1}`$

其中 $`\sigma(Z_{i},E)`$ 是构成材料的原子 $`i`$ 过程的横截面。每个原子的横截面和平均自由程值在初始化期间制成表格。

在Geant4中，三种模型可用于电磁过程：

- 标准工艺在 1 keV 和 100 TeV 之间有效
- 低能量过程在 250 eV 和 100 GeV 之间有效（偏振伽马还有 LivermorePolarizedModel）
- Penelope 过程在 250 eV 和 1 GeV 之间有效

模型和横截面基于理论计算和评估数据的利用。对于基于数据的标准过程，模型和横截面依赖于这些数据的参数化。由于原子壳层结构在大多数情况下在低能量下更为重要，因此低能过程直接使用壳层横截面数据。用于确定横截面和最终状态采样的数据是从一组自由分布的评估数据库中提取的：

- EPDL97（评估光子数据库）
- EEDL（评估电子数据库）
- EADL（评估原子数据库）
- 停止功率数据
- 基于 Scofield 数据的结合能值。

Penelope 模型是专门为 Monte Carlo simulation 开发的，并且非常注重低能量描述（i.e.原子效应等）。这些过程是为PENELOPE代码（正电子和电子的PENetration和能量LOss）2001版开发的物理模型的Geant4实现。

**\*\<！ \> 对于低能量过程，需要下载G4EMLOW数据文件。**

**\*\<！ \> 正电子没有低能过程。'**\*

**\*\<！ \> 自Geant4 9.3 起，用户可以混合电磁模型。**\*

<a id="光电效应"></a>
#### 光电效应

光电效应是原子电子吸收光子并从原子中发射电子。出射电子的能量为：

$`E = h \nu - L`$

其中 $`L`$ 是电子的结合能。由于自由电子不能吸收光子也不能守恒动量，因此光电效应总是发生在束缚电子上，而原子核吸收反冲动量。由于电子狄拉克波函数的组合，截面计算很复杂。它是通过使用参数化光子吸收截面来确定平均自由程、原子壳层数据来确定喷射电子的能量以及 K 壳层角分布来采样电子方向来进行模拟的。

横截面取决于材料的原子序数$`Z`$。光电工艺受到高$`Z`$材料的青睐。在当前的实现中，并未模拟原子的弛豫，而是将其计为局部能量沉积。对于低能过程，模拟原子的去激发。

在GATE中添加光电效应：

    /gate/physics/addProcess PhotoElectric gamma

请注意，以下两个宏是等效的，因为光电过程的默认粒子仅为伽马：

> /gate/physicals/addProcess PhotoElectric /gate/physicals/addProcess PhotoElectric 默认 /gate/physicals/addProcess PhotoElectric gamma

然后，选择型号：

    /gate/physics/processes/PhotoElectric/setModel StandardModel 

或者：

    /gate/physics/processes/PhotoElectric/setModel LivermoreModel 

或者：

    /gate/physics/processes/PhotoElectric/setModel LivermorePolarizedModel

或者：

    /gate/physics/processes/PhotoElectric/setModel PenelopeModel

<a id="康普顿散射"></a>
#### 康普顿散射

康普顿过程描述了自由电子的光子散射。尽管电子在物质中被束缚，但对于能量远大于电子束缚能的光子来说，电子可以被认为基本上是自由的。

在simulation中，使用了经验截面公式，该公式可再现低至 10 keV 的截面数据。最终状态是根据克莱因-仁科公式生成的。对于低能量入射光子，康普顿散射过程的simulation按照与标准康普顿散射simulation相同的程序进行，此外还考虑了哈勃原子形状因子（或散射函数）。非相干散射光子的角度和能量分布由克莱因-仁科公式和散射函数的乘积给出。

要在 GATE 中添加康普顿散射：

    /gate/physics/addProcess Compton gamma

请注意，以下两个宏是等效的，因为康普顿过程的默认粒子只是伽马：

    /gate/physics/addProcess Compton
    /gate/physics/addProcess Compton Default
    /gate/physics/addProcess Compton gamma

然后，选择型号：

    /gate/physics/processes/Compton/setModel StandardModel 

或者：

    /gate/physics/processes/Compton/setModel LivermoreModel 

或者：

    /gate/physics/processes/Compton/setModel LivermorePolarizedModel

或者：

    /gate/physics/processes/Compton/setModel PenelopeModel

<a id="瑞利散射"></a>
#### 瑞利散射

汤姆逊和瑞利散射与康普顿散射有关。汤姆逊散射类似于经典极限 *i.e.* 中的康普顿散射，即自由电子对光子的散射。对于瑞利散射，原子的所有电子以相干方式做出贡献（该过程也称为相干散射）。

对于这些过程，没有能量转移到目标。光子的方向是唯一修改的参数。原子没有被激发或电离。在高能量下，汤姆逊和瑞利散射的横截面非常小，可以忽略不计。由于这些原因，瑞利过程仅针对低能量和 Penelope 模型定义：

    /gate/physics/addProcess RayleighScattering gamma
    /gate/physics/processes/RayleighScattering/setModel LivermoreModel 
    /gate/physics/processes/RayleighScattering/setModel LivermorePolarizedModel
    /gate/physics/processes/RayleighScattering/setModel PenelopeModel

<a id="配对生产"></a>
#### 配对生产

电子对产生过程描述了光子转变为电子-正电子对。为了保存动量，这只能在存在第三体（通常是原子核）的情况下发生。此外，产生电子对所需的最小能量等于电子质量和正电子质量之和 (1.022 MeV)。

在GATE中添加配对生产过程：

    /gate/physics/addProcess GammaConversion

然后，选择型号：

    /gate/physics/processes/GammaConversion/setModel StandardModel 

或者：

    /gate/physics/processes/GammaConversion/setModel LivermoreModel 

或者：

    /gate/physics/processes/GammaConversion/setModel LivermorePolarizedModel

或者：

    /gate/physics/processes/GammaConversion/setModel PenelopeModel

<a id="电离"></a>
#### 电离

穿过物质的带电粒子由于与材料的原子电子的非弹性碰撞而损失能量。损失的能量转移到原子，引起电离或激发。使用 Bethe-Bloch 公式计算电离能量损失。粒子能量损失$`E`$分为连续能量损失和二次电子的产生。产生阈值定义为最小能量$`E_{cut}`$，超过该能量将产生并跟踪次级粒子。当$`E < E_{cut}`$、$`E`$包含在连续能量损失中，当$`E > E_{cut}`$时，产生二次电子。由于激励引起的能量损失包含在连续能量损失中。

平均激发势 $`I`$ 是 Bethe-Bloch 公式的主要参数。用户可以为每种材料定义此数量（请参阅有关几何形状和材料的章节）。

处理电离有三个过程：

- 对于电子和正电子：

      /gate/physics/addProcess ElectronIonisation e+
      /gate/physics/addProcess ElectronIonisation e-

- 对于强子和离子：

      /gate/physics/addProcess HadronIonisation [Particle Name]

- 对于离子：

      /gate/physics/addProcess IonIonisation [Particle Name]

电子电离过程有三种可用模型：

    /gate/physics/processes/ElectronIonisation/setModel StandardModel e+
    /gate/physics/processes/ElectronIonisation/setModel StandardModel e-
    /gate/physics/processes/ElectronIonisation/setModel LivermoreModel e-
    /gate/physics/processes/ElectronIonisation/setModel PenelopeModel e+
    /gate/physics/processes/ElectronIonisation/setModel PenelopeModel e-

新的Geant4模型选择尚未在GATEV6.2中的强子电离过程中实施。所以用户不得不选择旧的工艺/模型。

低能模型具有强子、离子、μ子和τ子电离的特定过程：

    /gate/physics/addProcess LowEnergyHadronIonisation

对于 1 keV 到 2 MeV 之间的能量范围，该过程有几个用于电子和核阻止功率参数化的模型：

    /gate/physics/processes/LowEnergyHadronIonisation/setModel Elec_Ziegler1977p proton

电子制动力型号：

- Elec_ICRU_R49p（默认）
- Elec_ICRU_R49He
- Elec_Ziegler1977p
- Elec_Ziegler1977He
- Elec_Ziegler1985p
- Elec_SRIM2000p

核停止功率模型：

- Nuclear_ICRU_R49（默认）
- Nuclear_Ziegler1977
- Nuclear_Ziegler1985

可以启用/禁用所有强子和离子电离过程的核停止能力：

    /gate/physics/processes/[Process name]/setNuclearStoppingOn
    /gate/physics/processes/[Process name]/setNuclearStoppingOff

例子：

    /gate/physics/processes/HadronIonisation/setNuclearStoppingOff

<a id="轫致辐射"></a>
#### 轫致辐射

轫致辐射过程是一个带电粒子在另一个带电粒子（例如原子核）的场中加速而产生电磁辐射。轫致辐射的横截面与质量的平方成反比。因此，这个过程对于电子和正电子来说比其他带电粒子更重要。对于电离过程，在给定阈值能量之上，通过光子的显式产生来模拟能量损失。低于阈值，软光子的发射被视为连续的能量损失。轫致辐射能谱是连续的：

    /gate/physics/addProcess Bremsstrahlung e+
    /gate/physics/addProcess Bremsstrahlung e-

电子电离过程有三种可用模型：

    /gate/physics/processes/Bremsstrahlung/setModel StandardModel e+
    /gate/physics/processes/Bremsstrahlung/setModel StandardModel e-
    /gate/physics/processes/Bremsstrahlung/setModel LivermoreModel e-
    /gate/physics/processes/Bremsstrahlung/setModel PenelopeModel e+
    /gate/physics/processes/Bremsstrahlung/setModel PenelopeModel e-

<a id="正电子和电子湮灭"></a>
#### 正电子和电子湮灭

在Geant4中，模拟正电子与原子电子在飞行中湮灭的过程被附加到正电子上。正如在淋浴程序中通常所做的那样，这里假设原子电子最初是自由且静止的。此外，产生一个、三个或更多光子的湮灭过程被忽略，因为这些过程与湮灭成两个光子相比可以忽略不计：

    /gate/physics/addProcess G4PositronAnnihilation e+

然后，选择型号：

    /gate/physics/processes/G4PositronAnnihilation/setModel StandardModel 

或者：

    /gate/physics/processes/G4PositronAnnihilation/setModel PenelopeModel

正电子-电子湮灭的改进已被开发以考虑$`\gamma\gamma`$非共线性。角度分布的平均值为$`\simeq 0.5^{0}`$（不需要选型）：

    /gate/physics/addProcess PositronAnnihilation  e+

<a id="单次和多次散射"></a>
#### 单次和多次散射

除了与原子电子的非弹性碰撞之外，穿过物质的带电粒子还会遭受来自原子核的重复弹性库仑散射。当粒子能量降低时，弹性横截面很大，因此应引入多重散射方法（MSC），以获得可接受的simulation的CPU性能。 GEANT4中使用的MSC模型属于压缩算法类别，其中碰撞的全局影响在轨道段（步骤）的末端进行模拟。这些代码中通常计算的全局效应是带电粒子的净位移、能量损失和方向变化。该模型基于 Lewis MSC 理论，并使用模型函数来确定一步后的角度和空间分布。这些函数的选择方式是为了给出与路易斯理论相同的（角度和空间）分布矩。有两种过程可用于多重散射。这些过程相似，但它们允许为粒子组（电子/正电子和强子）定义一些选项集。新的Geant4模型选择尚未在GATEV6.2中针对多重散射过程实现。所以用户不得不选择旧的工艺/模型。旧的 MultipleScattering 现已弃用：

    /gate/physics/addProcess eMultipleScattering e-
    /gate/physics/addProcess eMultipleScattering e+

    /gate/physics/addProcess hMultipleScattering proton
    /gate/physics/addProcess hMultipleScattering alpha
    /gate/physics/addProcess hMultipleScattering GenericIon
    ...

单弹性散射过程是多重散射过程的替代方法。单次散射过程的优点是可以使用基于理论的横截面，这与Geant4多重散射模型相反，后者在刘易斯理论之上使用了许多唯象近似。因为每次弹性碰撞都是模拟的，所以与多重散射方法相比，带电粒子的simulationCPU时间显着增加：

    /gate/physics/addProcess SingleScattering ...

<a id="介子电磁过程"></a>
#### μ介子电磁过程

μ子有自己的电磁过程：

- 电离：

      /gate/physics/addProcess MuIonisation mu+
      /gate/physics/addProcess MuIonisation mu-

- 轫致辐射：

      /gate/physics/addProcess MuBremsstrahlung mu+
      /gate/physics/addProcess MuBremsstrahlung mu-

- mu+ 和 mu- 直接产生 (e+, e-) 对：

      /gate/physics/addProcess MuPairProduction mu+
      /gate/physics/addProcess MuPairProduction mu-

对于电离，低能模型可以处理μ子。

<a id="电磁选项"></a>
#### 电磁选项

**\<！ \> 这部分仅推荐给高级用户！**

**\<！ \> 仅从 Geant4 版本 9.2 起有效 - Gate V6.0 和 V6.0.p01**

**\<！ \> 在 Geant4 版本 9.2 中，选项仅适用于标准流程 - Gate V6.0 和 V6.0.p01**

**\<！ \> 如果使用 Gate V6.2，用户必须使用 Geant4 版本 9.5 补丁 01 进行编译 - 此 Gate 版本NOT 与之前的 Geant4 版本兼容**

提供了用于控制标准电磁过程的选项。某些选项会修改simulation（全局选项）中初始化的所有电磁过程。必须为每个进程定义一些选项。

*全局选项：*

以下选项管理DEDX、平均自由程和横截面表。用户可以定义表格范围（默认 0.1 keV - 100 TeV）：

    /gate/physics/setEMin 0.1 keV
    /gate/physics/setEMax 10 GeV

DEDX 表的 bin 数量（默认 = 84）：

    /gate/physics/setDEDXBinning 500

以及平均自由路径表的 bin 数量（默认 = 84）：

    /gate/physics/setLambdaBinning 500

使用DEDX的三次样条插值和横截面表，发现更好的插值可以在改变强子能量沉积的传输参数（例如切割）时提高稳定性。默认情况下启用三次样条插值。如果禁用该选项，则使用旧的线性插值：

    /gate/physics/setSplineFlag true
    /gate/physics/setSplineFlag false

*步进功能*

由于横截面的能量依赖性，连续的能量损失对步长施加了限制。在MC程序中通常假设粒子横截面沿着步骤i.e近似恒定。台阶尺寸应足够小，以便从台阶开始到结束的横截面变化也很小。原则上，必须使用非常小的步长才能确保准确的simulation，但是计算时间随着步长的减小而增加。一个好的折衷方案是限制步长，不允许粒子的停止范围在步长期间减少超过一个值*\[Ratio\]*（\[Ratio\] = $`\Delta`$范围/范围）。此条件对于动能 \> 1 MeV 的粒子效果很好，但对于较低能量的粒子，它给出的步长非常短。

为了解决这个问题，引入了步长的下限（*\[最终范围\]*）。步长限制随着能量从值 *\[Ratio\]* 到最低可能值范围切割 *\[Final range\]* 的减小而平滑变化。默认情况下，电子的\[比率\] = 0.2 且\[最终范围\] = 0.1 mm：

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

例子：

    /gate/physics/processes/ElectronIonisation/setStepFunction e+ 0.01 1 mm

*线性损耗限制*

这种切割是限制步长的另一种方法。在一个步骤中，动能为 $`E`$ 的粒子的能量损失不能超过 $`E_{cut}`$ 值，例如 $`E_{cut}`$/$`E`$ \< *\[Ratio\]*。默认情况下，电子电离的限值为 0.01：

    /gate/physics/processes/IonIonisation/setLinearLossLimit [Particle] [Ratio]

    Parameter : Particle or Group of particles
    Parameter type  : s
    Omittable       : False

    Parameter : Limit
    Parameter type  : d
    Omittable       : False

例子：

    /gate/physics/processes/HadronIonisation/setLinearLossLimit proton 0.0001

*几何步限位型*

此选项允许为边界附近的多重散射过程选择传输算法。提出的两个选项是 *safety* 和 *distanceToBoundary* 例如，*distanceToBoundary* 算法将步长限制在几何边界附近：仅在非常接近边界的地方应用单次散射：

    /gate/physics/processes/MultipleScattering/setGeometricalStepLimiterType [Particle] [Limit type]

    Parameter : Particle or Group of particles
    Parameter type  : s
    Omittable       : False

    Parameter : Limit type
    Parameter type  : s
    Omittable       : False

例子：

    /gate/physics/processes/MultipleScattering/setGeometricalStepLimiterType proton distanceToBoundary

<a id="强子过程"></a>
### 强子过程

强子过程描述了入射强子/离子与目标核之间的相互作用。这部分我们还包括强子和原子核的衰变。核子-核子碰撞过程之间没有严格的边界，但我们可以根据能量和碰撞参数区分四种主要的过程类型。在低能量下，碰撞会导致中心碰撞中的不完全融合以及外围碰撞中的弹性散射或非弹性散射。在较高能量下，中心碰撞会碎裂成几个较轻的碎片或核子，而外围碰撞会碎裂成Actor和观众区域。在Geant4中，融合、非弹性散射和碎裂处理都包含在非弹性处理类型中。非弹性过程分为三个主要步骤：

- 级联：入射粒子与目标强烈相互作用并产生二次粒子
- 预平衡（热化过程）：激发的目标核通过发射激子和轻核转变为平衡状态。
- 去激发：平衡后的核残基蒸发成核子/轻核或分裂成几个碎片。

每个强子过程可能有一个或多个与其关联的数据集。术语“数据集”在广义上是指封装用于计算给定过程的总横截面的方法和数据的对象。方法和数据可以采用多种形式，从使用一些硬连线数字的简单方程到使用大型数据表的复杂参数化。对于横截面的评估，列表具有 LIFO（后进先出）优先级，这意味着后来添加到列表中的数据集将优先于先前添加到列表中的数据集。

最终状态是使用与流程耦合的模型产生的。在Geant4中，任何模型都可以与任何其他模型一起运行，并且可以控制不同模型的适用范围。这样，高度专业化的模型（仅对一种材料和粒子有效，并且仅适用于非常有限的能量范围）可以与更通用的代码一起以连贯的方式在同一应用中使用。每个模型都有其固有的适用范围，为 simulation 选择的模型在很大程度上取决于用例。已经实现了三种类型的强子模型：参数化驱动模型、数据驱动模型和理论驱动模型。

大多数强子过程需要显式选择模型，而许多过程都有默认数据集。

<a id="主要geant4型号"></a>
#### 主要Geant4型号

*LHEP*

LHEP 是默认使用的模型。它基于 H. Fesefeldt 自 1978 年以来开发的代码GHEISHA，用于模拟强子与原子核的相互作用。低能量部分的有效范围为几百MeV至20GeV。该模型基于核内级联原理，仅详细模拟第一次强子-核相互作用。原子核中的其他相互作用是通过产生额外的强子来模拟的，简单地视为次级粒子本身可以产生自己的核内级联。 LHEP是一个完全参数化的模型，但大量可调参数的物理意义有时不清楚。其主要优点是覆盖的能量范围广泛、分布平均值的良好再现和计算时间。

示例：G4LCapture、G4LENeutronInelastic、G4LFission、G4LCapture、G4LEProtonInelastic、G4LEPionMinusInelastic、G4LEPionPlusInelastic...

*贝尔蒂尼级联*

Bertini核内级联模型由H W. Bertini于1963年开发。该代码包括Bertini核内级联模型、预平衡模型、简单的核爆炸模型、裂变和蒸发模型。

*二进制级联*

Geant4二元级联是在原子核中传播初级粒子和次级粒子的核内级联。所覆盖的能量范围和弹丸类型与Bertini模型相同。从理论角度来看，考虑到大量共振，该模型更加进化，并且在三个维度上完全建模。初级或次级粒子与原子核的单个核子之间存在相互作用，因此被称为“二元级联”。横截面数据用于选择碰撞。如果有的话，simulation 使用实验横截面。粒子的传播是通过数值求解运动方程来完成核场的。当次级的平均和最大能量低于阈值时，级联终止。其余片段通过预复合和去激发模型进行处理。

*QMD*

*预复合*

<a id="弹性散射"></a>
#### 弹性散射

在弹性散射中，弹丸和目标颗粒在碰撞过程中不会发生变化，并且不会产生其他颗粒。有两种过程可用于强子和离子。第一个是老的弹性流程：

    /gate/physics/addProcess HadronElastic Default
    /gate/physics/processes/HadronElastic/setModel G4LElastic Default

或者：

    /gate/physics/addProcess HadronElastic 
    /gate/physics/processes/HadronElastic/setModel G4LElastic 

或者：

    /gate/physics/addProcess HadronElastic proton
    /gate/physics/processes/HadronElastic/setModel G4LElastic proton
    /gate/physics/addProcess HadronElastic alpha
    /gate/physics/processes/HadronElastic/setModel G4LElastic alpha
    .........

此过程有一个默认数据集 (G4HadronElasticDataSet) 和 6 个模型

- G4LElastic
- G4NeutronHPElastic
- G4NeutronHPorLElastic
- G4ElasticHadrNucleusHE
- G4LEpp
- G4LEnp

替代工艺是第一个工艺的改进。它应该是第一个过程的模型之间的良好组合：

    /gate/physics/addProcess HadronElastic
    /gate/physics/processes/HadronElastic/setModel G4HadronElastic
    /gate/physics/processes/HadronElastic/setDataSet G4HadronElasticDataSet

对于此过程，只有一个模型和一个主数据集 (G4HadronElasticDataSet)。还提供了其他低能中子数据集（G4NeutronHPElasticData）。

<a id="质子的非弹性过程"></a>
#### 质子的非弹性过程

这个过程管理质子与物质的非弹性相互作用。例如，质子非弹性过程的两个能量范围模型的选择（唯一的默认粒子是质子）：

    /gate/physics/addProcess ProtonInelastic
    /gate/physics/processes/ProtonInelastic/setModel G4BinaryCascade
    /gate/physics/processes/ProtonInelastic/G4BinaryCascade/setEmin 170 MeV
    /gate/physics/processes/ProtonInelastic/G4BinaryCascade/setEmax 500 GeV
    /gate/physics/processes/ProtonInelastic/setModel PreCompound
    /gate/physics/processes/ProtonInelastic/PreCompound/setEmin 0 MeV
    /gate/physics/processes/ProtonInelastic/PreCompound/setEmax 170 MeV

此过程有一个默认数据集 (G4HadronInelasticDataSet) 和一个替代数据集 (G4ProtonInelasticCrossSection)。有 6 种型号可供选择：

- G4LEProtonInelastic
- G4BertiniCascade
- G4BinaryCascade
- PreCompound
- G4QMDReaction

<a id="离子的非弹性过程"></a>
#### 离子的非弹性过程

该过程管理离子与物质的非弹性相互作用。此过程对于 GenericIon、α、氘核和 Triton 有效。例如，离子的完整模型和数据集选择：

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

IonInelastic过程包括针对GenericIon的G4IonInelasticProcess、针对氘核的G4DeuteronInelasticProcess、针对海卫一的G4TritonInelasticProcess和针对α的G4AlphaInelasticProcess。 G4QMDReaction 模型和G4BinaryLightIonReaction 模型适用于所有离子。对于GenericIon，可以使用一个附加模型（G4BinaryLightIonReaction）和 5 个数据集：

- G4TripathiCrossSection
- G4IonsKoxCrossSection
- G4IonsShenCrossSection
- G4IonsSihverCrossSection
- G4TripathiLightCrossSection

Alpha、deuteron 和 triton 有一个默认数据集 (G4HadronInelasticDataSet) 和一个替代数据集 (G4TripathiLightCrossSection)。每个粒子还有特定的模型：G4LEDeuteronInelastic、G4LETritonInelastic、G4LEAlphaInelastic。

<a id="介子"></a>
#### 介子

pi+ 和 pi- 与物质的非弹性相互作用由 PionPlusInelastic 和 PionMinusInelastic 过程处理。这些流程有两个特定模型 (G4LEPionMinusInelastic - G4LEPionPlusInelastic) 和三个通用模型：

- 贝尔蒂尼级联
- 二进制级联
- 主导粒子偏差

默认数据集为G4HadronInelasticDataSet。有一个替代数据集：G4PiNuclearCrossSection：

    /gate/physics/addProcess PionPlusInelastic pi+
    /gate/physics/processes/PionPlusInelastic/setModel G4LEPionPlusInelastic pi+
    /gate/physics/addProcess PionMinusInelastic pi-
    /gate/physics/processes/PionMinusInelastic/setModel G4LEPionMinusInelastic pi-

<a id="中子"></a>
#### 中子

低能中子的相互作用分为四个部分。我们将辐射捕获、弹性散射、裂变和非弹性散射视为单独的过程。每个过程都有像其他粒子一样的标准模型和数据集。此外，还提供了一些用于低能量相互作用的“高精度”模型和数据集。高精度中子模型依赖于评估中子数据库（G4NDL）的横截面、角度分布和最终状态信息。 G4NDL 数据主要来自ENDF/B-VI 库。

**\<！ \> 对于低能量过程，需要下载G4NDL数据文件。**

*辐射捕获*

G4LCapture模型生成中子俘获的最终状态。 G4NeutronHPCapture模型使用高精度中子模型生成中子捕获的最终状态。当所选元素或同位素有足够的高精度数据时，G4NeutronHPorLCapture模型使用高精度中子模型生成中子捕获的最终状态。当数据不足时，使用不太精确的低能量参数化模型捕获中子。

G4HadronCaptureDataSet 是此过程的默认数据集。替代的高精度数据集是G4NeutronHPCaptureData：

    /gate/physics/addProcess NeutronCapture
    /gate/physics/processes/NeutronCapture/setModel G4LCapture

*非弹性散射*

G4NeutronInelasticProcess 与质子非弹性和离子非弹性过程类似。除了标准型号（G4LENeutronInelastic、G4BertiniCascade、G4BinaryCascade、PreCompound、LeadingParticleBias）外，还有两种使用高精度数据的模型。 G4NeutronHPInelastic模型生成非弹性中子散射的最终状态。当所选元素或同位素有足够的高精度数据时，G4NeutronHPorLEInelastic模型使用高精度中子模型生成非弹性中子散射的最终状态。当数据不足时，中子会使用不太精确的低能量参数化模型（G4LENeutronInelastic）进行非弹性散射。

G4HadronInelasticDataSet 是此过程的默认数据集。替代数据集是G4NeutronInelasticCrossSection。高精度数据集为G4NeutronHPInelasticData：

    /gate/physics/addProcess NeutronInelastic
    /gate/physics/processes/NeutronInelastic/setModel PreCompound

*裂变*

G4LFission模型生成裂变的最终状态。 G4NeutronHPFission模型使用高精度中子模型生成中子诱发裂变的最终状态。当所选元素或同位素有足够的高精度数据时，G4NeutronHPorLFission模型使用高精度中子模型生成中子诱发裂变的最终状态。当数据不足时，使用不太精确的低能参数化模型进行中子诱发裂变。

G4HadronFissionDataSet 是此过程的默认数据集。替代的高精度数据集是G4NeutronHPFissionData：

    /gate/physics/addProcess Fission
    /gate/physics/processes/Fission/setModel G4LFission

<a id="粒子衰变"></a>
#### 粒子衰变

粒子衰变是一种基本粒子转变为另一种基本粒子的自发过程。如果产生的粒子不稳定，衰变过程就会继续。 Geant4 中的大部分衰减都是使用 G4PhaseSpaceDecayChannel 类实现的。它模拟质心系统中具有各向同性角分布的相空间衰减：

    /gate/physics/addProcess Decay

<a id="放射性衰变"></a>
#### 放射性衰变

放射性衰变是不稳定原子核通过发射电离粒子和辐射自发失去能量的过程。在Geant4中，考虑了$`\alpha`$、$`\beta+`$和$`\beta`$发射以及电子捕获引起的放射性核衰变。 simulation模型是经验和数据驱动的，并使用评估核结构数据文件（ENSDF）。

**\<！ \> 需要下载放射性衰变数据文件。**：

> /gate/physical/addProcess RadioactiveDecay

<a id="光学物理过程"></a>
### 光学物理过程

有关详细信息，请参阅`generating_and_tracking_optical_photons-label`。

<a id="大量吸收"></a>
#### 大量吸收

这个过程杀死了光学光子。它需要用户用吸收长度（光子在被介质吸收之前行进的平均距离）填充材料属性：

    /gate/physics/addProcess OpticalAbsorption

<a id="瑞利散射-2"></a>
#### 瑞利散射

这个过程取决于粒子的极化。在生产时未指定偏振的光子可能不会发生瑞利散射。光子被散射到一个新的方向，该方向需要垂直于光子的新偏振，这样最终方向、初始和最终偏振都在一个平面上。该过程需要用瑞利散射长度（光子在介质中瑞利散射之前行进的平均距离）填充材料属性。

N.B：对于水ONLY，当用户未指定散射长度时，Geant4代码将按照 Einstein-Smoluchowski 公式计算它们：

    /gate/physics/addProcess OpticalRayleigh

<a id="米氏散射"></a>
#### 米氏散射

米氏散射是球形粒子散射光学光子的麦克斯韦方程组的解析解。仅当散射物体的半径为波length.The量级时，这一点才有意义。米氏散射的解析表达式非常复杂，因为它们是贝塞尔functions.One通用近似的级数和，称为 Henyey-Greenstein (HG)。 GATE（Geant4）中的实现遵循HG近似，并且偏振和动量的处理与瑞利散射类似。

该过程要求用户使用米氏散射长度数据 (MIEHG) 填充材料属性。在实际应用中，用户不仅需要提供米氏散射的衰减长度，还需要提供近似的常数参数：MIEHG_FORWARD、MIEHG_BACKWARD和MIEHG_FORWARD_RATIO：

    /gate/physics/addProcess OpticalMie

<a id="边界处的流程"></a>
#### 边界处的流程

光学边界处理设计依赖于表面的概念：表面本身的物理属性（存储在Materials.xml中）以及指定接触表面（Surface.xml）的物理volumes的两个有序对的表面特征。

当不需要表面概念并且两种介电材料之间存在完美光滑的表面时，唯一相关的属性是折射率，即与材料一起存储的量：

    /gate/physics/addProcess OpticalBoundary

<a id="波长移动或荧光"></a>
#### 波长移动或荧光

荧光是在某些称为荧光团或荧光染料的分子中发生的三阶段过程的结果。荧光探针是一种荧光团，旨在响应特定刺激或定位在生物样本的特定区域内。产生荧光的过程涉及通过光学吸收创建激发电子单重态，并随后发射能量低于激发光子的光学光子：

    /gate/physics/addProcess OpticalWLS

<a id="dna物理过程"></a>
### DNA物理过程

可以使用以下命令行设置Geant4DNA进程：

    /gate/physics/addPhysicsList emDNAphysics_option4

可用的 DNA 物理列表：emDNAphysicals、emDNAphysics_option1、emDNAphysics_option2、emDNAphysics_option3、emDNAphysics_option4、emDNAphysics_option5、emDNAphysics_option6、emDNAphysics_option7、emDNAphysics_option8。

用户还可以使用以下命令行仅为特定区域设置DNA物理列表，同时保留其他区域的可用物理列表：

    /gate/physics/addPhysicsList emstandard_opt4
    /process/em/AddDNARegion Region1 DNA_Opt4
    /process/em/AddDNARegion Region3 DNA_Opt4

请注意，DNA物理列表使用的名称为：DNA_Opt0、DNA_Opt2、DNA_Opt4、DNA_Opt4a、DNA_Opt6、DNA_Opt6a、DNA_Opt7。在此示例中，必须将 Region1 和 Region3 创建为宏文件中的特定几何图形。

<a id="边界处的-x-射线"></a>
### 边界处的 X 射线

如果您使用 GATE_USE_XRAYLIB ON、 *i.e.* 编译 Gate，并激活对 [xraylib](https://github.com/tschoonj/xraylib) 的依赖，则可以使用以下方法来解释 X 射线折射：

    /gate/physics/addProcess XrayBoundary

这仅适用于分析描述的形状，因为在体素化volume中没有很好地定义与边界的正交。

该过程按照 [Wang et al, NSS/MIC, 2009](http://dx.doi.org/10.1109/NSSMIC.2009.5402180) 中的描述进行计算。

示例可参见 [GateContrib: XRayRefraction](https://github.com/OpenGATE/GateContrib/tree/master/imaging/CT/XRayRefraction)。

<a id="磁场"></a>
## 磁场

可以定义磁场。它将被附着并因此在整个世界volume中活跃。目前不可能将该字段限制为另一个volume。以下命令可用于激活和定义磁场属性：

    /gate/geometry/setMagField  Bx  By  Bz  Unit

这是该命令的帮助：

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

<a id="电磁场"></a>
## 电磁场

可以从外部查找表（e.g.，文本文件）生成自定义电磁场，其中包含以厘米为单位的空间位置（x、y、z）及其相关的电场和磁场强度（Ex、Ey、Ez）（以伏特/米为单位）和（Bx、By、Bz）（以特斯拉为单位）。使用线性插值方法读入 3 维场网格并插值到由网格的最小值和最大值确定的整个 simulation 几何形状。输入文件的结构如`em_input_file`所示。

![Figure 1: em_input_file](../figures/em_input_file.png)

*电磁矢量场图的输入文件。*

输入文件中指定的坐标假定为绝对笛卡尔坐标。文件的第一行必须是每个坐标值的数量，e.g.，对于范围从 −5cm ≤ x,y,z ≤ 5cm 且网格大小为 1cm 的场，每个坐标值的数量为 11。假设各种材料的介电常数和磁导率已在场强中考虑在内。通过将相应的场值设置为零，该方法还可用于纯磁场或纯电场。

以下命令可用于激活和定义电磁场：

    /gate/geometry/setElectMagTabulateField3D PATH_TO_TEXT_FILE

    **Warning about Cherenkov process:**

最近的 Gate 版本显示，在物理列表 /gate/physicals/addPhysicsList empenelope （或其他） /gate/physicals/addProcess Cerenkov 中使用激活 Cherenkov 不足以将 Cerenkov 过程添加到 Volume 中，**需要** 在感兴趣的 volume 中为感兴趣的粒子类型定义适当的物理切割/gate/physicals/Electron/SetCutInRegion Volume 0.1 mm 以产生切伦科夫光子。该功能的原因尚不清楚。

<!-- Source: cut_and_variance_reduction_technics.rst -->

<a id="削减和方差减少技术"></a>
# 削减和方差减少技术

<div class="contents" 深度="15" local="">

目录

</div>

<a id="生产阈值-步数限制器和特殊切割"></a>
## 生产阈值、步数限制器和特殊切割

<a id="生产门槛"></a>
### 生产门槛

为了避免红外发散，带电粒子过程（电离和轫致辐射）需要一个阈值，低于该阈值将不会生成二次粒子。由于这一要求，伽马、电子和正电子需要由用户定义的产生阈值。该阈值应定义为距离或范围截止，它在内部转换为单个材料的能量。生产阈值是针对几何区域定义的。在GATE中，每个volume被视为一个几何区域。如果未定义剪切，则该区域继承父级volume的阈值。世界的默认切割值设置为 1.0 毫米：

    /gate/physics/Gamma/SetCutInRegion      [Volume Name]  [Cut value] [Unit] 
    /gate/physics/Electron/SetCutInRegion   [Volume Name]  [Cut value] [Unit]
    /gate/physics/Positron/SetCutInRegion   [Volume Name]  [Cut value] [Unit]

例如：

    /gate/physics/Gamma/SetCutInRegion     world  1.0 mm

每个volume的范围和能量生产阈值列表可以使用以下命令显示：

    /gate/physics/displayCuts

用户应在初始化后使用该命令。

<a id="光电过程中的-x-射线切割和螺旋电子"></a>
### 光电过程中的 X 射线切割和螺旋电子

低能光电过程中的二次电子和光子产生（利弗莫尔和佩内洛普模型）可以定制。

俄歇电子可以在利弗莫尔和佩内洛普模型中被激活：

    /gate/physics/processes/PhotoElectric/setAugerElectron true

在利弗莫尔模型中，可以定义产生二次粒子的能量阈值。阈值是针对 simulation 的整个世界定义的：

    /gate/physics/processes/PhotoElectric/setDeltaRayCut [value] [unit]
    /gate/physics/processes/PhotoElectric/setXRayCut [value] [unit]

<a id="步数限制器"></a>
### 步数限制器

**\<！ \> 此部分仅推荐给高级用户！**

步长限制器可以被认为是一个具有固定步长的过程。它允许限制步长的最大尺寸。对于生产阈值，为几何区域定义步长限制器，并且该区域可以继承父代volume的步长限制器。用户必须定义​​该区域的步长：

    /gate/physics/SetMaxStepSizeInRegion [Volume Name] [Step size] [Unit]

例如：

    /gate/physics/SetMaxStepSizeInRegion world  1.0 mm

然后，必须将步长限制器过程添加到粒子中：

    /gate/physics/ActivateStepLimiter proton

<a id="特别剪裁"></a>
### 特别剪裁

**\<！ \> 此部分仅推荐给高级用户！**

用户可以定义四种切割来限制粒子的跟踪：

- 最大总轨道长度
- 最长总飞行时间
- 最小动能
- 最小剩余范围

步数限制器影响步数，而特殊剪切则影响轨道。当粒子停止时，能量会局部沉积。至于生产阈值，特殊切割是针对几何区域定义的，并且该区域可以继承父代volume的特殊切割。

用户必须定义​​该区域中特殊切割的值并激活粒子的切割：

    /gate/physics/SetMaxToFInRegion world 5 s
    /gate/physics/SetMinKineticEnergyInRegion world 1 keV
    /gate/physics/SetMaxTrackLengthInRegion world 0.01 mm
    /gate/physics/SetMinRemainingRangeInRegion world 0.02 mm
    /gate/physics/ActivateSpecialCuts proton 

The user does not have to define all the cuts. *ActivateSpecialCuts* 命令对所有定义的特殊剪切均有效。

<a id="方差减少"></a>
## 方差减少

GATE 中提供了两种标准减少方差技术：分割和俄罗斯轮盘赌。二次粒子的重量根据生成的二次粒子的数量重新计算。用户还可以定义filters来提高这些技术的效率。

**\<！ \> 用户必须验证他在simulation中使用的所有工具是否考虑了粒子重量！**

<a id="分裂和俄罗斯轮盘赌"></a>
### 分裂和俄罗斯轮盘赌

<a id="分裂"></a>
#### 分裂

在该技术中，过程的最终状态生成 N 次，每个次级的权重为 1/N：

    /gate/physics/processes/Bremsstrahlung/activateSplitting [Particle] [N]

    Parameter : [Particle]
    Parameter type  : s
    Omittable       : False

    Parameter : [N]
    Parameter type  : i
    Omittable       : False

示例：将电子轫致辐射光子分裂 100 倍（不是说我们指定 e- 是进行轫致辐射的粒子，而是将分裂应用于生成的光子）：

    /gate/physics/processes/Bremsstrahlung/activateSplitting e- 100

<a id="俄罗斯轮盘赌"></a>
#### 俄罗斯轮盘赌

在这种技术中，俄罗斯轮盘赌是在次级粒子上玩的。生存概率为 1/N，每个次级的权重为 N：

    /gate/physics/processes/Bremsstrahlung/activateRussianRoulette [Particle] [N]

    Parameter : [Particle]
    Parameter type  : s
    Omittable       : False

    Parameter : [N]
    Parameter type  : i
    Omittable       : False

示例：保留 2% 的电子轫致辐射光子 (2/100 = 1/50)：

    /gate/physics/processes/Bremsstrahlung/activateRussianRoulette e- 50

<a id="选择性分裂和俄罗斯轮盘赌"></a>
### 选择性分裂和俄罗斯轮盘赌

为了提高分裂和俄罗斯轮盘赌技术的效率，用户可以添加事件（初级）或次级粒子的选择标准。选择通过filters完成。分割和俄罗斯轮盘赌的filters与Actors相同。例如，要以绕 x 轴 20 度的圆锥内的矢量方向分割轫致辐射光子：

    /gate/physics/processes/Bremsstrahlung/addFilter angleFilter secondaries
    /gate/physics/processes/Bremsstrahlung/secondaries/angleFilter/setAngle 20
    /gate/physics/processes/Bremsstrahlung/secondaries/angleFilter/setDirection 1 0 0

有几种filters类型：粒子filters、粒子ID、能量、方向、volume...有关所有filters的描述，请参阅关于Actor的章节。

<a id="tle-和-settle-轨道长度估计器"></a>
### TLE 和 setTLE（轨道长度估计器）

请参阅TLEDoseActor 和SETLEDoseActor `tle_and_setle_track_length_estimator-label`。

<!-- Source: source_and_particle_management.rst -->

<a id="source"></a>
# Source

<div class="contents" 深度="15" local="">

目录

</div>

要将source引入GATEsimulation中，用户必须定义​​source的类型（体素化、linacBeam、phaseSpace、PencilBeam、TPSPencilBeam或GPS）及其特征（角度、能量和位置）。 GATE 中提供了许多活动分发。在每个新事件中，source管理器随机决定哪个source衰变，并为其生成一个或多个初级粒子。

<a id="创建source"></a>
## 创建source

不同类型的sources可以在同一个GATEsimulation中定义。每个source都是独立的。创建source的命令如下：

    /gate/source/NAME

其中“NAME”定义了source的名称。

<a id="添加source"></a>
### 添加source

下一步是添加source。为此，用户必须键入以下GATE命令：

    /gate/source/addSource NAME

或者：

    /gate/source/addSource NAME gps

在此示例中，添加了source“NAME”。添加source后，必须为其分配一系列属性。这些属性是：活性、粒子类型、能量分布、能量值或界限、角发射、空间分布和位置以及半衰期。以下段落描述了分配这些属性所需的命令。

<a id="定义-source-的类型"></a>
### 定义 source 的类型

**离子source**

离子source类型可以通过定义其原子序数（Z）、原子量（A）、以能量为单位的离子电荷（Q）及其以keV为单位的激发能（E）来模拟任何离子。它结合了放射性衰变和原子去激发。这是模拟放射性核素最“现实”的方式；然而，它也是最慢的。

要使用离子 source：

    /gate/source/NAME/gps/particle ion
    /gate/source/NAME/gps/ion 8 15 0 0
    /gate/source/NAME/setForcedUnstableFlag true
    /gate/source/NAME/useDefaultHalfLife

在上面的示例中，氧 15 的离子source已定义为 Z=8、A=15、Q=0、E=0。如果速度太慢，可以使用其他选项，如下所述。

**简单粒子**

您可以从一长串简单粒子 $`( e^{-} , e^{+}`$、gamma 等）中进行选择以在模拟中使用（使用 help 命令获取完整列表）。例如：

    /gate/source/NAME/gps/particle gamma

定义光子source并且：

    /gate/source/NAME/gps/particle e+

定义正电子source。如果您选择使用粒子，则必须定义更多属性。例如，模拟氟 18 的正电子source的正确使用是：

    /gate/source/NAME/gps/particle e+
    /gate/source/NAME/gps/energytype Fluor18
    /gate/source/NAME/setForcedUnstableFlag true
    /gate/source/NAME/setForcedHalfLife 6586 s

在上面的示例中，通过使用辅助关键字 Fluor18（见下文）添加了氟 18 的更多属性：半衰期和能量分布。请注意，这种 simulation 不考虑分支比，因为没有模拟衰减，i.e。发射为100%正电子。您可能希望将活动降低适当的系数以考虑到这一点。

**辅助关键字**

定义这些关键字是为了帮助您定义粒子属性。前三个关键字定义了由常见 β 发射器产生的正电子能量分布，最后一个关键字定义了特殊的双粒子source。

例如，**Fluor18** 定义了氟 18 的正电子能谱。请注意，该关键字仅定义能谱，您仍然必须指定粒子 $`e^{+}`$ 和半衰期。

**背对背** 此关键字是针对 PET 模拟实现的，其中两个湮灭光子以 180 度生成。这种类型的source比离子source或正电子source的模拟速度更快，并且允许选择发射角度。要使用背对背source类型：

    /gate/source/NAME/setType backtoback

请注意，使用背靠背类型时不会模拟放射性衰变，并且您仍然必须定义粒子（伽马）、能量类型（单声道）和能量值（0.511 MeV）。默认情况下，背靠背source不考虑光子共线性，但可以使用命令“setAccolinearityFlag”启用。如果共线性标志设置为 True，则使用默认值 0.5 度 (FWHM) 创建共线性角分布。但是，用户可以指定共线性的自定义值。在这种情况下，命令“setAccoValue”需要分布的FWHM：

    /gate/source/NAME/setType backtoback
    /gate/source/NAME/setAccolinearityFlag True
    /gate/source/NAME/setAccoValue 0.5 deg

请注意，默认值 0.5 度将覆盖 `/gate/source/NAME/setAccoValue 0.0 deg`。如果不需要模拟共线性，请将“AccolinearityFlag”设置为False或省略与共线性相关的命令。注意：过去，共线性标志存在问题，请参阅<https://github.com/OpenGATE/Gate/issues/381>了解详细信息。

要进行调试，您可以使用该命令将光子的角度保存在输出文件中：

    /gate/source/setDebugPositronAnnihilationFlag True
    /gate/output/debugPositronAnnihilation/setFileName output/dataAcoBTB.bin

**FastI124**

FastI124是特殊的source，实施非纯β发射体碘124的简化衰变方案，其中发射正电子但不发射中微子，没有核反冲，如果发射概率为\> 1%，则发射伽马射线；并且不会发生原子去激发（没有 X 射线、俄歇电子）。这些简化可以提高离子 source 的速度，同时保留碘 124、i.e 的重要特征。伽马射线可以与正电子同时发射，从而可能产生“肮脏”的巧合。由于模拟了衰变，因此考虑了支化比，因此不需要活性补偿。

要使用 fastI124 source：

    /gate/source/NAME/setType fastI124

source 负责粒子定义（伽马、正电子）和能量分布，因此无需指定粒子或提及其能量。

**定义活动**

要定义给定source的活动，用户使用以下命令定义活动量及其单位：

    /gate/source/NAME/setActivity 5. becquerel

在此示例中，被称为“NAME”的source的总活性被设置为5 Bq。活度可以用居里 (Ci) 和贝克勒尔 (Bq) 来定义。

<a id="定义能量"></a>
### 定义能量

**能量分配**

如果source不考虑能量分布的类型（e.g.fastI124），则必须明确定义它。这可以通过使用预定义的频谱（请参阅上面的帮助关键字）或使用内置分布来实现。

内置能量分布的候选包括：单能“Mono”、线性“Lin”、幂律“Pow”、指数“Exp”、高斯“Gauss”、轫致辐射“Brem”、黑体“Bbody”、宇宙扩散伽马射线“Cdg”、用户定义直方图“UserSpectrum”、任意点谱“Arb”和用户定义的每个核子能量直方图“Epn”。大写很重要：只有完全按照上面给出的字符串才会被识别。

在以下示例中，所有粒子都具有相同的能量：

    /gate/source/NAME/gps/energytype Mono

**能量值**

您可能必须根据您选择的能量分布类型指定能量值（或界限）。例如，对于单能分布（如连续sources），您可以使用以下方式指定能量值：

    /gate/source/NAME/gps/monoenergy 511. keV

对于离子，动能必须为 0，因为离子处于静止状态：

    /gate/source/NAME/gps/monoenergy 0. ev

可以使用国际单位制 (SI) 内的任何类型的能量单位：eV、GeV、MeV、keV...

**示例**

1) 氟 18 的离子 source：

        /gate/source/NAME/gps/particle ion
        /gate/source/NAME/gps/ion 9 18 0 0
        /gate/source/NAME/gps/monoenergy 0. keV
        /gate/source/NAME/setForcedUnstableFlag true # WARNING - DEBUG - New command line to debug the use of ion particle type
        /gate/source/F18/useDefaultHalfLife

2) 氟 18 的正电子source：

        /gate/source/NAME/gps/particle e+
        /gate/source/NAME/gps/energytype Fluor18
        /gate/source/NAME/setForcedUnstableFlag true
        /gate/source/NAME/setForcedHalfLife 6586 s

3) 氟18的背对背：

        /gate/source/NAME/setType backtoback
        /gate/source/NAME/gps/particle gamma
        /gate/source/NAME/gps/monoenergy 511. keV
        /gate/source/NAME/setForcedUnstableFlag true
        /gate/source/NAME/setForcedHalfLife 6586 s

4) 快速碘-124source：

        /gate/source/NAME/setType fastI124
        /gate/source/NAME/setForcedUnstableFlag true
        /gate/source/NAME/setForcedHalfLife 360806 s

![Figure 1: Properties of radioactive source](../figures/Table_rad_source_properties.jpg)

*放射性source*的特性

定义放射性source能量的另一种方法是使用能量类型UserSpectrum。您可以定义 3 种不同的用户光谱：离散光谱、直方图或线性插值光谱

**例子**：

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

用户光谱由文本文件指定。第一行的第一个数字表示模式如下：1 - 离散，2 - 直方图，3 - 插值频谱。第一行的第二个数字指定直方图模式下第一个 bin 下边缘的能量（以 MeV 为单位）。 （尽管在离散和插值模式中被忽略，但它必须存在才能使文件正确解析。）其余行在MeV中指定能量以及相关的概率权重。概率将由GATE软件标准化。

离散光谱生成具有所列能量之一的粒子：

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

在直方图模式下，每条线上指定的能量对应于相应箱的上边缘。生成的粒子的能量将介于文件第一行指定的最小能量和最后一个 bin 的上边缘之间。在每个箱内，能量均匀分布：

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

在插值模式下，根据提供的点之间的分段线性插值创建的概率分布，生成的粒子的能量将落在指定的第一个和最后一个能量之间：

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

下图显示了 3 个示例获得的结果（可在 example_UserSpectrum 存储库中找到）

![Figure 2: 3 different User spectra](../figures/UserSpectrum.jpg)

*3种不同的用户光谱*

<a id="定义发射的角分布"></a>
### 定义发射的角分布

发射角分布可以使用角跨度定义：

    /gate/source/NAME/gps/angtype iso
    /gate/source/NAME/gps/mintheta 90. deg
    /gate/source/NAME/gps/maxtheta 90. deg
    /gate/source/NAME/gps/minphi 0. deg
    /gate/source/NAME/gps/maxphi 360. deg

在这种情况下，所有粒子都具有相同的 90 度极角 (theta)。它们都沿着与 z 轴正交的方向发射。粒子沿所有可能的方向以 0 到 360 度之间的方位角 (phi) 发射。

默认情况下，极角定义为 0-180 度，方位角定义为 0-360 度。可以减少连续sources的发射跨度以加速simulation。

<a id="定义-source-的形状"></a>
### 定义 source 的形状

最后一步是定义其几何形状。以下命令定义source分布的类型：

    /gate/source/NAME/gps/type Volume

在上面的描述中，选择了Volumesource分布。可以使用其他类型的source分布：*点*、*梁*、*平面*或*表面*。默认值为*点*。

对于 *平面* source，source 形状类型可以是 *圆形*、*环形*、*椭圆体*、*正方形* 或 *矩形*。对于 *Surface* 和 *Volume* sources，这可以是 *Sphere*、*Ellipsoid*、*Cylinder* 或 *Para*。默认 source 是 *Point* source，因此 *Shape* 未设置为上述任何类型。每个形状都有自己的参数：

    /gate/source/NAME/gps/shape Cylinder
    /gate/source/NAME/gps/radius 1. cm
    /gate/source/NAME/gps/halfz 1. mm

在前面的命令中，source 是一个半径为 1 厘米、长度为 2 毫米的圆柱体。很多时候，给出的是半长而不是全长。

- 要定义圆，应设置半径 (*radius*)。 （实际上它并不是一个真正的圆，而是一个圆盘）。
- 要定义圆环，应给出内半径 (*radius0*) 和外半径 (*radius*)。
- 要定义椭圆形、正方形或矩形，必须给出沿 x (*halfx*) 和 y (*halfy*) 的半长。
- 要定义球体，只需指定半径 (*radius*)。
- 要定义椭球体，必须给出 x (*halfx*)、y (*halfy*) 和 z (*halfz*) 的半长。
- 要定义其轴沿 z 轴的圆柱体，只需指定半径 (*radius*) 和 z 半长 (*halfz*)。
- 要定义平行六面体，必须给出 x (*halfx*)、y (*halfy*) 和 z (*halfz*) 半长以及角度 alpha (*paralp*)、theta (*parthe*) 和 phi (*parphi*)。

<a id="定义-source-的位置"></a>
### 定义 source 的位置

source分布的位置可以使用以下方式定义：

    /gate/source/NAME/gps/centre 1. 0. 0. cm

在该示例中，source 分布的中心沿 x 轴偏离中心 1 厘米。

<a id="source的移动"></a>
### source的移动

<a id="附加到volume"></a>
#### 附加到volume

source 可以附加到 volume：

    /gate/source/[Source name]/attachTo   [Volume Name]

如果volume在simulation期间移动，则source与volume一起移动。请注意，将 source 附加到 volume 时，source 的位置将相对于 volume 进行。

<a id="限制source"></a>
#### 限制source

**注意：这是移动 source 的旧方法。这是非常低效的。请考虑改用“附加到volume”方法。**

为了定义运动中的sources，source分布必须被限制在Geant4volume中。此volume 将使用本手册第 4 章中所述的常用GATE 命令进行动画处理。

命令：

    /gate/source/NAME/gps/confine NAME_phys

指定发射必须限制在 Geant4 几何形状的 volume 内。在这种情况下，发射分布是一般粒子Source（GPS）和Geant4volume的交集。 Geant4 volume 必须由其物理 volume 名称指定：GATEname + '\_phys'。

应该注意的是，约束会减慢simulation的速度，约束volume必须与GPS形状相交，并且约束volume与GPS形状相比不得太大。

移动source的完整示例可以在SPECT基准或下面的宏中找到：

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

<a id="示例-两个伽玛"></a>
#### 示例：两个伽玛

以下示例提供了一个插入背对背类型的点source的脚本：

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

<a id="定义感冒source"></a>
### 定义感冒source

要在体模中定义冷（i.e.无活动）volume，可以使用专用命令。

命令：

    /gate/source/NAME/gps/Forbid Volume_Name

以下示例说明了如何使用此选项。首先，您必须定义一个 volume 来定义冷区域：

    /gate/world/daughters/name cold_area
    /gate/world/daughters/insert cylinder
    /gate/cold_area/vis/forceWireframe
    /gate/cold_area/vis/setColor green
    /gate/cold_area/geometry/setRmax 3.0 cm
    /gate/cold_area/geometry/setHeight 1. cm

然后你用禁止命令描述你的source：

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

请务必记住，必须在使用 Forbid 命令之前执行 /gate/run/initialize 命令，因为幻影几何图形只有在初始化后才可用。

<a id="可视化source"></a>
### 可视化source

要检查 sources 是否位于几何图形中的正确位置，可以使用以下命令：

    /gate/source/[Source name]/visualize

以及实时查看器（e.g.OpenGL）。为了可视化 source，Gate 将在 source 内随机选取一定数量的点，并将它们与几何图形一起显示在屏幕上。完整的语法是：

    /gate/source/[Source name]/visualize count color size

其中 name 是 source 的名称，count 是要选取的随机点的数量（必须为 \> 0 和 \<= 10000），color 是分配给这些点的颜色（有效颜色为：白色、灰色、灰色、黑色、红色、绿色、蓝色、青色、品红色、黄色），而 size 是每个点的屏幕尺寸（以像素为单位）（必须为 \> 0 和 \<= 20）。

根据source的大小和形状，可能需要更多或更少的点。

- 例子：

      /gate/source/backgroundSource/visualize 2000 yellow 3
      /gate/source/hotRegion/visualize 5000 red 2

<a id="强度"></a>
### 强度

如果添加了多个sources并且未定义任何活动，用户可以使用强度来定义source优先级。高强度对应于高优先级。对于每个事件，考虑到每个 sources 的强度，随机选择 source：

    /gate/source/MyBeam/setIntensity [value]

<a id="笔形光束source"></a>
## 笔形光束source

> [!WARNING]
> 在GATE 9.2之前，由于笔形光束source中存在未初始化的变量，时间列不会产生可用的输出。
>
> 这也会影响中子的simulation，它可能会部分或全部从运行的所有事件中被切断。
>
> 如果您依赖全局事件时间或中子 simulation，请确保使用 GATE 9.2 或更新版本。

simulationsource可以是笔形光束。该source允许表征具有能量和光学特性的粒子束。该光束可用于例如表征在无源光束线中相互作用的临床光束或表征来自主动扫描光束传输系统的光斑。

创建source：

    /gate/source/addSource [Source name] PencilBeam

人们可以选择用于笔形束的粒子类型（质子、电子等）：

    /gate/source/  [Source name]  /setParticleType [particle_type]

或者，可以通过将粒子类型定义为“GenericIon”，然后指定要生成的离子的粒子参数来定义特定类型的离子：Z：AtomicNumber，A：AtomicMass，Q：离子电荷（以 e 为单位），E：激发能量（以 keV 为单位）。作为示例，给出了 C12 离子束的定义：

    /gate/source/  [Source name]  /setParticleType GenericIon
    /gate/source/PBS/setIonProperties 6 12 6 0

source 的能谱是高斯分布的，由平均能量和标准差定义：

    /gate/source/ [Source name] /setEnergy [mean_energy] [Unit]
    /gate/source/ [Source name] /setSigmaEnergy [energy_standard_deviation] [Unit]

source位置可以设置如下：

    /gate/source/ [Source name] /setPosition [Pos_X Pos_Y Pos_Z] [Unit]

笔形光束形状为高斯光束。光斑尺寸可以由 x 和 y 方向上的正态概率密度函数的标准偏差来定义。光束默认方向为 +z：

    /gate/source/ [Source name] /setSigmaX [spot_size_X] [Unit]
    /gate/source/ [Source name] /setSigmaY [spot_size_Y] [Unit]

光束的特征还在于它的发散度：XoZ 平面中的 Theta 和 YoZ 平面中的 Phi。光束发散度由正态概率密度函数的标准差定义：

    /gate/source/ [Source name] /setSigmaTheta [divergence_Theta] [Unit]
    /gate/source/ [Source name] /setSigmaPhi [divergence_Phi] [Unit]

光斑尺寸和发散度（在两个平面中）之间的相关性由光束发射率来表征。光束发射率由正态概率密度函数的标准偏差定义。光束的发射率必须低于（或等于）椭圆相空间面积：\[Emittance_X_Theta\] \<= Pi\* \[divergence_Theta\] \* \[spot_size_X\] 和 \[Emittance_Y_Phi\] \<= Pi\* \[divergence_Phi\] \* \[spot_size_Y\]。

请注意，对于发射度，单位无法选择，必须为“mm\*mrad”：

    /gate/source/ [Source name] /setEllipseXThetaEmittance [Emittance_X_Theta] mm*mrad
    /gate/source/ [Source name] /setEllipseYPhiEmittance [Emittance_Y_Phi] mm*mrad

定义光束参数时，可以通过将“RotationNorm”设置为“正”（对于会聚光束）或“负”（对于发散光束）来定义两个计划（XoZ和YoZ）中的光束会聚或发散：

    /gate/source/ [Source name] /setEllipseXThetaRotationNorm [negative or positive]
    /gate/source/ [Source name] /setEllipseYPhiRotationNorm [negative or positive]

用户还可以通过沿 x、y 和 z 轴旋转光束来定义光束方向，默认为 +z (0 0 1)。例如，要将光束方向绕 x 轴旋转 90°：

    /gate/source/ [Source name] /setRotationAxis 1 0 0
    /gate/source/ [Source name] /setRotationAngle 90 deg

仅可打开 TestFlag 进行 source 的高级测试。它提供额外的输出：

    /gate/source/ [Source name] /setTestFlag true

模拟的粒子数量使用常规命令定义：

    /gate/application/setTotalNumberOfPrimaries [number_of_primaries]

**例子**

在以下示例中，我们定义了 180 MeV 质子束，能量扩散为 1 MeV。光束是不对称且会聚的。方向为-Y：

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

**笔形光束source坐标系**

![Figure 3: PBS coordinate](../figures/PBS-coordinate.jpg)

*PBS坐标*

<a id="tps笔形光束source"></a>
## TPS笔形光束source

simulation的source可以是一堆笔形梁。此source 的设计是为了允许主动光束扫描传输技术的真实治疗计划simulation。

为了更实际地了解source，请用户执行TPSsource验证程序，可在Gate的GATE-RTion分支的GitHub[GateContrib](https://github.com/OpenGATE/GateContrib)中使用。

创建source：

    /gate/source/addSource [Source name]  TPSPencilBeam

人们可以选择用于笔形束的粒子类型（质子、电子等）：

    /gate/source/ [Source name] /setParticleType [particle_type]

或者，可以通过将粒子类型定义为“GenericIon”，然后指定要生成的离子的粒子参数来定义特定类型的离子：Z：AtomicNumber，A：AtomicMass，Q：离子电荷（以 e 为单位），E：激发能量（以 keV 为单位）。作为示例，给出了 C12 离子束的定义：

    /gate/source/  [Source name]  /setParticleType GenericIon
    /gate/source/PBS/setIonProperties 6 12 6 0

治疗计划由一个或多个区域组成，每个区域由龙门架角度和具有不同能量、方向、重量等的笔形光束集合来描述。用户必须选择simulation的“计划描述文件”：

    /gate/source/ [Source name] /setPlan [plan_description_file]

通过使用“setAllowedFieldID”或“setNotAllowedField”命令的设置，可以同时模拟所有字段或仅模拟其中的某些字段。在下面的示例中，将模拟除字段 \[field_ID_3\] 之外的所有字段：

    /gate/source/ [Source name] /setNotAllowedFieldID [field_ID_3]

在下面的示例中，仅模拟字段 \[field_ID_3\]：

    /gate/source/ [Source name] /setAllowedFieldID [field_ID_3]

如果选择了单个交付字段，也可以在该字段中选择特定层：

    /gate/source/ [Source name] /setAllowedFieldID [field_ID]
    /gate/source/ [Source name] /selectLayerID [n; n=0 being the first layer]

如果选择单个字段和单个层进行交付，也可以在该字段中选择特定点：

    /gate/source/ [Source name] /setAllowedFieldID [field_ID]
    /gate/source/ [Source name] /selectLayerID [n; n=0 being the first layer]
    /gate/source/ [Source name] /selectSpotID [m; m=0 being the first spot of that layer]

在“计划描述文件”中，每个单个点的特征在于其在治疗等中心点的位置以及其重量或计量重量（强度）。在某些情况下，“处理计划文件”中提供的点计量重量直接对应于颗粒数量N（第一种情况）。在这种情况下，用户应使用以下命令：

    /gate/source/ [Source name] /setSpotIntensityAsNbIons true

在其他情况下，“处理计划文件”中提供的点计量重量对应于多个监控单元MU（或计数），并且MU和粒子数量N之间的关系必须插入simulation（第二种情况）中。在这种情况下，用户应使用以下命令，并将校准曲线 (N/MU) 的多项式描述作为能量 E 的函数提供到“source 描述文件”（默认选项）中：

    /gate/source/ [Source name] /setSpotIntensityAsNbIons false

可以以相同的概率（平坦生成）或通过考虑点强度（概率密度函数）随机地模拟每个点。强烈建议使用第二个选项（为了提高效率）并默认使用。如果选择第一个选项，则每个点的强度将设置为 1，并且每个点的评分将按初始点强度进行加权。可以通过将“FlatGenerationFlag”分别设置为 true 或 false 来选择第一个或第二个选项：

    /gate/source/ [Source name] /setFlatGenerationFlag [true or false]

治疗计划中每个点的交付可以根据点强度（默认选项）进行排序（从“治疗计划文件”中读取的第一个点到最新的点）或随机（i.e.以随机方式）：

    /gate/source/ [Source name] /setSortedSpotGenerationFlag [true or false]

使用“source描述文件”计算所交付的每个单笔形光束的物理属性。该文件由一组多项式方程组成，允许用能量定义每个笔形光束的物理和光学属性，以及作为能量函数的校准 N/MU（如果选项 setSpotIntensityAsNbProtons 设置为 false）。笔形光束属性如前一节“笔形光束source”中所述：

    /gate/source/ [Source name] /setSourceDescriptionFile [source_description_file]

照射系统可以用会聚光束或发散光束进行调谐。默认情况下，系统被定义为发散：

    /gate/source/ [Source name] /setBeamConvergence [true or false]

在某些情况下，可能一个轴发散而另一轴收敛（或反之亦然）。以下选项允许单独设置光束的会聚/发散属性：

    /gate/source/ [Source name] /setBeamConvergenceXTheta [true or false]
    /gate/source/ [Source name] /setBeamConvergenceYPhi [true or false]

描述光束能量分布的多项式函数可以以平均能量的百分比（默认选项）或绝对MeV的形式提供：

    /gate/source/ [Source name] /setSigmaEnergyInMeVFlag [true or false]

仅可打开 TestFlag 进行 source 的高级测试。它提供额外的输出：

    /gate/source/ [Source name] /setTestFlag true

模拟的粒子数量使用常规命令定义：

    /gate/application/setTotalNumberOfPrimaries 10

**例子**

以下示例显示如何根据以下 2 个输入文件模拟质子治疗计划：“MyPlanDescriptionFile.txt”和“MySourceDescriptionFile.txt”。光束被认为是会聚的，光斑强度定义为质子数：

    /gate/source/addSource PBS TPSPencilBeam
    /gate/source/PBS/setParticleType proton
    /gate/source/PBS/setPlan MyPlanDescriptionFile.txt
    /gate/source/PBS/setNotAllowedFieldID 1
    /gate/source/PBS/setFlatGenerationFlag false
    /gate/source/PBS/setSourceDescriptionFile MySourceDescriptionFile.txt
    /gate/source/PBS/setSpotIntensityAsNbIons true
    /gate/source/PBS/setBeamConvergence true
    /gate/application/setTotalNumberOfPrimaries 10

**关于“source_description_file”**

它包含 source 到等中心点的距离，以及扫描磁体到 x 和 y 方向等中心点的距离。这些参数允许计算用户定义的source位置（喷嘴入口或出口）处的每个单笔形光束的位置和方向。它包含 9 个多项式方程：2 个描述能量属性（以 MeV 为单位的平均能量和以 % 或 MeV 为单位的能量扩散），6 个描述光束的光学属性（以 mm 为单位的光斑尺寸，以 rad 为单位的光束发散度，以 mm.rad 为单位的光束发射率；每个在 x 和 y 方向），1 个以每个监视器单元的粒子数 (N/MU) 为单位描述光束监视器校准。多项式是系统能量的函数，可在每个笔形光束的“计划描述文件”中读取。对于每个多项式，必须给出多项式阶数，然后给出多项式参数。例如，对于二阶多项式 (ax² + bx + c)，必须给出多项式阶数：2，然后按此顺序给出 a、b 和 c 参数。请注意，他们无法选择不同多项式所使用的单位！请查看 source 代码中的示例“example_Radiotherapy/example5”。警告，可以通过直接在 source 描述文件中的多项式阶数之前添加“%”或“PERCENT”或“百分比”或“MeV”，直接覆盖source描述文件中的能量扩散（%或MeV）的定义。

**关于“plan_description_file”**

它包含有关计划的许多信息，但 simulation 并未考虑所有信息，例如分数的数量。这些附加信息可能会在进一步的版本中使用。请查看示例“example_Radiotherapy/example5”和“Gate/examples/example_Radiotherapy/example5/data/PlanDescriptionToGATE.txt”文件。警告，计划描述文件中未使用的字段无法删除。文件的主要参数是场数、每个场的龙门架角度、每个场每层的能量、每层中的点数量、每层每个点的点描述（等中心点在 x 和 y 方向上的位置和强度）。

**TPS 笔形光束 source 与笔形光束 Source** 相关的坐标系

笔形光束source（PBS）根据IEC坐标系设置； i.e。光束方向 +Z，X 和 Y 方向的光斑位置（见下图）

![Figure 4: TPS coordinate](../figures/TPS-coordinate.jpg)

*TPS坐标*

TPS PencilBeam source (TPS) 由PencilBeam sources 和DICOM 图像坐标系的集合组成，如图所示。两个sources（从IEC坐标到DICOM坐标）之间的关系总结如下表：

|  | PBSsource（+X，+Y，+Z） |
|------------|-------------------------|
| 龙门架 0 | TPSsource（+X，+Z，+Y） |
| 龙门90 | TPSsource（+Y，+Z，-X） |
| 龙门180 | TPSsource（-X，+Z，-Y） |
| 龙门270 | TPSsource（-Y，+Z，+X） |

PBSsource

**激活的默认选项：SUMMARY**

| TPSsource特性 | 默认激活选项 | 相关命令 |
|----|----|----|
| 点重（强度） | 监控单元数量 (MU) | setSpotIntensityAsNbIons false |
| 剂量评分权重 | 设置为 1 | setFlatGenerationFlag false |
| 现货发货 | 随机（随机时尚） | setSortedSpotGenerationFlag false |
| 光束会聚 | 发散型 | setBeamConvergence false |
| 光束能量扩散\* | 百分比 | setSigmaEnergyInMeVFlag false |

激活的默认选项

*\*警告：它可以根据您的source描述文件被覆盖！*

<a id="快速y90source"></a>
## 快速Y90source

*fastY90 source 将成为 GATE 版本 8.0 的一部分，但它也可用于 GATE 7.2 的开发版本，自 2016 年 6 月起可在 GitHub 上使用*

*fastY90* source 可用于模拟 Y90 sources 的 PET 或 SPECT 成像。 *fastY90* source 不是模拟发射的 β 粒子的完整电子传输，而是使用预先计算的轫致辐射内核来直接生成光子以加速 simulation。请注意，由于内核是使用水中的点 source 计算的，因此使用此 source 的模拟仅对水中或具有相似密度和 Zeff 的材料内的sources 建模有效。为了获得精确的simulation，衰减介质还必须稍微超出source的范围几毫米。尽管预先计算的核的半径为 12 毫米，但超过 95% 的轫致辐射是在 source 的 6 毫米范围内产生的，如果仅考虑较高能量的轫致辐射，则比例更高。

*fastY90* 模型包括由内部电子对产生（0+/0+ 跃迁）产生的正电子，但不包括 2.186 MeV 伽玛（2+/0+ 跃迁）。

要使用 fastY90 source：

    /gate/source/addSource mySource fastY90

通过在轫致辐射生成中添加低能量截止，可以进一步加快 *fastY90* source 的模拟，从而有效地忽略那些能量太少而无法在成像中发挥任何作用的轫致辐射光子。例如：

    /gate/source/mySource/setMinBremEnergy  50 keV

Y90 衰变产生的正电子的分布率约为 31.86 ppm。尽管模型默认为此值，但可以通过 setPositronProbability 命令对其进行修改（例如，出于测试目的）：

    /gate/source/mySource/setPositronProbability  0.00003186

**使用带有 fastY90 source** 的体素化分布

*fastY90* source 可与体素化分布一起使用。体素化分布必须采用 Interfile 格式，并具有至少包含数据文件名称、矩阵大小和比例因子的头文件：

    /gate/source/mySource/loadVoxelizedPhantom tia_map.h.hdr

    !INTERFILE :=
    !name of data file :=tia_map.v
    matrix size[1] := 256
    matrix size[2] := 256
    matrix size[3] := 147
    scale factor (mm/pixel) [1]:= 1.91
    scale factor (mm/pixel) [2]:= -1.91
    scale factor (mm/pixel) [3]:= -2.00

数据文件必须是包含 IEEE 32 位浮点格式数据的原始二进制文件。体素化分布将在内部进行缩放，以创建 source 几何形状的 3D 概率图，但与任何其他 source 一样，总活动由 setActivity 命令设置。默认情况下，体素化的 source 的位置将以原点为中心。体素化分布的位置也可以使用 setVoxelizedPhantomPosition 命令来更改，以指定数据文件中第一个像素的位置：

    gate/source/mySource/setVoxelizedPhantomPosition -3.5 6.0 -10.0 cm

<a id="extendedvsource"></a>
## ExtendedVSource

*ExtendedVSource* 是基本GATE 的VSource 类的扩展，它提供了正电子衰变的模型。

VSource source 的所有属性均由ExtendedVSource 继承。

提供两个正电子素衰变通道：双光子衰变（顺正电子素 (pPs) 衰变）和三光子衰变（正正电子素 (oPs) 衰变）。此外，还可以在衰减模型中添加去激励（即时）伽玛。

<a id="创建source-2"></a>
### 创建source

要创建source，请使用命令：

    /gate/source/addSource NAME Extended

并选择型号：

    /gate/source/NAME/setType MODEL

有 4 种可能的模型：

- **sg** - 单光子发射
- **pPs** - pPs 衰变产生的双光子发射
- **oPs** - oPs 衰变产生的三光子发射
- **Ps** - 混合发射（来自 oPs 和 pPs 衰变的混合光子发射）

此外，还可以添加即时伽马发射（在去激励期间发射伽马）。

为此，请使用命令：

    /gate/source/NAME/setEnableDeexcitation true
    /gate/source/NAME/setPromptGammaEnergy ENERGY UNIT

*ENERGY* 是浮点数，*UNIT* 是能量单位（eV、keV、MeV、...）

<a id="其他命令"></a>
### 其他命令

对于所有型号，都可以使用以下命令：

- **setFixedEmissionDirection** - 设置单个伽玛或提示伽玛的固定发射方向：

      /gate/source/NAME/setFixedEmissionDirection X Y Z

- **setEnableFixedEmissionDirection** - 设置启用/禁用单个伽玛或提示伽玛的固定发射方向：

      /gate/source/NAME/setEnableFixedEmissionDirection true

对于 **sg** 模型，有一个专用命令来设置发射光子能量 **setEmissionEnergy**：

    /gate/source/NAME/setEmissionEnergy ENERGY UNIT

可以为以下模型设置正电子平均寿命：**pPs**、**oPs** 和 **Ps**。真空中的平均寿命值用作默认值。每个事件的生命周期是从指数分布中随机选择的。每个湮灭伽玛的时间都会增加该值。要设置平均正电子寿命，请使用命令 **setPostriumLifetime**：

    /gate/source/NAME/setPostroniumLifetime POSITRONIUM TIMEVALUE TIMEUNIT

其中 *POSITRONIUM* 是正电子素类型的名称（pPs 或 oPs），*TIMEVALUE* 是浮点数，*TIMEUNIT* 是时间单位（ns、ps、...）。

对于 **Ps** 模型，需要定义 pPs 和 oPs 衰变发射光子的分数（标准化为 1）。用户必须定义​​一种正电子素的分数 - 第二种正电子素将自动计算。为此，请使用命令 **setPositroniumFraction**：

    /gate/source/NAME/setPositroniumFraction POSITRONIUM PROBABILITY

其中 *POSITRONIUM* 是正电子素类型的名称（pPs 或 oPs），*PROBABILITY* 是 0 到 1 范围内的浮点数。

<a id="专设分支机构"></a>
### 专设分支机构

对于此source，在 **Hits** 树中提供了 3 个附加分支：

- **gammaType** - 描述伽玛的类型
- **sourceType** - 描述source类型
- **decayType** - 描述正电子素的衰变通道从哪个通道发射伽马

Int 是存储在所有三个分支中的值类型。每个分支中的值的含义如下表所示

| 价值 | 描述 |
|-------|------------------------------------------------|
| 0 | ExtendedVSource 未发射光子/粒子 |
| 1 | 单光子（由 sg 模型发射） |
| 2 | 湮灭伽马 |
| 3 | 瞬发伽玛 |

gammaType 分支中值的描述

| 价值 | 描述 |
|-------|---------------------------------|
| 0 | 不是 ExtendedVSource 的 source |
| 1 | 单伽马发射器（sg 型号） |
| 2 | 仲正电子铵 (pPs) |
| 3 | 正正电子铵 (OPS) |

sourceType 分支中值的描述

| 价值 | 描述 |
|----|----|
| 0 | 未知的衰变 |
| 1 | 标准衰减通道（pPs--\>2 gamma，ops--\>3 gamma） |
| 2 | 去激励和衰减通道（pPs--\>2 gamma + 提示，oPs--\>3 gamma + 提示） |

DecayType 分支中值的描述

<!-- Source: voxelized_source_and_phantom.rst -->

<a id="voxelizedsource和幻影"></a>
# Voxelizedsource和幻影

<div class="contents" 深度="15" local="">

目录

</div>

<a id="介绍-2"></a>
## 介绍

Voxelizedsource和体模的目的是使用数字体模或患者数据作为非均匀拟人衰减图或发射sources以便模拟并再现真实的采集。

自首次公开发布以来，GATE 能够读取以各种图像文件格式存储的数字体模或临床数据，以便允许用户从这些体素化体模和 sources 中读取衰减图或发射数据。

要读取体素化几何图形，GATE 需要用于描述材料的文本文件（例如AttenuationRange.dat）以及以以下格式之一存储的 3D 图像：**ASCII**、**Interfile**（8 位、16 或 32 位有符号和无符号，以及 32 或 64 位实数）、**分析**、**MetaImage** 和**DICOM**。文本文件必须提供多个细分，定义与每个细分相关的间隔，并附加相关的材料名称。

AttenuationRange.dat 文件示例：

    # Number of subdivisions
    3
    # Define the intervals and attach a correlated material
    0 10 Air
    11 200 Water
    201 255 SpineBone

要读取体素化的sources、GATE，需要一个用于描述活动级别的文本文件（例如ActivityRange.dat）以及以以下格式之一存储的 3D 图像：**ASCII**、**文件间**（8 位、16 位或 32 位有符号和无符号以及 32 位或 64 位实数）、**分析**、 **MetaImage** 和 **DICOM**。文本文件必须提供多个细分，定义与每个细分相关的间隔，并将它们附加到相关活动（以 Bq 为单位）。扩展体素化sources图像文件格式的可能性仍在开发中。

ActivityRange.dat 文件示例：

    # Number of subdivisions
    6
    # Define the intervals and attach a correlated activity (in Bq)
    200 210 1.
    211 220 3.
    221 230 5.
    231 240 10.
    241 250 20.
    251 255 40.

<a id="voxelized幻影"></a>
## Voxelized幻影

<a id="体素化几何描述"></a>
### 体素化几何描述

要将数字体模或患者数据导入为体素化几何图形，GATE 使用特殊的“导航器”算法，可以快速跟踪从体素到体素的粒子。有几个可用的导航器。对于大多数用途，我们建议使用“\*\*ImageNestedParametrisedVolume\*\*”。

<a id="常规参数化方法"></a>
#### 常规参数化方法

自Geant4.9.1起，一种新的导航算法（称为常规导航）可用于跟踪体素化volumes中的粒子。常规导航算法执行快速直接相邻体素识别，而不需要大量内存开销。这是所实施的常规导航算法加速的主要source。此外，共享相同材料的体素之间的边界可以忽略。使用此选项，几何结构仅限制在具有不同材料的体素之间的边界处的跟踪，从而显着减少传播步骤的数量。常规导航器使用一种新算法，仅针对实际体素的邻居执行此搜索。因此，由于体素的数量很大，因此它大大减少了搜索所花费的时间。它还包括一个名为 ComputeStepSkippingEqualMaterials 的新方法；当遇到边界时，导航器会搜索它应该进入的下一个体素，并检查其材质是否与实际材质相同。如果是这种情况，则直接再次调用该方法，而不通过导航器管理器加载下一个体素的新属性等。因此材料越少，simulation就越快。总之，使用常规导航器节省的时间直接取决于体素的数量以及体素化模型中包含的不同材料的数量。在使用精细采样的模型定义模拟PET采集（3种不同的材料：空气、水、骨骼）时获得了更好的加速因子。在这些情况下，该系数可能约为 3。但无论如何，即使使用许多不同的材质，该导航器也始终比使用较旧的导航器（例如parameterizedBoxMatrix 或compressedMatrix）更快。这就是为什么这些导航器仍然逐渐被弃用的原因。

此外，由于SkipEqualMaterials方法可以导致更少的G4steps，人们可能想要在每个边界强制执行步进过程。在这种情况下，可以使用以下命令停用该方法：

    /gate/world/anyname/setSkipEqualMaterials 0

此外，粒子追踪的效果也将不可避免地降低。

<a id="嵌套参数化方法"></a>
#### 嵌套参数化方法

自 6.1 版起，在 Geant4 中创建参数化 volumes 的另一种方法是使用嵌套参数化和相应的导航算法，该方法已在 GATE 中提供。基于参数化方法，该方法允许GATE在内存中存储单个体素表示，并在导航期间在运行时动态改变其位置和组成。该方法的主要优点是内存空间效率高。在重用与参数化volume相同的机制的同时，嵌套表示还沿着三个主要方向分割 3D volume，从而允许对相邻体素进行对数查找。嵌套方法假设几何形状具有相同形状和尺寸的volumes的三维规则声誉，volumes之间没有间隙，并且这种volumes的材料根据位置而变化。可以顺序使用第一轴和第二轴的副本，然后沿第三轴使用一维参数化，而不是直接三维参数化volume。这种方法需要更少的内存访问和几何优化消耗，并为超大数量的体素提供更快的导航。使用嵌套表示，图像被分割成均匀成分的子volumes，它们是平行六面体，具有体素大小或更大。主要缺点是，即使两个相邻的平行六面体共享相同的内容，所有粒子都被迫停在所有平行六面体的边界处，从而产生补充步骤和额外的时间成本。由于人体器官远非平行六面体，因此这种人工步骤经常发生。

<a id="区域化参数化方法"></a>
#### 区域化参数化方法

最近，一些GATE开发人员提出了一种用于蒙特卡罗模拟的体素化几何中有效粒子传输的新方法，特别是用于计算放射治疗的CT图像中的剂量分布。所提出的方法基于名为分段volume的隐式volume表示，加上经过调整的分段程序和距离图，允许他们最大限度地减少边界交叉的数量，从而减慢simulation的速度。在GATE内实施之前，该方法是使用GEANT4工具包开发的，并与其他四种方法进行了比较：每个体素一个框、参数化volumes、基于八叉树的volumes和嵌套参数化volumes。对于每种表示，他们比较了剂量分布、时间和内存消耗。所提出的方法使他们能够将计算时间减少多达 15 倍，同时保持较低的内存消耗，并且无需对运输引擎进行任何修改。加速与几何复杂性和使用的不同材料的数量有关。他们获得了最佳的步数，并删除了共享相似材料的相邻体素之间的所有不必要的步数。然而，每一步的成本都增加了。当步骤的数量不能足够减少时，例如由于大量的材料边界，这种方法被认为是不合适的。因此，优化内存中图像的表示可能会提高计算效率。

**警告**。在某些情况下，例如剂量分布的计算，可能需要StepLimiter以避免太大的步长。如有疑问，请使用ImageNestedParametrisation。

<a id="虚拟互动"></a>
#### 虚拟互动

**重要提示：** 到目前为止，此方法仅在使用 Interfile reader 的 GATE v7.0 版本中可用。

详细信息请参考虚拟交互部分

<a id="体素化模型的描述"></a>
### 体素化模型的描述

GATE V7.0 中提供了用于体素化模型的常规、嵌套和区域化参数化方法及其相应的导航算法。请注意，到目前为止，他们当前的实现不支持基于每种材料的体素可视化属性。

要使用上述三种方法中的任何一种创建参数化幻像对象，可以使用相应的命令行，如下所示：

    /gate/world/daughters/name anyname 
    /gate/world/daughters/insert  ImageRegularParametrisedVolume

或者：

    /gate/world/daughters/name anyname 
    /gate/world/daughters/insert ImageNestedParametrisedVolume

或者：

    /gate/world/daughters/name anyname 
    /gate/world/daughters/insert ImageRegionalizedVolume

所有这三种方法都支持以各种图像文件格式存储的 3D 图像，这些图像文件格式是根据其扩展名自动定义的：

- ASCII
- 文件间格式：标头 .h33 + 原始图像 .i33
- 分析格式： header .hdr + raw image .img
- MetaImage 格式：标题。 mhd + 原始图像.raw
- DICOM 格式：一系列 .dcm 文件

<a id="转换为材料定义"></a>
#### 转换为材料定义

无论选择哪种导航算法，图像灰度到材质定义的转换均按如下方式执行：

当已在GateMaterials.db文件中定义时，使用范围转换器（与提供标签值的图像一起使用）或单位到材料转换描述符（与提供标签或HU值的图像一起使用）将适当的材料属性分配给每个体素编码值。

<a id="范围转换器"></a>
##### 范围转换器

范围转换器读取的表具有规定的格式。

第一行定义材质细分的数量（i.e.后续行的数量）。以下几行描述了与每个细分（i.e材质）关联的编码值（位或分段值）的间隔（i.e范围），后跟材质名称。特定材质将分配给值落在材质范围内的每个体素。

人们可以在范围转换器内继续指定可见性布尔值（true 或 false）和颜色属性值（红色、绿色、蓝色分量和透明度系数），就像使用以前的 GATE 版本时所做的那样。然而，如前所述，到目前为止，三种新参数化方法中任何一种的当前实现都不支持基于每种材料的体素可视化属性，因此阻止了体素化模型的显示。

范围转换表的示例（例如AttenuationRange.dat）：

    4 
    0 0 Air false 0.0 0.0 0.0 0.2
    4 4 Water true 1.0 0.0 1.0 0.2
    5 5 Water true 0.0 1.0 0.0 0.2
    6 15 SpineBone true 0.0 0.0 1.0 0.2

在此示例中，材质细分数为 4。材质空气分配给值为 0 的像素，水分配给值为 4 和 5 的像素，SpineBone 分配给值为 6 到 15 之间的像素。

<a id="单位到材料转换描述符"></a>
##### 单位到材料转换描述符

单位到材料转换描述符是一个简单的文本文件，包含三列：标签或HU_start、标签或HU_end和material_name。它允许将材质与图像中的每个标签或HU体素编码值相关联。该文本文件可以手动编写或使用自动方法生成，特别是对于 HU 值（请参阅`for_rt_applications_only_automated_hu_stoichiometric_calibration-label`）

单位到材料转换描述符的示例（例如AttenuationRange.dat）：

    6 
    0 1  Air
    1 4  Water
    4 6  Bone
    6 16 SpineBone

在此示例中，材质“空气”分配给值为 0 的像素，“水”分配给值为 1 到 3 和 4 到 5 之间的像素，SpineBone 分配给值为 6 到 15 之间的像素。

<a id="体素化模型描述宏示例"></a>
#### 体素化模型描述宏示例

例子：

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

文件间格式标头示例：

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

使用这样的图像读取器，可以将数字体模或患者数据读入体素化的衰减几何形状。此外，当敏感探测器 (phantomSD) 与该模型关联时，系统可以检索有关该 volume 内的康普顿和瑞利相互作用的信息。

![Figure 1: Attenuation map](../figures/Attenuation_map.jpg)

*数字霍夫曼模型的衰减图（左：数据 - 右：转换为材料定义后）。*

<a id="仅适用于rt应用-自动hu化学计量校准"></a>
#### 仅适用于RT应用：自动HU化学计量校准

要生成 HU（体素值）和材质之间的对应关系，您可以使用以下命令：

    /gate/HounsfieldMaterialGenerator/SetMaterialTable                  data/Schneider2000MaterialsTable.txt 
    /gate/HounsfieldMaterialGenerator/SetDensityTable                   data/Schneider2000DensitiesTable.txt
    /gate/HounsfieldMaterialGenerator/SetDensityTolerance               0.1 g/cm3
    /gate/HounsfieldMaterialGenerator/SetOutputMaterialDatabaseFilename data/patient-HUmaterials.db
    /gate/HounsfieldMaterialGenerator/SetOutputHUMaterialFilename       data/patient-HU2mat.txt
    /gate/HounsfieldMaterialGenerator/Generate

在这种情况下，您需要提供：

- “Schneider2000MaterialsTable.txt”校准文本文件允许将HU范围分割成多种材料（参见\[Schneider2000\]）。
- “Schneider2000DensitiesTable.txt”校准文本文件，指示HU和质量密度（g/cm3）之间的关系。它通常是通过您的CT扫描仪的校准给出的。请务必注意，您提供的密度值必须与您声明的 HU 值相匹配，因此，如果您为材料设置初始 HU 值，则还必须提供初始密度值。一个常见的错误是您提供了平均密度，使得 Gate 在执行插值时高估了它，所以要小心。
- 参数“DensityTolerance”允许用户定义密度公差。即使可以为每个不同的HU生成新的Geant4材料（原子组成和密度），也会导致不同材料过多，初始化时间较长。因此，我们为属于相同材料范围（在第一个校准表中）的HU范围定义单一材料，并且密度差异小于公差值。
- 生成文件“患者-HUmaterials.db”和“病人-HU2mat.txt”，并且可以与 setMaterialDatabase 和 SetHUToMaterialFile 宏一起使用。

示例可用`gatert-label`

<a id="voxelizedsources"></a>
## Voxelizedsources

自版本 V7.1 以来，读取 GATE 内的体素化 sources 的可能性已得到扩展。它们都要求用户提供以下列格式之一存储的 3D 图像：Interfile（8 位、16 或 32 位有符号和无符号，以及 32 或 64 位实数）、分析、MetaImage 和 DICOM。

<a id="转换为活动值"></a>
### 转换为活动值

使用线性或范围（与体素化模型相同的类型）转换表将灰度图像的每个体素转换为实际活动值。

从体素编码值到活动（示例中的ActivityRange.dat）的范围转换表的示例如下所示：

    3
    4 4   1
    5 5   3
    14 15 5

您可以在其中指定细分或间隔的数量（本例中为 3），后跟间隔定义和附加到每个间隔的相关活动。例如，如果ASCII文件中对于给定体素的数字在14和15之间，则该体素的活动被设置为5.Bq。由此产生的体素化source具有离散数量的活动值（初步分割）。

<a id="位置"></a>
### 位置

默认情况下，活动图像放置在“第一季度”，i.e。图像从 0 0 0 mm (x, y, z) 开始放置。这与将volumes放置在Geant4和GATE中不同，其中volumes以其几何中心为中心。为了将活动图像与模型volume对齐，需要进行平移，在最简单的情况下（活动图像具有与volume相同的大小和位置），平移是负方向上volume大小的一半的平移。

然而，当活动图像和volume具有不同的尺寸和/或偏移量时，应将上述平移添加到图像和模型偏移量中，以便正确放置模型和活动图像。

下面的例子：

    #Activity image of 100 100 100 mm with an offset of 50 50 50 mm
    #Phantom volume of 200 200 200 mm with an offset of 0 0 0 mm
    #Phantom placement by GATE will be -100 -100 -100 mm
    #The translation to apply is:
    #translation = (50 50 50) + (0 0 0) + (-100 -100 -100) = (-50 -50 -50)
    /gate/source/activityImage/setPosition -50 -50 -50 mm

注意：读取 .mhd 图像时 GATE 不考虑 Offset 关键字。要在几何中考虑 Offset 关键字，必须应用 /gate/volumeName/geometry/TranslateTheImageAtThisIsoCenter x y z 单位方法。对于source，必须应用方法/gate/source/sourceName/TranslateTheSourceAtThisIsoCenter x y z 单位。这些方法可用于对齐几何图形上的source。

<a id="体素化source描述宏示例"></a>
### 体素化source描述宏示例

InterFile图像中的体素化source描述宏读取为source分布的示例详述如下：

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

使用此图像文件读取器，以ASCII、Interfile、Analyze、MetaImage和DICOM之间的任何图像格式存储的任何数字体模或患者数据都可以作为发射分布读取。然后，活动水平可用于确定每个体素的初级粒子的数量。

`Emission_map`中显示了霍夫曼大脑模型的示例，其中灰度已转换为活动分布。

![Figure 2: Emission map](../figures/Emission_map.jpg)

*来自数字霍夫曼模型的发射图（左：数据 - 右：转换后的活动值）。*

<a id="剂量收集"></a>
## 剂量收集

要收集沉积在体模中的吸收剂量，请使用新的attachVoxelPhantomSD命令（而不是attachPhantomSD）连接体模敏感探测器并添加剂量输出模块：

    /gate/anyname/attachVoxelPhantomSD 
    /gate/anyname/addOutput outputModuleName 

输出模块响应以下命令：

    /gate/output/outputModuleName/saveUncertainty [true|false] 
    /gate/output/outputModuleName/setFileName anyFileName 

输出文件是一个二进制文件（数字格式为 4 字节浮点数），其中包含以 cGy 为单位的吸收剂量。它具有与幻影相同的尺寸。输出模块可选择写入第二个二进制文件，其中包含吸收剂量的不确定性，以 0 到 1 之间的分数表示。不确定性文件也具有与体模相同的尺寸，并且其创建由 saveUncertainty 命令控制。文件名与吸收剂量文件相同，并附加大写 **U**。默认情况下，输出文件名为 **doseMatrix.bin**，并且不会创建不确定性文件。

**例子**：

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

**评论**

根据模型维度，使用参数化BoxMatrix 可能会将内存使用量增加多达 2 倍，并将 CPU 时间增加 5-50。

如果您计划仅收集体模中的剂量，建议您禁用其他类型的输出，例如：

    /gate/output/ascii/disable

![Figure 3: A simple voxellized phantom without transparency](../figures/Image1.jpg)

*不透明的简单体素化模型*

![Figure 4: A simple voxellized phantom with transparency](../figures/Image2.jpg)

*具有透明度的简单体素化模型*

**剂量不确定度计算**

剂量的相对不确定性是按每个体素计算的。令 $`\{d_{i}\} i = 1,...,N`$ 为体素 $`i`$ 中的能量沉积序列，剂量的相对统计不确定性根据 Chetty IJ 等人定义如下。国际放射肿瘤生物学杂志。 2006 年 7 月 15 日；65(4)：1249-59。 [doi：10.1016/j.ijrobp.2006.03.039](https://doi.org/10.1016/j.ijrobp.2006.03.039)。 PMID：16798417。：

$`s=\frac{\sqrt{\frac{1}{N - 1} \lbrack \frac{\sum d_{i}^{2}}{N}-(\frac{\sum d_{i}}{N})^{2}\rbrack}}{\frac{\sum d_{i}}{N}}`$

或简化：

$`s=\frac{1}{\sum d_{i}}\sqrt{\frac{N\sum d_{i}^{2} - (\sum d_{i})^{2}}{N-1}}`$

<a id="体素source和体模的实时运动管理"></a>
## 体素source和体模的实时运动管理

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

标题NCAT_header.h33看起来像：

    !matrix size [1] := 128 
    !matrix size [2] := 128 
    !number format := unsigned integer 
    scaling factor (mm/pixel) [1] := +3.125000e+00 
    scaling factor (mm/pixel) [2] := +3.125000e+00 
    !number of slices := 128 
    slice thickness (pixels) := +3.125000e+00 

对于活动source：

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

activityRange_test.dat 是一个文本文件，如下所示：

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

TimeActivity_Tables.dat 是一个文本文件，如下所示：

    2
    950  lesion.dat
    352  liver.dat

其中值950是衰减图中对应于病变的关键，而352是衰减图中对应于肝脏的关键。

请注意，lesion.dat 是一个文本文件，其中包含病变的时间活动表曲线，如下所述：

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

其中第一列是秒中的时间，第二列是时间 t 时 Bq 中的活动。

<a id="示例-2"></a>
## 示例

您可以在专用于示例的新存储库 (<https://github.com/OpenGATE/GateContrib>) 中找到与使用体素化模型和 source 相关的几个示例。

- [关于如何使用新的体素化方法进行成像应用的完整simulation描述](https://github.com/OpenGATE/GateContrib/tree/master/imaging/PhantomSource/Voxelized_Phantom_Source)

自GATE v7.0 起，这种新方法对于成像和RT 应用都很常见。用户需要执行mainMacro.mac文件才能启动完整的示例。

本例中涉及到的宏文件列表如下：

> - mainMacro.mac
> - MoveVisu.mac
> - VoxelizedPhantom.mac
> - VoxelizedSource.mac
> - MoveVisu.mac
> - Verbose.mac

本应用程序中使用的模型（文件间格式）

> - 原始数据：brain_phantom.i33
> - 头文件：brain_phantom.h33

以及关联的 ASCII 文件，用于转换材料属性和活动值中的幻像体素值

> - range_atten_brain.dat
> - activity_range_brain.dat

- [患者CT图像中的光子束示例](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/Radiotherapy/example2)

两种不同的导航器使用两种材料进行了NestedParameterized和区域化测试。

输出是 3D 剂量分布图（具有相关的不确定性）。

- [MetaImage 和 DICOM 格式之间的比较](https://github.com/OpenGATE/GateContrib/tree/master/imaging/DICOM/mhd-dcm-comparison)

主要的simulation文件的构造如下：

> - main-\[系列名称\]-\[输入格式\].mac
> - \[系列名称\] : ffp, ffs, hfp, hfs
> - \[输入格式\]: mhd, dcm

每个主文件都会生成两个mhd图像：

> - 包含图像密度转储的一个（密度-\[系列名称\]-\[输入格式\].mhd/.raw）
> - 包含图像中沉积剂量的图像（DA-\[系列名称\]-\[输入格式\]-Dose.mhd/.raw）

输入格式之间的比较可以通过 diff 命令进行：

    diff DA-[seriesA]-mhd-Dose.raw DA-[seriesA]-dcm-Dose.raw

<!-- Source: tools_to_interact_with_the_simulation_actors.rst -->

<a id="与simulation交互的工具-actors"></a>
# 与Simulation交互的工具：Actors

<div class="contents" 深度="15" local="">

目录

</div>

Actors 是允许与simulation 交互的工具。它们可以在simulation期间收集信息，例如能量沉积、给定volume中产生的粒子数量等。它们还可以修改simulation的行为。 Actors 在simulation 中使用钩子：运行（开始/结束）、事件（开始/结束）、跟踪（开始/结束）、步骤。

<a id="通用型"></a>
## 通用型

<a id="添加actor"></a>
### 添加actor

使用命令：

    /gate/actor/addActor [Actor Type]  [Actor Name]

<a id="附加到volume-2"></a>
### 附加到volume

告知 actor 附加到 volume \[Volume 名称\]。对于轨迹和步进级别，actor 会针对 volume 内的步进以及在 volume 中创建的轨迹激活。如果未提供附加命令，则在任何 volume 中激活actor。 volume 的子代继承 actor：

    /gate/actor/[Actor Name]/attachTo   [Volume Name]

<a id="保存输出"></a>
### 保存输出

该命令允许将actor的数据保存到文件\[文件名\]。特定行为（格式等）取决于actor的类型：

    /gate/actor/[Actor Name]/save   [File Name]

可以使用以下命令每 N 个事件保存输出：

    /gate/actor/[Actor Name]/saveEveryNEvents   [N]

可以使用以下命令每 N 秒保存一次输出：

    /gate/actor/[Actor Name]/saveEveryNSeconds [N]

<a id="3d-矩阵actor-图像actor"></a>
### 3D 矩阵actor（图像actor）

有些actors，例如`dose_measurement_doseactor-label`，可以根据命中的空间位置将一些信息存储到3D图像（或矩阵）中。用户可以指定 3D 矩阵的分辨率（在这种情况下，大小等于所附volume的边界框的大小）。或者，用户可以指定大小以允许更小的矩阵（永远不会更大）。

- “attachTo”：仅当附加的volume中发生命中时，评分值才会存储在3D矩阵中。如果volume的大小大于3D矩阵，则不会记录发生在矩阵之外的命中。相反，如果 3D 矩阵大于所附的volume，则volume之外的部分将永远不会记录命中（即使发生），因为命中是在volume之外执行的。

- “type”：在Geant4中，当发生击中时，能量沿着阶梯线沉积。步骤由两个位置“PreStep”和“PostStep”定义。用户可以选择actor必须存储信息的位置（edep、剂量...）：它可以位于PreStep（“前”）、PostStep（“后”）、PreStep和PostStep（“中间”）之间的中间位置或从PreStep到PostStep（“随机”）分布。根据矩阵尺寸，该线可以位于单个剂量内或跨越多个剂量。优选的命中类型是“随机”，这意味着沿着该阶梯线计算随机位置，并且所有能量都沉积在包含该点的剂量内。

- 附加的volume可以是体素化图像。因此，评分矩阵volume（剂量）与描述图像的几何体素不同：

      /gate/actor/[Actor Name]/attachTo       waterbox
      /gate/actor/[Actor Name]/setSize        5 5 5 cm
      /gate/actor/[Actor Name]/voxelsize      10 20 5 mm
      /gate/actor/[Actor Name]/setPosition    1 0 0 mm
      /gate/actor/[Actor Name]/stepHitType    random

- 如果您希望剂量actor使用与输入图像完全相同的体素，那么最安全的配置方法是使用*setResolution*。否则，在设置 *voxelsize* 时，舍入误差可能会导致剂量略有不同，特别是在体素大小不是一个好的舍入数的情况下（512 体素的尺寸上的e.g. 1.03516 mm）。 Gate 版本 7.2 中已观察到此类不良舍入效应，并且可能会在后续版本中修复。

<a id="可用actors列表"></a>
## 可用Actors列表

<a id="simulation统计"></a>
### Simulation统计

此actor 计算simulation 中的步数、轨迹、事件和跑步数。如果actor附加到volume，则actor计算volume中的步数和轨迹数。输出是一个 ASCII 文件：

    /gate/actor/addActor SimulationStatisticActor     MyActor
    /gate/actor/MyActor/save                          MyOutput.txt

<a id="电磁-em-特性"></a>
### 电磁 (EM) 特性

此actor允许提取simulation中定义的所有材料的EM属性，如下所列：

- 密度（质量密度，单位为 g/cm3）
- e-密度（电子密度，单位为 e-/mm3）
- RadLength（辐射长度，单位：毫米）
- I（电离势，单位为 eV）
- EM-DEDX（EM质量阻止本领，单位为MeV.cm²/g）
- Nucl-DEDX（核质量阻止本领，单位为MeV.cm²/g）
- Tot-DEDX（总质量阻止本领，单位为MeV.cm²/g）

EM属性是相对于用户定义的特定粒子类型和能量计算的。例如，对应于 30 MeV 中子的 EM 属性可以使用以下命令行计算：

    /gate/actor/addActor EmCalculatorActor            MyActor
    /gate/actor/MyActor/setParticleName               proton
    /gate/actor/MyActor/setEnergy                     150 MeV
    /gate/actor/MyActor/save                          MyOutput.txt

<a id="剂量测量-doseactor"></a>
### 剂量测量 (DoseActor)

DoseActor 在给定框中构建沉积能量 (edep)、沉积剂量和命中次数的 3D 图像volume（不支持其他类型的volumes；有关可能的解决方法，请参阅此处[此处](http://lists.opengatecollaboration.org/pipermail/gate-users/2022-May/013041.html)）。它考虑了颗粒的重量。它可以将多个信息存储到 3D 网格中，每个信息可以通过使用以下方式启用：

    /gate/actor/[Actor Name]/enableEdep             true
    /gate/actor/[Actor Name]/enableUncertaintyEdep  true
    /gate/actor/[Actor Name]/enableSquaredEdep      true
    /gate/actor/[Actor Name]/enableDose             true
    /gate/actor/[Actor Name]/enableUncertaintyDose  true
    /gate/actor/[Actor Name]/enableDose             true
    /gate/actor/[Actor Name]/enableUncertaintyDose  true
    /gate/actor/[Actor Name]/enableSquaredDose      true
    /gate/actor/[Actor Name]/enableNumberOfHits     true

可以使用“false”而不是“true”来禁用信息（默认情况下所有状态均为 false）：

    /gate/actor/[Actor Name]/enableEdep             false

edep 的单位是MeV，剂量的单位是Gy。剂量/edep 平方用于计算添加多个文件的输出时的不确定性。不确定性是相对统计不确定性。 “SquaredDose”标志允许存储剂量（或能量）的平方和。当在具有大量作业的多个工作站上使用GATE时，它非常有用。要计算最终的不确定性，您只需将剂量图和剂量图的平方相加，即可根据不确定性方程估计最终的不确定性。

可以将最大剂量值标准化为 1：

    /gate/actor/[Actor Name]/normaliseDoseToMax   true

为了标准化目的，还可以使用更多命令：

    /gate/actor/[Actor Name]/normaliseDoseToWater   true

或者：

    /gate/actor/[Actor Name]/normaliseDoseToIntegral   true

对于输出，后缀 Edep、Dose、NbOfHits、Edep-Uncertainty、Dose-Uncertainty、Edep-Squared 或 Dose-Squared 将添加到用户指定的输出文件名中。您可以使用多种文件类型：ASCII 文件 (.txt)、根文件 (.root)、分析 (.hdr/.img) 和 MetaImage (.mhd/.raw)（建议使用 mhd！）。根文件仅适用于 1D 和 2D 分布：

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

还可以计算水当量剂量（或水剂量），以便估计使用水当量路径长度近似值计算的剂量，例如在治疗计划系统（TPS）中。先前针对“剂量”提供的命令也适用于“水剂量”，如下所示：

    /gate/actor/[Actor Name]/enableDoseToWater                   true
    /gate/actor/[Actor Name]/enableUncertaintyDoseToWater        true
    /gate/actor/[Actor Name]/normaliseDoseToWater                true

**新图像格式：MHD**

Gate现在可以读写mhd/raw图像文件格式。这种格式与之前的 hdr/img 格式类似，但应该可以解决许多问题。要使用它，只需指定 .mhd 作为扩展名而不是 .hdr。主要区别在于 mhd 存储图像的“原点”，即在*物理世界*坐标系（通常以毫米为单位）中表示的 (0,0,0) 像素的坐标。通常，如果您获得 DICOM 图像并将其转换为 mhd（[vv](http://vv.creatis.insa-lyon.fr) 可以方便地执行此操作），mhd 将保持与 DICOM 相同的像素坐标系。

在 GATE 中，如果您使用 DICOM-RT-plan 文件中的等中心点坐标指定宏“TranslateTheImageAtThisIsoCenter”，则图像将被放置，使得该等中心点位于母 volume（通常是世界）的位置 (0,0,0)。这对于精确定位 RT 计划中所示的图像非常有用。此外，当使用附加到 mhd 文件的 DoseActor 时，输出剂量分布可以以 mhd 格式存储。在这种情况下，剂量分布的原点将被设置为与附加图像相对应（容易叠加显示）。

其他信息可在此处找到：<span class="title-ref">here \<http://lists.opengatecollaboration.org/pipermail/gate-users/2021-March/012331.html\></span>

但请注意，mhd 模块仍处于实验阶段且不完整。因此，某些 mhd 图像可能无法读取。使用和享受的风险由您自行承担，如果您发现错误，请与我们联系，如果您纠正错误，我们将表示热烈的感谢。

<a id="各地区剂量"></a>
#### 各地区剂量

剂量actor还可以计算由一组体素定义的区域中沉积的剂量和能量，并将结果输出到文本文件中。这些区域是从包含标签（整数）的 .mhd 图像文件中读取的，标签的大小必须与剂量actor相同。图像中的每个标签定义了一个区域，所有能量将在该区域中求和，并在simulation期间计算剂量。区域必须包含相同材料的体素，剂量计算才能正确。此输出允许获得一组体素的统计不确定性。

要激活此输出：

    /gate/actor/[Actor Name]/inputDoseByRegions     data/regionImage.mhd
    /gate/actor/[Actor Name]/outputDoseByRegions    output/DoseByRegions.txt

可以通过指定新区域标签后跟冒号和原始区域标签列表来定义由原始区域（相同材料）组成的附加区域：

    /gate/actor/[Actor Name]/addRegion              1000: 89, 90, 91
    /gate/actor/[Actor Name]/addRegion              1001: 92, 93, 94

输出 ascii 文件每个区域包含一行，其中包含以下信息：

    #id  vol(mm3)    edep(MeV)   std_edep    sq_edep     dose(Gy)    std_dose    sq_dose     n_hits  n_event_hits
    0    158092650.2908  13.08421506078  0.053474625991  0.489560086787  1.10061390e-11  0.053474625991  3.46402200e-25  40288   814

可以在 GateContrib GitHub 存储库中的 [dosimetry/doseByRegions](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/doseByRegions) 下找到示例。

<a id="剂量计算算法"></a>
#### 剂量计算算法

当使用 DoseActor 存储剂量 (D=edep/质量) 时，通过使用步骤位置处的材料密度和剂量的 volume 来计算质量。如果图像体素的尺寸小于DoseActor的剂量尺寸，则可能导致不期望的结果。 DoseActor 有两种算法可用。

<a id="volume加权算法"></a>
##### Volume加权算法

默认情况下使用此算法。每种材料的吸收剂量由材料volume的分数计算：

    /gate/actor/[Actor Name]/setDoseAlgorithm VolumeWeighting

<a id="质量加权算法"></a>
##### 质量加权算法

该算法通过获取沉积能量并将其除以其质量来计算每个剂量的剂量：

    /gate/actor/[Actor Name]/setDoseAlgorithm MassWeighting

**质量图像：**

可以导入和导出质量图像（.txt、.root、.mhd）以供质量加权算法使用。

- 出口：

      /gate/actor/[Actor Name]/exportMassImage path/to/MassImage

- 进口：

      /gate/actor/[Actor Name]/importMassImage path/to/MassImage

- 质量图像的单位是kg。

- 当质量加权算法用于未体素化的volume时，根据DoseActor的剂量分辨率，计算可能需要很长时间。

- **重要提示：** 如果使用质量加权算法时未导入质量图像，Gate 将在simulation 期间计算质量（这可能需要很长时间）。

命令“exportMassImage”可用于一次性生成DoseActor所附加的volume的质量图像，并使用“importMassFile”命令将其导入。

**限制：**

- **带有体素化模型：**
  - MassWeighting 算法适用于通过 *ImageRegularParametrisedVolume* 和 *ImageNestedParametrisedVolume* 导入的模型。
  - 目前无法选择小于体模分辨率的 actor 分辨率。
  - 必须将 actor 直接连接到体模上。
- **对于非体素化几何：**剂量的分辨率必须相当低，否则计算时间可能会过长！ （并且可能需要大量内存！）

<a id="tet-mesh-剂量actor"></a>
### Tet-Mesh 剂量Actor

**TetMeshDoseActor** 只能附加到“TetMeshBox”volumes。它对TetMeshBox中包含的四面体网格的每个四面体的剂量进行评分。用法示例：

    /gate/actor/addActor              TetMeshDoseActor doseSensor
    /gate/actor/doseSensor/attachTo   meshPhantom
    /gate/actor/doseSensor/save       output/phantom_dose.csv

TetMeshDoseActor的输出是一个列出结果的csv文件，e.g：

    # Tetrahedron-ID, Dose [Gy], Relative Uncertainty, Sum of Squared Dose [Gy^2], Volume [cm^3], Density [g / cm^3], Region Marker
    0, 1.33e-08, 1.30e-01, 3.03e-18, 1.94e-02, 9.49e-01, 1
    1, 1.96e-09, 9.99e-01, 3.86e-18, 1.13e-04, 9.49e-01, 1
    ...

每一行对应一个四面体。区域标记列标识了四面体属于哪个宏观结构——它等于在构造TetMeshBox的“.ele”文件中为此四面体定义的区域属性。

<a id="生物剂量测量-biodoseactor"></a>
### 生物剂量测量 (BioDoseActor)

BioDoseActor 构建以下 3D 图像：

    the energy deposited (edep)
    physical and biological doses deposited
    alphamix and sqrtbetamix deposited
    the number of hits

在给定的框中volume。生物剂量计算如下：

    :math:`\frac{-\alpha_{ref} + \sqrt{\alpha_{ref}^2 + 4\,\beta_{ref}\,({\alpha_{mix}}\,Z + ({\sqrt{\beta_{mix}}}\,Z)^2 )}}{2\,\beta_{ref}}`

它考虑了颗粒的重量。它可以将多个信息存储到 3D 网格中，每个信息可以通过使用以下方式启用：

    /gate/actor/[Actor Name]/enableEdep                true
    /gate/actor/[Actor Name]/enableDose                true
    /gate/actor/[Actor Name]/enableAlphaMix            true
    /gate/actor/[Actor Name]/enableSqrtBetaMix         true
    /gate/actor/[Actor Name]/enableRBE                 true
    /gate/actor/[Actor Name]/enableUncertainty         true
    /gate/actor/[Actor Name]/enableUncertaintyDetails  true
    /gate/actor/[Actor Name]/enableHitEventCount       true

可以使用“false”（默认）而不是“true”来禁用信息。 edep的单位是MeV，剂量的单位是Gy，生物剂量的单位是GyRBE。不确定性输出是相对统计不确定性。

对于输出，后缀：

    _edep
    _dose
    _alphamix
    _sqrtbetamix
    _biodose
    _rbe
    _hitevent_count
    _dose_uncertainty
    _biodose_uncertainty

添加到用户指定的输出文件名中。

用户必须提供细胞系和生物物理模型：

    /gate/actor/[Actor Name]/setCellLine         HSG
    /gate/actor/[Actor Name]/setBioPhysicalModel NanOx

将组合起来形成文件名：data/{CellLine}\_{BioPhysicalModel}.db，例如 data/HSG_NanOx.db。仅提供HSG（人类唾液腺）细胞系。有两种生物物理模型可用：NanOx（碳，质子）和MMKM（碳）。用户可以提供自己的数据文件（与生物物理模型数据库关联的细胞系）。

用户还必须提供与细胞系对应的 alpha 和 beta 参考值：

    /gate/actor/[Actor Name]/setAlphaRef         0.313
    /gate/actor/[Actor Name]/setBetaRef          0.0615

如果用户想要达到大的剂量值输出，则用户可以使用剂量比例因子以便达到大的剂量值，而不需要运行更多数量的初级粒子。使用此命令设置剂量比例因子（默认为 1）：

    /gate/actor/[Actor Name]/setDoseScaleFactor  1e3

它将乘以剂量值（并影响生物剂量值）。请注意，它不会影响相对不确定性，因此一旦达到某个不确定性阈值就可以使用它。

使用示例：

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

<a id="杀戮轨迹"></a>
### 杀戮轨迹

此actor 会杀死进入volume 的轨迹。输出是被杀死的轨道数。它存储为 ASCII 文件：

    /gate/actor/addActor KillActor       MyActor
    /gate/actor/MyActor/save             MyOutputFile.txt
    /gate/actor/MyActor/attachTo         MyVolume

<a id="停止在脚本上"></a>
### 停止在脚本上

此actor 获取脚本的输出，如果此输出为真，则停止simulation：

    /gate/actor/addActor  StopOnScriptActor     MyActor
    /gate/actor/MyActor/save                    MyScript

在停止 simulation 之前，可以使用以下命令保存所有其他 actors：

    /gate/actor/MyActor/saveAllActors           true

<a id="轨道长度"></a>
### 轨道长度

该actor存储根文件中每个轨道的长度。它考虑了颗粒的重量。它们是定义直方图边界和分箱的三个命令：

    /gate/actor/addActor  TrackLengthActor      MyActor
    /gate/actor/MyActor/save                    MyOutputFile.root
    /gate/actor/MyActor/setLmin                 0 mm
    /gate/actor/MyActor/setLmax                 1 cm
    /gate/actor/MyActor/setNumberOfBins         200

<a id="能谱"></a>
### 能谱

此actor 构建一个包含 N 个直方图的文件。默认情况下，启用 3 个直方图：能量注量和能量沉积光谱差异以及能量沉积光谱作为 LET 的函数。理想情况下，指定直方图的下边界 (Emin) 和上边界 (Emax) 以及分辨率/箱数：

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

默认情况下，应用等距的 bin 宽度。但是，可以启用对数 bin 宽度：

    /gate/actor/MyActor/setLogBinWidth                   true

在这种情况下，直方图的下边界不应为 0。如果将 0 指定为下边界，则在内部将其替换为 $`\epsilon`$ \> 0。

要将一维直方图标准化为模拟主要事件的数量，请启用：

    /gate/actor/MyActor/normalizeToNbPrimaryEvents                   true

要对相对于单位粒子质量 \[MeV/u\] 而不是总能量 \[MeV\] 的能量进行评分，请启用：

    /gate/actor/MyActor/setEnergyPerUnitMass                   true

进入 volume 能量差的粒子数量：（这不是注量）：

    /gate/actor/MyActor/enableNbPartSpectrum         true

能量注量差由 1/cos($`\phi`$) 校正，$`\phi`$ 是粒子进入volume的角度。这仅适用于垂直于 z 方向的平面。不应用 cos($`\phi`$) = 0 的校正。仅对进入volume的粒子进行评分：

    /gate/actor/MyActor/enableFluenceCosSpectrum           true

能量的注量差总结了粒子的轨迹长度。该向量的结果需要除以 actor 所附加的几何图形的 volume：

    /gate/actor/MyActor/enableFluenceTrackSpectrum         true

能量的能量沉积差异使用GetTotalEnergyDeposit()进行评分：

    /gate/actor/MyActor/enableEdepSpectrum         true

每个事件的能量沉积 ('edepHisto')、每个轨道的能量沉积 ('edepTrackHisto') 和每个轨道的能量损失 ('eLossHisto') 以及每步的能量沉积 ('edepStepHisto')。这些直方图存储在根文件中。他们考虑了颗粒的重量：

    /gate/actor/MyActor/enableEdepHisto      true
    /gate/actor/MyActor/enableEdepTimeHisto      true
    /gate/actor/MyActor/enableEdepTrackHisto     true
    /gate/actor/MyActor/enableEdepStepHisto      true
    /gate/actor/MyActor/enableElossHisto     true
    /gate/actor/MyActor/energyLossHisto/setEmin              0 eV
    /gate/actor/MyActor/energyLossHisto/setEmax              15 MeV
    /gate/actor/MyActor/energyLossHisto/setNumberOfBins      120

要对能量沉积差异进行评分，单位为 $`Q = charge^2 / E_{kin}`$：

    /gate/actor/MyActor/enableQSpectrum                  true
    /gate/actor/MyActor/QSpectrum/setQmin                0 keV/um
    /gate/actor/MyActor/QSpectrum/setQmax                100 keV/um
    /gate/actor/MyActor/QSpectrum/setNumberOfBins            1000

默认情况下，直方图保存为 .root 文件。通过启用以下功能，直方图将（另外）转换为 ASCII 格式文件：

    /gate/actor/MyActor/saveAsText               true

<a id="生产及停止颗粒位置"></a>
### 生产及停止颗粒位置

此actor 在 3D 图像中存储粒子产生的位置和粒子停止的位置。对于输出，后缀“Prod”和“Stop”将添加到用户指定的输出文件名中。您可以使用多种文件类型：ASCII 文件 (.txt)、根文件 (.root)、（.mhd/.raw 或 .hdr/.img）。根文件仅适用于 1D 和 2D 分布：

    /gate/actor/addActor ProductionAndStoppingActor      MyActor
    /gate/actor/MyActor/save                             MyOutputFile.mhd
    /gate/actor/MyActor/attachTo                         MyVolume
    /gate/actor/MyActor/setResolution                    10 10 100
    /gate/actor/MyActor/stepHitType                      post

**\<！ \> 在Geant4中，二次生产发生在步骤结束时，'stepHitType'的推荐状态是'post'**

“prod”输出包含创建粒子的位置（第一步）的 3D 分布，“stop”包含粒子停止位置（轨道末端）的 3D 分布。因此，两个图像的每个体素都包含在该体素中产生（或停止）的粒子数量。 Source代码是：https://github.com/OpenGATE/Gate/blob/develop/source/digits_hits/src/GateProductionAndStoppingActor.cc

<a id="二次生产"></a>
### 二次生产

该actor创建一个根文件并存储粒子类型函数中的次级数量。电离电子与其他过程产生的电子分离。衰变正电子从其他过程产生的正电子中解离出来。伽玛分为四类：EM过程产生的伽玛、强子过程产生的伽玛、衰变过程产生的伽玛和其他伽玛：

    /gate/actor/addActor  SecondaryProductionActor     MyActor
    /gate/actor/MyActor/save                           MyOutputFile.root
    /gate/actor/MyActor/attachTo                       MyVolume

<a id="动能增量"></a>
### 动能增量

该actor对相对和绝对$`\Delta`$（动能）求和并将结果存储在两个文件中（带有后缀“-RelStopPower”和“-StopPower”）。它还存储命中图，以便用户计算平均值：

    /gate/actor/addActor   StoppingPowerActor       MyActor
    /gate/actor/MyActor/save                        MyOutputFile.hdr
    /gate/actor/MyActor/attachTo                    MyVolume
    /gate/actor/MyActor/setResolution               10 10 100
    /gate/actor/MyActor/stepHitType                 random

<a id="进入volume的粒子数"></a>
### 进入volume的粒子数

该actor构建了在actorvolume之外产生并在volume中相互作用的粒子数量的图。粒子在相互作用的每个体素中记录一次：

    /gate/actor/addActor    ParticleInVolumeActor       MyActor
    /gate/actor/MyActor/save                            MyOutputFile.hdr
    /gate/actor/MyActor/attachTo                        MyVolume
    /gate/actor/MyActor/setResolution                   10 10 100
    /gate/actor/MyActor/stepHitType                     post

<a id="q值"></a>
### Q值

此actor计算相互作用的 Q 值：

    /gate/actor/addActor     QvalueActor         MyActor
    /gate/actor/MyActor/save                     MyOutputFile.hdr
    /gate/actor/MyActor/attachTo                 MyVolume
    /gate/actor/MyActor/setResolution            10 10 100
    /gate/actor/MyActor/stepHitType              random

<a id="crosssectionproductionactor"></a>
### CrossSectionProductionActor

CrossSectionProductionActor 根据（Parodi 等人，2007 年）提出的方程式得出 C-11 或 O-15 的产量。横截面数据直接在类代码中提供。默认情况下，仅激活 C-11 的生产。

**WARNING**：图像的尺寸必须以毫米为单位

横截面数据的当前限制为 199 MeV。可以在类中添加其他数据：

    /gate/actor/addActor                CrossSectionProductionActor beta
    /gate/actor/beta/attachTo           volume
    /gate/actor/beta/save               output_dump/test_small.hdr
    /gate/actor/beta/addO15             true
    /gate/actor/beta/addC11             true
    /gate/actor/beta/setVoxelSize       1 1 1 mm
    /gate/actor/beta/saveEveryNEvents   100000

<a id="washoutactor"></a>
### WashOutActor

生物清洗遵循 Mizuno 模型（H. Mizuno 等人 Phys. Med. Biol. 48, 2003）。与 volume 相关的冲洗 actor 的活性分布根据以下等式作为采集时间的函数不断修改：

$`Cwashout(t)=Mf.exp(-t/Tf.ln2)+Mm.exp(-t/Tm.ln2)+Ms.exp(-t/Ts.ln2)`$

其中定义了 3 个组件（快、中、慢），每个组件有两个参数：半衰期 T 和分数 M (Mf + Mm + Ms = 1)。

用户应提供一个表格作为ASCII文件，其中包含相关volume中任何放射性source的冲洗参数值。为了考虑每种组织的生理特性，重要的是要强调，应为 simulation 中涉及的每种材料定义一个独立的放射性source：

    /gate/actor/addActor                               WashOutActor [ACTOR NAME]
    /gate/actor/[ACTOR NAME]/attachTo                   [VOLUME NAME]
    /gate/actor/[ACTOR NAME]/readTable          [TABLE FILE NAME]

\[TABLE FILE NAME\] 示例：如何指定与冲蚀模型相关的不同参数 - 该 ASCII 文件将由冲蚀 Actor 使用：

    2 
    [SOURCE 1 NAME]   [MATERIAL 1 NAME]     [Mf VALUE]  [Tf VALUE IN SEC]   [Mm VALUE]  [Tm VALUE IN SEC]   [Ms VALUE]  [Ts VALUE IN SEC] 
    [SOURCE 2 NAME]   [MATERIAL 2 NAME]     [Mf VALUE]  [Tf VALUE IN SEC]   [Mm VALUE]  [Tm VALUE IN SEC]   [Ms VALUE]  [Ts VALUE IN SEC] 
    ...
    ...

<a id="fluence-actor-粒子计数"></a>
### Fluence Actor（粒子计数）

该actor计算（新）粒子穿过volume的次数；输出为图像：

    /gate/actor/addActor FluenceActor      Detector
    /gate/actor/Detector/save              output/detector.mhd
    /gate/actor/Detector/attachTo          DetectorPlane
    /gate/actor/Detector/stepHitType       pre
    /gate/actor/Detector/setSize           10 410 410 mm
    /gate/actor/Detector/setResolution     1 256 256
    /gate/actor/Detector/enableScatter     true

<a id="tle-和-settle-轨道长度估计器-2"></a>
### TLE 和 setTLE（轨道长度估计器）

TLE 是最初由 \[Williamson1997\] 提出的轨迹长度估算器方法，允许对低能光子束进行非常快速的剂量计算（大约低于 1MeV）。比模拟蒙特卡罗快约 1000 倍。第二种方法，用于分割指数TLE的seTLE，是在\[Smekens2014\]中提出的，比TLE快约15倍。

- Williamson J F 1987 年蒙特卡洛评估光子输运问题中的比释动量 Med。物理。 14 567–76
- 6. Smekens、J. M. Létang、C. Noblet、S. Chiavassa、G. Delpon、N. Freud、S. Rit 和 D. Sarrut，“小动物放射治疗蒙特卡罗模拟的分割指数轨迹长度估计器”，医学和生物学物理学，Volume。 59，第 24 期，第 7703-7715 页，2014 年 [pdf](http://iopscience.iop.org/0031-9155/59/24/7703/pdf/0031-9155_59_24_7703.pdf)
- 6. Baldacci、A. Mittone、A. Bravin、P. Coan、F. Delaire、C. Ferrero、S. Gasilov、J. M. Létang、D. Sarrut、F. Smekens 等人，“低能 X 射线照射剂量计算的轨迹长度估计方法：实施、特性和性能”，Zeitschrift Fur Medizinische Physik，2014 年。
- 1. Mittone、F. Baldacci、A. Bravin、E. Brun、F. Delaire、C. Ferrero、S. Gasilov、N. Freud、J. M. Létang、D. Sarrut 等人，“应用于同步加速器医学成像和放射治疗的剂量沉积预测的有效数值工具。”，同步加速器辐射杂志，Volume。 20，第 5 期，第 785-92 页，2013 年

用法非常简单，只需将DoseActor替换为TLEDoseActor即可。请参阅 Gate source 代码中的示例/example_Radiotherapy/example10：

    /gate/actor/addActor                  TLEDoseActor  tle
    /gate/actor/tle/attachTo           phantom
    /gate/actor/tle/stepHitType           random
    /gate/actor/tle/setVoxelSize          2 2 2 mm
    /gate/actor/tle/enableDose            true
    /gate/actor/tle/save                  output/dose-tle.mhd

或者：

    /gate/actor/addActor                             SETLEDoseActor setle
    /gate/actor/setle/attachTo                       phantom
    /gate/actor/setle/setVoxelSize                   2 2 2 mm
    /gate/actor/setle/enableHybridino                true
    /gate/actor/setle/setPrimaryMultiplicity         200
    /gate/actor/setle/setSecondaryMultiplicity       400
    /gate/actor/setle/enableDose                     true
    /gate/actor/setle/save                           output/dose-setle.mhd

详细文档可在此处获取：<http://midas3.kitware.com/midas/download/item/316877/seTLE.pdf>

<a id="固定强制检测ct"></a>
### 固定强制检测CT

此actor是CT的simulation的*方差减少技术*。

固定强制检测技术（Colijn & Beekman 2004、Freud et al. 2005、Poludniowski et al. 2009）依赖于散射光子瞄准探测器每个像素的概率的确定性计算。散射光子的图像是从这些概率的总和中获得的。

每个散射点对第 j−th 像素的中心有贡献的概率是两项的乘积：

- 光子沿像素方向散射的概率
- 散射光子到达探测器并被探测到的概率

**修复强制检测摘要**

1) 初级 (DRR) 的确定性simulation 2) 低统计蒙特卡罗simulation ⇒ 计算散射点 3) 固定强制检测（确定性）

输入：

    /gate/actor/addActor    FixedForcedDetectionActor        MyActor
    /gate/actor/MyActor/attachTo                             world
    /gate/actor/MyActor/setDetector                          DetectorPlane
    /gate/actor/MyActor/setDetectorResolution                128 128
    /gate/actor/MyActor/responseDetectorFilename             responseDetector.txt

探测器响应 δ(E) 使用连续能量函数进行建模，该函数描述给定入射能量 E 的平均测量信号。每个图像中的输出信号取决于探测器响应（参数 responseDetectorFilename）。例如，如果 δ(E)=1，则输出信号是光子的数量，如果 δ(E)=E（如 github 示例中的responseDetector.txt），则输出信号是光子的总能量。

可以分离康普顿、瑞利和荧光光子、次级（康普顿+瑞利+荧光）、初级或全部（次级+初级）。如果没有物体，平场可用于计算测量的主信号，这对于 CT 应用比尔朗伯定律很有用。衰减为 ln(平场/初级)，以获得线积分i.e.，这是大多数CT重建算法的输入。为了在衰减中包含辅助信号（康普顿+瑞利+荧光），可以使用actor保存的图像来重新计算衰减（例如在Python中使用ITK）。衰减的公式为 ln(平场/(初级+次级))。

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

example_CT/fixedForcedDetectionCT 提供了一个示例。

GateHybridForcedDetectionActor 适用于：

- 一个体素化 (CT) volume，其余部分必须与世界材质相同 → 体素化volume和探测器之间没有volume。
- 点sources（聚焦平面分布）。
- 给定的探测器描述。
- 有一些额外的几何限制。

Gate 中的FFD 实现基于重建工具包。确定性部分（光线投射）是多线程的。可以通过设置环境变量ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS来控制线程数量。如果不设置，默认是机器中有很多线程作为核心。

<a id="固定强制检测ct与菲涅耳相衬"></a>
### 固定强制检测CT与菲涅耳相衬

如果您还使用 GATE_USE_XRAYLIB ON（除了 RTK）、i.e. 来编译 Gate，激活对 [xraylib](https://github.com/tschoonj/xraylib) 的依赖，您还可以使用以下选项在计算主图像时考虑 X 射线波的相位变化：

- **materialDeltaFilename** ⇒ 设置折射率减量查找表的输出文件名。两个参数：物质指数和能量。
- **fresnelFilename** ⇒ 设置菲涅尔衍射图像的输出文件名（printf 格式，runId 作为单个参数）。

fresnelFilename 中的输出按照 [Weber et al, Journal of Microscopy, 2018](http://doi.org/10.1111/jmi.12606) 的方程 (2) 计算。

示例可参见 [GateContrib: Fresnel_FFD](https://github.com/OpenGATE/GateContrib/tree/master/imaging/CT/Fresnel_FFD)。

<a id="固定强制检测spect"></a>
### 固定强制检测SPECT

此actor是SPECT的simulation的*方差减少技术*。

固定强制检测技术（Colijn & Beekman 2004、Freud et al. 2005、Poludniowski et al. 2009）依赖于散射光子瞄准探测器每个像素的概率的确定性计算。散射光子的图像是从这些概率的总和中获得的。

每个散射点对第 j−th 像素的中心有贡献的概率是两项的乘积：

- 光子沿像素方向散射的概率
- 散射光子到达探测器并被探测到的概率

输入：

    /gate/actor/addActor    FixedForcedDetectionActor        MyActor
    /gate/actor/MyActor/attachTo                             world
    /gate/actor/MyActor/setDetector                          DetectorPlane
    /gate/actor/MyActor/setDetectorResolution                128 128
    /gate/actor/MyActor/setSourceType                        isotropic
    /gate/actor/MyActor/generatePhotons                      true

或者：

    /gate/actor/MyActor/connectARF                            true

- **attachTo** ⇒ 将传感器连接到给定的volume
- **setDetector** ⇒ 设置用于检测器的volume的名称（必须是一个Box）。
- **setDetectorResolution** ⇒ 设置探测器的分辨率 (2D)。
- **generatePhotons** ⇒ 生成指向探测器每个像素的 volume 之外的加权光子。
- **connectARF** ⇒ 将FFD 的输出连接到ARF 表（参见`angular_response_functions_to_speed-up_planar_or_spect_simulations-label`）。

示例可参见 [GateContrib: SPECT_FFD](https://github.com/OpenGATE/GateContrib/tree/master/imaging/SPECT_FFD)

GateHybridForcedDetectionActor 适用于：

- 一个体素化 (CT) volume，其余部分必须与世界材质相同 → 体素化volume和探测器之间没有volume。
- 有一些额外的几何限制。

<a id="promptgammatleactor"></a>
### PromptGammaTLEActor

该actor用于研究质子治疗模拟中的瞬发伽马产生。与模拟MC相比，它提供了大约1000的加速系数。 vpgTLE 分为三个部分。阶段 0 需要运行一次，然后每个 vpgTLE simulation 分为阶段 1 和阶段 2。对于每个阶段，您可以在 *examples/vpgTLE* 目录中找到示例。

要了解此示例的背景、物理和数学，请参阅B.F.B的*临床质子治疗模拟的加速瞬发伽马估计*。豪氏威马。

<a id="letactor"></a>
### LETActor

此actor以 keV/um 为单位计算剂量或轨迹平均线性能量传输：

    /gate/actor/addActor    LETActor       MyActor
    /gate/actor/MyActor/save               output/myLETactor.mhd
    /gate/actor/MyActor/attachTo           phantom
    /gate/actor/MyActor/setResolution      1 1 100
    /gate/actor/MyActor/setType            DoseAveraged

选项：DoseAveraged（默认）或TrackAveraged。该实现相当于“Cortes-Giraldo 和 Carabe，2014 年，对剂量平均线性能量转移图的不同蒙特卡罗评分方法的批判性研究”中的“方法 C”。阻止本领从Geant4EMCalculator方法“ComputeElectronicDEDX”中检索。可以通过将类型设置为“DoseAveragedEdep”来启用方法“A”，但不建议使用此方法，因为它没有进行基准测试，并且会受到与几何边界（体素边界）、步长限制器和生产削减值的相互作用影响。

合并多个独立的LET模拟（e.g.来自集群上多个CPUs的运行）需要特别小心。径迹/通量和平均剂量LET是根据加权LET值之和的商计算的，并通过步长或能量沉积的总和进行归一化。合并多个模拟需要将分子和分母分别相加，然后将这些和相除。因此，为了将simulation分割成几个子模拟（e.g.并行计算），启用：

    /gate/actor/MyActor/doParallelCalculation true

默认值为 false。启用此选项将为每个 LET actor 生成 2 个输出图像并运行，一个标记为“-分子”的文件和一个标记为“-分母”的文件。对这两个图像求商会得到平均的LET图像。请注意，分子和分母图像必须在除法之前求和。如果在按质量或volume标准化后分别启用DoseAveraged和TrackAveraged，则分母文件等于剂量和注量。

默认情况下，使用 PreStepPoint 处材料的阻止本领。通常，转换为LET（特别是水）是令人感兴趣的。要将阻止能力转换为 volume 中存在的另一种材料，请使用：

    /gate/actor/MyActor/setOtherMaterial G4_WATER

将 LET 分成几个区域可能会很有趣。使用以下命令 /gate/actor/MyActor/setLETthresholdMin 10 keV/um /gate/actor/MyActor/setLETthresholdMax 100 keV/um

只会对 LET 介于 10 到 100 keV/um 之间的粒子进行评分。通过这种方式，可以提取该区域中的平均值LETd,t。请注意，启用 doParallelCalculation 选项时，还可以提取具有特定 LET 的粒子的剂量和注量。

ID 和粒子 filters 可用于：

    /gate/actor/MyActor/addFilter                    particleFilter
    /gate/actor/MyActor/particleFilter/addParticle   proton

LETActor中的其他选项是通过将setType更改为“AverageKinEnergy”来计算启用的注量平均动能。放射变色EBT3薄膜在质子束放射治疗中会出现LET依赖性反应。 Resch 等人提出了一种校正方法。 2019年，可以通过将类型设置为“gqq0EBT3线性”或“gqq0EBT3fourth”来计算\$g\_{Q,Q0}\$因子，这分别启用一阶或四阶多项式校正功能。

<a id="组织当量正比计数器actor"></a>
### 组织当量正比计数器Actor

组织等效正比计数器（TEPC）是一种探测器，专用于测量微米scale.These物理数据中volume中的线性能量转移（LET）分布，具体取决于光束质量和探测器在光束中的位置，主要用于计算高LET辐射的生物剂量，并表征辐射防护问题的光束质量。

TEPC 与经典的气体电离室非常相似。主要区别在于敏感的volume，它是球形的，充满低压组织等效气体而不是空气。这些特性使得TEPC能够模仿细胞核中微小结构（直径约1微米）的形状和组成。

**快速使用**

TEPCactor的原理与EnergySpectrumActor相同，只是存储的是线性能量的频率而不是沉积的能量。为了获得线性能量，将沉积的能量除以TEPCvolume（$`\overline{L}=\frac{2}{3}\pi\varnothing_{TEPC}`$）的平均弦。这强制创建一个球体作为TEPC的几何体。

**通用命令** – 以下命令允许在 ROOT 文件（以及 .txt 文件，如果需要）中创建、附加和保存结果：

    /gate/actor/addActor TEPCActor  myTEPC
    /gate/actor/myTEPC/attachTo     myDetector
    /gate/actor/myTEPC/saveAsText   true
    /gate/actor/myTEPC/save         output/myLETspectrum.root

**压力命令** – 组织等效气体（丙烷基材料）的压力用于调整由TEPC探测器表示的水等效球体的大小。在文献中，此类材料的密度通常是在标准压力和温度条件下定义的。尽管用户可以直接在“data/myGateMaterial.db”文件中创建低压和密度气体材料，但如果该材料是针对标准压力和温度条件定义的，则以下命令允许在线修改TEPC材料中的压力：

    /gate/actor/myTEPC/setPressure   0.044 bar

**输出命令** – 此命令列表可以更改 LET 分布的比例，以便正确地符合预期结果。由于线性能量分布通常会扩展几个数量级，因此默认选项是对数刻度：

    /gate/actor/myTEPC/setLogscale     true
    /gate/actor/myTEPC/setNumberOfBins 150
    /gate/actor/myTEPC/setEmin         0.01 keV
    /gate/actor/myTEPC/setNOrders      6

这可以用线性比例代替：

    /gate/actor/myTEPC/setLogscale      false
    /gate/actor/myTEPC/setNumberOfBins  150
    /gate/actor/myTEPC/setEmin          0 keV
    /gate/actor/myTEPC/setEmax          100 keV

最后一个命令允许通过入射粒子的数量对分布进行归一化：

    /gate/actor/myTEPC/setNormByEvent   true

**例子**

[dosimetry/TEPCActor](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry/TEPCActor) 文件夹下的示例存储库中提供了 TEPC actor 使用的示例。在此示例中，TEPC 探测器放置在水箱中的不同位置，并用 155MeV 单能质子束照射。该设置用于根据 Kase 等人发布的TEPC测量来验证结果。 2013。在这次比较中，我们的关键点是粒子切割和步长限制器的优化。事实上，微米尺度的线性能量分布对这两个参数非常敏感。粒子切割必须足够低，以模拟线性能量分布中的任何显着贡献，并且必须正确调整步长限制器，以避免对几何元素的边界影响，同时保持全局simulation时间尽可能低。有关为获得最终宏文件而进行测试的几何形状和物理参数的更多信息，请参见示例存储库 ([TEPCactor.pdf](https://github.com/OpenGATE/GateContrib/blob/master/dosimetry/TEPCActor/TEPCactor.pdf))。

<a id="相空间actor"></a>
### 相空间Actor

例子：

    /gate/actor/addActor PhaseSpaceActor         MyActor
    /gate/actor/MyActor/save                     MyOutputFile.IAEAphsp
    /gate/actor/MyActor/attachTo                 MyVolume
    /gate/actor/MyActor/enableProductionProcess  false
    /gate/actor/MyActor/enableDirection          false
    /gate/actor/MyActor/useVolumeFrame

该actor记录了进入volume（actor所附）的粒子的信息。输出有两种文件类型：根文件 (.root) 和 IAEA 文件（.IAEAphsp 和 .IAEAheader）。记录粒子的名称、动能、沿三个轴的位置、沿三个轴的方向、重量。在IAEA文件中，每个粒子由一个整数指定，而粒子的全名记录在根文件中。 IAEA 文件中的粒子仅限于光子、电子、正电子、中子和质子。根文件有两条附加信息：生成粒子的volume的名称和生成粒子的进程的名称。可以启用或禁用相空间文件中的某些信息：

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

默认情况下，用于粒子位置和方向的框架是世界框架。要使用 actor 所附加的 volume 的框架，应使用以下命令：

    /gate/actor/source/useVolumeFrame

默认情况下，相空间存储进入volume的粒子。要存储退出volume的粒子，应使用以下命令：

    /gate/actor/MyActor/storeOutgoingParticles true

要存储在volume中创建的所有次级粒子，请使用以下命令：

    /gate/actor/MyActor/storeSecondaries true

用所有次级粒子构建的相空间不应用作source，因为某些粒子可能会生成多次。

**对于ROOT文件**，为了避免文件过大，可以限制相空间的最大大小。如果相空间达到最大大小，则关闭文件并创建一个新文件。新文件具有相同的名称并添加了后缀。后缀是文件的编号。例如，用户可能更喜欢 10 个 1 GB 文件，而不是 10 个 GB 的一个文件。最大大小的值并不完全是文件的大小（值是TTree的大小）：

    /gate/actor/MyActor/setMaxFileSize [Value] [Unit (B, kB, MB, GB)]

**simulation的source可以是相空间。**门读取两种类型的相空间：根文件和IAEA相空间。两者都可以用 Gate 创建。然而，Gate 可以读取用其他模拟创建的IAEA相空间：

    /gate/source/addSource  [Source name]  phaseSpace

用户可以添加多个相空间文件。所有文件都应具有相同的粒子信息。文件被链接起来：

    /gate/source/[Source name]/addPhaseSpaceFile [File name 1]
    /gate/source/[Source name]/addPhaseSpaceFile [File name 2]

如果相空间中的粒子是在世界框架中定义的，则用户必须使用以下命令：

    /gate/source/[Source name]/setPhaseSpaceInWorldFrame

如果相空间文件中未定义粒子类型，则用户必须给出粒子名称。假设所有粒子都具有相同的名称：

    /gate/source/[Source name]/setParticleType [Particle name]

如果用户有多个相空间sources，则每个source具有相同的强度。用户还可以选择为每个source提供与附加到source的文件中的粒子数量成比例的强度：

    /gate/source/[Source name]/useNbOfParticleAsIntensity true

对于每次运行，如果事件数高于文件中的粒子数，则每个粒子会在相同的初始条件下使用多次。但是，可以围绕 volume 的 z 轴旋转粒子位置和方向（确保相空间文件具有旋转对称性）。正则旋转是固定角度的旋转：

$`\alpha = \frac{ 2 \pi }{ N_{used} }`$

其中 $`N_{used}`$ 是粒子使用的次数：

    /gate/source/[Source name]/useRegularSymmetry

随机旋转是具有随机角度的旋转：

    /gate/source/[Source name]/useRandomSymmetry

默认情况下，使用相空间中的所有粒子。相空间中的粒子可以根据它们在 $`(x , y)`$ 计划中的位置进行预选。例如，原点远离准直器孔径的粒子是没有用的，应该被忽略。选择 $`r`$ cm 半径圆内的粒子。圆外的粒子被忽略：

    /gate/source/[Source name]/setRmax [r] [unit]

<a id="热actor"></a>
### 热Actor

该actor记录了actor所附的volume中的光学光子沉积能量（组织/材料吸收的光子）。它还执行沉积能量的扩散。输出文件格式是 3D 矩阵（体素化图像 img/hdr）。 Pennes 生物热模型用于描述生物灌注组织中的热扩散。 Pennes 方程通过傅里叶变换和Volume积定理进行解析求解。扩散方程的解相当于将初始条件（3D 能量图）与标准差为 $`\sigma = \sqrt{2t K_1}`$ 的高斯函数进行Volume积，其中 t 为扩散时间，$`K_1`$ 为组织热扩散率。血液灌注项通过指数函数出现在溶液中：

    /gate/actor/addActor ThermalActor                 MyActor
    /gate/actor/MyActor/save                          3DMap.hdr
    /gate/actor/MyActor/attachTo                      phantom
    /gate/actor/MyActor/stepHitType                   random
    /gate/actor/MyActor/setPosition                   0. 0. 0. mm
    /gate/actor/MyActor/setVoxelSize                  0.5 0.5 0.5 mm

组织热性能：

    /gate/actor/MyActor/setThermalDiffusivity         0.32 mm2/s

对于血液和组织来说，密度和热容量应该采用相同的单位。在以下示例中，密度单位为 kg/mm3，热容量单位为 mJ kg-1 C-1：

    /gate/actor/MyActor/setBloodDensity               1.06E-6
    /gate/actor/MyActor/setBloodHeatCapacity          3.6E6
    /gate/actor/MyActor/setTissueDensity              1.04E-6
    /gate/actor/MyActor/setTissueHeatCapacity         3.65E6
    /gate/actor/MyActor/setBloodPerfusionRate         0.004

在光照射组织期间，由光学光子沉积能量产生的热量不会在组织中局部积聚；它在光照期间在生物组织中扩散。 GATE 代码中已考虑到这种动态效应。通过将simulation参数setNumberOfTimeFrames设置为p，将n秒光照明simulation采样为p个时间帧3D图像。每个 p 个样本图像的扩散持续时间为 \[1, 2, ..., p-1\] x n/p 秒。通过将所有漫射图像添加到最后 n/p 秒的照明图像中，获得说明照明时间结束时组织中的热量分布的最终图像。通过将参数 setDiffusionTime 设置为感兴趣的值，该热能（或热量）图将在照明后继续扩散。在纳米颗粒引起初始温度升高后的某个时间点，组织的温度将由于扩散而回到其初始值。在GATEsimulation的后处理步骤中考虑了该边界条件：

    /gate/actor/MyActor/setNumberOfTimeFrames         5
    /gate/actor/MyActor/setDiffusionTime              5 s

<a id="合并volumeactor"></a>
### 合并VolumeActor

自 GATE V8.0 起，用户可以在体素化 volume（由 ImageRegularParametrisedVolume 或 ImageNestedParametrisedVolume 定义）内添加 G4VSolid（或分析实体，例如：长方体、圆柱体、棋盘格、球体等...）。

为此，用户需要以特定顺序使用 actor 和 MUST 声明 volumes。

这是一个示意性过程：

1) 声明包含体素化模型 AND 和 volume(s) 的 volume 与体素化模型合并 2) 声明体素化模型 3) 声明要添加到体素化模型中的所有分析实体

这是一个简单的例子：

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

最后一步是声明 actor。该actorMUST是GATE宏中声明的第一个actor。这个actor就像一个导航仪，它在simulation期间的影响力非常重要。以下是与上述示例相关的 actor 的声明：

    /gate/actor/addActor MergedVolumeActor mergedVol
    /gate/actor/mergedVol/attachTo GlobalVol
    /gate/actor/mergedVol/volumeToMerge BoxAir,BoxLung

对于此actor，声明的volume和声明的actor的顺序非常重要。在剂量测定的情况下，用户可以添加剂量测定actor（在MergedVolumeActor之后）以检索volume中的能量沉积，如下所示：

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

这里提供了一个完整的例子。

<a id="质子核信息actor"></a>
### 质子核信息Actor

该actor记录了质子核相互作用的信息（数量和类型）。该信息可以存储在相空间文件中，如 [imaging/ProtonRadiography](https://github.com/OpenGATE/GateContrib/tree/master/imaging/ProtonRadiography) 中所示。

<a id="mumapactor"></a>
### MuMapActor

在PET侦察中，需要MuMap进行衰减校正，人们可以使用MuMapActor得到MuMap和源图。注：体素 Mu Uint（默认）为 cm-1：

    /gate/actor/addActor MuMapActor getMuMap
    /gate/actor/getMuMap/attachTo world
    /gate/actor/getMuMap/save myMapFileName.mhd
    /gate/actor/getMuMap/setPosition 0 0 0 mm
    /gate/actor/getMuMap/setVoxelSize 2 2 2 mm
    /gate/actor/getMuMap/setResolution 128 128 100
    /gate/actor/getMuMap/setEnergy 511 keV
    /gate/actor/getMuMap/setMuUnit 1 1/mm ##assign Mu uint

<a id="filters"></a>
## Filters

Filters 用于在actors 上添加选择标准。它们还与减少方差技术一起使用。它们是粒子类型filters、粒子ID、能量、方向......

下面列出的所有filters都可以反转并生成完全相反的选择：

    /gate/actor/[Actor Name]/[Filter Name]/invert

<a id="filter-关于粒子类型"></a>
### Filter 关于粒子类型

使用此 filter 可以选择名称为 \[Particle Name\] 的粒子：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticle      [Particle Name]

用户可以选择各种粒子。还可以选择父级名称为“\[粒子名称\]”的粒子：

    /gate/actor/[Actor Name]/addFilter                           particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParentParticle    [Particle Name]

对于离子，用户应使用Geant4命名法（C12\[0.0\]、c11\[0.0\]...）。这些名称与物理学中使用的名称不同。要选择除 α、氘核和氚核之外的所有离子，请使用关键字“GenericIon”。

也可以对原子序数 (Z) 和质量数 (A) 进行 filter：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z
    /gate/actor/[Actor Name]/particleFilter/addParticleA      A

其中 A 和 Z 是整数值。

要寻址原子序数为 Z1 OR 原子序数 Z2、Z3 ... 的所有粒子：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z1
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z2
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      Z3

在原子序数内，多个条目的逻辑连接是OR，而两种类型的粒子filters，原子数和质量数filter，与逻辑AND连接。

到粒子编号 PDG 上的 filter：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticlePDG      PDG

因此，对于质子来说，filter（例如）有 3 种可能性：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticleZ      1
    /gate/actor/[Actor Name]/particleFilter/addParticleA      1

或者：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticle      proton

或者：

    /gate/actor/[Actor Name]/addFilter                       particleFilter
    /gate/actor/[Actor Name]/particleFilter/addParticlePDG      2212

示例：要杀死 volume MyVolume 中的电子和正电子：

    /gate/actor/addActor     KillActor                    MyActor
    /gate/actor/MyActor/save                              MyOutputFile.txt
    /gate/actor/MyActor/attachTo                          MyVolume
    /gate/actor/MyActor/addFilter                         particleFilter
    /gate/actor/MyActor/particleFilter/addParticle        e-
    /gate/actor/MyActor/particleFilter/addParticle        e+

<a id="粒子-filter-id"></a>
### 粒子 Filter ID

在一场比赛中，每条赛道都有一个唯一的ID。入射粒子的 ID 等于 1。此 filter 选择具有 ID \[粒子 ID\] 的粒子或具有 ID \[粒子 ID\] 父级的粒子。对于粒子filter，用户可以选择多个IDs：

    /gate/actor/[Actor Name]/addFilter               IDFilter
    /gate/actor/[Actor Name]/IDFilter/selectID       [Particle ID]

    /gate/actor/[Actor Name]/addFilter                     IDFilter
    /gate/actor/[Actor Name]/IDFilter/selectParentID       [Particle ID]

示例：要杀死 volume MyVolume 中除入射粒子外的所有粒子（除入射粒子本身外，所有粒子都是入射粒子的子代）：

    /gate/actor/addActor    KillActor                   MyActor
    /gate/actor/MyActor/save                            MyOutputFile.txt
    /gate/actor/MyActor/attachTo                        MyVolume
    /gate/actor/MyActor/addFilter                       IDFilter
    /gate/actor/MyActor/IDFilter/selectParentID         1

您不能将ID和粒子过滤器结合起来。

<a id="filter-于-volume"></a>
### Filter 于 volume

此actor 对于减少方差技术或子volumes 的选择特别有用。

示例：要杀死 volume A 和 B 中的粒子（volume MyVolume 的子粒子）：

    /gate/actor/addActor   KillActor                         MyActor
    /gate/actor/MyActor/save                                 MyOutputFile.txt
    /gate/actor/MyActor/attachTo                             MyVolume
    /gate/actor/MyActor/addFilter                            volumeFilter
    /gate/actor/MyActor/volumeFilter/addVolume               A
    /gate/actor/MyActor/volumeFilter/addVolume               B

<a id="filter-关于能源"></a>
### Filter 关于能源

此filter允许选择动能高于阈值 Emin 和/或低于阈值 Emax 的粒子：

    /gate/actor/[Actor Name]/addFilter              energyFilter
    /gate/actor/[Actor Name]/energyFilter/setEmin   [Value]  [Unit]
    /gate/actor/[Actor Name]/energyFilter/setEmax   [Value]  [Unit]

示例：要杀死能量高于 5 MeV 的粒子：

    /gate/actor/addActor   KillActor                     MyActor
    /gate/actor/MyActor/save                             MyOutputFile.txt
    /gate/actor/MyActor/attachTo                         MyVolume
    /gate/actor/MyActor/addFilter                        energyFilter
    /gate/actor/MyActor/energyFilter/setEmin             5 MeV

<a id="filter-方向"></a>
### Filter 方向

此filter 用于选择方向位于以参考轴为中心的圆锥体内的粒子。轴线与圆锥体边缘之间的角度以度为单位。轴由 (x,y,z) 方向定义：

    /gate/actor/[Actor Name]/addFilter                    angleFilter
    /gate/actor/[Actor Name]/angleFilter/setAngle         [Value]
    /gate/actor/[Actor Name]/angleFilter/setDirection     [x] [y] [z]

示例：要杀死绕 x 轴 20 度圆锥内的粒子：

    /gate/actor/addActor    KillActor                         MyActor
    /gate/actor/MyActor/save                                  MyOutputFile.txt
    /gate/actor/MyActor/attachTo                              MyVolume
    /gate/actor/MyActor/addFilter                             angleFilter
    /gate/actor/MyActor/angleFilter/setAngle                  20
    /gate/actor/MyActor/angleFilter/setDirection              1 0 0

<a id="filter-关于材料类型"></a>
### Filter 关于材料类型

actor 所附的volume 可能包含不同的材料。此filter用于选择撞击不同材质的粒子：

    /gate/actor/[Actor Name]/addFilter                    materialFilter
    /gate/actor/[Actor Name]/materialFilter/addMaterial   [Material Name]

示例：要杀死 volume MyVolume 中撞击水的粒子：

    /gate/actor/addActor    KillActor                         MyActor
    /gate/actor/MyActor/save                                  MyOutputFile.txt
    /gate/actor/MyActor/attachTo                              MyVolume
    /gate/actor/MyActor/addFilter                             materialFilter
    /gate/actor/MyActor/materialFilter/addMaterial            Water

<!-- Source: how_to_run_gate.rst -->

<a id="如何运行门"></a>
# 如何运行门

<div class="contents" 深度="15" local="">

目录

</div>

<a id="交互模式"></a>
## 交互模式

要以交互模式启动 Gate，只需键入：

    $ Gate

并且屏幕上将出现以下输出（或类似的内容）：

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

此输出将根据您的 Gate 安装而有所不同，即安装的 Geant4 软件版本以及安装方式。

第 2 行指示您安装的Geant4软件的版本。第 8-10 行是来自Geant4的初始化消息。第 13 行表示您正在使用的 Gate 软件的版本。最后，如果一切顺利，Gate 将输出解释器命令提示符（第 21 行）。这意味着 Gate 已准备好读取用户输入的命令。

如果您还不熟悉 Gate 命令，可以通过输入 *ls* 获得帮助：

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

当*子目录*名称以 \\（斜杠）结尾时，这意味着您可以深入该子目录。例如，假设您想了解有关如何运行宏的更多信息：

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

*子目录* 名称末尾的 *\** 表示它是该子目录的最后一级。第13行解释了命令**/control/execute**执行宏文件。该命令基本上读取宏文件并执行文件中出现的行。假设您有一个名为 *myScanner.mac* 的文件，其中包含运行特定simulation 所需的所有命令。然后输入：

    1   Idle> /control/execute myScanner.mac

运行宏文件。宏文件 *myScanner.mac* 可以包含额外的 **/control/execute** 命令来运行其他宏文件等。 Gate 将按照这些文件出现的顺序读取并执行它们。请注意，**/control/execute** 不会启动simulation（数据采集），它只是读取命令并执行它们。启动实际simulation的命令是**/gate/application/startDAQ**，这通常是在宏文件中找到的最后一个命令。

根据您在宏中指定的详细级别，您将看到更多或更少有关 simulation 的消息。如果您的simulation包含可视化命令，您将看到一个OpenGL窗口出现，其中包含扫描仪的漂亮图片。

在simulation结束时，命令行解释器提示符将再次出现。要退出解释器，请输入：

    Idle> exit
    Graphics systems deleted.
    Visualization Manager deleting...

您可以输入以下命令来显示帮助：

    $ Gate -h

并且屏幕上将出现以下输出（或类似的内容）：

    [Core-0] Gate command line help
    [Core-0] Usage: Gate [OPTION]... MACRO_FILE
    [Core-0] 
    [Core-0] Mandatory arguments to long options are mandatory for short options too.
    [Core-0]   -h, --help             print the help
    [Core-0]   -v, --version          print the version
    [Core-0]   -a, --param            set alias. format is '[alias1,value1] [alias2,value2] ...'
    [Core-0]   --d                    use the DigiMode
    [Core-0]   --qt                   use the Qt visualization mode

<a id="在-qt-模式下运行gate"></a>
## 在 Qt 模式下运行GATE

首先，您需要编译Geant4，并将变量“GEANT4_USE_QT”设置为“ON”。您可以使用 Qt 模式可视化系统的位置。

然后您需要在控制台中输入以下命令：

    $ Gate --qt

将显示一个窗口：

![Figure 1: Gate Qt](../figures/GateQt.png)

*门Qt*

之后，您可以使用“会话：”部分并键入 /control/execute benchPET.mac 来启动宏GATE。您将能够在查看器窗口中可视化您的系统：

![Figure 2: Gate Qt](../figures/GateQt2.png)

*门Qt*

为了使用 Qt，您必须在 GATE 宏中写入以下行：

    /vis/open OGLSQt

IMPORTANT!!!：Qt 可视化模式是simulation之后的可视化。事实上，您只能在simulation的末尾进行缩放、平移等操作。

WARNING!!!!!!：在使用 **/vis/open** 启动可视化之前，请务必使用 **/gate/run/initialize** 运行初始化

<a id="运行参数化宏"></a>
## 运行参数化宏

用户运行多个仅少数参数不同的模拟是很常见的。例如，用户可能设计了一个小动物PET扫描仪，并希望评估其对于五种不同晶体材料和三个能量窗口的性能。在这种情况下，用户不需要为每个simulation场景编写完整的宏集。相反，他可以编写参数化宏。参数的实际值在运行 Gate 时在命令行上指定，或者可以使用解释器定义。

例如，假设我们想要参数化下层和上层能量鉴别器以及重合窗口的长度。以下是相应的宏命令行：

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

第 8、10 和 11 行分别定义了下层鉴别器、上层鉴别器和重合窗口长度的别名。

别名始终在 **{** 和 **}**（大括号）之间指定，并且可以由任意字符集组成。

要将实际值传递给宏文件，您可以运行 Gate，例如，如下所示：

    $ Gate -a [CoincWindow,10][lld,350][uld,650]

关于别名，值得强调以下几点：

- 命令行中别名的顺序并不重要。
- 别名区分大小写，因此 **\[lld,350\]** 与 **\[LLD,350\]** 不同。
- 运行 Gate 时，必须定义宏文件中的所有别名。如果某些未定义，simulation 将失败。

<a id="如何启动-digigate"></a>
## 如何启动 *DigiGate*

GATE 提供了一种专用于数字化仪优化的操作模式，称为 *DigiGate*（参见`digitizer_and_readout_parameters-label`）。 *DigiGate* 通过重新读取先前生成的ROOT命中文件来工作。

**DigiGate** 的使用包含两个步骤。

- 第一步，simulation按照**MacroTest.mac**运行。此宏文件应将 **Hits** 数据保存在根输出文件中，名称为 **gate.root**（这是默认名称）。

- 在第二步中，在 **MacroTest.mac** 中进行数字化仪修改（例如用于能量分辨率的新模块，或不同的死区时间...），然后使用 **gate.root** 文件作为程序 **DigiGate** 的输入文件来重复分析。这是通过使用“-d”选项启动 **Gate** 来实现的：

      Gate < MacroTest.mac

-\> 使用 *Hits* 信息生成根输出文件。

-\> MacroTest.mac 的数字化仪与根输出文件的名称一起更改：

    Gate --d < MacroTest.mac 

-\> 生成一个新的根输出文件，其中包含由于不同数字化仪而产生的更改，而无需重复粒子生成及其传播。用户可以使用以下GATE命令来读取替换名称**gate.root**的命中文件：

    /gate/hitreader/setFileName FileName

<a id="如何分离体模和探测器跟踪-相空间方法"></a>
## 如何分离体模和探测器跟踪 - 相空间方法

为了加速simulation，可以分割和分离粒子跟踪。这是一种相空间方法，可以将模型跟踪粒子历史记录存储在根文件中并将其用作探测器跟踪的输入文件。

<a id="在跟踪器模式下使用-gate-幻象跟踪"></a>
### 在跟踪器模式下使用 Gate：幻象跟踪

基本上，如文件夹example_TrackerDetector所示，可以使用 3 个主要命令行来使用幻像跟踪器模式：

    # Selection of the tracking mode
    #
    /gate/stepping/SetMode Tracker
    #
    # Setting of the policy regarding the tracker mode
    #
    /gate/stepping/SetPolicy Option1
    /gate/stepping/SetPolicy Option2

**Option1** 变量可以从以下列表中选择：

- StopOnPhantomBoundary（默认）：跟踪粒子直到幻影边界之前的最后一次命中；
- StopAfterPhantomBoundary：跟踪粒子直到幻影边界后第一次命中；
- KillTrackAndSecondaries: StopOnPhantomBoundary + 无二次生产。

**Option2** 变量可以选自：

- KeepAll（默认）：存储所有粒子（初级和次级）
- KeepOnlyPrimaries：仅存储source粒子
- KeepOnlyPhotons：仅存储光子
- KeepOnlyElectrons：仅存储电子

还提供两个附加命令行选项：

    /gate/stepping/SetEnergyThreshold aThreshold keV

WIth此选项，只有到达幻影边界且能量大于**aThreshold**（以keV表示）能量阈值的粒子才会被存储：

    /gate/stepping/SetTextOutput status

状态标志设置为“开”或“关”。此命令将打印 PostStepInfo.txt 文件中的 *Tracks* 信息。

最后跟踪器模式采集将生成N个名为OutPutRoot_TrackerData_number.root的根文件。基本输出名称（在本示例中为 OutPutRoot）由用户使用通常的输出命令行来选择以设置文件名：

    /gate/output/root/setFileName OutPutRoot

<a id="在探测器模式下使用-gate-探测器跟踪"></a>
### 在探测器模式下使用 Gate：探测器跟踪

在跟踪器模式采集期间，会生成具有以下名称架构的 N 个文件：

- OutPutRoot_TrackerData.root
- OutPutRoot_TrackerData_1.root
- OutPutRoot_TrackerData_2.root
- ...
- [OutPutRoot_TrackerData]()(N-1).root

要使用检测器模式，用户必须选择模式并指定在跟踪器模式期间生成 N TrackerData 文件。所有这些都可以使用以下 2 个命令行来完成：

    /gate/stepping/SetMode Detector
    /gate/stepping/SetNumberOfTrackerDataFiles N

<a id="探测器模式下的新命令"></a>
### 探测器模式下的新命令

在检测器模式下，我们需要告诉GATEN个TrackerData文件是在跟踪器模式下生成的，我们应该使用这些命令行：

    /gate/stepping/SetMode Detector
    /gate/stepping/SetNumberOfTrackerDataFiles N

<a id="批处理模式"></a>
## 批处理模式

可以在*批处理*模式下运行门simulation，i.e。无需每次都进入解释器并运行 **/control/execute** 和 **exit** 命令。

如果要在*批*模式下运行模拟，可以通过在要运行的宏的文件名之前键入别名值或（--qt 参数）来实现。例如：

    $ Gate -a [CoincWindow,10][lld,350][uld,650] myScanner.mac

或者：

    $ Gate --qt myScanner.mac

为了返回命令提示符，**myScanner.mac** 文件中的最后一行必须是：

    exit

这非常重要，尤其是当您按顺序运行一系列模拟时。如果 Gate 没有找到退出命令，它将返回到用户界面提示符，并且其余的模拟将不会运行。

建议通过将simulation（物理过程列表、sources、运行时等）的终端输出写入文本文件而不是在终端中打印来重定向。这允许存储每个simulation的终端输出以供以后查看。例如：

    $ Gate -a [CoincWindow,10][lld,350][uld,650] myScanner.mac > terminal_output.txt

上述命令创建一个名为terminal_output.txt的文件，并且不会打印到终端窗口。

当以批处理模式从命令行同时运行多个模拟时，通常需要让进程在后台运行。这可以通过在命令末尾插入与号“&”来实现。例如：

    $ Gate -a [CoincWindow,10][lld,350][uld,650] myScanner.mac > terminal_output.txt &

建议（尽管不是强制）避免在批处理模式下运行可视化命令。

<!-- Source: visualization.rst -->

<a id="可视化"></a>
# 可视化

<div class="contents" 深度="15" local="">

目录

</div>

<a id="介绍-3"></a>
## 介绍

GATE中的可视化选项提供与GEANT4中提供的相同的功能。 GEANT4 中用于可视化探测器几何结构、粒子轨迹、跟踪步骤等的大多数选项也可在 GATE 中使用。 GATE 中可以选择的图形系统有：存储和立即模式下的DAWNFILE、VRMLFILE（版本 1 和 2）和 OpenGL，需要 OpenGL 作为外部库。大多数图书馆都是免费提供的。

<a id="重要提示"></a>
## 重要提示

使用 OpenGL 加载数字图像时，建议使用 OpenGL Immediate-X 查看器，而不是常用的 Stored-X 查看器。

使用DAWN和VRMLVIEW，复杂的几何形状，例如圆柱形PET系统中的大量晶体，可能需要很长时间才能渲染。要减小文件大小并加快可视化速度，可以使用以下选项：

    /gate/crystal/vis/setVisible 0 

使用该选项，单个晶体不会被渲染，而是显示为线框。

另一个重要的一点是，从 geant4 版本 11 开始，您需要确保在使用 **/vis/open** 创建可视化之前使用 **/gate/run/initialize** 初始化 simulation

<a id="命令行"></a>
## 命令行

GEANT4-包提供的基本命令可用于设置基本可视化选项，如下所示。

<a id="opengl-可视化"></a>
### OpenGL 可视化

最好的方法是让Geant4使用**/vis/open OGL**选择最佳的OpenGL模式，而不是强制选择用户系统上可以存在或不存在的模式。

- 所有OpenGL命令均可在此处获得：

<http://geant4.slac.stanford.edu/Presentations/vis/G4OpenGLTutorial/G4OpenGLTutorial.html>

例如，如果您希望更改 simulation 的中心以缩放到其特定部分，您可以使用平移命令并放大：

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

以下命令实现 GATE 中相关的附加选项：

    # draw object in WireFrame Mode
    /gate/block/vis/forceWireframe 

或者：

    # draw object to appear as a solid 
    /gate/block/vis/forceSolid

    # define object color
    /gate/block/vis/setColor blue 

与此处示例中的块不同，水晶、source、扫描仪等对象可以分配特定的可视化属性。

自 6.0.0 版本以来，“自动更新”功能已被删除，必须使用手动几何更新。这可以随时在GATE命令提示符环境中使用以下命令来完成：

    /gate/geometry/rebuild

否则，当给出 /gate/run/initialize 命令时，完整的几何构建就会完成。

<a id="图像可视化"></a>
## 图像可视化

从 7.0 开始，GATE 可以显示带有 OpenGL 的图像，但仅限于立即模式，并且图像的 volume 必须处于 WireFrame 模式下。此功能适用于 X11 和 Qt。

<a id="立即模式"></a>
## 立即模式

命令：

    /vis/open OGLI

![Figure 2: Opengl immediate](../figures/Opengl_immediate.jpg)

*OpenGL立即模式*

<a id="存储模式"></a>
## 存储模式

命令：

    /vis/open OGLS

![Figure 3: Opengl stored](../figures/Opengl_stored.jpg)

*OpenGL存储模式*

<a id="dawn-可视化"></a>
### DAWN 可视化

与基于 OpenGL 的实时可视化不同，将图像存储在文件（主要是 eps）中以供进一步处理可能会很有用。 DAWN提供了这样的选项。

该软件包可以从 Internet 下载并按照 <http://geant4.kek.jp/~tanaka/src/dawn_3_85e.taz> 中给出的说明进行安装

要在宏中使用DAWN和DAWNFILE，应使用特定的打开命令来代替OpenGL的打开：

    /vis/open DAWNFILE
    /vis/viewer/reset
    /vis/viewer/set/viewpointThetaPhi 30 0
    /vis/viewer/zoom 1.5
    /vis/drawVolume
    /tracking/storeTrajectory 1
    /vis/scene/endOfEventAction accumulate
    /vis/viewer/update /vis/viewer/refresh 

必须在 shell 脚本中设置特定的环境变量才能访问 GATE 中的 DAWN。例如，在 C-shell 中：

    if ( Xn == Xy ) then
    setenv G4VIS_BUILD_DAWN_DRIVER 1 
    echo "On this machine the G4VIS_BUILD_DAWN_DRIVER= G4VIS_BUILD_DAWN_DRIVER"
    endif 

还有：

    if ( Xn == Xy ) then
    setenv G4VIS_USE_DAWN 1$
    echo "On this machine the G4VIS_USE_DAWN= G4VIS_USE_DAWN"
    endif

<a id="vrml-可视化"></a>
### VRML 可视化

有时，通过交互操作可视化场景来检查几何设置可能会有所帮助。这些功能由选项 VRML2FILE 与适当的查看器（如 vrmlview）结合提供。此类查看器可以从以下位置免费下载：<http://www.sim.no/products/VRMLview/>

必须首先设置一个特定的环境变量：

    setenv G4VRMLFILE_VIEWER vrmlview 

要在 Gate 中使用此选项，必须将以下行添加到宏中，而不是相应的 OpenGL 开头：

    /vis/open VRML2FILE 

同样，必须正确设置环境变量（此处为 C-schell 示例）：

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

在GATE的处理过程中，会写入一个扩展名为wrl的文件。

<a id="轴-2"></a>
### 轴

*世界*中的任何位置都是相对于三轴系统定义的：X、Y 和 Z。可以使用以下命令在显示窗口中看到这三个轴：

    /vis/scene/add/axes

<!-- Source: imaging_applications.rst -->

<a id="影像应用"></a>
# 影像应用

[示例列表](https://github.com/OpenGATE/GateContrib/tree/master/imaging)

<!-- Source: defining_a_system_scanner_ct_pet_spect_optical.rst -->

<a id="定义一个系统"></a>
# 定义一个系统

<div class="contents" 深度="15" local="">

目录

</div>

<a id="定义-2"></a>
## 定义

系统是GATE的关键概念。它提供了预定义几何形状的“模板”来模拟扫描仪。一个系统可用于对具有相同一般几何特征的多个扫描仪进行建模。它可以被视为一种由以某种方式组织的关键组件描述的模板，即所谓的“树级结构”，每个组件都有自己的特定角色或顺序。

例如，在圆柱形PET扫描仪系统中，包含晶体的几何*volumes*被分组在矩阵中，它们本身组装在子模块和模块中。在该结构的顶层，由模块组成的扇区在圆柱形表面上“重复”以构建整个设备。因此，可以使用该系统来描述遵循此结构的一系列PET扫描仪，如`5sector`所示，由称为*rsectors*、*modules*、*submodules*、*crystal*和finally（crystal）*layer*的volumes组成。

GATE 中提供了不同的系统：*扫描仪*、*SPECTHead*、*cylindricalPET*、*ecat*、*CPET*、*OPET* 和 *OpticalSystem*，可用于模拟大多数现有的成像设备。

![Figure 1: 5sector](../figures/5sector.jpg)

*由 5 个扇区、4 个模块（沿 Z 轴重复）、3 个子模块（沿 Y 轴重复）、64 个晶体 (8 x 8) 和 2 层（红色和黄色）组成的体模和圆柱形 PET 系统的图片*

<a id="系统的选择"></a>
## 系统的选择

可以在不使用系统的情况下使用GATE，但在这种情况下，将无法获得有关探测器中粒子相互作用的信息。原因是volumes中的*命中*（扫描仪的探测器部分内部发生的相互作用，参见`digitizer_and_readout_parameters-label`）仅记录属于定义系统的volumes（那些volumes被声明为*crystalS*，*SD*用于*敏感探测器*，参见`attaching_the_sensitive_detectors-label`）。当用户仅测试扫描仪几何形状时，不需要使用预定义的系统。但如果用户想要记录与探测器内的粒子历史相关的信息，则几何形状必须与系统相关联。本节介绍将几何图形与系统关联的元素和规则。

<a id="几何约束"></a>
### 几何约束

除了通用系统*扫描仪*之外，还应首先考虑不同组件（龙门架、扇形、桶等）的*几何*形状以及晶体或探测器材料（*e.g.*闪烁体）的形状。

每个*级别*都必须分配给几何体的物理volume。级别 volume 必须完全包含在上层 volume 中。

必须设置级别数，并且必须符合`system_tab`中列出的规范。不同敏感volumes的编号完全由系统的选择来设置，并符合特定的输出格式。

每个级别中组件的最大数量取决于输出格式，因为它可能受到用于晶体编号的位数的限制。有关详细信息，请参阅`data_output-label`。

<a id="与-daq-电子器件的-simulation-相关的限制"></a>
### 与 DAQ 电子器件的 simulation 相关的限制

设计电子卡simulation时必须考虑几点。首先，应对整个读出电子器件进行分析，明确其主要部件。这不仅涉及单通道simulation（具有阈值响应等效应），还涉及不同通道之间的串扰，包括同一级别组件之间的电子或光学串扰。对于PET扫描仪，必须基于*单组件*模拟来模拟两个通道之间的重合。在GATE中，可以通过数字转换器模块引入所有这些信号处理步骤（参见`digitizer_and_readout_parameters-label`），在不同级别或深度上操作，如`keywords_tab`中所示。这里使用深度值来标记在某个级别上运行的一组相似组件，该级别可以是闪烁体块级别（深度=5的晶体，或深度=1的一组晶体矩阵，这些示例中给出的深度值指的是圆柱形PET系统）。

为了模拟与用于探测器建模的系统一致的电子处理，应使用以下程序：

- 重新组合不同级别的探测器电子元件。
- 列出用于结果组的信号处理（参见`digitizer_and_readout_parameters-label`中的*加法器*、*读数*、*死区时间*），
- 将来自不同volumes的信号与例如volume的信号求和的读出模块组合，或者串扰和/或信号与重合之间的重合。

NOTE：不同级别的器件可以进行一种或多种串扰处理，例如晶体之间的串扰，然后是模块之间的串扰。这种处理涉及同一级别的组件。对于PET扫描仪，通过测试最上层的数字差异（如表中定义为深度= 1）来验证重合。该测试可以拒绝相邻逻辑结构之间的偶然重合。当用户构建几何图形时，此逻辑组织应对应于使用此重合排序的系统的第一级（参见`digitizer_and_readout_parameters-label`）。

<a id="如何将几何图形连接到系统"></a>
## 如何将几何图形连接到系统

几何体和系统之间的连接分以下几个步骤进行：

- 首先需要定义几何结构，记住它必须满足一些约束，如前面所述。

- 然后，必须在simulation过程中使用“附加”命令和对应于一级几何结构的特定*关键字*参数来引入或“附加”系统几何形状。该附件的通用宏行是：

      systems/SystemName/Level/attach UserVolumeName

在哪里：

> - *SystemName* 是系统的具体名称（第 1 列中的条目之一），
> - *Level* 是级别的具体名称（参见第 2 列），
> - *UserVolumeName* 是用户根据`defining_a_geometry-label` 的约定为volume 指定的名称。

- 最后，必须定义与系统相对应的具体输出以进行进一步的数据分析（参见`data_output-label`）。

<table> <caption>GATE 中提供的不同系统及其特性。第二列列出了宏中也使用的一些关键字（完整列表另请参见表 2）。第三列中的形状描述了母亲volume，由“女儿”volumes组成，如第1章中所述。 3：盒子意味着盒子形状的母体volume包含一系列子盒子，圆柱体母体volumes将包含圆柱体。圆柱体在这里被理解为由内半径和外半径定义的管扇区。</caption> <thead> <tr> <th>系统</th> <th colspan="2">组件和形状</th> <th>可用输出</th> </tr> </thead> <tbody> <tr> <td rowspan="5">扫描仪或PETscanner</td> <td>level1</td> <td rowspan="5">几何形状不固定</td> <td rowspan="5"><p>基本输出：ASCII或ROOT。巧合仅适用于“PETscanner”系统</p> <p>“level5”密钥是在 Gate v8.2 之后引入的。对于Gate v8.2，使用了关键层0和层1</p></td> </tr> <tr> <td>level2</td> </tr> <tr> <td>level3</td> </tr> <tr> <td>level4</td> </tr> <tr> <td>level5</td> </tr> <tr> <td rowspan="3">CTscanner</td> <td>模块</td> <td>框</td> <td rowspan="3">原始数据，ASCII、ROOT</td> </tr> <tr> <td>集群</td> <td>框</td> </tr> <tr> <td>像素</td> <td>框</td> </tr> <tr> <td rowspan="5">CPET</td> <td>扇区</td> <td>圆柱体</td> <td rowspan="5">基本输出：ASCII、ROOT</td> </tr> <tr> <td>盒式磁带</td> <td>圆柱体</td> </tr> <tr> <td>模块</td> <td>盒子</td> </tr> <tr> <td>水晶</td> <td>盒子</td> </tr> <tr> <td>层</td> <td>盒子</td> </tr> <tr> <td rowspan="5">圆柱形PET</td> <td>rsector</td> <td>盒子</td> <td rowspan="5">基本输出：ASCII， ROOT 和原始。具体：LMF</td> </tr> <tr> <td>模块</td> <td>盒子</td> </tr> <tr> <td>子模块</td> <td>盒子</td> </tr> <tr> <td>水晶</td> <td>盒子</td> </tr> <tr> <td>层</td> <td>盒子</td> </tr> <tr> <td rowspan="2">SPECThead</td> <td>水晶</td> <td rowspan="2">几何形状不固定</td> <td rowspan="2"><p>基本输出：ASCII、ROOT和原始数据。具体：</p> <p>PROJECTIONSET或INTEFILE，没有巧合</p></td> </tr> <tr> <td>像素</td> </tr> <tr> <td rowspan="2">ecat</td> <td>block</td> <td rowspan="2">box</td> <td rowspan="2">基本输出：ASCII， ROOT 和原始。具体：SINOGRAM或ECAT7</td> </tr> <tr> <td>crystal</td> </tr> <tr> <td rowspan="2">ecatAccel</td> <td>block</td> <td rowspan="2">box</td> <td rowspan="2">基本输出：ASCII、ROOT和原始。具体：SINOGRAM或ECAT7</td> </tr> <tr> <td>crystal</td> </tr> <tr> <td rowspan="5">OPET</td> <td>rsector</td> <td>box</td> <td rowspan="5">基本输出：ASCII、ROOT和原始。具体：LMF</td> </tr> <tr> <td>模块</td> <td>盒子</td> </tr> <tr> <td>子模块</td> <td>盒子</td> </tr> <tr> <td>水晶</td> <td>盒子</td> </tr> <tr> <td>层</td> <td>楔形</td> </tr> <tr> <td rowspan="2">OpticalSystem</td> <td>水晶</td> <td rowspan="2">几何形状不固定</td> <td rowspan="2">基本输出：ROOT和原始。具体：PROJECTIONSET</td> </tr> <tr> <td>像素</td> </tr> </tbody> </table>

<table> <caption>与“attach”命令一起使用的系统组件定义相对应的关键字。至少必须将一个级别附加到系统。如有必要，这些级别的名称可以用作数字化仪模块的输入：例如，可以对每个级别的电子设备的不同电子死区时间进行建模。此处列出的最后两行仅供参考，与“点击”相关，仅适用于“敏感”volume。请参阅第 1 章。 5 有关此主题的更多详细信息。</caption> <thead> <tr> <th>系统</th> <th>附加关键字参数</th> <th>读出分段深度</th> </tr> </thead> <tbody> <tr> <td rowspan="5">扫描仪</td> <td>"level1"</td> <td>1</td> </tr> <tr> <td>“level2”</td> <td>2</td> </tr> <tr> <td>“level3”</td> <td>3</td> </tr> <tr> <td>“level4”</td> <td>4</td> </tr> <tr> <td>“level5”</td> <td>5</td> </tr> <tr> <td rowspan="3">CTscanner</td> <td>“模块”</td> <td>1</td> </tr> <tr> <td>“cluster_0...2”</td> <td>2</td> </tr> <tr> <td>“pixel_0...2”</td> <td>3</td> </tr> <tr> <td rowspan="5">cylindricalPET</td> <td>“rsector”</td> <td>1</td> </tr> <tr> <td>“模块”</td> <td>2</td> </tr> <tr> <td>“子模块”</td> <td>3</td> </tr> <tr> <td>“水晶”</td> <td>4</td> </tr> <tr> <td>“层[i]，i=0,3”</td> <td>5</td> </tr> <tr> <td rowspan="5">CPET</td> <td>“扇区”</td> <td>1</td> </tr> <tr> <td>“磁带”</td> <td>2</td> </tr> <tr> <td>“模块”</td> <td>3</td> </tr> <tr> <td>“水晶”</td> <td>4</td> </tr> <tr> <td>“层[i]，i=0,3”</td> <td>5</td> </tr> <tr> <td rowspan="2">SPECThead</td> <td>“水晶”</td> <td>1</td> </tr> <tr> <td>“像素”</td> <td>2</td> </tr> <tr> <td rowspan="2">ecat</td> <td>“块”</td> <td>1</td> </tr> <tr> <td>“水晶”</td> <td>2</td> </tr> <tr> <td rowspan="2">ecatAccel</td> <td>“块”</td> <td>1</td> </tr> <tr> <td>“水晶”</td> <td>2</td> </tr> <tr> <td rowspan="5">OPET</td> <td>“rsector”</td> <td>1</td> </tr> <tr> <td>“模块”</td> <td>2</td> </tr> <tr> <td>“子模块”</td> <td>3</td> </tr> <tr> <td>“水晶”</td> <td>4</td> </tr> <tr> <td>“层[i]，i=0,7”</td> <td>5</td> </tr> <tr> <td rowspan="2">OpticalSystem</td> <td>“水晶”</td> <td>1</td> </tr> <tr> <td>“像素”</td> <td>2</td> </tr> </tbody> </table>

<a id="不同类型的系统"></a>
## 不同类型的系统

![Figure 2: Scanner system](../figures/Scanner_system.jpg)

*扫描仪系统插图。不同的volumes，特别是敏感的，可以是任何形状，这里是圆柱形扇形晶体，而不是其他系统中的盒子。扫描仪圆柱体以洋红色绘制，而扇区组件之一：Level1、Level2、Level3、Level4 分别以黄色、蓝色、绿色、红色显示。圆柱形扇形形状的“探测器”volumes以纯红色显示。*

<a id="扫描器"></a>
### 扫描器

<a id="描述"></a>
#### 描述

*扫描仪*系统是 Gate 中最通用的系统。五个不同的组件没有几何约束。

<a id="使用-2"></a>
#### 使用

可以选择树级别内volumes的不同形状，在`shape_tab`中列出的形状中

`onesectorCPET` 说明了可以使用该系统进行模拟而没有任何几何约束的探测器类型。另一方面，没有与该系统相关的特定输出格式，并且有关点击的信息仅以ROOT或ASCII格式提供。

<a id="ctscanner"></a>
### CTscanner

CTscanner系统允许您模拟简单的CT扫描仪。它具有三个可能的级别：

- **模块**组件，可以沿Y轴线性重复。
- **簇**组件，在模块内重复，允许您模拟多种像素
- **像素**组件，在簇内重复。原始数据是标准 imageCT 输出，用于存储模拟的 CT 投影并在每个时间切片生成它。图像类型是一个浮点矩阵（32 位），其尺寸由 X 和 Y 中像素数的乘积给出，内容对应于每次采集（时间片）每个像素的计数数。

向用户建议三种类型的模拟：

- **完成simulation:** 模块、簇和像素是用户定义的。所有volumes均由Geant4创建，并且可以在像素级（级别3）进行数字化。
- **快速simulation:** 仅定义了模块级别。 Geant4创建一个对应于CT模块的volume（仅可能是一个块）并且由输出模块进行数字化。每个模块的像素数通过输出模块信使给出。这种模式速度更快，因为仅模拟一个Geant4volume，但显然，只能保证相当近似的扫描仪响应。
- **使用方差减少技术 (VRT) 完成simulation：** 与完整simulation相同，组件（像素、簇和模块）是用户定义的。与完整的simulation不同，在探测器中使用Geant4，用户处理CT扫描仪表面上的粒子。有关更多信息，请参阅下面的部分。

这种方差减少技术 (VRT) 的开发目的是使 simulation 时间更快。以下是实施的连续步骤：

- **粒子在世界中的产生和传播**，然后检测探测器表面上的粒子。粒子通过检测器的传播被“杀死”，以便我们自己进行检测，而不是通过Geant4。
- **使用标准模型计算粒子通过探测器的平均自由程** (MFP)（尚未实现与低能模型的兼容性）
- **计算探测器中粒子的路径**：

$`PATH = MFP * - log( 1 - R )`$

R 是 0 到 1 之间均匀分布的随机数

用户可以对每个粒子执行最后一步 K 次，以便通过避免粒子的新生成和传播来减少simulation时间。然而，它对输出数据的方差有影响。以下方案显示了带有 simulation 和不带有 VRT 的差异：

![Figure 3: VRTscheme](../figures/VRTscheme.png)

*VRT方案*

N：生成粒子的平均值，$`\sqrt{N}`$其标准差。

p：粒子检测的二项式概率。

n = Np：检测到的粒子数的平均值，$`\sqrt{n} = \sqrt{Np}`$其标准差。

simulation时间随着K线性减小。但是K$`\geqslant 10`$，因为方差的减小应该避免。如需更深入的了解，请参阅下表和图表。

![Figure 4: TableVRT](../figures/TableVRT.png)

*VRT表*

表中对应的simulation为：

- 硅 (Si) 材质的 10,000 像素 (0.5x0.5x0.5 mm3) 探测器
- 单色source (17.6 keV)
- 曝光时间1秒

![Figure 5: GraphVRT](../figures/GraphVRT.png)

*VRT图表*

<a id="使用-3"></a>
#### 使用

**示例 1：完成 CT simulation**：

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

**示例 2：用 VRT** 完成 CT simulation

与完整的simulation相同，不同之处在于输出（K = 5）：

    /gate/output/imageCT/vrtFactor 5

**示例 3：快速CTsimulation**：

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

<a id="cylindricalpet"></a>
### CylindricalPET

<a id="描述-2"></a>
#### 描述

**CylindricalPET**是PET系统，可以描述大多数小动物PET扫描仪。 *cylindricalPET* 的主要特点是能够以 Crystal Clear Collaboration 开发的列表模式格式 (LMF) 记录输出数据。 LMF 的完整描述可在`lmf_output-label` 中找到。

CylindricalPET 基于圆柱形几何形状，由从母亲到女儿的 5 个层次结构组成，定义如下：

- **世界** **cylindricalPET** 被定义为世界中的圆柱体，具有非零内半径。

- **rsector**（深度=1）被定义为一个盒子，并用圆柱形PET中的*环形中继器*重复。

- **模块**（深度=2）是*rsector*内的一个盒子。它由 *cubicarray 中继器* 重复，没有 X 次重复 (*repeatNumberX = 1*)。该级别是可选的。

- **子模块**（深度=3）是*模块*内的一个盒子。它由 *cubicarray 中继器* 重复，没有 X 次重复 (*repeatNumberX = 1*)。该级别是可选的。

- **水晶**（深度=4）是*子模块*内的一个盒子。它由 *cubicarray 中继器* 重复，没有 X 次重复 (*repeatNumberX = 1*)。

- **层**（深度=5）是*晶体*内的一个（或多个，在福斯维奇系统的情况下）径向排列的盒子。中继器不应该用于层，但应该在宏中一层一层地构建它们。 *layer* 必须使用宏命令设置为敏感检测器：

      /attachCrystalSD

粗体字是专用的。另请参阅`keywords_tab`中的关键字。

*层*的材料必须是探测器的材料，例如双层 phoswich 系统的 LSO 或 BGO + GSO。其他级别的材料（晶体、子模块、模块、扇区、圆柱PET）可以是任何其他材料。

**IMPORTANT :** 可视化应该可以帮助您构建没有重叠的几何图形。 GATE执行检测volume重叠的测试，但精度有限。该测试在 Gate 初始化结束时执行（参见`getting_started-label`）：

    /run/initialize
    /geometry/test/recursive_test 

用户应仔细检查volumes是否不大于它们所包含的母volume。

<a id="使用-4"></a>
#### 使用

下面给出了遵循CylindricalPET系统结构的PET扫描仪的定义示例。扫描仪的定义应在宏的开头、初始化之前执行：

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

<a id="cpet"></a>
### CPET

该系统是针对 CPET 类扫描仪（C-PET Plus，飞利浦医疗系统公司，荷兰）的simulation 定义的，具有一圈NaI 晶体，具有弯曲形状。对于此扫描仪，除了系统级别之外的单个级别足以描述volume层次结构。

<a id="描述-3"></a>
#### 描述

该系统的特殊之处在于具有基于*圆柱*形状的圆柱形扇形组件（定义参见`pie_sector`和`defining_a_geometry-label`），而这些组件在其他系统中通常是盒子。

![Figure 6: pie_sector](../figures/Pie_sector.jpg)

*CPET扇区volume的定义。该系统允许定义圆柱形扇区，而不是像其他PET系统*中那样定义盒子形状的扇区

<a id="使用-5"></a>
#### 使用

![Figure 7: onesectorCPET](../figures/OnesectorCPET.jpg)

*一颗NaI弯曲形状的水晶*

![Figure 8: fullsectorCPET](../figures/FullsectorCPET.jpg)

*在环形中继器之后，扫描仪由 6 个 NaI 晶体组成*

下面描述的是适用于对具有弯曲形状的 NaI 晶体的单环扫描仪进行建模的代码示例：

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

然后，对象 *crystal* 被附加到 CPET 系统中的相应组件（级别 1：CPET 系统的扇区级别 - 有关详细信息，请参阅上一节）：

    /gate/systems/CPET/sector/attach crystal 

晶体被设置为敏感探测器（参见`the_crystalsd-label`）：

    /gate/crystal/attachCrystalSD 

数字化仪部分（参见`digitizer_modules-label`）由*加法器*模块和一些模糊模块（参见`digitizer_and_readout_parameters-label`）组成。

<a id="埃卡特"></a>
### 埃卡特

<a id="描述-4"></a>
#### 描述

ecat 系统是 *cylindricalPET* 的简化版本，之所以命名为 *ecat*，是因为它适合对来自 CPS Innovations（诺克斯维尔、TN、U.S.A.）的 **ECAT** 系列的 PET 扫描仪进行建模。此类扫描仪基于块检测器原理，由晶体阵列组成，通常为 8 x 8，由几个光电倍增器（通常为 4 个）读取。这些块沿着环形几何形状组织，以产生多环检测器。

具有 ecat 定义的宏示例如下：

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/PET/PET_Ecat_System.mac>

ecat 系统只有三个层级：一层用于整个探测器 (*base*)，一层用于块 (*block*)，一层用于块内的晶体 (*crystal*)。

除了标准输出模块（*ASCII* 和 *root*）之外，还有两个附加输出模块专门与 *ecat* 系统关联，并且对应于正弦图格式。这些是 *sinogram* 和 *ecat7* 输出模块，在`sinogram_output-label`和`ecat7_output-label`中讨论。

<a id="使用-6"></a>
#### 使用

下面描述的是用于对四块环扫描仪进行建模的代码示例。

它必须以所选系统命名（此处为 *ecat*），并被定义为 *world* 的 volume 子系统。它具有环形形状，应包含所有探测器（参见`EcatBase`）：

    /gate/world/daughters/name ecat 
    /gate/world/daughters/insert cylinder 
    /gate/ecat/setMaterial Air 
    /gate/ecat/geometry/setRmax 442.0 mm 
    /gate/ecat/geometry/setRmin 412.0 mm 
    /gate/ecat/geometry/setHeight 155.2 mm 
    /gate/ecat/setTranslation 0.0 0.0 0.0 mm 

![Figure 9: EcatBase](../figures/EcatBase.jpg)

*基础的定义*

![Figure 10: EcatBlock](../figures/EcatBlock.jpg)

*块的定义*

以下命令设置基本 *ecat* 中第一个块的大小和位置。它是一个长方体，应包含一个块内的所有晶体。对于在底座 *ecat* 上轴向居中的多块环系统，第一个块的轴向位置应设置为零（参见`EcatBase`）：

    /gate/ecat/daughters/name block 
    /gate/ecat/daughters/insert box 
    /gate/block/placement/setTranslation 427.0 0.0 0.0 mm 
    /gate/block/geometry/setXLength 30.0 mm 
    /gate/block/geometry/setYLength 35.8 mm 
    /gate/block/geometry/setZLength 38.7 mm 
    /gate/block/setMaterial Air 

![Figure 11: EcatCrystal](../figures/EcatCrystal.jpg)

*晶体的定义*

接下来的命令设置*块*内第一个晶体的大小和位置。对于以*块*为中心的晶体阵列，第一个晶体的位置应位于块的中心（参见`EcatCrystal`）：

    /gate/block/daughters/name crystal 
    /gate/block/daughters/insert box 
    /gate/crystal/placement/setTranslation 0.0 0.0 0.0 mm 
    /gate/crystal/geometry/setXLength 30.0 mm 
    /gate/crystal/geometry/setYLength 4.4 mm 
    /gate/crystal/geometry/setZLength 4.75 mm 
    /gate/crystal/setMaterial BGO 

最后，描述了晶体阵列。定义块内晶体的采样，以及块内晶体阵列的大小和采样。晶体阵列以原晶体的位置为中心：

    /gate/crystal/repeaters/insert cubicArray 
    /gate/crystal/cubicArray/setRepeatNumberX 1 
    /gate/crystal/cubicArray/setRepeatNumberY 8 
    /gate/crystal/cubicArray/setRepeatNumberZ 8 
    /gate/crystal/cubicArray/setRepeatVector 0. 4.45 4.80 mm 

要创建完整的扫描仪，必须定义环。以下命令设置每个块环的块数和块环数。多个块环系统将在原始块的轴向位置上轴向居中：

    /gate/block/repeaters/insert linear 
    /gate/block/linear/setRepeatNumber 4 
    /gate/block/linear/setRepeatVector 0. 0. 38.8 mm 
    /gate/block/repeaters/insert ring 
    /gate/block/ring/setRepeatNumber 72 

此描述导致 4 块环扫描仪，*i.e.* 32 晶体环扫描仪，每个晶体环有 576 个晶体。

然后使用命令行将对象 *block* 和 *crystal* 连接到 ecat 系统中相应的组件：

    systems/ecat/block/attach block 
    systems/ecat/crystal/attach crystal 

为了检测事件，晶体最终被设置为敏感检测器（参见`the_crystalsd-label`）：

    /gate/crystal/attachCrystalSD 

数字化仪部分（参见`digitizer_modules-label`）可以与圆柱形PET系统相同。

<a id="ecat加速器"></a>
### ecat加速器

<a id="描述-5"></a>
#### 描述

引入 ecatAccel 系统是为了对新的 PET 扫描仪系列 ECAT ACCEL 进行建模（来自诺克斯维尔的CPS Innovations、TN、U.S.A.）。 ecatAccel 系统与 ecat 系统的几何形状不同：检测块沿球环排列，而 ecat 系统则沿圆环排列。由于数据处理和输出格式高度依赖于扫描仪的几何形状，因此有必要引入一个新系统，尽管它与 ecat 系统具有许多共同特征。与 ecat 系统相同的层次级别（基础、块和晶体）用于描述 ecatAccel 系统的几何形状，并且还提供相同的标准输出模块（ASCII和根）和特定输出（sinogram 和 ecat7）。有关 ecatAccel 系统的正弦图和 ecat7 输出的更多信息，请参阅`sinogram_output-label`和`ecat7_output-label`。

<a id="使用-7"></a>
#### 使用

下面描述的是用于对BIOGRAPH-LSO(SIEMENS-CTI)PET-CT扫描仪的ACCELPET扫描仪建模的代码示例。

扫描仪以所选系统命名（此处为 ecatAccel），并被定义为世界的 volume 女儿。至于 ecat 系统，它具有环形形状并且应包括所有探测器（参见`EcatBase`）。对于BIOGRAPH，可以描述如下：

底座描述为：

    /gate/world/daughters/name ecatAccel 
    /gate/world/daughters/insert cylinder 
    /gate/ecatAccel/setMaterial Air 
    /gate/ecatAccel/geometry/setRmax 437.0 mm 
    /gate/ecatAccel/geometry/setRmin 412.0 mm 
    /gate/ecatAccel/geometry/setHeight 162. mm 
    /gate/ecatAccel/setTranslation 0.0 0.0 0.0 mm

然后描述该块：第一个块的大小和位置在基本 ecatAccel 内设置。至于ecat系统，它是一个长方体，并且应该包括一个块内的所有晶体。对于在底座 ecatAccel 上轴向居中的多块环系统，第一个块的轴向位置应设置为零：

    /gate/ecatAccel/daughters/name block 
    /gate/ecatAccel/daughters/insert box 
    /gate/block/geometry/setXLength 51.6 mm 
    /gate/block/geometry/setYLength 25.0 mm 
    /gate/block/geometry/setZLength 51.6 mm 
    /gate/block/setMaterial Air 

然后指定晶体的几何形状和设置。以下命令设置块内第一个晶体的大小和位置。对于以块为中心的晶体阵列，第一个晶体的位置应位于块的中心：

    /gate/block/daughters/name crystal 
    /gate/block/daughters/insert box 
    /gate/crystal/placement/setTranslation 0.0 0.0 0.0 mm 
    /gate/crystal/geometry/setXLength 6.45 mm 
    /gate/crystal/geometry/setYLength 25.0 mm 
    /gate/crystal/geometry/setZLength 6.45 mm 
    /gate/crystal/setMaterial LSO 

然后在块内描述晶体阵列。晶体阵列将以原始晶体的位置为中心：

    /gate/crystal/repeaters/insert cubicArray 
    /gate/crystal/cubicArray/setRepeatNumberX 8 
    /gate/crystal/cubicArray/setRepeatNumberY 1 
    /gate/crystal/cubicArray/setRepeatNumberZ 8 
    /gate/crystal/cubicArray/setRepeatVector 6.45 0.0 6.45 mm 

最后，描述了扫描仪的不同环。指示每个块环的块数（命令 setRepeatNumberWithTheta）以及块环的数量（命令 setRepeatNumberWithPhi）。块环中两个相邻块之间的角度用命令 setThetaAngle 设置，属于轴向方向上两个相邻环的两个相邻块之间的角度用命令 setPhiAngle 设置。多个挡块环将在原始挡块的轴向位置上轴向居中：

    /gate/block/repeaters/insert sphere 
    /gate/block/sphere/setRadius 424.5 mm 
    /gate/block/sphere/setRepeatNumberWithTheta 3ionSource 
    /gate/block/sphere/setRepeatNumberWithPhi 48 
    /gate/block/setThetaAngle 7.5 deg 
    /gate/block/setPhiAngle 7.5 deg 

该描述产生了 3 块环扫描仪，i.e。 24个水晶环扫描仪，每个水晶环有384个水晶。

对象块和水晶附加到 ecatAccel 系统中相应的组件上：

    /gate/systems/ecatAccel/block/attach block 
    /gate/systems/ecatAccel/crystal/attach crystal 

对于 ecat 系统，敏感探测器设置在晶体上，数字转换器部分与圆柱形 PET 系统相同。

<a id="opet"></a>
### OPET

<a id="描述-6"></a>
#### 描述

引入OPET系统来模拟新的PET原型。

<a id="使用-8"></a>
#### 使用

下面描述的是用于对 OPET PET 扫描仪进行建模的代码示例：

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

`OPET2-1` 显示最终的OPET 扫描仪。

![Figure 12: OPET2-1](../figures/OPET2.jpg)

*OPET扫描仪*

<a id="specthead"></a>
### SPECTHead

<a id="描述-7"></a>
#### 描述

*SPECTHead* 是SPECT系统，适用于GATE内的SPECT专用扫描仪模型。指定SPECThead的主要原因是它可以耦合到InterFile输出，这在`interfile_output_of_projection_set-label`中讨论。定义典型SPECT扫描仪的示例宏可以在以下位置找到：

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/SPECT/SPECT.mac>

其中调用特定的Interfile输出模块。

SPECThead系统是一个盒形几何元素，由三个层次结构级别组成：

- **base** 始终附加在 volume SPECThead 后面，这是一个专用词。
- **晶体**，耦合到主探测器块。
- **像素** 可用于对像素化探测器进行建模。

如果使用统一的探测器模块，则“晶体”材料应为探测器的材料。如果探测器是像素化的，则*像素*材料定义应对应于探测器材料，而晶体材料可以是任何非特定的材料。

<a id="使用-9"></a>
#### 使用

以下是SPECT基准宏的一部分，它与GATE软件一起分发，并且涉及SPECTHead系统：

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

*假设的四头SPECThead系统示例。本例中探测器未像素化*

<a id="准直器建模"></a>
#### 准直器建模

SPECT系统需要准直器。为平行孔准直器和扇形光束准直器开发了参数化准直器设置。它基于GEANT4复制系统，其中单个volume代表其母volume（准直器本身）内的volume（气孔）的多个副本。 SPECT 使用这种方法可以在不到一秒的时间内构建准直器几何形状。

平行孔准直器示例：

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

**！扇形光束选项发生故障 - 应该进行调试 ASAP !**

扇形束准直器建模的代码示例：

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

<a id="参数化针孔准直器建模"></a>
#### 参数化针孔准直器建模

从 Gate9.2 开始，可以定义 GateParameterisedPinholeCollimator 类的参数化针孔准直器。计算的描述和该类的一些附加信息可以在这里找到：

<https://github.com/kochebina/ParametrisedPinholeCollimator/blob/main/PinholeCollimatorClass/GATE_PinholeCollimatorClass.pdf>

用于具有四个头和多孔准直器的临床前 SPECT 扫描仪的 GATE 宏示例也位于此处：

<https://github.com/kochebina/ParametrisedPinholeCollimator/tree/main/macros>

![Figure 14:nanoSPECT_pinhole](../figures/nanoSPECT_pinhole.png)

具有四个头和针孔准直器的 nanoSPECT 相机示例。

为了使用针孔准直器，应该这样做：

    /gate/SPECThead/daughters/name colli
    /gate/SPECThead/daughters/insert pinhole_collimator

针孔准直器的几何形状被定义为一个 G4 金字塔，其中两个减锥体形成一个针孔。每个针孔都是从准直器两侧钻出的两个锥体的叠加。金字塔是用 mac 选项来反抗的：

    /gate/colli/geometry/setDimensionX1 80 mm
    /gate/colli/geometry/setDimensionY1 84 mm
    /gate/colli/geometry/setDimensionX2 80 mm
    /gate/colli/geometry/setDimensionY2 84 mm
    /gate/colli/geometry/setHeight 10 mm

准直器旋转半径，i.e。视场中心到针孔中心的距离定义为：

    /gate/colli/geometry/setRotRadius 45 mm

![Figure 15:pinhole_rot_radius](../figures/pinhole_rot_radius.png)

针孔是用选项文件定义的：

    /gate/colli/geometry/input mac/APT2.pin

选项文件APT2.pin的结构如下（示例见下表）：

    [NAME OF COLLIMATOR]
    Number of pinholes
    x y diameter cone_angle/alpha x_focal y_focal

其中x和y是针孔中心的坐标，直径是针孔的尺寸（也在中心位置），cone_angle是锥体的开口角或顶角，焦点x和y如下图所示。

![Figure 16: pinhole_for_option_file](../figures/pinhole_for_option_file.png)

.pin 文件示例：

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

在此表中可以找到对 9 孔 APT2 准直器的描述。针孔（中心）直径为2.5毫米，开口锥角为7.5度。 x 和 y 坐标是针孔的中心。焦点坐标如上图所示。

最棘手的部分是获取 .pin 文件。还可以在本文档中找到如何完成此操作的示例：

<https://github.com/kochebina/ParametrisedPinholeCollimator/blob/main/PinholeCollimatorClass/GATE_PinholeCollimatorClass.pdf>

<a id="隔膜穿透"></a>
#### 隔膜穿透

如果想要记录检测到的每个光子穿过准直器隔片的次数，则必须打开命令 recordSeptalPenetration（默认值为 false），并且隔片 volume 名称必须附加到 PhantomSD：

    /gate/output/analysis/recordSeptalPenetration true
    /gate/output/analysis/setSeptalVolumeName collimator

如果间隔 volume 名称不存在，则 simulation 将中止。

<a id="opticalsystem"></a>
### OpticalSystem

<a id="描述-8"></a>
#### 描述

*OpticalSystem* 适用于 GATE 内的光学成像建模。定义典型光学成像系统的示例宏可以在以下位置找到：

> <https://github.com/OpenGATE/GateContrib/blob/master/imaging/Optical/Optical_System.mac>

OpticalSystem 是一个盒形几何元素，由三个层次结构级别组成：

- **底座** 始终连接到 volume OpticalSystem。
- **晶体**，耦合到主探测器块。
- **像素** 可用于对像素化探测器进行建模。

![Figure 14: OpticalImaging](../figures/OpticalImaging.jpg)

*假设的OpticalImaging像素化系统的示例。像素化相机以红色模拟。黄色的附加volume可以代表一些电子板。*

<a id="使用-10"></a>
#### 使用

以下是光学成像基准宏的一部分，随GATE软件一起分发：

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

<a id="如何定义多系统探测器"></a>
## 如何定义多系统探测器

要模拟由多个探测器（PET、SPECT、CT、..）组成的多系统设备，您需要在宏中添加特殊命令，如下所述。这将允许您同时注册每个检测器内的命中。

<a id="定义系统"></a>
### 定义系统

GATE系统的标准定义是根据以下命令完成的：

    /gate/world/daughters/name  SystemName

其中SystemName必须是GATE中的可用系统名称之一（参见`system_tab`）。不幸的是，使用此命令定义系统会阻止您插入多个相同类型的系统。 GATE 中插入了另一种方法来一次定义多个系统。使用这种更通用的方法，用户可以同时模拟多个系统。现在，系统根据接下来的两个命令行由其自己的名称和类型定义：

    /gate/world/daughters/name AnyName
    /gate/world/daughters/systemType SystemType

其中，AnyName 可以是任何 Geant4 volume 名称，而 SystemType 必须是 `system_tab` 中提到的 GATE 系统的名称之一。

<a id="如何将几何图形连接到系统-2"></a>
### 如何将几何图形连接到系统

通过使用多个系统，我们必须更改附件命令以将每个系统的几何元素与其定义的组件连接起来，为此，我们使用下一个命令：

    /gate/systems/SystemName/Level/attach UserVolumeName

该命令与一个系统的形式相同，但本质区别在于，此处的SystemName可以是用户为系统指定的任何名称。

<a id="多系统示例"></a>
### 多系统示例

下面解释了创建三个系统的示例，一个系统类型为“cylindricalPET”，两个系统类型为“scanner”。请注意，对于圆柱形PET系统，没有必要使用“systemType”命令，因为这种类型的系统只有一个：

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

<a id="笔记"></a>
### 笔记

1) 仅使用一个系统时，命令“systemType”是可选的，但系统名称必须是标准定义中的GATE系统（`system_tab`中的第一列）。 2) 同理，所有系统都有不同类型的情况。 3) 一般来说，只有在模拟多个相同类型的系统时才必须使用“systemType”命令。

<!-- Source: sensitive_detector_concept.rst -->

<a id="连接敏感探测器"></a>
# 连接敏感探测器

<div class="contents" 深度="15" local="">

目录

</div>

<a id="通用"></a>
## 通用

通过构建系统为扫描仪定义模型后（参见`defining_a_system-label`），下一步是将**敏感探测器**（SD）连接到几何体的某些volumes上。与任何Geant4simulation中一样，这些敏感探测器用于使用沿粒子轨迹发生的步骤的信息来存储有关物质中粒子相互作用的信息（*点击*）。命中是探测器敏感区域中轨道物理交互的快照。 `Sensitive_detector` 说明了这些概念。命中包含与脚步对象相关的各种信息，例如脚步的能量沉积、几何信息、脚步的位置和时间等。

![Figure 1: Sensitive_detector](../figures/Sensitive_detector.jpg)

*灵敏探测器中的粒子相互作用*

GATE仅记录和存储与连接到敏感探测器的volumes的命中相关的信息。有关*非敏感* volumes 中发生的交互的所有信息都会丢失。

<a id="水晶sd"></a>
### 水晶SD

*crystalSD* 用于记录有关扫描仪（晶体或准直器）的 volumes 内发生的相互作用的信息：能量沉积、相互作用的位置、粒子的起源（发射顶点）、相互作用的类型（所涉及的物理过程的名称）等。

*crystalSD* 只能附加到属于给定系统的volumes。一旦连接*crystalSD*，它就被视为连接到该系统。可以使用命令 **attachCrystalSD** 连接此敏感探测器。这些volumes本质上是闪烁元件（晶体），但也可以连接到非闪烁元件，例如准直器、护罩或隔片。

以下是应包含在使用 *crystalSD* 的宏中的命令行示例。这些命令行必须插入到系统附件的描述之后：

第一个命令用于将闪烁晶体连接到SPECThead系统的检测级*晶体*：

    /systems/SPECThead/crystal/attach crystal 

然后，第二个命令将 crystalSD 连接到代表几何结构中的闪烁晶体的 volume：

    /gate/crystal/attachCrystalSD

Sinse Gate9.3 可以在没有系统定义的情况下连接敏感探测器：

    /gate/box2/attachCrystalSDnoSystem

<a id="幻影sd"></a>
### 幻影SD

*phantomSD* 在GATE模拟中起着至关重要的作用，因为它用于记录在扫描仪系统检测之前在volumes中发生的康普顿和瑞利相互作用的信息（e.g.，对于SPECT相机，这些volumes可以是工作台、模型和准直器，其中它可以与检索有关康普顿和瑞利相互作用的信息相关）。然后，这些数据可用于估计到达探测器的光子是直接光子还是康普顿散射光子。因此，在PET中，*phantomSD*是目前区分分散与真实巧合的唯一方法。为了模拟低能量 X 射线采集（例如 7 至 28 keV 的乳房 X 射线摄影采集），有关瑞利相互作用的信息非常重要。

使用这种类型的敏感探测器，可以检索与命中相关的两条信息：

- 在附加到 *phantomSD* 的所有 volumes 中发生的康普顿和瑞利相互作用的数量：**nPhantomCompton** 和 **nPhantomRayleigh**。这些信息也可用于具有变量 **nCrystalCompton** 和 **nCrystalRayleigh** 的 *crystalSD*。不可能将两个敏感探测器连接到同一个volume。
- 最后一个volume附加到*phantomSD*，其中发生康普顿或瑞利相互作用：**compVolName**和**RayleighVolName**。

**IMPORTANT:** 要检索有关 *phantomSD*（nPhantomCompton 和 compVolName）中发生的命中的数据输出信息，必须在 simulation 中定义 *crystalSD*。否则，将创建数据输出变量，但该变量将为空。当满足所有这些条件时，扫描仪视场（FOV）内发生的任何相互作用都会被*phantomSD*自动记录，以便可以准确计算每个光子的康普顿相互作用的数量。

该过程没有考虑检测器内发生的康普顿相互作用，因此不会检测到通过康普顿相互作用产生的晶体间串扰。以下是应包含在宏中以便使用 *phantomSD* 的命令行示例。这些命令行必须插入到系统附件的描述之后。首先，使用命令将散射volumes附加到SPECThead系统的检测水平*基础*：

    /systems/SPECThead/base/attach FOV 
    /systems/SPECThead/base/attach head 
    /systems/SPECThead/base/attach body 

然后，我们可以将 phantomSD 附加到代表几何中的散射 volumes 的 volumes 上：

    /FOV/attachPhantomSD 
    /head/attachPhantomSD 
    /body/attachPhantomSD 

最后，最后的命令用于将闪烁晶体附加到SPECThead系统的检测级*晶体*，并将crystalSD附加到代表几何结构中闪烁晶体的volume：

    /systems/SPECThead/crystal/attachCrystalSD 
    /gate/crystal/attachCrystalSD 

**在体素化矩阵的情况下：** 先前附加敏感探测器的命令用于使用 GATE 的几何命令创建的 volumes（参见`defining_a_geometry-label`）。为了记录有关体素化矩阵中发生的相互作用的相同信息，请参阅`voxelized_source_and_phantom-label`。

<!-- Source: digitizer_and_detector_modeling.rst -->

<a id="数字化仪和读出参数"></a>
# 数字化仪和读出参数

<div class="contents" 深度="15" local="">

目录

</div>

<a id="通用型-2"></a>
## 通用型

数字化仪模块的目的是模拟扫描仪探测器和信号处理链的行为。

自 Gate 9.3 起就提出了新版本的数字化仪。

总体架构和主要建议发生了变化。

**请随时使用帮助脚本将旧的数字转换器宏转换为新的：**`_digi_mac-convertor-label`。

<a id="从粒子检测到gate中的巧合"></a>
### 从粒子检测到GATE中的巧合

GATE 使用Geant4 生成粒子并通过材料传输它们。这模仿了粒子和物质之间的“物理”相互作用。 GATE 使用此过程中生成的信息来模拟探测器脉冲（*数字*），该脉冲对应于*观察到的数据*。数字化仪代表构成此过程的一系列步骤和filters。

事件的典型数据流如下：

- 生成粒子及其参数，例如初始类型、时间、动量和能量。
- 应用基本轨迹步骤。一个步骤对应于离散相互作用之间的粒子轨迹（i.e.光电、康普顿、对产生等）。在一个步骤中，计算粒子能量和动量的变化。步长的长度取决于相互作用的性质、颗粒和材料的类型等。步长的计算很复杂，这里仅简单提及。有关更多详细信息，请参阅Geant4文档。
- 如果一个步骤发生在对应于“敏感”探测器的volume内，则粒子和材料之间的相互作用信息将被存储。例如，该信息可以包括沉积的能量、相互作用之前和之后的动量、发生相互作用的volume的名称等。这组信息被称为*命中*。
- 重复步骤2和3，直到粒子的能量变得低于预定义值，或者粒子位置超出预定义限制。整个系列的步骤形成了粒子的模拟轨迹，在Geant4中被称为*轨迹*。
- 沉积在晶体中的能量由数字转换器模块过滤。数字化仪的输出对应于前端电子器件 (FEE) 处理后的信号。一般来说，FEE由多个处理单元组成，串行和/或并行工作。将*命中*的能量转换为最终数字值的过程称为*数字化*，由GATE数字转换器执行。 FEE中的每个处理单元在GATE中由相应的数字转换器模块表示。经过一组这些模块过滤后获得的最终值称为*Single*。 *单曲*可以保存为输出。两个模块之间的每个瞬态值称为*Digi*。

对simulation中的每个项目重复此过程，以产生一组或多组单打。这些*单曲*可以存储到输出文件中（例如，作为ROOT树）。

对于 PET 系统，可以插入第二个处理阶段来对 *Singles* 列表进行排序以查找重合情况。为此，算法在此列表中搜索在给定时间间隔内检测到的一组“单一事件”（所谓的“重合事件”）。

最后，可以滤除符合数据以模拟在符合逻辑电路中或在数据传输期间可能发生的任何可能的数据丢失。对于*Singles*，通过指定应用于符合数据流的通用模块列表来执行处理。

<a id="geant4-中的命中定义"></a>
#### Geant4 中的命中定义

命中是探测器敏感区域内轨道物理相互作用的快照。命中给出的信息是

- 步骤的位置和时间
- 赛道的动量和能量
- 台阶的能量沉积
- 命中的交互类型
- Volume 包含命中的名称

因此，粒子的历史记录被保存为沿粒子轨迹生成的一系列“命中”。除了物理打击之外，Geant4还保存了特殊的*打击*。当粒子从一个volume移动到另一个volume时，就会发生这种“撞击”（这种类型的“撞击”能量为零）。 *命中*数据代表用户用来构建扫描仪的物理可观察行为的基本信息。要查看存储在 *hit* 中的信息，请参阅文件 *GateHit.hh*。

Geant4 自动为每个事件存储*点击集合*。命中必须存储在命中集合*GateHitsCollection*（从G4THitsCollection模板类实例化）中。命中集合的名称在SensitiveDetector构造函数中声明。 SD 可以为每个事件声明多个点击集合。

Geant4 中数字的定义 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Geant4中的*数字*旨在用于模拟信号读出的过程：例如，“真实”能量可以转化为收集的电荷，并且可以应用电子噪声。就门而言，它主要应用由于仪器效应（检测、电子设备读出、信号处理链、光电检测组件的响应等）而产生的失真。

*Digis* 由继承自 G4VDigi 的类 *GateDigi* 描述。数字存储在一个容器中，它是 *GateDigiCollection*（来自G4TDigiCollection）类的实例，与点击机制非常相似。

数字化仪管理器----------------

将 *Hits* 转换为 *Digis*（另存为 *Singles*）的一般操作由继承自 G4DigiManager 的数字化仪管理器 *GateDigitizerMgr* 管理。它管理成像应用程序所需的多项功能（见下图）：

- 由 **Singles 数字化仪** 构建 *Singles*，而这些数字化仪又管理用户设置的 *Digitizer Modules* 序列。
- 由**巧合分类器**构建的*巧合*
- （待添加）来自**巧合数字化仪**制作的不同巧合分类器的*巧合*的组合
- （待补充）电子脉冲对应波形的生成

![Figure 0: Digitizer Manager](../figures/DigitizerMgr.jpg)

![Figure 1: Class diagram for Gate Digitizer Unit. Inherited Geant4 classes are represent by blue color. Messenger Classes are presented in grey.](../figures/DigitizerClasses.jpeg)

它还管理在simulation中创建的*GateDigiCollections*、用于记录单数和巧合的输出标志、单数数字转换器、巧合排序器、巧合数字转换器（待添加）和波形发生器（待添加）的不同集合。

它还运行所有单数数字化仪、重合分类器、重合数字化仪和波形发生器。

<a id="gate-new-数字化仪的命令-自-gate-9-3-起"></a>
### Gate New 数字化仪的命令（自 Gate 9.3 起）

Gate New Digitizer 的更改之一是使宏命令行更加明确。

而不是：

    /gate/digitizer/Singles/

其中 *Singles* 是用户想要附加数字化仪模块的 Singles 集合的名称（名称“Singles”是默认值）

现在命令如下所示：

    /gate/digitizerMgr/<sensitive_detector_name>/SinglesDigitizer/<singles_digitizer_name>/setInputCollection Singles

其中 *\<sensitive_detector_name\>* 是用户想要使用数字化仪分析命中的敏感探测器的名称（与命令 /gate/\<sensitive_detector_name\>/attachCrystalSD 中设置的名称相同），*SinglesDigitizer* 是数字化仪管理器中可用的一种功能类型（例如“SinglesDigitizer”、“CoincidenceSorter”、 "CoincidencesDigitizer", "WaveformGenerator"), *\<singles_digitizer_name\>* 是选择的名称，例如SinglesDigitizer，它与输出单曲集合的名称相同（名称“Singles”为默认值）。

用于多个灵敏探测器的独立数字化仪（自 Gate 9.3 起） \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

从 Gate 9.3 开始，可以将不同的单数数字化仪应用于不同敏感探测器的命中。如果您只有一个敏感探测器并附有命令：

    /gate/<sensitive_detector_name>/attachCrystalSD

在数字化仪中，命令将如下所示：

    /gate/digitizerMgr/<sensitive_detector_name>/SinglesDigitizer/<singles_digitizer_name>/....

在输出文件中，您将获得像以前一样的输出（例如，根输出）：

    Hits
    Singles

如果您只有几个带有命令的敏感探测器：

    /gate/<sensitive_detector_name1>/attachCrystalSD
    /gate/<sensitive_detector_name2>/attachCrystalSD

在数字化仪中，命令将如下所示：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/....
    /gate/digitizerMgr/<sensitive_detector_name2>/SinglesDigitizer/<singles_digitizer_name>/....

在输出文件中，您将获得像以前一样的输出（例如，根输出）：

    Hits_<sensitive_detector_name1>
    Hits_<sensitive_detector_name2>
    Singles_<sensitive_detector_name1>
    Singles_<sensitive_detector_name2>

如果您想在某个时刻合并 Detector1 和 Detector2 中的 Singles，您可以使用合并`_merger-label`。

这还意味着，如果有多个敏感探测器，应注意哪一个应用作 CoincidenceSorter（如果使用）的输入：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name1>
    or
    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name2>

<a id="禁用数字化仪"></a>
### 禁用数字化仪

如果要禁用数字化仪进程和所有输出（默认情况下已禁用），可以使用以下命令：

    /gate/digitizerMgr/disable

开发人员注意事项（如果您想在数字化仪中开发一些东西）------------------------------------

如果您想在数字化仪中开发一些东西，这里有一些有用的重要信息：

**单曲数字转换器**

单数数字化仪（*GateSinglesDigitizer* 级）管理数字化仪模块。然而，值得注意的是，DigitizerMgr以*GateDigitizerInitializationModule*开始所有数字化，将*GateHit*转换为*GateDigi*，将*GateHitsCollecion*转换为*GateDigiCollection*。它还消除了零能量的撞击。

*GateSinglesDigitizer* 使用多个名称：

- m_digitizerName = 用户为SinglesDigitizer定义的名称（默认为“Sinlges”，或者通过 /gate/digitizerMgr/name \<singles_digitizer_name\> 设置）
- m_outputName = \<singles_digitizer_name\>\_\<sensitive_detector_name\>
- m_inputName = \<input_singles_digitizer_name\>\_\<sensitive_detector_name\>，其中 \<input_singles_digitizer_name\>=\<singles_digitizer_name\> 默认情况下或可由用户使用 /gate/digitizerMgr/\<sensitive_detector_name\>/SinglesDigitizer/\<singles_digitizer_name\>/setInputCollection \<input_singles_digitizer_name\> 进行更改。

**数字化仪模块**

如果您想创建新的数字化仪模块，可以使用示例类：*GateDummyDigitizerModule* 和 *GateDummyDigitizerModuleMessenger*。那里还可以找到一些开发建议。您的数字化仪模块应继承自*GateVDigitizerModule*。在方法 *Digitize()* 中输入数字化仪模块的操作。

在 *GateSinglesDigitizerMessenger* 方法 *DoInsertion(const G4String&)* 中添加数字化仪模块也很重要。

**巧合排序器**

如果您想创建一个新的重合排序器作为数字化仪模块，则应从 *GateVDigitizerModule* 继承。在 *Digitize()* 方法中放入巧合排序器的操作。它将与 *GateCoincidenceDigi* 和 *GateCoincidenceDigiCollection* 一起运行。

<a id="工具"></a>
## 工具

<div id="digi_mac-转换器标签">

数字化仪宏转换器（9.2及之前到9.3及之后） \~\~\~\~\~\~\~\~\~\~\~\~~ 由于版本9.3 Gate数字化仪进行了重大升级，因此，一些宏命令发生了变化。然而，合作提供了一个工具，可以将旧宏转换为新宏，在带有电话敏感探测器的simulation的情况下，该工具可以直接工作。如果有多个灵敏探测器，也可以使用转换器，但应特别小心以获得正确的结果（数字化仪模块`_merger-label`也可能对您有用）。

</div>

要使用宏转换，需要执行以下命令：

    pip install gatetools
    git clone --recursive https://github.com/OpenGATE/GateTools.git
    cd GateTools
    pip install -e .

使用示例：

    gt_digi_mac_converter -i digitizer_old.mac -o digitizer_new.mac -sd <SDname> -multi SinglesDigitizer

其中 *-i* 定义输入旧数字化仪宏，*-o* 定义输出新数字化仪宏，*-sd* 定义敏感探测器名称（与 /gate/\<SDname\>/attachCrystalSD 中的相同），*-multi \<mode\>* 是如果您有多个 SinglesDigitizers 或 CoincidenceSorters 的选项，其中 \<mode\> = *SinglesDigitizer* 或*CoincidenceSorter*。

<a id="发行版"></a>
### 发行版

由于下面介绍的许多模块必须处理函数或概率密度，因此在GATE中提供了一个通用工具来描述此类数学对象。基本上，GATE 中的分布由其名称、类型（高斯、指数等）以及每种分布类型的具体参数（例如高斯函数的平均值和标准差）来定义。根据上下文，这些对象直接用作函数，或用作随机选择变量的概率密度。在下文中，通用术语“分发”将用于描述这两个对象，因为它们的声明在该术语下统一到GATE中。

GATE 中提供了五种分配类型，即：

- 平坦分布，由函数不为空的范围以及在此范围内取的值定义。
- 高斯分布，由平均值和标准差定义。
- 指数分布，由其幂定义。
- 手动分布，由GATE宏文件中指定的一组离散点定义。对数据进行线性插值以定义连续范围内的函数。
- 文件分发，充当手动分发，但点在单独的ASCII文件中定义，其名称作为参数给出。该方法适用于大量点，并允许以完全通用的方式描述任何分布。现在，GATE 支持从 ASCII 文件读取 2D 分布，其中值以矩阵形式组织。

分配是通过指定其名称然后创建一个新实例及其类型名称来声明的：

    /gate/distributions/name my_distrib 
    /gate/distributions/insert Gaussian 

可用的可能类型名称对应于上述五种分布，即*Flat*、*Gaussian*、*Exponential*、*Manual* 或*File*。创建分布（例如高斯分布）后，可以设置相关参数：

    /gate/distributions/my_distrib/setMean 350 keV 
    /gate/distributions/my_distrib/setSigma 30 keV 

<table> <caption>每种分布类型的参数摘要</caption> <thead> <tr> <th>参数名称</th> <th>描述</th> </tr> </thead> <tbody> <tr> <td colspan="2">FLAT DISTRIBUTION</td> </tr> <tr> <td>setMin</td> <td>设置函数所在范围的下限is not null（默认为0）</td> </tr> <tr> <td>setMax</td> <td>设置函数不为null的范围的高边（默认为1）</td> </tr> <tr> <td>setAmplitude</td> <td>设置函数在非空范围内取的值（默认为1）</td> </tr> <tr> <td colspan="2">GAUSSIANDISTRIBUTION</td> </tr> <tr> <td>setMean</td> <td>设置分布的平均值（默认为0）</td> </tr> <tr> <td>setSigma</td> <td>设置分布的标准差（默认为1）</td> </tr> <tr> <td>setAmplitude</td> <td>设置分布的幅度（默认为1）</td> </tr> <tr> <td colspan="2">EXPONENTIAL DISTRIBUTION</td> </tr> <tr> <td>setLambda</td> <td>设置分布的幂（默认为1）</td> </tr> <tr> <td>setAmplitude</td> <td>设置分布的幅度（默认为1）</td> </tr> <tr> <td colspan="2">MANUAL DISTRIBUTION</td> </tr> <tr> <td>setUnitX</td> <td>设置x轴的单位</td> </tr> <tr> <td>setUnitY</td> <td>设置 y 轴的单位</td> </tr> <tr> <td>insertPoint</td> <td>插入一个新点，给出一对 (x,y) 值</td> </tr> <tr> <td>addPoint</td> <td>添加一个新点，给出其 y 值，并自动递增 x 值</td> </tr> <tr> <td>autoXstart</td> <td>如果是自动增量 x 值，请设置要使用的第一个 x 值</td> </tr> <tr> <td colspan="2">FILE DISTRIBUTION</td> </tr> <tr> <td>setUnitX</td> <td>设置 x 轴的单位</td> </tr> <tr> <td>setUnitY</td> <td>设置 y 轴的单位</td> </tr> <tr> <td>autoX</td> <td>指定 x 值是从文件读取还是自动递增</td> </tr> <tr> <td>autoXstart</td> <td>如果是自动递增 x 值，则设置要使用的第一个 x 值</td> </tr> <tr> <td>setFileName</td> <td>要读取数据的ASCII文件的名称</td> </tr> <tr> <td>setColumnX</td> <td>ASCII文件的哪一列包含x轴数据</td> </tr> <tr> <td>setColumnY</td> <td>ASCII文件的哪一列包含y 轴数据</td> </tr> <tr> <td>读取</td> <td>读取文件（应在指定所有其他参数后调用）</td> </tr> <tr> <td>ReadMatrix2d</td> <td>读取以二维矩阵格式组织内容的数据文件</td> </tr> </tbody> </table>

<a id="单打数字转换器"></a>
## 单打数字转换器

如上所述，*命中*中包含的信息与真实检测器提供的信息并不对应。要模拟前端电子设备输出产生的数字值 (*digis*)，必须指定信号的采样方法。为此，可以使用多种数字化仪模块，如下所述。

*单数数字化仪*的作用是根据*命中*信息构建物理可观测值，其中包括每个粒子的能量、位置和检测时间。此外，数字化仪必须实现所需的逻辑，以在PET模拟期间模拟巧合。数字化仪模块的典型用法包括以下操作：

- 模拟探测器响应
- 模拟读出方案
- 模拟触发逻辑

Singles 数字化仪被组织为一系列数字化仪模块，从命中开始，以代表从探测器看到的物理可观测值的单曲结束。

当用户创建一个 GATE simulation 并启用保存 *Singles* 和至少一个数字化仪模块的选项时，会自动创建一个名为 *Singles\_\<SDname\>* 的默认 *Single Digitizer*。

如果还需要一台新的单数数字化仪，则应使用以下命令模板：

    /gate/digitizerMgr/name <singles_digitizer_name>
    /gate/digitizerMgr/chooseSD <sensitive_detector_name>
    /gate/digitizerMgr/insert SinglesDigitizer 

如果需要，还可以定义输入 Singles 集合：: /gate/digitizerMgr/\<sensitive_detector_name\>/SinglesDigitizer/\<singles_digitizer_name\>/setInputCollection Singles

数字化由一系列信号处理器组成，*数字化模块*位于GATE中。该系列中每个步骤的输出被定义为*digi*，并且可以在每个步骤中保存（请参阅输出部分!!!）。这些 *digis* 或 \*Singles\* 真实地模拟了探测器对其相互作用的粒子响应的物理可观测值。 `Digitizer` 中显示了一个示例。

![Figure 1: Digitizer](../figures/Digitizer.jpg)

*值得注意的是，数字化仪模块声明的顺序应该有意义。数据流遵循与宏中的模块声明相同的顺序。在典型的扫描仪中，以下顺序运行良好，尽管它不是强制性的（模块名称将在本节的其余部分中解释）：*

- 在读出之前插入加法器
- 在能量框架之前插入读数
- 在能量框架之前插入分辨率

<a id="数字化仪模块"></a>
### 数字化仪模块

*数字化仪模块*（电子读出模拟器）可用于将*Hits* 转换为*Digis*。

数字化仪模块的输出对应于前端电子器件 (FEE) 处理后的信号。

为了在simulation中再现所有失真效果，通常应该使用一系列数字化仪模块。它们中的每一个都代表一个相应的分析模型。

<a id="加法器"></a>
#### 加法器

一个粒子通常会在晶体内产生多种相互作用，从而产生多次“撞击”。数字化仪的第一步是对同一晶体内发生的所有*命中*求和（i.e.相同的volume）。这是因为电子设备总是测量积分信号，并且不具备区分晶体内粒子的各个相互作用所需的时间或能量分辨率。该数字化仪操作由称为加法器的模块完成。加法器应该是数字化仪链的第一个模块。它作用于系统层次结构的最低级别，如`defining_a_system-label`中所述：

- 必须使用系统来描述几何形状（母volume名称也必须对应于系统名称）
- 该系统的最低级别必须连接到探测器volume，并且必须声明为*敏感探测器*

如果进入探测器的一个粒子在停止之前在两个不同的晶体volumes内进行多次*命中*，则加法器模块的输出将由两个*单粒子*组成。每个*单*的计算如下：能量被视为每个volume中的能量总和，位置是通过不同*命中*位置的能量加权质心获得的。该时间等于第一次“命中”发生的时间。

使用加法器模块的命令是：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert    adder

默认能源政策为EnergyCentroid。以下命令可用于选择用户能源策略：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/adder/positionPolicy energyWeightedCentroid
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/adder/positionPolicy takeEnergyWinner

**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert    adder 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/adder/positionPolicy energyWeightedCentroid

<a id="阿德-康普顿"></a>
#### 阿德·康普顿

adderCompton 模块的行为与经典加法器不同，后者对所有电子和光子命中执行能量加权质心加法。相反，对于每个电子能量沉积，能量都会添加到相同volumeID中的先前光子撞击中（如果没有则丢弃），但局部化仍然是光子相互作用的局部化。这样，康普顿运动学对于光子相互作用就变得精确，从而能够进行进一步的研究。之后用户必须使用经典的加法器来处理同一晶体中的多个光子相互作用。使用加法器模块的命令是：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert adderCompton
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert adder

**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert    adderCompton 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert    adder 

<a id="读出"></a>
#### 读出

除了每个晶体由单独的光电探测器读取的探测器系统之外，读出分段通常与探测器的基本几何结构不同。读出几何结构是一种人工几何结构，通常与一组敏感探测器相关联。对该读出过程进行建模的方法有两种：要么是赢家通吃的方法，在某种程度上模拟类似于APD的读出，要么是更接近块PMT读出的能量质心方法。使用赢者通吃的策略，分组必须由用户通过名为“深度”的变量来确定，该变量对应于volume层次结构中脉冲相加在一起的组件。还有 *setReadoutVolume* 选项可根据系统元素的名称选择读出级别。使用此变量，如果 *digits* 的 volume ID 与该深度级别相同，则对它们进行求和。使用能量质心策略，无论使用什么系统，分组的深度都被迫发生在“晶体”级别，因此深度变量被忽略。这意味着位于晶体能级之上的相同能级的脉冲被加在一起。

读出模块重新组合每个块的脉冲（*敏感探测器*组）。对于这两种策略，块中产生的脉冲具有所有脉冲总能量的总和。对于赢家通吃的政策，脉冲的位置是能量最大的位置。对于能量质心策略，通过用沉积能量对每个脉冲的晶体指数进行加权来确定位置，以获得能量质心位置。在这种情况下，仅确定晶体索引，并将所得脉冲的实际笛卡尔坐标重置为该晶体的中心。如果使用晶体的子级别（不同的层），则最终的子级别由沉积能量最大的子级别决定（因此对晶体的这些子级别使用赢者通吃的方法）：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert readout
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/readout/setPolicy myPolicy
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/readout/setDepth X
    or equivalent to setDepth command
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/setReadoutVolume <YourVolumeName>

参数 *myPolicy* 可以是 *TakeEnergyWinner* （赢者通吃策略）或 *TakeEnergyCentroid* （能量质心策略）。如果使用能量质心策略，则无论使用什么系统，深度都被迫处于晶体水平之上的水平。要设置/强制您自己的质心策略深度，可以使用：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/readout/forceReadoutVolumeForEnergyCentroid true 

如果使用赢者通吃的策略，则用户必须选择进行读出过程的*深度*或*Volume*。如果未设置 *setPolicy* 命令，则默认选择赢家通吃策略，以便与以前的 Gate 版本向后兼容。

`Hittosingle` 说明了*加法器* 和*读出* 模块的操作。 The *adder* module transforms the *hits* into a *pulse* in each individual volume and then the *readout* module sums a group of these *pulses* into a single *pulse* at the level of depth as defined by the user for the winner-takes-all policy.

![Figure 2: Hittosingle](../figures/Hittosingle.jpg)

*<em>it adder</em> 和 <em>it readout</em> 模块的操作*

通过以下来自PET系统的示例（参见`defining_a_system-label`）说明了使用赢家通吃策略时*setDepth*命令行的重要性。在 *cylindricalPET* 系统中，第一个 volume 级别是 *rsector*，第二个 volume 级别是 *module*，如 `Depth-p4` 所示，*读数* *深度* 取决于电子读数的功能。

如果PMT读取轴向方向上的四个模块，则应使用以下命令设置*深度*：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 1 

此*单个*事件的能量是`Depth-p4`白色矩形（*rsector*）内脉冲能量的总和。但是，如果单独的PMTs读取每个模块（晶体组），则应使用以下命令设置*深度*：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 2 

在这种情况下，*单个*事件的能量是`Depth-p4`红色框（*模块*）内脉冲能量的总和。

![Figure 3: Depth-p4](../figures/Depth-p4.jpg)

*在CylindricalPET系统中设置<em>读出深度</em>*

下一个任务是将读出模块的输出*脉冲*转换为*单个*，这是实验的物理可观测值。这种转换是探测器响应的结果，并且应该模仿光电探测器、电子设备和采集系统的行为。

<a id="能量分辨率"></a>
#### 能量分辨率

*(先前模糊、水晶模糊、局部能量模糊、水晶模糊(部分))*

*能量分辨率*数字化仪模块模拟*读出*模块后脉冲能谱的高斯模糊。这是通过在给定能量 $`E_0`$ 下引入分辨率 $`R_0`$ (FWHM) 来实现的。启用模块：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert   energyResolution
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/fwhm 0.15
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/energyOfReference 511. keV

在所有探测器均由相同类型的晶体制成的扫描仪的情况下，为探测器块中的每个晶体分配在最小值和最大值之间的不同能量分辨率通常是有用的。为了对系统效率进行建模，还可以设置一个系数（0 到 1 之间）。例如，在 511 keV 的参考能量和 90% 的量子效率下，所有晶体的随机模糊在 15% 到 35% 之间，可以使用以下命令进行建模：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert   energyResolution
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/fwhmMin 0.15
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/fwhmMax 0.35
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/energyOfReference 511. keV

根据相机，能量分辨率可以遵循不同的定律，例如平方反比定律或线性定律。

默认情况下使用平方反比定律 ($`R=R_0\frac{\sqrt{E_0}}{\sqrt{E}}`$)。

对于线性定律，必须指定线性定律并固定参考能量、分辨率和斜率等属性：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyResolution/slope -0.055 1/MeV

**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert   energyResolution
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/fwhm 0.15
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/energyOfReference 511. keV
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/slope -0.055 1/MeV

<a id="时间分辨率"></a>
#### 时间分辨率

*时间分辨率*模块在检测时间中引入高斯模糊。它的工作方式与*能量分辨率*模块相同，但使用的是时间而不是能量。要将高斯时间分辨率 (FWHM) 设置为 1.4 ns，请使用以下命令：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert timeResolution 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/timeResolution/fwhm 1.4 ns

如果您使用PET系统，则可以直接设置重合时间分辨率(CTR)。要计算 *fwhm* 的等效值，使用的公式为：$`CTR=\sqrt{2*STR^2+S^2}`$，其中 STR = 单时间分辨率或 *fwhm*，S = 由于探测器几何尺寸而产生的时间扩展/DOI（在此近似值中），i。 e. $`S=\frac{DOIdimention}{c_{light}}`$。这就是为什么为探测器的几何尺寸设置正确的值很重要：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/timeResolution/CTR 300 ps
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/timeResolution/DOIdimention4CTR 25 mm

**重要说明**：这是典型长度的无机闪烁体的近似值。然而，需要小心其他闪烁体或短晶体，因为在这种近似中，DOI对CTR的贡献。假设指数衰减被充分截断，但实际上它不是正态分布的 (10.1186/s40658-020-00309-8)。

**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert   timeResolution
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/timeResolution/fwhm 1.4 ns

或者：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/timeResolution/CTR 300 ps
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/timeResolution/DOIdimention4CTR 25 mm

<a id="空间分辨率"></a>
#### 空间分辨率

*（之前的空间模糊）*

假设空间分辨率遵循由其宽度定义的高斯分布：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert spatialResolution 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhm 2.0 mm 

或者如果 X、Y 和 Z 的分辨率不同：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhmX 2.0 mm  
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhmY 3.0 mm 
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/fwhmZ 1.0 mm 

如果应用高斯模糊后获得的位置超出原始volume的限制，则将其设置为volume（例如，晶体）的表面或一组volumes（例如，晶体块）的表面。例如，在SPECT中，最终位置应位于原始检测器volume（最小的volume）内，在这种情况下，应应用以下命令：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/spatialResolution/confineInsideOfSmallestElement true

BEWARE：此重定位过程仅对第一组晶体级别有效。

**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert   spatialResolution
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/spatialResolution/fwhm 1.0 mm
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/spatialResolution/confineInsideOfSmallestElement true 

引入了在晶体边缘截断高斯分布的选项，以保留靠近晶体边缘的命中的标准偏差。此选项对于将元素限制在大晶体中特别有用，而不会影响空间模糊的标准偏差（和FWHM）。

BEWARE：限制和使用截断高斯是默认选项。使用以下命令激活或停用这两个选项：

**例子**：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/spatialResolution/confineInsideOfSmallestElement true 
    /gate/digitizerMgr/pseudoCrystal/SinglesDigitizer/Singles/spatialResolution/useTruncatedGaussian        true

**使用 1D 和 2D 分布配置空间分辨率**：

这种方法对于单片晶体探测器尤其重要，其中边缘效应和相互作用位置等因素可能会显着影响空间分辨率。

为了用晶体绘制二维分布图，使用命令“nameAxis”。提供的轴的值将是分配文件的 2 个维度（列和行）的值。假设晶体将沿 Z 方向放置，对于从顶部开始的环，选项为“XZ”，对于从侧面开始的环，选项为“YZ”。 “nameAxis”的默认值为“YZ”。

以下是如何在宏文件中进行配置的示例：

**二维分布示例**：

    /gate/distributions/name    my_distrib2D
    /gate/distributions/insert   File
    /gate/distributions/my_distrib2D/setFileName    Lut_XY.txt
    /gate/distributions/my_distrib2D/readMatrix2d
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/insert spatialResolution
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/nameAxis       YZ
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/fwhmYdistrib2D my_distrib2D
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/fwhmZdistrib2D my_distrib2D

**一维分布示例**：

    /gate/distributions/name   my_distrib1D
    /gate/distributions/insert  File
    /gate/distributions/my_distrib1D/setFileName  macros/Lut_Y.txt
    /gate/distributions/my_distrib1D/read
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/insert spatialResolution
    /gate/digitizerMgr/crystalUnit/SinglesDigitizer/Singles/spatialResolution/fwhmYdistrib my_distrib1D

这些命令允许通过使用 X 轴和 Y 轴的预定义分布来更精确地控制空间分辨率。

BEWARE：2D 分布文件的结构应如下：

- 第一行包含 x 值。

- 每个后续行以 y 值开始，后跟与每个 x 值和 y 值对对应的标准偏差 (stddev) 值。

**例子**：

    -30 -15 0 15 30
    -15 9.31 7.25 6.22 7.31 9.73
    0 9.42 6.25 3.25 6.22 9.72
    15 9.42 6.53 3.15 6.32 9.71
    30 9.42 7.45 6.25 7.32 9.74

**IMPORTANT!** 可以保留每个单一事件和巧合事件的空间分辨率历史记录。目前仅在 ROOT 输出 (`data_output_management.html#root-output`) 中使用以下命令可用：

    /gate/output/root/SpRes2DStdDevOutput 1

<a id="能量框架"></a>
#### 能量框架

*以前的门槛者和支持者*

*能量框架*模块允许用户选择一个能量窗口来丢弃低能量和高能量事件。由用户提供的低能量切断代表阈值响应，低于该阈值探测器保持不活动状态。用户提供的高能量截断是探测器将记录的最大能量。在PET和SPECT分析中，这些窗口的正确设置对于模拟真实扫描仪的行为至关重要，例如在散射分数和计数率性能方面。使用以下命令执行光峰值的能量选择：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert    energyFraming
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/setMin 400. keV
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/setMax 600. keV

**例子**：

在SPECT分析中，可以在对从多个能量窗口获得的图像进行后处理时执行减色散射校正方法，例如双能量窗口或三能量窗口方法。如果需要多个能量窗口，将创建多个数字化仪分支。此外，与每个能量窗口相关的投影可以记录到一个文件间输出中。在以下示例中，分别定义了 3 个能量窗口及其名称和能量框架：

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

对于立体角加权能量策略，每个脉冲的有效能量是通过将沉积能量乘以一个系数来计算的，该系数表示相对于以探测器层读出表面的 X-Y 脉冲位置为中心的虚拟像素所对的脉冲位置的立体角的分数。为此，必须指定像素和探测器读出表面的尺寸。使用以下命令包含这些特征：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert energyFraming
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/setLaw/ solidAngleWeighted
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/solidAngleWeighted/setRentangleLengthX [szX]
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/solidAngleWeighted/setRentangleLengthY [szY]
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/energyFraming/solidAngleWeighted/setZSense4Readout   [1/-1]

**例子**：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert energyFraming
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/setLaw solidAngleWeighted
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/setMin 250 keV
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/solidAngleWeighted/setRentangleLengthX 2 mm  
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/solidAngleWeighted/setRentangleLengthY 6 mm
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/energyFraming/solidAngleWeighted/setZSense4Readout 1 mm

<a id="聚类"></a>
#### 聚类

该模块在设计时考虑了分段光电探测器的单片晶体读出功能。全局模块的开发如下：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert clustering

如果检测到的命中距离其中一个簇的距离小于指定的接受距离，则将其添加到最近的簇中；否则，它会生成一个新的簇。将命中相加，将其沉积的能量相加并计算能量加权质心位置。如果两个簇比可接受的距离更近，它们将按照相同的标准进行合并。如果需要，可以拒绝在同一 volume 中具有多个集群的事件：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/clustering/setAcceptedDistance [distance plus units]
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/clustering/setRejectionMultipleClusters [0/1]

**例子**：

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert  clustering
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/clustering/setAcceptedDistance  5 mm
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/clustering/setRejectionMultipleClusters     1

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert     clustering
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/clustering/setAcceptedDistance 10 mm
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/clustering/setRejectionMultipleClusters    0

<a id="效率"></a>
#### 效率

*（以前的能源效率、局部效率、晶体模糊（部分））* 成像系统的效率是一个重要参数，因为它定义了其灵敏度：光电子转换概率、晶体内部及其边界到光电阴极的传输效率、光电阴极的量子效率和其他类型的效率。

GATE 提出了一种效率数字化仪模块来考虑此类影响：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/insert    efficiency

最简单的方法是独立于能量定义效率，并且对于所有晶体都相同：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setUniqueEfficiency <value between 0 and 1>

<a id="能量模式"></a>
##### 能量模式

要借助GATE分布`Distributions-label`将效率分配为能量的函数，请使用：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setMode energy
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setEfficiency <User_Distribution>

**示例**:: /gate/distributions/name energy_eff_distrib /gate/distributions/insert 指数 /gate/distributions/energy_eff_distrib/setLambda 1 keV /gate/distributions/energy_eff_distrib/setAmplitude 100 keV

以及之后：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setMode energy
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency energy_eff_distrib

或者从文件中读取效率：

**例子**：

    /gate/distributions/name energy_eff_distrib
    /gate/distributions/insert File
    /gate/distributions/energy_eff_distrib_file/autoX false
    /gate/distributions/energy_eff_distrib_file/setUnitX keV
    /gate/distributions/energy_eff_distrib_file/setColumnX 0
    /gate/distributions/energy_eff_distrib_file/setColumnY 1
    /gate/distributions/energy_eff_distrib_file/setFileName energy_efficiency.dat
    /gate/distributions/energy_eff_distrib_file/read

其中 *energy_efficiency.dat* 具有结构 \<energy in keV or MeV，上面用 `/setUnitX` 指定\> 和 \<efficiency\> （不要忘记以回车结束最后一行）：

    100 0.01
    200 0.12
    511 0.43

<a id="晶体模式"></a>
##### 晶体模式

组成PET/SPECT系统的不同晶体或晶体组可以通过其自身的效率来表征。 GATE提供了一种描述每个晶体的效率的方法或volume。为了定义扫描仪中的效率分布，可以指定系统的volume层次结构的哪一级是不同的（参见`command_line-label`中的示例）。然后，对于每个微分volume，效率的分布通过通用分布指定，如`Distributions-label`中所述：

    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setMode crystal
    /gate/digitizerMgr/<detector_name>/SinglesDigitizer/<singles_digitizer_name>/efficiency/setEfficiency <User_Distribution>

**例子**

在以下示例中，假设系统由 8 个块（level1）和 64 个晶体（level2）组成。第一个示例显示如何指定每个块的一个效率，在名为 **eff_per_block.dat** 的文件中定义，包含 8 个值（每个块一个，文件中的每行一个，不要忘记以回车结束最后一行）：

    /gate/distributions/name block_eff_distrib 
    /gate/distributions/insert File 
    /gate/distributions/block_eff_distrib/autoX true 
    /gate/distributions/block_eff_distrib/setFileName eff_per_block.dat 
    /gate/distributions/block_eff_distrib/read

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert efficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/disableLevel 2 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency block_eff_distrib 

在第二个示例中，为块内的每个晶体指定不同的效率，但该方案从一个块到另一个块重复。因此，文件 **eff_within_block.dat** 中定义了 64 个效率值的模式：

    /gate/distributions/name within_block_eff_distrib 
    /gate/distributions/insert File 
    /gate/distributions/within_block_eff_distrib/autoX true 
    /gate/distributions/within_block_eff_distrib/setFileName eff_within_block.dat 
    /gate/distributions/within_block_eff_distrib/read

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert efficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/disableLevel 1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 2 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency within_block_eff_distrib 

最后，在下一个示例中，每个晶体都有自己的效率，如包含 8 x 64 元素的文件 **eff_per_crystal.dat** 中所述：

    /gate/distributions/name crystal_eff_distrib 
    /gate/distributions/insert File 
    /gate/distributions/crystal_eff_distrib/autoX true 
    /gate/distributions/crystal_eff_distrib/setFileName eff_per_crystal.dat 
    /gate/distributions/crystal_eff_distrib/read

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert efficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/enableLevel 2 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/efficiency/setEfficiency crystal_eff_distrib

<a id="堆积"></a>
#### 堆积

探测器的一个重要特性是其响应时间，即辐射到达后探测器形成信号所需的时间。信号的持续时间也很重要。在此期间，如果可以接受第二个事件，则第二个信号将“堆积”在第一个信号上。由此产生的数字是两个信号在时间和能量方面的组合。如果 N 个脉冲进入同一敏感volume的时间窗口（由系统电平深度设置），则堆积模块的输出数字将是输出能量由$`( E_{out}= \sum_{i=0}^{N} E_{i} )`$能量之和定义的数字，时间设置为最后一个参与堆积$`t_{out}=t_{N}`$的数字的最后时间。由于多个事件被分组为具有堆积效应的唯一事件，因此可以将其视为在给定时间长度内发生的事件丢失，这可以被视为死区时间效应。此外，由于堆积结束时间总是随着最后一次发生而更新，因此效果或多或少由可瘫痪的死区时间来表示。要在与系统第 4 级或其volume_name（必须事先附加到系统的一级）所描述的晶体组相对应的模块中插入与 100 ns 信号形成时间相对应的堆积，应使用：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert pileup 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/pileup/setDepth 4 # to set depth 
    or
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/pileup/setPileupVolume your_volume_name # to set volume name
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/pileup/setPileup 100 ns

<a id="死区时间"></a>
#### 死区时间

由于信号的整形时间或任何其他原因，单个事件的每次检测都可以隐藏在同一电子模块上检测到的后续单个事件。这种损失会持续一定的时间，具体取决于所使用的探测器以及读出电子设备的特性。死区时间可以在GATE中建模，如下所示。数字化仪中实现了两种死区时间模型：*可瘫痪*和*不可瘫痪*响应。这些模型可以在simulation期间*逐个事件*实施。这些模型背后的详细方法可以在 Knoll 1979（辐射检测和测量，John Wiley & Sons，纽约）中找到。这两个模型所做的基本假设如`Like_knoll`所示。

![Figure 4: Like_knoll](../figures/Like_knoll.jpg)

*对于 7 个传入粒子和固定死区时间 <span class="math inline"><em>τ</em></span>，<em>不可瘫痪</em> 电子读数器将接受 3 个粒子，而<em>可瘫痪</em> 电子读数器将仅接受 1 个粒子（虚线箭头表示已删除的事件，而实线箭头表示接受的单个事件）*

死区时间模块应用于灵敏检测器系统层次结构中的特定volume。在此volume级别内发生的所有事件都将触发死区时间检测器响应。数字化仪的这一动作模拟了探测器忙于处理一个粒子而无法处理下一个粒子的时间。此外，可以模拟这样一种情况：数据累积到缓冲器中，该缓冲器被写入具有时间访问的大容量存储器，在此期间不能处理其他数据。在这种情况下，死区时间不是在第一个数据之后开始，而是在缓冲区满后开始。这种情况也可以在GATE中模拟。

要将死区时间应用于volume_name（必须事先附加到系统的某个级别），可以使用以下命令：

    # ATTACHEMENT TO THE SYSTEM 
    /gate/systems/system_name/system_level_name/attach volume_name 
    ..
    ..
    # DEADTIME 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert deadtime 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setDeadTime 100000. ns 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/setMode paralysable 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/deadtime/chooseDTVolume volume_name 

名称*system_name*及其对应的*system_level_name*不存在，必须在`defining_a_system-label`中给出的表中选择。

在第二个示例中，给出了与 1 MB 内存缓冲区的 1 µs 磁盘访问相对应的死区时间。 *setMode* 命令指定磁盘访问期间死区时间的行为。如果该模式设置为0，则内存缓冲区被假定为计算机的共享资源，因此在磁盘写入期间不可用。因此，在磁盘访问期间没有数据可以填充缓冲区。另一方面，在模型 1 的情况下，缓冲区在发送到磁盘控制器后立即释放。因此，数据不会被拒绝，除非在磁盘访问完成之前缓冲区再次被填满。在这种情况下，死区时间模块将是完全透明的（即不会拒绝任何数据），除非计数率足够高以在低于磁盘访问死区时间的时间内填充缓冲区：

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

<a id="噪音"></a>
#### 噪音

PET/SPECT架构中存在不同的sources背景噪声。例如，电子设备可能会引入其自身的噪声，或者某些用于检测的晶体（例如LSO）包含放射性核，这可能会影响背景检测计数率。在GATE内，*噪声*模块以完全通用的方式添加此类背景事件，以便可以模拟任何类型的source噪声。为此，通过使用`Distributions-label`中描述的机制，将每个事件的能量和事件间时间间隔随机选择为用户定义的分布。

In the following example, a noise source is introduced, whose energy is distributed according to a Gaussian law, and whose time distribution follows a Poisson process.为此，首先定义两个必要的分布。 Since the noise description uses the distribution of the time interval between consecutive events, one has to define an exponential distribution. Indeed, if the probability of detecting k events in a time interval of t is distributed along a Poisson law $`P_1(k,t) = e^{-\lambda t }\frac{(\lambda t)^k}{k!}`$, then the probability density of having a time interval in the range $`[t;t+dt]`$ between two consecutive events is given by $`dP_2(t) = \lambda e^{-\lambda t}dt`$:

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

特殊事件ID、**event_ID=-2** 被分配给这些噪声事件。

<div id="合并标签">

合并（对于多个敏感检测器） ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 如果是多个敏感检测器：

    /gate/<detector1>/attachCrystalSD
    /gate/<detector2>/attachCrystalSD
    /gate/<detector3>/attachCrystalSD

</div>

在您的simulation的某个点上，可以通过执行以下操作来合并来自这些不同敏感探测器的单身人士：

    /gate/digitizerMgr/<detector2>/SinglesDigitizer/<singles_digitizer_name>/insert merger
    /gate/digitizerMgr/<detector2>/SinglesDigitizer/<singles_digitizer_name>/addInput <singles_digitizer_name>_<detector1>

在示例中很容易看出模块的正确使用：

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

**重要提示：** 必须为最后连接的敏感探测器插入合并，否则它将无法工作。

在输出中，您将为两个敏感检测器存储 Singles 集合，但是仅对于最后一个连接，您才会获得与合并输出相对应的结果（例如，在根中）：

    Singles_crystal1 #(contains the outpout of last digitizer module used for crystal1 in this ex.) 
    Singles_crystal2 #(contains the outpout of last digitizer module used for crystal2 in this ex.)  
    Singles_crystal3 #(contains the outpout of last digitizer module used for crystal1+crystal2+crystal3 in this ex.) 

因此，*Singles_crystal3* 的输出应用于以下分析或插入CoincideneSorter：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_crystal3

<a id="固有分辨率"></a>
#### 固有分辨率

*（之前使用不同成分的晶体进行模糊处理，现在包括GateLightYield、GateTransferEfficiency和GateQuantumEfficiency）*

该分辨率基于以下模型模拟能谱的高斯模糊：

$`R=\sqrt{{2.35}^2\cdot\frac{1+\bar{\nu}}{{\bar{N}}_{ph}\cdot \bar{\epsilon} \cdot \bar{p}} +{R_i}^2}`$

其中 $`N_{ph}=LY\cdot E`$ 和 $`LY`$、$`\bar p`$ 和 $`\bar \epsilon`$ 是每个晶体的光产量、传输效率和量子效率。

$`\bar{\nu}`$ 是光电倍增管 (PMT) 或雪崩光电二极管 (APD) 增益的相对方差。它是硬编码的并设置为 0.1。

如果单个晶体的固有分辨率 $`( R_i )`$ 未定义，则它们设置为 1。

LightYield：它将*digi*能量转换为发射的闪烁光子的数量，$`N_{ph}`$。

TransferEfficiency：每个晶体中光子的传输效率。它通过传输效率系数来减少“脉冲”能量（通过减少闪烁光子的数量），该系数必须是 0 到 1 之间的数字。

QuantumEfficiency：模拟光电探测器每个通道的量子效率，光电探测器可以是光电倍增管（PMT）或雪崩光电二极管（APD）。

还可以考虑相邻晶体之间的闪烁光的串扰。给予邻近晶体的能量百分比由用户决定。要插入角点和边缘的串扰模块，请使用 *setXtalkEdgesFraction* 和 *setXtalkCornersFraction*。

使用由两层不同晶体制成的 phoswich 模块的示例来说明命令行。一颗晶体的光产量为每MeV（LSO晶体）27000个光子，传输效率为28%，固有分辨率为8.8%。另一种晶体的光产量为每MeV（LuYAP晶体）8500个光子，传输效率为24%，固有分辨率为5.3%

在 *cylindricalPET* 系统的情况下，为了清晰起见，晶体几何结构被截断（截断用...表示）。 *数字转换器*命令行是：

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

注意： phoswich 模块的完整示例可以在PET 基准测试中找到。

**量子效率注释**

使用前面的命令，相同的量子效率将应用于所有探测器通道。用户还可以为每个检测器模块提供查找表。这些查找表是根据用户文件构建的。

要使用文件（*fileName1*、*fileName2*，...对于每个不同的模块）设置多个量子效率，可以使用以下命令：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert quantumEfficiency 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/intrinsicResolution/useFileDataForQE fileName1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/intrinsicResolution/useFileDataForQE fileName2  

如果 *crystal* volume 是 *module* volume（8 x 8 晶体阵列）的子级，则文件 *fileName1* 将包含 64 个量子效率值。如果给定了多个文件（在本例中为两个文件），程序将为每个*模块*在这些文件之间随机选择。

<a id="相声"></a>
#### 相声

串扰模块模拟相邻晶体之间闪烁光的光学和/或电子串扰。因此，如果输入脉冲到达晶体阵列，该模块会在其周围（在边缘和角落的相邻晶体中）创建脉冲。给予邻近晶体的能量百分比由用户决定。要插入一个串扰模块，将 10% 的输入脉冲能量分配到相邻晶体，将 5% 分配到角晶体，可以使用以下命令：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert crosstalk 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/crosstalk/setEdgesFraction 0.1 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/crosstalk/setCornersFraction 0.05 

在此示例中，在接收初始脉冲的晶体的每个相邻晶体中都会创建一个脉冲。这些次级脉冲具有脉冲初始能量的 10%（每个角晶体 5%）。

**BEWARE:** 该模块仅适用于所选的volume，即阵列中继器！！！

<a id="内存缓冲区和带宽"></a>
#### 内存缓冲区和带宽

为了模拟有限传输速率的影响，模块对由于内存缓冲区溢出而导致的数据丢失进行建模，并按照给定的读取频率定期读取。该模块使用两个参数，读取频率$`\nu`$和存储深度$`D`$。此外，可以对两种读取方法进行建模，即，在每个事件的基础上（在每个读取时钟滴答处读取一个事件），或在全缓冲区读取基础上（在每个读取时钟滴答处，整个缓冲区被清空）。在第一种读取方法中，数据速率被限制为$`\nu`$，而在第二种方法中，数据速率被限制为$`D\cdot\nu`$。当达到大小限制时，任何新脉冲都会被拒绝，直到下一个读取时钟节拍到达，这会释放一部分缓冲区。在这种情况下，非空缓冲区深度允许管理输入数据流的局部上升。要指定一个缓冲区，在 10 MHz 处读取，缓冲区深度为 64 个事件，在一个时钟周期内读取整个缓冲区的模式下，可以使用：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert buffer 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/buffer/setBufferSize 64 B 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/buffer/setReadFrequency 10 MHz 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/buffer/setMode 1 

缓冲区的大小表示用户可以在缓冲区中存储的元素数量，在此示例中为 64 个 Singles。要按事件读取缓冲区，应将最后一行替换为 **setMode = 0。**

<a id="网格离散化模块"></a>
#### 网格离散化模块

该模块允许模拟条形和像素化探测器的读数。由于它是本地模块，因此第一件事是将其附加到特定的volume，该volume必须充当SD：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/insert gridDiscretizator

必须在 X 和 Y 方向指定条带/像素的数量。此外，可以指定条带/像素的宽度和偏移量，以考虑探测器层中的不敏感材料：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberStripsX [Nx]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberStripsY [Ny]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripOffsetX  [offSet_x]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripOffsetY  [offSet_y]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripOffsetZ  [offSet_z]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripWidthX   [size_x]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripWidthY   [size_y]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setStripWidthZ   [size_z]

在条带/像素中检测到的“命中”在每个空间方向上的条带/像素的中心处合并。当在两个空间方向上定义条带时，仅存储由两个条带相交定义的volume中的命中；从而生成像素。

当采用网格离散化模块来再现带状探测器的响应时，通常应应用带状激活能量阈值和多重单拒绝模块，以避免模糊的带状交叉点识别。

另一方面，当模拟像素化晶体时，在由多个像素组成的块级别应用读出可能会很有趣。可以使用以下命令在每个方向上单独设置读出块的数量：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberReadOutBlocksX [NBx]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/gridDiscretizator/setNumberReadOutBlocksY [NBy]

块中的能量对应于沉积能量和组成该块的像素中的能量加权质心位置的总和。

例子：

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

<a id="理想加法器模块"></a>
#### 理想加法器模块

该模块的设计目的是恢复精确的康普顿运动学，以便进一步研究。

adderCompton 模块的设计也是出于同样的目的。然而，当同一volume中存在多个光子命中和二次电子命中时，它无法正常工作，因为该模块仅区分光子和电子命中。 adderCompton 模块的设计使得电子*命中*的能量被添加到同一volume中的最后一个光子命中。因此，当同一volume中有两个光子撞击时，所有电子撞击的能量都会添加到第二个光子撞击中，从而使第一次撞击通常与相关的不正确的零能量沉积有关。

为了开发一个加法器，使我们能够在同一volume中发生多个初级光子命中时恢复精确的康普顿运动学，额外的信息（例如后步过程、创建者过程、轨道的初始能量、最终能量、trackID和parentID）被添加到脉冲中。该模块从经历康普顿、光电或配对创建相互作用的每个主光子“命中”创建“单个”。其他信息，例如在主相互作用之前 (*energyIni*) 和之后 (*energyFinal*) 生成脉冲的光子能量，都包含在内，以便能够恢复理想的康普顿运动学，因此得名。当未应用此模块时，这些属性具有无效值 (-1)。每个脉冲的沉积能量值（*能量*）应对应于初级撞击和其产生的所有次级撞击的沉积能量之和。使用利弗莫尔物理列表验证沉积的能量。请注意，用于获取沉积能量（\*能量属性）的方法并不稳健，可能会导致其他物理列表的值不正确。

可以使用以下命令来使用它：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/insert    adderComptPhotIdeal

使用以下命令，可以在全局模块中包含拒绝主光子经历至少一种与康普顿或光电不同的相互作用的事件的选项：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/adderComptPhotIdeal/rejectEvtOtherProcesses [1/0]

为了每volume获得一个*单个*，用户可以随后应用另一个模块（例如标准加法器）来处理多个交互。

例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert    adderComptPhotIdeal
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/adderComptPhotIdeal/rejectEvtOtherProcesses 0

<a id="doi建模"></a>
#### DoI建模

使用以下命令应用DoI建模数字转换器：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/insert    doIModel

例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert    doIModel

所考虑的不同DoI模型可应用于两种读出几何结构（Schaart et al. 2009）：前表面（入口表面）读出，其中光电探测器放置在面向辐射source的晶体表面上，以及传统的背表面（出口表面）读出。为此，必须使用以下命令指定DoI的生长方向：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/setAxis      0 0 1

例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/setAxis     0 0 1    

在上面的示例中，DoI的生长方向设置为Z轴的生长方向。 DoI生长的标准设置为朝向读出表面，因此该表面中的DoI值对应于晶体的厚度。读出表面的相对表面被称为外表面。因此，所实现的不同不确定性模型可以应用于不同的读出配置。

DoI 建模有两个选项：双层结构和DoI 不确定性的指数函数。双层模型将真实值DoI离散到晶体中的两个位置。如果脉冲的位置记录在靠近读出表面的晶体的一半中，则DoI设置为中心部分，否则设置为外表面。可以使用以下命令选择该模型：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/setDoIModel      dualLayer

例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/setDoIModel      dualLayer   

DoI指数不确定性被建模为DoI增长方向上的负指数函数。 FWHM 外表面值（最大不确定性）和指数衰减常数必须设置为输入参数。可以使用以下命令加载该不确定性模型和必要的参数：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/setDoIModel              DoIBlurrNegExp
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/DoIBlurrNegExp/setExpInvDecayConst       [length]
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/<singles_digitizer_name>/doIModel/DoIBlurrNegExp/setCrysEntranceFWHM       [length]

例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/setDoIModel              DoIBlurrNegExp
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/DoIBlurrNegExp/setExpInvDecayConst   1.4 nm
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/doIModel/DoIBlurrNegExp/setCrysEntranceFWHM   1.4 nm

<a id="延时"></a>
#### 延时

该模块延迟指定*灵敏检测器* volume 中检测到的脉冲的时间值。例如，它在康普顿相机系统中很有用，当吸收体发出重合触发时，可以延迟散射体探测器中的*单光*：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/insert  timeDelay
    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/timeDelay/setTimeDelay [time value]

    /gate/digitizerMgr/<sensitive_detector_name2>/SinglesDigitizer/<singles_digitizer_name>/insert  timeDelay
    /gate/digitizerMgr/<sensitive_detector_name2>/SinglesDigitizer/<singles_digitizer_name>/timeDelay/setTimeDelay [time value]

例子：

    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/insert    timeDelay
    /gate/digitizerMgr/scatterer/SinglesDigitizer/Singles/timeDelay/setTimeDelay 12 ns

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert     timeDelay
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/timeDelay/setTimeDelaY  14 ns

<a id="多重剔除模块"></a>
#### 多重剔除模块

该模块允许您在单打构建级别上丢弃多个数字。可以使用以下命令插入它：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/insert  multipleRejection

必须设置多脉冲的定义。有两种选择：同一volume名称中的多个脉冲或同一VolumeID中的多个脉冲。当需要多个相同的volumes时，例如对于多个散射体层，通常使用中继器将它们创建为副本。在这种情况下，所有volumes共享相同的名称，但它们具有不同的VolumeID。在这些情况下，基于volume名称和VolumeID的拒绝之间的区别很重要。使用以下命令行选择这些选项：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/multipleRejection/setMultipleDefinition [volumeID/volumeName]

然后，可以将拒绝设置为整个事件或仅设置为发生多重性的相同volume名称或VolumeID内的那些脉冲。：

    /gate/digitizerMgr/<sensitive_detector_name1>/SinglesDigitizer/<singles_digitizer_name>/multipleRejection//setEventRejection [1/0]

例子：

    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/insert                        multipleRejection
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/multipleRejection/setMultipleDefinition volumeID
    /gate/digitizerMgr/absorber/SinglesDigitizer/Singles/multipleRejection/setEventRejection 1

<a id="虚拟分割"></a>
#### 虚拟分割

在传统的PET图像重建中，CASToR等软件使用晶体IDs而不是交互的位置。这种方法已经足够了，因为小晶体的尺寸本质上决定了空间分辨率。然而，新的PET扫描仪系统正在探索使用单片晶体，它可以以特定的分辨率重建晶体内的相互作用位置。

虚拟分段数字转换器模块提供了一种机制，可根据单片晶体的虚拟分段生成ID，并与其空间分辨率对齐。理想情况下，节距大小应至少是位置分辨率的一半。这种虚拟分割发生在simulation之后，确保即使在处理大型系统和大量晶体（例如全身PET扫描）时，simulation的速度也不会受到影响。

与该数字化仪关联的GateTool允许用户使用分段几何创建新的几何宏，适合在图像重建软件中使用。

**几何要求：**

要利用此数字化仪，必须按如下方式配置圆柱形 PET 几何形状： 晶体的尺寸应使用空气作为材料在子模块级别定义。晶体和 Layer0 级别都应反映晶体大小并使用晶体的材料。此设置允许分别在层、晶体和子模块级别为 XYZ 轴分配新的虚拟IDs。

例子：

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

**命令**

*“nameAxis”* 使用户能够指定哪些轴需要离散化。所选轴可以是“XYZ”、“XY”、“XZ”或“YZ”、“X”、“Y”或“Z”的任意组合。

*“节距、节距X、节距Y、节距Z”*允许用户指定所有轴所需的节距大小，或X、Y和Z轴的特定值。如果未提供间距尺寸，数字化仪将使用空间分辨率值来计算最佳间距尺寸，确保定义为（晶体尺寸）/（间距）的箱数为整数。请注意，每个轴的空间分辨率必须是单个值；如果空间分辨率是用分布定义的并且未提供音高值，则数字化仪将无法正常工作。

*“useMacroGenerator”*布尔标志，确定用户是否想要通过分段生成新的几何宏。

提供空间分辨率的示例：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/insert                             spatialResolution
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/spatialResolution/fwhm         2. mm

/gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/插入 virtualSegmentation /gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/virtualSegmentation/nameAxis XYZ /gate/digitizerMgr/\<sensitive_detector\>/SinglesDigitizer/Singles/virtualSegmentation/useMacroGenerator true

在这种情况下，提供了空间分辨率的FWHM值，但没有为虚拟分割提供节距大小。该模块将读取空间分辨率的值，并生成一个节距大小，该节距大小至少是空间分辨率FWHM值的一半。

提供音调的示例：

    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/insert                       virtualSegmentation
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/virtualSegmentation/nameAxis XYZ
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/virtualSegmentation/pitch 1.0 mm
    /gate/digitizerMgr/<sensitive_detector>/SinglesDigitizer/Singles/virtualSegmentation/useMacroGenerator true

在这种情况下，节距大小由用户提供，并且无论空间分辨率模块中提供的FWHM的任何值如何，都将使用它。

<a id="多个单一数字化仪的示例"></a>
### 多个单一数字化仪的示例

以下命令序列将生成三个输出：

- *单打*，无能量削减
- *LESingles* 具有低能量窗口
- *HESingles* 具有高能窗口

对于标准PET（带有BGO晶体），标准处理器链的组件将包含以下命令：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert adder 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert readout 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/readout/setDepth 1 

要将能量分辨率添加到“单一”分支：

    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/insert energyResolution 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/fwhm 0.26 
    /gate/digitizerMgr/crystal/SinglesDigitizer/Singles/energyResolution/energyOfReference 511. keV 

以下命令从“Singles”链的输出创建一个低能链分支：

    /gate/digitizerMgr/name LESingles 
    /gate/digitizerMgr/chooseSD crystal 
    /gate/digitizerMgr/insert SinglesDigitizer 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/setInputCollection Singles 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/insert energyFraming 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/energyFraming/setMin 50. keV 
    /gate/digitizerMgr/crystal/SinglesDigitizer/LESingles/energyFraming/setMax 350. keV 

接下来的命令从“Singles”链的输出创建一个高能链分支：

    /gate/digitizerMgr/name HESingles 
    /gate/digitizerMgr/chooseSD crystal 
    /gate/digitizerMgr/insert SinglesDigitizer 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/setInputCollection Singles 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/insert energyFraming 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/energyFraming/setMin 350. keV 
    /gate/digitizerMgr/crystal/SinglesDigitizer/HESingles/energyFraming/setMax 650. keV

<a id="巧合排序器"></a>
## 巧合排序器

重合排序器在单曲列表中搜索重合单曲对。每当在重合窗口内发现两个或多个*单个*时，这些*单个*就会被分组以形成*重合*事件。有两种方法可以在GATE内找到重合的单点。在第一种方法中，当检测到单个信号时，它打开一个新的重合窗口，并搜索在窗口长度期间出现的第二个单个信号。在这种方法中，只要第一个单机打开的窗口没有关闭，其他单机就不能打开自己的重合窗口。在第二种方法中，所有单个信号打开自己的重合窗口，并在所有单个信号之间进行逻辑OR以寻找重合。这两种方法在GATE中可用，对于给定的窗口宽度，可能会导致略有不同的结果。 `Comp_allOpen_or_not` 中概述了真实案例中这两种行为差异的比较。

![Figure 4: Comp_allOpen_or_not](../figures/Comp_allOpen_or_not.jpg)

*对于给定的单打序列，两种重合排序方法之间的比较。在第一个（顶部）中，S2 单条不打开自己的窗口，因为它的到达时间在 S1 打开的窗口内。使用此方法，仅在 S1 和 S2 之间创建一个重合。使用第二种方法（底部），所有单身人士打开自己的巧合窗口，识别出 2 个不同的巧合。*

为了排除来自从一个块散射到相邻块的同一粒子的重合，测试形成重合事件的两个块的接近度。默认情况下，仅当块编号的差异大于或等于 2 时，重合才有效，但如果需要，可以在GATE中更改该值。

<a id="延迟的巧合"></a>
### 延迟的巧合

从给定的source粒子发射的每个*单粒子*都与事件ID编号一起存储，该编号唯一地标识单粒子来自的衰变。如果巧合事件中的两个事件ID编号不相同，则该事件被定义为*随机*巧合。

用于估计随机巧合数量的实验方法包括使用延迟巧合窗口。默认情况下，当检测到粒子时（i.e.创建 *Single* 时），重合窗口将打开。在此方法中，与正常符合窗口（在这种情况下称为提示窗口）并行地创建第二个符合窗口。第二个窗口（通常具有相同的宽度）打开，但时间发生了变化。这种转变应该足够长，以确保其中检测到的两个粒子来自不同的衰变。在此延迟窗口中检测到的重合结果数量近似于提示窗口中计数的随机事件数量。 GATE 提供了为重合分类器指定偏移值的可能性，以便可以模拟提示和/或延迟重合线。

<a id="多重巧合"></a>
### 多重巧合

当发现两个以上“单身”同时发生时，可以实施多种类型的行为。 GATE 允许对可在这种情况下使用的 9 种不同规则进行建模。 `policy_tab` 中给出了规则列表及其解释，`MultipleCases` 中显示了每个处理规则对于多种重合的各种情况的效果的比较。如果未指定策略，则使用默认策略：takeWinnerIfAllAreGoods。

| 保单名称 | 描述 |
|----|----|
| 通吃 | 每个好对都被考虑 |
| 取得货物优胜者 | 仅考虑能量最高的好对 |
| 如果是好就取胜者 | 如果能量最高的对是好的，则接受它，否则，终止该事件 |
| 取胜者如果全部都是商品 | 如果所有对都是商品，则取能量最高的一对 |
| 取胜者如果只有一个好 | 如果恰好一对是好的\ |  |
| 杀死所有如果多个商品 | 如果不止一对是好的，则该事件被视为真正的“多对”，因此所有事件都会被杀死 |
| 全部杀死 | 无论有多少对好配对，都不接受多重巧合 |

Available multiple policy and associated meaning.当处理涉及 n *单个* 的多重巧合时，首先将其分解为 n·(n−1) 对的列表，并单独进行分析。在此表中，术语“良好”意味着一对单打重合，并且这 2 个单打之间的块数大于或等于重合排序器的 **minSectorDifference** 参数。 The prefix "take" means that 1 or more pairs of coincidences will be stored.用户可以通过使用 multipleKiller 模块（在#多重重合去除中描述）在任何所需的采集步骤中清除多重重合。 The "kill" prefix means that all events will be discarded and will not produce any coincidence.

![Figure 5: MultipleCases](../figures/MultipleCases.jpg)

*Comparison of the behavior of the available multiple processing policies, for various multiple coincidence situations.星星代表检测到的单身人士。星星的大小以及它旁边的数字表示单个 1 号星的能量水平（即，单个 1 号星的能量比单个 2 号星的能量多，而单个 2 号星的能量又比单个 3 号星的能量高）。这些线代表可能的良好重合（即，扇区差异高于或等于重合排序器的 minSectorDifference）。 In the table, a minus(-) sign indicates that the event is killed (ie. no coincidence is formed).*

| 保单名称 | 案例1 | 案例2 | 案例3 | 案例4 |
|-------------------------|--------|---------------------|--------------|--------------|
| 通吃 | (1,2) | (1,2); (1,3); (2,3) | (1,2); (2,3) | (1,3); (2,3) |
| 取得货物优胜者 | (1,2) | (1,2) | (1,2) | (1,3) |
| 如果是好就取胜者 | (1,2) | (1,2) | (1,2) | \- |
| 取胜者如果全部都是商品 | \- | (1,2) | \- | \- |
| 取胜者如果只有一个好 | (1,2) | \- | \- | \- |
| 杀死所有如果多个商品 | (1,2) | \- | \- | \- |
| 全部杀死 | \- | \- | \- | \- |

与`MultipleCases`相关的表

**NOTE：在以前的版本（9.4 之前）中，存在带有前缀“keep”的过时策略。请使用 keepIfOnlyOneGood=takeWinnerIfOnlyOneGood、keepIfAnyIsGood = takeWinnerOfGoods、keepIfAllAreGoods = takeWinnerIfAllAreGoods。**

<a id="命令行-2"></a>
### 命令行

要设置 10 ns 的重合窗口，用户应指定：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setWindow 10. ns 

要更改有效重合的最小扇区差异的默认值（默认值为 2），应使用命令行：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/minSectorDifference <number> 

要更改两个事件 z 位置的最大允许差异的默认值（默认情况下禁用），应使用命令行：

    /gate/digitizer/Coincidences/setDeltaZMax <value_in_mm>

对于非标准扫描仪，例如方形扫描仪，您可以设置两个事件之间允许的最小扇区距离 s。此选项比默认的最小扇区差异提供了更大的灵活性：

    /gate/digitizer/Coincidences/setSMin <value_in_mm>

此命令对于定义非圆形或不规则扫描仪几何形状的两个事件之间所需的最小空间间隔特别有用。 setMinS 命令允许用户直接控制该参数。

默认情况下，偏移值等于0，对应于提示重合排序器。如果要模拟延迟符合分拣机，例如具有 100 ns 时移，则应使用以下命令设置偏移值：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setOffset 100. ns 

要更改预排序缓冲区的大小（最小 32，默认 256），应使用以下命令：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setPresortBufferSize 512

要指定必须对重合进行排序的系统层次结构的深度，应使用以下命令：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setDepth <system's depth (1 by default)> 

正如`Comp_allOpen_or_not`中所解释的，有两种构建巧合的方法。默认是方法 1。要切换到方法 2，应该使用：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/allDigiOpenCoincGate true

因此，当设置为 false（默认情况下）时，将选择方法 1，而当设置为 true 时，将选择方法 2。 **请注意，方法 2 是实验性的，根本未经验证，因此可能包含未报告的错误。**

最后，在多次重合的情况下应用的规则指定如下：

    /gate/digitizerMgr/CoincidenceSorter/Coincidences/MultiplesPolicy <policyName>

默认多重策略是 keepIfAllAreGoods。

多个重合排序器\~\~\~\~\~\~\~\~\~\~\~~

GATE中可以使用多个重合分拣机。要创建符合排序器，必须命名排序器并为输入数据指定位置。在下面的示例中，创建了三个新的重合排序器：

- 具有很长重合窗口的一个：

      /gate/digitizerMgr/name LongCoincidences 
      /gate/digitizerMgr/insert CoincidenceSorter 
      /gate/digitizerMgr/CoincidenceSorter/LongCoincidences/setInputName Singles 
      /gate/digitizerMgr/CoincidenceSorter/LongCoincidences/setWindow 1000. ns 

- 适合低能量单身人士的一种：

      /gate/digitizerMgr/name LECoincidences 
      /gate/digitizerMgr/insert CoincidenceSorter 
      /gate/digitizerMgr/CoincidenceSorter/LECoincidences/setWindow 10. ns 
      /gate/digitizerMgr/CoincidenceSorter/LECoincidences/setInputName LESingles 

- 适合高能量单身人士的一种：

      /gate/digitizerMgr/name HECoincidences 
      /gate/digitizerMgr/insert coincidenceSorter 
      /gate/digitizerMgr/CoincidenceSorter/HECoincidences/setWindow 10. ns 
      /gate/digitizerMgr/CoincidenceSorter/HECoincidences/setInputName HESingles 

本例对应的示意图如`Readout_scheme1`所示。

![Figure 6: Readout_scheme1](../figures/Readout_scheme1.jpg)

*由各部分列表生成的读出方案*

重合排序器在多个敏感检测器的情况下 \~\~\~\~\~\~\~\~\~\~\~~ 如果有多个敏感检测器，应注意哪一个应用作 CoincidenceSorter 的输入（如果使用）：

    # ATTACH SD
    /gate/crystal1/attachCrystalSD
    /gate/crystal2/attachCrystalSD
    ...
    #CHOOSE INPUT FOR COINCIDENCE SORTER
    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name1>
    or
    /gate/digitizerMgr/CoincidenceSorter/Coincidences/setInputCollection Singles_<sensitive_detector_name2>

<a id="重合处理和过滤"></a>
## 重合处理和过滤

重合脉冲处理器 (NOT YET IN GATE NEW DIGITIZER) \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

一旦识别出一致性，就可以应用进一步的处理来模拟由于采集限制（例如死区时间）而可能发生的计数损失。计数丢失也可能是由于线路带宽有限或 I/O 接口的缓冲区容量造成的。下面解释了 GATE 内此类效应的建模。此外，对于使用延迟重合线的PET扫描仪，来自两种重合类型（即提示和延迟）的数据可以由独特的重合分类器处理。如果是这样，一种重合类型的比率可能会影响另一种重合类型的比率。例如，即时重合可能会产生死区时间，从而隐藏延迟重合。即时巧合事件也会使带宽饱和，从而使随机事件被部分隐藏。

此类效应的建模包括将两种不同的巧合类型分组为一种独特的巧合类型，然后由独特的filter进行处理。

重合脉冲处理器是一种结构，其中包含将应用一组filters的重合sources列表以及filters本身的列表。重合列表的顺序可能会影响提示线和延迟线之间的数据丢失的重新分配。例如，如果即时重合行的优先级高于延迟重合行，则后者的事件比前者的事件有更大的风险被可能的缓冲区溢出拒绝。可以通过指定在事件内部以随机顺序合并具有相同时间标志的所有巧合来抑制这种影响。

要实现将两条重合线合并为一条的重合脉冲处理器，并在总数据流上应用 XXX 模块，后跟另一个 YYY 模块，应使用以下命令，假设名为 *prompts* 和 *delayed* 的两条重合线已定义：

    /gate/digitizer/name myCoincChain 
    /gate/digitizer/insert coincidenceChain 
    /gate/digitizer/myCoincChain/addInputName prompts 
    /gate/digitizer/myCoincChain/addInputName delayed 
    /gate/digitizer/myCoincChain/insert XXX
    # set parameter of XXX.... 
    /gate/digitizer/myCoincChain/insert YYY
    # set parameter of YYY.... 

要指定必须以随机顺序处理具有相同时间标志的两个巧合，应使用以下命令：

    /gate/digitizer/myCoincChain/usePriority false

<a id="重合死区时间"></a>
### 重合死区时间

巧合的停滞时间的工作方式与作用于*单次*数据流的方式相同。唯一的区别是，对于“单个”死区时间，可以指定死区时间应用的层次级别（对应于探测器和电子模块的分离），而在重合死区时间中，没有实现模拟单独的重合单元（可能存在）的可能性。除此限制外，重合死区时间的命令行与*单次*死区时间的命令行相同，如`pile-up-label`中所述。当单个GEANT4事件可能发生多个重合时（如果将多个重合线添加到重合脉冲处理器，或者如果多个重合被处理为多个重合对），则用户可以指定保留或拒绝整个事件，具体取决于第一个重合的到达时间。为此，应该使用命令行：：

> /gate/digitizer/myCoincChain/deadtime/conserveAllEvent true

<a id="重合缓冲区"></a>
### 重合缓冲区

它通过对巧合、传输速度限制和由于缓冲区容量溢出导致的数据丢失进行建模来模拟检测器的操作。它管理重合事件的内存缓冲区，允许对由于缓冲区溢出而导致的数据丢失进行建模。它使用读取频率并允许定义缓冲区大小和读取模式，从而影响事件的处理方式。有两种缓冲区操作模式。模式 1 在每个读取时钟周期清空整个缓冲区，而模式 0 则一个接一个地读取事件。以下是如何在宏文件中进行配置的示例：

**例子**：

    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert buffer
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setBufferSize 64 B
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setReadFrequency 10 MHz
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/buffer/setMode 1

对于重合排序器，用户可以使用以下命令选择预排序缓冲区：

> /gate/digitizer/Coincidences/setPresortBufferSize 256

预排序缓冲区包含尚未检查与已打开的符合窗口是否一致的单项。默认值为 256，最小值为 32。更多详细信息，请查看<https://iopscience.iop.org/article/10.1088/0031-9155/61/18/N522>

<a id="多重重合去除"></a>
### 多重重合去除

如果保留多个重合且不分成对（i.e.，如果使用任何 **keepXXX** 多个重合策略），则多重重合可能会导致数据流占用，但无法写入磁盘。除非另有说明，否则在磁盘写入之前，所有多重重合都会从数据中清除。如果需要，可以通过在所需级别插入 **multiplesKiller** 模块，在任何早期的重合处理步骤中执行此清除。该模块没有参数，只是删除多重巧合事件。分成许多对的多重巧合不受此模块的影响，并且无法与正常的“简单”巧合区分开来。要插入 multipleKiller，请使用以下语法：

    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert multiplesKiller

重合时差选择器 \~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~\~~

该模块重新处理巧合列表，并对形成巧合的两个 Singles 之间的时间差进行剪切，即。 e.比重合分类器选择的重合时间窗口更严格的切割令人震惊。

**例子**：

    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/insert timeDiffSelector
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/timeDiffSelector/setMin 1 ns
    /gate/digitizerMgr/CoincidenceDigitizer/finalCoinc/timeDiffSelector/setMax 100 ns

这些命令将 <span class="title-ref">Coincidence Time Difference Selector</span> 配置为仅保留时间差在 1 纳秒到 100 纳秒之间的事件。超出此范围的事件将被忽略。

<a id="数字化仪设置示例"></a>
## 数字化仪设置示例

此处，逐行分析GATE宏文件的数字化仪部分。该宏产生的读出方案（下面对此进行了评论）在`Schema_listing`中进行了说明。

![Figure 6: Schema_listing](../figures/Schema_listing.jpg)

*读出方案由下面的列表生成。 The disk icons represent the data written to the GATE output files*

例子：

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

第 1 行到第 15 行：名为“Singles”的分支包含应用加法器、读出、模糊和阈值 (50 keV) 模块的结果。

第 17 至 20 行：定义了一个新分支（第 18 行），名为“cutLowSingles”（第 17 行），它在数据流方面遵循“Singles”分支（第 19 行）。

第 21 至 35 行：创建两个分布，用于定义背景噪声。第一个分布名为energy_distribution（第 23 行），是一个以 450 keV 为中心、标准差为 30 keV 的高斯分布，而第二个分布是幂为 7.57 mu s 的指数分布。这两个分布用于添加噪声。这source噪声的能量分布是高斯分布，而指数分布表示两个连续噪声事件之间的时间间隔分布（第32-34行）。

第 37 行到第 40 行：对生成的信号+噪声事件应用 2.2 μs 的可瘫痪（第 39 行）死区时间。

第 43 至 62 行：定义了名为“cutSingles”（第 43 行）的另一个分支（第 44 行）。该分支包含“cutLowSingles”分支（第 45 行）（应用死区时间后）的子集，由通过 350 keV/700 keV 阈值/维持窗口的那些事件组成（第 46-50 行）。此外，该分支中统计的事件必须在能量窗口切割后通过两次死区时间切割（第 52 至 61 行）。

第 65 至 68 行：“默认”重合分支由取自高阈值输出和两个死区时间切割（“cutSingles”）的数据组成（第 65 行）。此时，为该重合分类器定义了一个无延迟的 24 ns 窗口。

第 70 到 75 行：定义了第二个重合分支（第 71 行），其名称为“delayedCoincidences”。该分支从相同的输出（“cutSingles”）获取数据，但由 24 ns 的延迟符合窗口和 100 ns 的延迟定义（第 73 行）。

第 80 至 102 行：对延迟和即时重合集合进行分组（第 81-82 行）。未在这些集合的重合之间设置优先级，因为优先级选项已被注释掉（第 83 行）。 60 ns 的可瘫痪死区时间应用于组合的延迟和即时重合（第 87-90 行）。如果在给定事件内发生多个巧合，则死区时间可能会消除所有巧合或不消除其中任何一个，具体取决于第一个巧合的到达时间。结果，如果延迟的重合紧接着来自同一光子的即时重合，则延迟的重合可能会抑制即时的重合（第 89 行）。最后，以 0.1MHz 的频率读取的 64 个重合的内存缓冲区，逐个事件地读取（第 94 行），应用于合并的延迟和即时重合（第 92-96 行）。插入了附加模块，包括倍数抑制器和时差选择器。时间差选择器设置范围从 1 ns 到 500 ns 的重合窗口（第 98-102 行）。

------------------------------------------------------------------------------------

在GATE标准操作模式下，初级粒子由source管理器生成，然后通过衰减几何体传播，然后在探测器中生成“命中”，馈入数字化仪链。虽然这种操作模式适用于传统模拟，但在尝试优化数字化仪链的参数时效率低下。在这种情况下，用户需要比较基于相同系列点击的不同数字化仪参数集获得的结果。因此，调整数字化仪设置不需要重复simulation的粒子生成和传播阶段。

针对这种特定情况，GATE 提供了一种专用于数字化仪优化的操作模式，称为 *DigiGATE*。在这种模式下，不再生成*命中*：相反，它们是从命中数据文件（从初始GATE运行中获得）中读取的，并直接输入到数字化仪链中。通过绕过生成和传播阶段，计算速度显着降低，从而允许用户快速比较各种数字化仪参数，并优化检测电子设备的模型。 *DigiGATE* 在第 13 章中有进一步解释。

<a id="角度响应函数可加速平面或spect模拟"></a>
## 角度响应函数可加速平面或SPECT模拟

ARF 是入射光子方向和能量的函数，表示光子与准直器相互作用或穿过准直器，并在感兴趣的能量窗口中的光子方向矢量和检测平面的交点处被检测到的概率。使用ARF可以显着加速平面或SPECT模拟。使用此功能涉及 3 个步骤。

<a id="计算导出-arf-表所需的数据"></a>
### 计算导出 ARF 表所需的数据

在此步骤中，生成ARF表所需的数据是根据位于FOV中心的矩形source计算的。 SPECT 头部被复制两次，位于距轴线约 30 厘米处。

计算ARF数据所需的命令是：

    /gate/systems/SPECThead/arf/setARFStage generateData

ARF 数据以 ROOT 格式存储，如 GATE 命令输出所指定：

    /gate/output/arf/setFileName testARFdata

默认情况下，ROOT 文件的最大大小为 1.8 GB。一旦文件达到此大小，ROOT 将自动关闭它并打开一个新文件名testARFdata_1.root。当此文件达到 1.8 Gb 时，它会被关闭并创建一个新文件testARFdata_2.root等。<https://github.com/OpenGATE/GateContrib/blob/master/imaging/ARF/generateARFdata.mac> 中提供了一个模板宏文件，它说明了前面列出的命令的用法。

<a id="根据模拟数据计算arf表"></a>
### 根据模拟数据计算ARF表

一旦所需的数据存储在ROOT文件中，就可以计算ARF表并将其存储在二进制文件中：

    /gate/systems/SPECThead/arf/setARFStage computeTables

计算 ARF 表所需的数字化仪参数定义如下：

    /gate/systems/SPECThead/ARFTables/setEnergyDepositionThreshHold 328. keV
    /gate/systems/SPECThead/ARFTables/setEnergyDepositionUpHold 400. keV
    /gate/systems/SPECThead/ARFTables/setEnergyResolution 0.10
    /gate/systems/SPECThead/ARFTables/setEnergyOfReference 140. keV

在此示例中，我们发射动能为 364.5 keV 的光子。我们选择能量分辨率为 10% @ 140 keV，能量窗口设置为“328-400”keV。能量 Edep 处的模拟能量分辨率将通过以下方式计算：

$`FWHM = 0.10 * \sqrt{140 * Edep}`$ 其中 Edep 是光子沉积能量。

如果我们想丢弃沉积小于 130 keV 的光子，我们可以使用：

    /gate/systems/SPECThead/setEnergyDepositionThreshHold 130. keV

ARF 表很大程度上取决于检测器到上一步中使用的 source 的距离。检测器平面设置为SPECT头的检测器部分的半中间平面。在我们的示例中，SPECT 头部沿 X 方向（径向轴）的平移为 34.5 厘米，探测器沿 X 方向宽 2 厘米，其中心位于相对于SPECThead 框架的 x = 1.5 厘米处。这就是我们所说的探测器平面 (x = 1.5 cm)，因此从 source 到探测器平面的距离为 34.5 + 1.5 = 36 cm：

    # DISTANCE FROM SOURCE TO DETECTOR PLANE TAKEN TO BE THE PLANE HALF-WAY THROUGH THE CRYSTAL RESPECTIVELY TO THE SPECTHEAD FRAME : here it is 34.5 cm + 1.5 cm
    /gate/systems/SPECThead/ARFTables/setDistanceFromSourceToDetector 36 cm

然后根据一个文本文件计算表格，该文本文件包含有关名为 ARFData.txt 的入射光子的信息，该信息在 <https://github.com/OpenGATE/GateContrib/tree/master/imaging/ARF> 中提供：

    # NOW WE ARE  READY TO COMPUTE THE ARF TABLES
    /gate/systems/SPECThead/ARFTables/ComputeTablesFromEnergyWindows ARFData.txt

文本文件如下所示：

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

这里我们只有一个入射能量窗口，我们要为其计算相应的ARF表。该窗口的数据存储在 20 个文件中，其基本文件名为 test1head。这些ARF数据文件是从第一步生成的，并以test1head.root、test1head_1.root...test1head_19.root的名称存储。

最后，计算表存储到二进制文件中：

    /gate/systems/SPECThead/ARFTables/list
    # SAVE ARF TABLES TO A BINARY FILE FOR PRODUCTION USE
    /gate/systems/SPECThead/ARFTables/saveARFTablesToBinaryFile ARFSPECTBench.bin

<a id="arf-表的使用"></a>
### ARF 表的使用

告诉GATE使用ARF表的命令是：

    /gate/systems/SPECThead/arf/setARFStage useTables

ARF 灵敏探测器连接到 SPECThead：

    /gate/SPECThead/attachARFSD

这些表是从二进制文件加载的：

    /gate/systems/SPECThead/ARFTables/loadARFTablesFromBinaryFile ARFTables.bin

<a id="多系统方法-如何在一个模拟设置中使用多个系统"></a>
## 多系统方法：如何在一个模拟设置中使用多个系统？

来自不同系统的单身人士要求在数字化仪中进行不同的处理。因此，我们必须使用多个数字化仪链，并根据它们的系统在这些单个数字化仪之间进行区分。

SystemFilter (NOT YET IMPLEMENTED) \~\~\~\~\~\~\~\~\~\~\~~ systemFilter 模块分离来自系统的单信号。该模块有一个参数，即系统名称：

    /gate/digitizer/SingleChain/insert systemFilter 
    /gate/digitizer/SingleChain/systemFilter/selectSystem SystemName

SingleChain是单打链，默认为单打，SystemName是所选系统的名称。

假设我们有两个名为“cylindricalPET”和“Scanner_1”的系统，因此要在圆柱PET系统中选择单项，我们使用：

    /gate/digitizer/Singles/insert systemFilter 
    /gate/digitizer/Singles/systemFilter/selectSystem cylindricalPET

请注意，我们没有插入单链，因为我们有默认链“Singles”，在“Scanner_1”的另一侧，我们插入一个新的单链“Singles_S1”：

    /gate/digitizer/name Singles_S1 
    /gate/digitizer/insert singleChain 

然后我们插入系统filter：

    /gate/digitizer/Singles_S1/insert systemFilter 
    /gate/digitizer/Singles_S1/systemFilter/selectSystem Scanner_1

<a id="如何使用多个系统管理符合排序机-三重符合排序机方法"></a>
### 如何使用多个系统管理符合排序机：三重符合排序机方法

该模块的目的是获得重合脉冲与另一个单链（例如TEP相机和扫描仪之间）的单链之间的重合。在此模块中，我们根据时间窗口搜索相关单链的单链，这些单链与符合脉冲一致。事实上，这个模块从代码的角度来看，就是重合脉冲处理器。所以我们有一个重合链作为单链的输入。我们还必须定义一个时间窗口来搜索该窗口内的重合重合单点。我们测试重合脉冲的两个单脉冲的平均时间与相关单脉冲链中每个单脉冲的时间之间的时间差。作为该模块的输出，我们有两棵 ROOT 树：一棵树包含巧合，这些巧合首先与其中的每一个都有一个重合。第二棵树包含重合单打，它是自动生成的，名称为重合树+“CSingles”。例如，如果我们将巧合称为“triCoinc”，那么单打树的名称将为“triCoincCSingles”。该单数树包含与任何单数树相同的分支，并具有来自（三重合ID）的名为“triCID”的附加分支，并且对于与一个重合脉冲重合的所有单数具有相同的值。

在此模块中，我们将单打事件逐个存储在单打缓冲区中，该缓冲区具有用户可以调整的半恒定大小。当我们有一个重合脉冲时，我们会比较该重合脉冲的平均时间和缓冲区中每个单个脉冲的时间。当我们有符合重合脉冲的重合单数时，我们将它们存储在如上所述的两棵树中。

定义应用于圆柱PET系统的经典重合排序器：

    /gate/digitizer/Coincidences/setWindow 30. ns

现在定义一个“coincidenceChain”，您将在其中插入第一个巧合排序器（在这种情况下名为“Coincidences”）：

    /gate/digitizer/name TriCoinc
    /gate/digitizer/insert coincidenceChain
    /gate/digitizer/TriCoinc/addInputName Coincidences

最后，我们调用“triCoincProcessor”模块，并在其上插入第二个系统，在这种情况下由“Singles_S1”链定义：

    /gate/digitizer/TriCoinc/insert triCoincProcessor
    /gate/digitizer/TriCoinc/triCoincProcessor/setSinglesPulseListName Singles_S1
    /gate/digitizer/TriCoinc/triCoincProcessor/setWindow 15 ns
    /gate/digitizer/TriCoinc/triCoincProcessor/setSinglesBufferSize 40

<!-- Source: data_output_management.rst -->

<a id="数据输出"></a>
# 数据输出

<div class="contents" 深度="15" local="">

目录

</div>

在GATE中，有多种类型的输出格式可以启用。默认情况下，所有输出均被禁用，而且没有默认的输出文件名。您**必须**给出一个文件名，否则输出模块将被自动禁用。

所有输出命令必须始终写在初始化行之后：

    /gate/output/...

<a id="ascii-和-二进制-输出"></a>
## ASCII 和 **二进制** 输出

GateToASCII/GateToBinary类启用ASCII/\*\*二进制\*\*文件输出。它允许您使用自己的工具处理原始数据。另一方面，此输出未压缩，并且输出文件非常大。如果分析不需要ASCII/\*\*二进制\*\*文件，强烈建议不要使用此输出来加速simulation并节省空间：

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

数字化仪模块的名称为：*Adder*、*Readout*、*Spblurring*、*Blurring*、*Thresholder*、*Upholder*。他们的行为在`digitizer_and_readout_parameters-label`中进行了解释。

要禁用这些可能很大的 ASCII(**binary**) 文件，宏应包含以下行：

    /gate/output/ascii(**binary**)/setOutFileHitsFlag            0
    /gate/output/ascii(**binary**)/setOutFileSinglesFlag         0
    /gate/output/ascii(**binary**)/setOutFileCoincidencesFlag    0

然后将仅创建包含每次运行的衰减数的文件 *gateRun.dat*。

<a id="ascii-二进制-文件内容的描述"></a>
### ASCII(**二进制**)文件内容的描述

单位是：

- MeV（能量）
- 毫米（位置）
- s（时间）
- 度（角度）

<a id="点击文件-gatehits-dat-bin"></a>
#### 点击文件：gateHits.dat(**.bin**)

每一行都是一个命中，各列代表：

- 第 1 列：运行的 ID（i.e.时间片）**（4 字节，G4int）**
- 第 2 列：事件的ID **（4 字节，G4int）**
- 第 3 列：其后代产生此命中的初级粒子的ID **（4 字节，G4int）**
- 第 4 列：发射初级粒子的 source 的 ID **（4 字节，G4int）**
- 第 5 列到第 N+4 列：VolumeIDs位于系统层次结构的每个级别，因此列数取决于所使用的系统。

示例：圆柱形PET系统N=6

- 第 5 列：volume 的 ID 附加到系统的“基本”级别 **（4 字节，G4int）**
- 第 6 列：volume 的 ID 附加到系统的“rsector”级别 **（4 字节，G4int）**
- 第 7 列：volume 的ID 附加到系统的“模块”级别 **（4 字节，G4int）**
- 第 8 列：volume 的 ID 附加到系统的“子模块”级别 **（4 字节，G4int）**
- 第 9 列：ID 的 volume 附加到系统的“水晶”级别 **（4 字节，G4int）**
- 第 10 列：volume 的ID 附加到系统的“层”级别 **（4 字节，G4int）**

示例：SPECTHead系统 N=3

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

<a id="单打文件-gatesingles-dat-bin"></a>
#### 单打文件：gateSingles.dat(**.bin**)

该系统被设置为圆柱形PET系统。每一行都是单独的，列是：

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

<a id="巧合文件-gatecoincidences-dat-bin"></a>
#### 巧合文件：gateCoincidences.dat(**.bin**)

该系统被设置为圆柱形PET系统。每行都是由两个单打创建的巧合，列是：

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

不同volumeID的数量取决于系统几何形状的复杂性（圆柱形PET系统为6IDs，ECAT系统为3ECAT系统，...）。那么，ASCII 文件的列数不是恒定的，而是取决于系统。

- 第 41 列：到达检测器之前体模中康普顿相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 42 列：到达检测器之前检测器中康普顿相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 41 列：到达检测器之前体模中瑞利相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 42 列：到达检测器之前检测器中瑞利相互作用的数量（第二个单个）**（4 字节，G4int）**
- 第 45 列：扫描仪轴向位置（第二个单）**（8 字节，G4double）**
- 第 46 列：扫描仪角度位置（第二个单）**（8 字节，G4double）**

<a id="选择-singles-coincidences-ascii-中的变量和二进制输出"></a>
### 选择 Singles/Coincidences ASCII 中的变量和二进制输出

用户可以在 ASCII(**binary**) 文件中选择他/她想要的变量。该机制基于一系列 0/1，每个变量对应一个。默认情况下，所有变量均已启用，但可以选择仅启用 10.4.1 中列出的部分变量：

    /gate/output/ascii(**binary**)/setCoincidenceMask      1 0 1 0 1 1
    /gate/output/ascii(**binary**)/setSingleMask           0 0 1 1

**注意**：VolumeID 变量作为一个组一起启用/禁用。相反，3D 矢量的分量与位置（分量 x、y、z）一样，是一一启用/禁用的。

<a id="大文件-自动文件交换"></a>
### 大文件：自动文件交换

当重合或单个 ASCII(**二进制**) 输出文件达到用户定义的限制时，默认情况下 Gate 会关闭该文件并打开另一个同名但后缀为 1（然后是 2，依此类推）的文件。默认情况下，文件限制设置为 2000000000 字节。可以使用如下命令更改字节数：

    /gate/output/ascii(**binary**)/setOutFileSizeLimit 30000

如果该值为 \< 10000，则不会进行文件交换（以避免错误创建数千个文件）。

例如，如果操作系统没有任何限制，则可以将数字设置为0，那么最后就只有一个大（大）文件。

在高统计应用程序的情况下，可以考虑仅启用ROOT输出（参见`root_output-label`），它包含与二进制输出相同的信息，但自动压缩并准备分析。

<a id="文件gaterun-dat-bin-是什么"></a>
### 文件gateRun.dat(**.bin**)是什么？

该文件是每次运行由 source 生成的衰减数列表（逐行）。即使衰变的粒子没有到达检测器，每个事件都会调用输出管理器。请注意，由于控制事件生成的衰变的随机特征（泊松定律），处理的衰变数量可能与预期数量 $`\rm N=A \times \Delta t`$ 略有不同，其中 $`\rm A`$ 是活动，$`\rm \Delta t`$ 是采集时间。 Gate 生成前一个事件的时间延迟，如果超出时间片，则停止当前时间片的事件处理，如果需要，则启动新的时间片。

<a id="根输出"></a>
## 根输出

请考虑使用`new_unified_tree_output_general_set-label`。

例子：

    /gate/output/root/enable
    /gate/output/root/setFileName FILE_NAME

这将为您提供一个 FILE_NAME.root 文件。默认情况下，此根文件将包含：SPECT系统（命中和单打）的2棵树或PET系统（巧合、命中和单打）的3棵树，其中存储了多个变量。

如果需要，并且考虑到文件大小的问题，您可以选择不生成所有树。在这种情况下，只需在宏中添加以下行：

    /gate/output/root/setRootHitFlag            0
    /gate/output/root/setRootSinglesFlag        0
    /gate/output/root/setRootCoincidencesFlag   0
    /gate/output/root/setRootNtupleFlag         0

通过将此树标志之一设为 1（或 0），您将填充（或不填充）给定的树。

在调试模式下，将数字化仪链的一个特定模块执行操作后的信息存储在树中可能会很有用。存在以下标志来打开或关闭这些中间树：

    /gate/output/root/setOutFileSinglesAdderFlag         0
    /gate/output/root/setOutFileSinglesReadoutFlag       0
    /gate/output/root/setOutFileSinglesSpblurringFlag    0
    /gate/output/root/setOutFileSinglesBlurringFlag      0
    /gate/output/root/setOutFileSinglesThresholderFlag   0
    /gate/output/root/setOutFileSinglesUpholderFlag      0

如果您想禁用整个ROOT输出，只需不要调用它，或使用以下命令：

    /gate/output/root/disable

<a id="使用tbrowser浏览root对象"></a>
### 使用TBrowser浏览ROOT对象

ROOT图形用户界面TBrowser是一个有用的工具，用于交互式检查和可视化生成的simulation数据。

自 Gate 8.0 起，ROOT 命中树中包含新分支：trackLength、trackLocalTime、momDirX、momDirY 和 momDirZ。现在可用的附加信息可用于在定义表面时闪烁晶体的定时分辨率和表面处理研究等应用（参见`defining_surfaces-label`）。

在终端中使用命令启动 ROOT 时：

    root FILE_NAME.root
    root [1] TBrowser t

您可以轻松查看ROOT数据文件的内容。

选择所需的输出文件 (.root)。

树（点击数、单打数等）将根据 .mac 文件中设置为 1 的标志来填充：

    /gate/output/root/setRootHitFlag            1

![Figure 1: RootTree](../figures/RootTree.png)

*根文件test.root在TBrowser.*

Hits 树打开并显示许多分支。选择一棵树。双击每个分支以查看直方图/绘制的数据或使用根命令，例如：

    Hits->Draw( “posX:posY:posZ”) 

此命令以 3D 形式绘制命中的位置。

![Figure 2: Posxposyposz](../figures/Posxposyposz.png)

*点击的 3D 位置*

添加条件以指定您的直方图e.g：

    Hits->Draw(“posX:posY:posZ”,”PDGEncoding==0”)

此命令绘制 3D 中光学光子 (PDGEncoding=0) 的命中位置：

    Hits->Draw(“posX:posY:posZ”,”PDGEncoding==0 && time<=1 ”)

可以添加多个条件e.g.：simulation第一秒内光学光子的3D位置。

- PDGEncoding（粒子数据组）：可以获得粒子类型（e.g.：“0”光学光子；“22”伽马粒子；完整列表访问：<http://pdg.lbl.gov/2007/reviews/montecarlorpp.pdf>）。
- trackLocalTime\[s\]：（从 Gate 8.0 开始可用）粒子完成一个轨迹所需的时间。

$`t_0 =\text{start of particles path }`$

$`t_{max} =\text{end  of  path}`$

根据以下公式，它与 trackLength 直接相关：

$`trackLocalTime[s] = \frac{trackLength[mm]*10^{-3} *n}{ c}`$

$`n =\text{refractive index of medium }`$

$`c =\text{speed of light} =2.99792458 * 10^8  m`$

- time\[s\]: 敏感探测器命中的绝对时间。

$`t_0 =\text{start of particles path }`$

$`t_{max} =\text{end  of  path}`$

- stepLength\[mm\]：粒子两次相互作用之间的距离（e.g.：伽马粒子进入敏感volume和被散射之间的距离）
- trackLength\[mm\]：（从 Gate 8.0 开始可用）一个粒子的总距离，通常包括多个步骤。也可以通过trackLocalTime得出。

![Figure 3: TrackLength](../figures/TrackLength.png)

*轨道长度*

- momDirX,Y,Z：（从 Gate 8.0 开始可用）敏感探测器中检测到/吸收的粒子的动量方向，由构成 3D 矢量的三个分量组成。

使用：

    Hits->Draw(“momDirX: momDirY: momDirZ”) 

查看 3D 向量。

![Figure 4: MomDirPlot](../figures/MomDirPlot.png)

*粒子的动量方向。*

- processName：粒子在敏感探测器中结束其路径的过程（e.g.：传输（“T”）、光学吸收（“O”）、康普顿散射（“C”）、PhotoElectric（“P”）、RaleighScattering（“R”））。您可能有兴趣区分探测器检测到的粒子（“T”）和被吸收的粒子（“O”）。经历康普顿散射（“C”）的粒子在分裂时被计为两次命中。

（有关更多信息，请参阅<https://usermanual.wiki/Document/ROOTmanualforGATEusers.1287112941/view>或<http://www-root.fnal.gov/root/GettingStarted/GettingStarted.htm>）

<a id="如何合并根文件"></a>
### 如何合并根文件？

通过在命令行上使用 **hadd** 实用程序，可以将两个或多个根文件合并为一个文件：

    hadd MergedFile.root file1.root file2.root ... fileN.root

<a id="如何分析-root-输出"></a>
### 如何分析 Root 输出

您可以直接从浏览器绘制变量，也可以通过宏文件（e.g.称为PET_Analyse.C）绘制变量。分析宏可在 <https://github.com/OpenGATE/GateContrib/tree/master/imaging/ROOT_Analyse> 中使用

在这种情况下，启动ROOT后：

    root [0] .x PET_Analyse.C

您还可以使用名为 **MakeClass** (<http://root.cern.ch/download/doc/ROOTUsersGuideHTML/ch12s21.html>) 的根类，它生成一个骨架类，旨在**从根文件中遍历树的条目**。请参阅ROOT主页：<http://root.cern.ch/>了解更多详情。在 output.root 文件的位置，启动 root 并执行以下操作：

    root [0] TChain chain(“Hits”);          <<<=== name of the tree of interest : Hits
    root [1] chain.Add(“output1.root”);
    root [1] chain.Add(“output2.root”);
    root [2] chain.MakeClass(“MyAnalysis”); <<<==== name of your macro : MyAnalysis.C

MakeClass() 将自动创建 2 个文件：**MyAnalysis.h**（头文件）和 **MyAnalysis.C**（循环事件的模板）。您可以通过执行以下操作在ROOT中运行此代码：

    Root >  .L MyAnalysis.C
    Root >  MyAnalysis t
    Root >  t.Loop();

<a id="在root中写入一个计数器"></a>
### 在ROOT中写入一个计数器

您可以通过添加计数器来修改/改进MyAnalysis.C宏，如下所示：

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

<a id="在-postscript-文件中绘制所有-root-树枝"></a>
### 在 postscript 文件中绘制所有 ROOT 树枝

如果您查看GATE代码光学示例目录（<https://github.com/OpenGATE/GateContrib/tree/master/imaging/Optical>），您将看到一个名为**DrawBranches.C**的宏。如果您修改它，使其指向您的根文件并在根中执行它：

    root> .x DrawBranches.C

这会将树的所有分支绘制/绘制到后记文件中。这可能会有帮助。

<a id="将-root-文件转换为文本文件"></a>
### 将 ROOT 文件转换为文本文件

此链接显示如何将根文件中的数据转换为文本文件以供进一步分析：<http://root.cern.ch/phpBB3/viewtopic.php?f=3&t=16590>：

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

<a id="root在线绘图仪"></a>
### ROOT在线绘图仪

GATE提供了一个非常方便的工具，称为在线绘图仪，它可以在线显示多个变量。即使在宏中禁用了根输出（例如，因为用户不想保存大型根文件），也可以使用此在线分析。 **但是 Gate 必须使用某些选项进行编译才能提供此输出。** 在线绘图仪可以轻松地与以下宏一起使用：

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

`Root_output` 展示了通过上述宏获得的在线绘图仪的​​示例。

![Figure 5: Root_output](../figures/Root_output.jpg)

*在线绘图仪*

<a id="投影集的文件间输出"></a>
## 投影集的文件间输出

Interfile 格式特别适合使用多头旋转伽玛相机的采集协议。 Interfilev3.3 格式的完整描述可以在 Interfile 网站上找到：<http://www.medphys.ucl.ac.uk/interfile/index.htm>。

当在多个窗口（e.g.能量窗口、时间窗口、多个头）中获取图像时，根据定义相应键的顺序记录图像。因此，如果使用多个能量窗口，则必须首先给出第一个窗口的所有图像数据，然后是第二个窗口的图像数据，依此类推。此循环结构是通过使用“for”语句在 Interfile 语法中定义的。使用 Interfile/Projection 输出时会创建两个文件：*your_file.hdr* 和 *your_file.sin*。头文件包含有关采集的所有信息，而 *your_file.sin* 文件包含二进制信息。此类标头的示例是：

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

要使用 Interfile 输出，必须将以下行添加到宏中：

    # PROJECTION
    /gate/output/projection/enable
    /gate/output/projection/setFileName      your_file
    /gate/output/projection/projectionPlane  YZ
    /gate/output/projection/pixelSizeY       1. mm
    /gate/output/projection/pixelSizeX       1. mm
    /gate/output/projection/pixelNumberY     16
    /gate/output/projection/pixelNumberX     16

根据模拟实验，应正确选择投影平面。 PixelSize 和 PixelNumber 始终在固定的XY轴系统中描述。

<a id="使用-imagej-读取文件间图像"></a>
### 使用 ImageJ 读取文件间图像

文件间输出可作为“.sin”和“.hdr”文件直接放入相关文件夹中。可以使用多种软件来读取数据，其中最常用的是ImageJ软件。使用过程如下：

打开ImageJ后，单击拇指**文件**并选择**导入-\>原始**。出现一个窗口，可以在其中选择 **name.sin**。

选择图像后，选择以下信息：

- 图像类型：*16 位无符号*
- 如果未知，*宽度* 和 *高度* 和 *图像数量* 可以读入 **.hdr** 文件。
- 勾选案例：*Little Endian 字节顺序*
- 勾选案例：*如果数据有多个投影窗口，则使用虚拟堆栈*。

![Figure 6: ImageJ_sin](../figures/ImageJ_sin.png)

*ImageJ 中 .sin 文件的窗口快照。*

然而，必须小心这一编辑。一些用户抱怨断层扫描视图中的图像以奇怪的方式提供堆叠图像。

读取 Interfile 图像的第二种方法是将此插件与 ImageJ [Interfile 插件解码器](http://www.med.harvard.edu/jpnm/ij/plugins/Interfile.html) 一起使用。优点是插件会自行查找 .hdr 文件中的所有信息。

<a id="使用-idl-读取文件间图像"></a>
### 使用 IDL 读取文件间图像

对于平面投影，使用GATE创建的图像投影也可以使用IDL和函数*Read_Binary""来读取。在下面的示例中，投影*name.sin\* 必须插入IDL主文件夹中。图像大小必须在READ_BINARY函数中详细说明，如果指定不正确，可能会导致错误图像。如果有疑问，可在 .hdr 文件中获取图像大小信息。

- **IDL\>** 文件 = 'name.sin'
- **IDL\>** SizeIMageX = 128
- **IDL\>** SizeImageZ = 128
- **IDL\>** 数据=READ_BINARY(文件,DATA_DIMS=\[SizeIMageX,SizeIMageY\],DATA_TYPE=12,ENDIAN='小')

<a id="正弦图输出"></a>
## 正弦图输出

如果选择了 ecat 系统或 ecatAccel 系统（参见`ecat-label`），则可以使用以下命令启用正弦图输出模块：

对于 **ecat** 系统：

    /gate/output/sinogram/enable
    /gate/output/sinogram/setFileName MySinogramFileName

对于 **ecatAccel** 系统：

    /gate/output/sinoAccel/enable
    /gate/output/sinoAccel/setFileName MySinogramFileName

使用这种格式，重合事件存储在二维正弦图数组中。每对晶体环都有一个二维正弦图。例如，对于 CPS Innovations 的 ECAT EXACT HR+ 扫描仪（32 个水晶环），有 1024 个 2D 正弦图。使用以下命令指定径向 bin 的数量：

对于 ecat 系统：

    /gate/output/sinogram/RadialBins 256

对于 ecatAccel 系统：

    /gate/output/sinoAccel/RadialBins 256

正弦图箱和同时连接两个晶体的响应线 (LOR) 之间存在一一对应关系。正弦图箱分配不是基于LOR的真实径向和方位角位置，而是基于晶体的索引。这意味着正弦图会受到曲率效应的影响。默认情况下，记录所有重合事件，无论其来源如何（随机、真正的非分散巧合或真正的分散巧合）。可以丢弃随机事件：

对于 ecat 系统：

    /gate/output/sinogram/TruesOnly true

对于 ecatAccel 系统：

    /gate/output/sinoAccel/TruesOnly true

在真实情况中，既包括分散的巧合，也包括非分散的巧合。不存在延迟符合窗口的simulation。每次运行开始时，二维正弦图的内容都会重置为零。每次运行结束时，可以选择将 2D 正弦图的内容写入原始文件（每次运行一个）。必须启用此功能：

对于 ecat 系统：

    /gate/output/sinogram/RawOutputEnable

对于 ecatAccel 系统：

    /gate/output/sinoAccel/RawOutputEnable

每次运行写入三个文件：

- MySinogramFileName.ima中的原始数据（无符号短整数）
- MySinogramFileName.dim **\<=== 中的迷你 ASCII 标头包含读取 MySinogram-FileName.ima** 所需的最少信息
- MySinogramFileName.info **\<=== 中的信息文件描述了 MySinogram-FileName.ima.** 中二维正弦图的顺序

以下是具有 ECAT EXACT HR+ 扫描仪默认设置的头文件示例：

    288 288 1024    <=== size of the matrix : 1024 2D sinograms with 288 radial bins and 288 azimuthal bins
    -type U16       <=== format : unsigned short integer
    -dx 1.0         <=== size of x-bin; set arbitrarly to 1.
    -dy 1.0         <=== size of y-bin; set arbitrarly to 1.
    -dz 1.0         <=== size of z-bin; set arbitrarly to 1.

以下是带有 ECAT EXACT HR+ 扫描仪默认设置的信息文件示例：

    1024 2D sinograms
    [RadialPosition;AzimuthalAngle;AxialPosition;RingDifference]
    RingDifference varies as 0,+1,-1,+2,-2, ...,+31,-31
    AxialPosition varies as |RingDifference|,...,62-|RingDifference| per increment of 2
    AzimuthalAngle varies as 0,...,287 per increment of 1
    RadialPosition varies as 0,...,287 per increment of 1
    Date type : unsigned short integer (U16)

每个二维正弦图的特征是重合的两个晶体环ring1 和ring2。不是通过ring1和ring2对二维正弦图进行索引，而是通过环差ring2−ring1和轴向位置ring2+ring1对它们进行索引：

    for RingDifference = 0,+1,-1,+2,-2,....,+31,-31
     for AxialPosition = |RingDifference|; AxialPosition <= 62-|RingDifference|; AxialPosition += 2
       ring_1 = (AxialPosition - RingDifference)/2
       ring_2 = RingDifference + (AxialPosition - RingDifference)/2
       Write Sinogram(ring_1;ring_2)

除了正弦图输出模块之外，ecat7 输出模块中还可以将 2D 正弦图转换为 ecat7 格式的 3D 正弦图。然后将该 3D 正弦图写入 ecat7 矩阵文件。

<a id="ecat7输出"></a>
## Ecat7输出

当且仅当同时选择了 ecat 系统和正弦图输出模块时，才可以使用以下命令启用 ecat7 输出模块：

    /gate/output/ecat7/enable
    /gate/output/ecat7/setFileName MySinogramFile

该模块将正弦图输出模块中定义的 2D 正弦图内容写入 ecat7 格式的矩阵扫描文件，该文件格式来自 CPS Innovations（诺克斯维尔（TN）、U.S.A.）的 *ECAT* 扫描仪系列。由于完整 3D PET 数据集较大，因此在将其写入磁盘之前会减小数据集大小。因此，无法从 *ecat7* 格式的 3D 正弦图返回到原始 2D 正弦图集。

<a id="安装"></a>
### 安装

为了编译 Gate 的 ecat7 输出模块，需要在新鲁汶天主教大学（UCL，比利时）PET单位编写的 ecat 库。可以从他们的网站下载：<http://www.topo.ucl.ac.be/ecat_Clib.html>

需要三个文件：库文件libecat.a和两个头文件matrix.h和machine_indep.h。

要使用 ecat7 库编译 Gate，而不更改 env_gate.csh 和 GNUmakefile 文件，必须定义环境变量 ECAT7_HOME 并将其设置为安装 ecat7 库的主目录的名称（例如，/usr/local/ecat7）。在此 ecat7 主目录中，应创建两个子目录：lib 和 include。头文件放在\${ECAT7_HOME}/include 目录中。对于每个系统，应在 \${ECAT7_HOME}/lib 目录中创建一个以G4SYSTEM环境变量值命名的特定子目录。相应的库文件libecat.a必须位于\${ECAT7_HOME}/lib/\${G4SYSTEM}目录中。必须修改 *matrix.h* 文件以添加 mh_update() 函数的声明。可以在matrix.h的“高级用户功能”部分添加以下行：

    int mh_update(MatrixFile*);

<a id="数据缩减"></a>
### 数据缩减

LOR 的极坐标大约由重合的 2 个环之间的晶体环折射率差定义。对于具有 N 个晶体环的扫描仪，极性样本的总数由 2 × N − 1 给出。通常，在 ecat 系统上，不会记录所有晶体环差异。仅记录达到给定值（称为最大环差）的绝对晶体环差。在 Gate 中，最大环差定义为：

    /gate/output/ecat7/maxringdiff 22

最大环差值应小于N。

极坐标混合应用于具有相邻极坐标的二维正弦图组。该分组的大小称为跨度\[参考\]。它的最小值是 3，并且应该是奇整数。可以使用以下方式设置跨度值：

    /gate/output/ecat7/span 9

![Figure 7: Michelogram](../figures/Michelogram.jpg)

*用于 16 晶环扫描仪的米氏图谱*

`Michelogram`中表示的*米歇尔图*以图形方式说明了 16 晶体环扫描仪的极坐标混合，最大环差设置为 12，跨度因子为 5，得到 5 个极性样本，而不是 31 个。每个点代表给定一对晶体环的 2D 正弦图。分组的二维正弦图通过对角线连接。

默认情况下，最大环差设置为 $`N-1`$，跨度因子设置为 3。选择最大环差值 $`MaxRingDiff`$ 后，仅可能使用某些 *span* 因子，因为生成的极坐标样本数必须为整数：

$`\frac{2 \times MaxRingDiff + 1}{span}`$

除了极坐标混合之外，方位角样本的数量也可以从 $`N_{azi} = N_{cryst} / 2`$ 减少到 $`N_{azi} / m`$，其中 m 是混合因子。糖化系数可以使用以下方式设置：

    /gate/output/ecat7/mashing 2

默认混搭值为 1。

<a id="正弦图文件"></a>
### 正弦图文件

每次运行结束时，都会使用增量帧索引写入新的 3D 正弦图。例如，使用以下配置，将生成 5 个帧，每个帧 60 秒：

    /gate/application/setTimeSlice   60 s
    /gate/application/setTimeStart    0 s
    /gate/appication/setTimeStop    300 s

扫描仪型号的 *ECAT* 代码由以下方式指定：

    /gate/output/ecat7/system 962

一些基于 **ecat7** 的重建例程可能需要此信息。

应当注意的是，并非主标头或子标头的所有字段都被填充。特别是，无论 /gate/output/sinogram/TruesOnly 标签的值如何，主标头的 *coincidence_sampling_mode* 字段始终设置为 *Prompts and Delayed* (1)。

对于扫描子标头，*prompts* 字段的值已正确填写，*delayed* 字段的值设置为实际随机重合数，而不是延迟重合数（未模拟）。

扫描子标题中的径向箱大小设置为晶体横向采样值的一半，并且不考虑弧度和相互作用深度（DOI）效应。弧度校正后，径向箱尺寸应稍微增加以考虑DOI效应。请注意，此校正包含在 *ECAT* 扫描仪随附的重建软件中。

![Figure 8: Arceffect](../figures/Arceffect.jpg)

*由于 DOI 效应，径向箱尺寸增加。*

<a id="lmf输出"></a>
## LMF输出

Crystal Clear Collaboration 开发了一种列表模式格式 (LMF) 来存储ClearPET原型的数据。由GATE生成的蒙特卡罗数据也可以使用类**GateToLMF**以相同的格式存储。此格式仅适用于圆柱形 PET 系统（请参阅`defining_a_system-label`），并且GATE只能存储*单个*事件。

LMF 库中实现了多种能够读取此格式和处理事件的工具。例如，可以从GATE*单个*事件中创建巧合。还可以应用不同的死区时间，甚至可以生成 STIR 库所使用的 Interfile 格式的正弦图，该库实现了多种图像重建算法。

LMF 库及其文档可在OpenGate 网站上获取。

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

LMF 中要存储的信息大小。

LMF数据由两个具有相同基本名称但扩展名不同的文件组成：

- 扩展名为 .cch 的 ASCII 文件包含有关扫描和扫描仪的一般信息，例如扫描持续时间、探测器的大小或角旋转速度。
- 扩展名为 .ccs 的二进制文件包含标头，用于设置扫描仪的拓扑，后跟固定大小的记录。

用户可以使用宏脚本自动生成这两个输出文件。除时间外，所有信息都是可选的，这使得 ClearPET LMF 非常通用。 `size_tab`列出了使用圆柱形PET系统时可存储在**LMF事件记录**中的所有选项和内存要求：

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

<a id="局限性"></a>
### 局限性

LMF格式最初设计用于开发小动物PET扫描仪，其晶体数量小于临床PET扫描仪。因此，用户应仔细阅读LMF规范，并确保该格式允许他对其扫描仪设计进行建模。特别地，volume中子volumes的最大数量（e.g.模块中子模块的最大数量）由用于编码子volumeID的位数来设置。编码事件位置的最终ID只能存储在16、32或64位上。

<a id="图像ct输出"></a>
## 图像CT输出

*imageCT* 输出是一个浮点数的二进制矩阵，它存储每个像素的 Singles 数量，并为每个时间片生成：

    /gate/output/imageCT/enable
    /gate/output/imageCT/setFileName     test

输出文件名为“test_xxx.dat”，其中xxx是相应的时间片编号。

在快速simulation模式的情况下，像素数设置为：

    /gate/output/imageCT/numPixelX   80
    /gate/output/imageCT/numPixelY   80

在 VRT simulation 模式的情况下（参见`ctscanner-label`），VRT K 因子通过以下方式设置：

    /gate/output/imageCT/vrtFactor   10

最后，可以使用以下方式定义随机种子：

    /gate/output/imageCT/setStartSeed   676567

<a id="新的统一树输出-root-numpy-等"></a>
## 新的统一树输出（ROOT、numpy 等）

<a id="介绍-4"></a>
### 介绍

GATE 中的GateToTree 类提供了一种新的统一方式来保存命中数、单打数和巧合数。该新系统可与当前的ROOT输出系统一起使用

这个类可以这样使用，例如如果你想保存点击和单打：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable
    /gate/output/tree/addCollection Singles

这些命令将创建两个新文件：

    /tmp/p.hits.npy
    /tmp/p.Singles.npy

保存数据的位置（/tmp/p.hits.npy 中的点击和单曲 /tmp/p.Singles.npy）

由于扩展名“.npy”，文件是一个 numpy 兼容的文件，可以直接在 python 中使用，如下所示：

    import numpy
    hits = numpy.open("/tmp/p.hits.npy")

'hits' 是一个 [Numpy 结构化数组](https://docs.scipy.org/doc/numpy/user/basics.rec.html)

我们可以轻松添加 ROOT 输出：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/addFileName /tmp/p.root
    /gate/output/tree/hits/enable
    /gate/output/tree/addCollection Singles

需要注意的重要事项：为了在 ROOT、numpy 和 ascci 输出之间具有相同的行为，GateToTree 不会在同一文件中保存多个数组，而是会创建：

    /tmp/p.hits.root
    /tmp/p.Singles.root

在GateToTree中，可以禁用分支来限制输出大小（而不是掩码）：

    /gate/output/tree/hits/enable
    /gate/output/tree/hits/branches/trackLocalTime/disable

对于VolumeID\[0\]、VolumeID\[1\]、...：

    /gate/output/tree/hits/branches/volumeIDs/disable

还针对单身人士实施：

    /gate/output/tree/addCollection Singles
    /gate/output/tree/Singles/branches/comptVolName/disable

和巧合：

    /gate/output/tree/addCollection Coincidences
    /gate/output/tree/Coincidences/branches/eventID/disable

<a id="实现的输出格式"></a>
### 实现的输出格式

我们在这里举一个用户想要将点击次数保存到文件的示例。输出将在名为“/tmp/p.hits.X”的文件上，其中 X 取决于提供的扩展名。

类似 numpy 的格式：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy #saved to /tmp/p.hits.npy
    /gate/output/tree/hits/enable

ROOT 格式：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.root  #saved to /tmp/p.hits.root
    /gate/output/tree/hits/enable

ASCII 格式：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.txt #saved to /tmp/p.hits.txt
    /gate/output/tree/hits/enable

二进制格式尚未（尚未实现）

<a id="选择集合输出格式"></a>
### 选择集合输出格式

如果您只想保存点击次数：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable

如果您想保存点击次数AND单曲：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable               #saved to /tmp/p.hits.npy
    /gate/output/tree/addCollection Singles     #saved to /tmp/p.Singles.npy

如果您想保存点击次数 AND 单打 AND 巧合：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/hits/enable                   #saved to /tmp/p.hits.npy
    /gate/output/tree/addCollection Singles         #saved to /tmp/p.Singles.npy
    /gate/output/tree/addCollection Coincidences    #saved to /tmp/p.Coincidences.npy

如果您只想保存单身人士：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/addCollection Singles     #saved to /tmp/p.Singles.npy

<a id="选择要保存的变量"></a>
### 选择要保存的变量

在GateToTree中，有一个类似于 ASCII 和二进制输出的掩码的机制，以便选择要保存的变量。然而，与掩码相反，新机制适用于命中、单打和巧合。

例如，要禁用 hit 中的“trackLocalTime”：

    /gate/output/tree/hits/enable
    /gate/output/tree/hits/branches/trackLocalTime/disable

与掩码一样，VolumeID 变量作为一个组一起启用/禁用：

    /gate/output/tree/hits/branches/volumeIDs/disable

另外，要在单打中禁用“comptVolName”：

    /gate/output/tree/addCollection Singles
    /gate/output/tree/Singles/branches/comptVolName/disable

在点击中，可以禁用的变量有：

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

在单打中，可以禁用的变量有：

    runID,eventID,
    sourceID,
    sourcePosX,sourcePosY,sourcePosZ,
    globalPosX,globalPosY,globalPosZ,
    gantryID,rsectorID,moduleID,submoduleID,crystalID,layerID, #/!\ depend on the system type
    time,
    energy,
    comptonPhantom,comptonCrystal,RayleighPhantom,RayleighCrystal,comptVolName,RayleighVolName,
    rotationAngle,axialPos

在巧合中，可以禁用的变量有：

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

<a id="多个处理器链"></a>
### 多个处理器链

要按此处所述处理多个处理器链（请参阅`digitizer_multiple_processor_chains-label`），数据可以保存为：

    /gate/output/tree/enable
    /gate/output/tree/addFileName /tmp/p.npy
    /gate/output/tree/addCollection Singles #optionnal
    /gate/output/tree/addCollection LESingles   #saved to /tmp/p.LESingles.npy
    /gate/output/tree/addCollection HESingles   #saved to /tmp/p.HESingles.npy

以及禁用变量输出：

    /gate/output/tree/LESingles/branches/comptVolName/disable

<a id="多系统探测器"></a>
### 多系统探测器

当使用“多系统探测器”功能时（参见`multi-system-detector-label`），命中、单数和巧合中会出现一个新变量：\*systemID”。systemID 对应于系统定义中幻影出现的编号顺序。例如：

    /gate/world/daughters/name scanner_lead
    /gate/world/daughters/systemType scanner

    /gate/world/daughters/name scanner_water
    /gate/world/daughters/systemType cylindricalPET

属于 scanner_lead 的命中的 systemID 等于 0，scanner_water 等于 1。

对于componentsID，变量名称变为“SYSTEMNAME/COMPONENTNAME”，例如，这里我们将有新变量：

    scanner_lead/level1ID, scanner_lead/level2ID, scanner_lead/level3ID, scanner_lead/level4ID, scanner_lead/level5ID
    scanner_water/gantryID, scanner_water/rsectorID, scanner_water/moduleID, scanner_water/submoduleID, scanner_water/crystalID, scanner_water/layerID

<a id="附加输出摘要"></a>
### 附加输出摘要

以下输出名为“summary”，将在 simulation 的末尾写入一个 txt 文件，其中指示命中数、单打数、巧合数：

    /gate/output/summary/enable
    /gate/output/summary/setFileName output/digit_summary.txt
    /gate/output/summary/addCollection Singles
    /gate/output/summary/addCollection Coincidences

通常，“hits”和“singles”输出会生成非常大的文件，通常仅用于调试目的。我们建议禁用“hits”和“Singles”的输出，仅保留“Coincidences”输出。摘要输出仍可用于获取总数。

Numpy 或 Root 输出：选择什么？您会注意到 npy 输出大于 ROOT 输出。因此，您可以决定压缩 npy 输出，以便按照以下建议使用 Python 加载它： data = np.load('myfile.zip') tab_1 = data\['tab_1.npy'\] tab_2 = data\['tab_2.npy'\]

或者，您可以决定保留 ROOT 文件并使用 Python 以及相关的 pandas 和 uproot 库来分析它们：

要加载 ROOT 树文件，请读取 Hits 和/或 Singles 树并恢复一些叶子信息：

import uproot import pandas as pd f=uproot.open("myfile.root") rawSingles = f\['Singles'\].pandas.df().to_records() rawHits = f\['Hits'\].pandas.df().to_records() posx = rawSingles\['globalPosX'\] posy = rawSingles\['globalPosY'\] posz = rawSingles\['globalPosZ'\]

要加载 ROOT 直方图并使用 Python 绘制它，您可以执行以下操作：

import uproot import matplotlib.pyplot as plt f=uproot.open("myfile.root") f.allclasses() h1=f\["histo;1"\] plt.plot(line.get_xdata(),line.get_ydata())

<!-- Source: generating_and_tracking_optical_photons.rst -->

<a id="生成和跟踪光学光子"></a>
# 生成和跟踪光学光子

<div class="contents" 深度="15" local="">

目录

</div>

<a id="geant4-10-7-及更新版本的重要说明"></a>
## Geant4 10.7 及更新版本的重要说明

如果您使用 Geant4 10.7 或更高版本编译 GATE，则光学光子的 PDG 代码已更改 [从 0（零）到 -22](https://geant4.kek.jp/lxr/diff/particles/bosons/src/G4OpticalPhoton.cc?v=10.6.p3;diffval=10.7;diffvar=v)。

<a id="介绍-5"></a>
## 介绍

要使用 GATE 的光学光子功能，必须在使用 ccmake 的配置过程中将 **GATE_USE_OPTICAL** 变量设置为 **ON**。

在讨论如何使用光学光子跟踪之前，必须提到使用光学传输有一些缺点。首先，simulation时间将急剧增加。例如，PET中使用的大多数闪烁体在511 keV处产生大约10,000个光学光子，这意味着对于检测到的每个湮灭光子，必须跟踪大约10,000个以上的粒子。尽管光学光子的跟踪速度相对较快，但带有光学光子跟踪的simulation很容易比不带有光学光子跟踪的§0002慢千倍。最后，为了进行光学模拟，材料和表面需要许多参数，其中一些参数可能难以确定。

<a id="在gate中启用光学过程"></a>
## 在GATE中启用光学过程

在GATE中添加光学处理有两种方法：

<a id="手动添加每个进程"></a>
### 手动添加每个进程

在GATE上添加光学处理的事实上的方式是手动添加每个想要的光学处理，如下所示：

    /gate/physics/addPhysicsList emlivermore #Standard physics
    /gate/physics/addProcess OpticalAbsorption
    /gate/physics/addProcess OpticalRayleigh
    /gate/physics/addProcess OpticalBoundary
    /gate/physics/addProcess OpticalMie
    /gate/physics/addProcess OpticalWLS
    /gate/physics/addProcess Scintillation
    /gate/physics/addProcess Cerenkov

文档的其余部分都使用这种方式。

<a id="来自geant4的g4opticalphysics物理列表"></a>
### 来自geant4的`G4OpticalPhysics`物理列表：

或者您可以使用 <span class="title-ref">predefined list </span><span class="title-ref">G4OpticalPhysics</span><span class="title-ref"> \`list \<https://gitlab.cern.ch/geant4/geant4/-/blob/e2d2f9810a9c69a246ddee17ae224bf9d5ac3453/source/physics_lists/builders/include/G4OpticalPhysics.hh\></span>\_ Geant4：

    /gate/physics/addPhysicsList emlivermore
    /gate/physics/addPhysicsList optical

这将添加G4OpticalPhysics中定义的所有光学过程。

请注意，GATE还重新定义了一些流程，使它们更易于使用或维护。例如，G4Scintillation过程不再适用于Geant410.6中的伽马，因此必须使用GateScintillation版本，当然它不与G4OpticalPhysics一起使用。为了避免这种情况，可以替换G4Scintillation：

    /gate/physics/addPhysicsList emlivermore
    /gate/physics/addPhysicsList optical
    /gate/physics/addProcess  Scintillation

<a id="光学光子产生"></a>
## 光学光子产生

例子：

    /gate/source/addSource                           Mysource gps
    /gate/source/Mysource/gps/particle               opticalphoton
    /gate/source/Mysource/gps/energytype             Mono
    /gate/source/Mysource/gps/angtype                iso

波长为530nm的光学光子对应能量=2.34eV的光学光子\[近似值：1240/E(eV)=波长(nm)\]：

    /gate/source/Mysource/gps/monoenergy             2.34 eV

在生产时未分配偏振的光学光子可能不会发生瑞利散射：

    /gate/source/Mysource/gps/polarization           1 0 0

<a id="光学系统"></a>
## 光学系统

GATE **OpticalSystem** 适用于光学成像系统建模。该系统在以下第 `opticalsystem-label` 节中定义。

<a id="定义材料属性"></a>
## 定义材料属性

材料的光学特性存储在材料特性表中。在此表中，材料的每个属性均由名称标识。有两种属性。第一个是常量属性，它们仅包含一个值。第二个是属性向量，它们包含取决于光学光子能量的属性。这样的向量是能量值对的列表。

simulation中使用的材料的属性表将存储在与材料数据库分开的文件中。这使得更改属性变得更加容易，而无需更改材料数据库。该文件应命名为**Materials.xml**。当 Gate 从材料数据库中读取材料时，它还会检查 *Materials.xml* 文件是否包含该材料的属性表。如果是这样，则读入该表并将其与材料结合起来。

<a id="闪烁"></a>
### 闪烁

闪烁体的特征在于其光子发射光谱。闪烁遵循最多三个时间常数的指数衰减。各组分相对强度占总闪烁产额的比例由 **SCINTILLATIONYIELD1**、**SCINTILLATIONYIELD2** 和 **SCINTILLATIONYIELD3** 给出。衰变的发射光谱由属性向量**SCINTILLATIONCOMPONENT1**、**SCINTILLATIONCOMPONENT2**和**SCINTILLATIONCOMPONENT3**以及时间常数**SCINTILLATIONTIMECONSTANT1**、**SCINTILLATIONTIMECONSTANT2**和**SCINTILLATIONTIMECONSTANT3**给出。这些向量指定发射具有给定能量的光子的概率。因此，每个向量的总和应该为 1。

为了在材料中产生闪烁，必须指定的第一个参数是 **SCINTILLATIONYIELD** (1/Mev, 1/keV)，它给出了每吸收能量所发射的光子数量，或者更准确地说，它给出了该数字的*期望*值，因为发射光子的实际数量遵循正态分布。此正态分布的方差是 **RESOLUTION-SCALE** 乘以此期望值。因此，例如，当伽马光子在闪烁体中沉积 $`E`$ 能量时，会发射 $`N`$ 光学光子，其期望值为 $`\mu_N`$ = *E*。 SCINTILLATIONYIELD

标准差为 $`\sigma_N = RESOLUTIONSCALE \cdot\sqrt{E\cdot SCINTILLATIONYIELD}`$

参数*RESOLUTIONSCALE*可以根据闪烁体的能量分辨率计算出来。文献中指定的能量分辨率可能包含电子噪声的贡献。计算 *RESOLUTIONSCALE* 所需的能量分辨率应该是闪烁体的固有能量分辨率。

$`RESOLUTIONSCALE = \frac{R}{2.35}\cdot\sqrt{E\cdot SCINTILLATIONYIELD}`$

其中 $`R`$ 是能量 $`E`$ 处的能量分辨率（FWHM - 半峰全宽）：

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

切伦科夫光子 \~\~\~\~\~\~\~\~\~~

当带电粒子穿过色散介质的速度快于该介质中光的群速度时，就会发生切伦科夫光的辐射。光子在圆锥体表面发射，圆锥体相对于粒子瞬时方向的张角随着粒子减速而减小。要在材料中生成切伦科夫光学光子，必须使用材料属性名称RINDEX指定折射率。用户可以使用 setMaxPhotons 命令指定在步骤期间创建的切伦科夫光子的最大（平均）数量来限制步骤大小。由于生产的泊松性质，实际生成的数字必然会有所不同。在当前的实现中，光子的产生密度沿粒子的轨迹段均匀分布，即使粒子在该步骤中明显减慢。还可以使用 setMaxBetaChange 命令限制该步长，其中参数是允许的百分比更改。

> **有关切伦科夫过程的警告：**

最近的 Gate 版本显示，在物理列表 /gate/physicals/addPhysicsList empenelope （或其他） /gate/physicals/addProcess Cerenkov 中使用激活 Cherenkov 不足以将 Cerenkov 过程添加到 Volume 中，**需要** 在感兴趣的 volume 中为感兴趣的粒子类型定义适当的物理切割/gate/physicals/Electron/SetCutInRegion Volume 0.1 mm 以产生切伦科夫光子。

<a id="吸收"></a>
### 吸收

这个过程杀死了粒子。它需要用户用吸收长度*ABSLENGTH*（光子在被介质吸收之前行进的平均距离）填充Material.xml属性：

    /gate/physics/addProcess OpticalAbsorption

<a id="米氏-瑞利散射"></a>
### 米氏/瑞利散射

米氏散射是球形粒子散射光学光子的麦克斯韦方程组的解析解。仅当散射物体的半径为波length.The量级时，它才有意义。米氏散射的解析表达式非常复杂。一种常见的近似值（后跟 Geant4）称为 **Henyey-Greenstein** (HG)。对于小尺寸参数（散射颗粒直径）范围，米氏理论简化为瑞利近似：

    /gate/physics/addProcess OpticalRayleigh
    /gate/physics/addProcess OpticalMie

对于瑞利或米氏散射，我们要求最终动量、初始偏振和最终偏振位于同一平面。米氏/瑞利过程要求用户用米氏/瑞利散射长度数据填充材料属性：**MIEHG/RAYLEIGH**，这是光子在介质中被米氏/瑞利散射之前行进的平均距离。在米氏散射的情况下，用户还需要提供HG近似的参数：**MIEHG_FORWARD**（前向各向异性）、**MIEHG_BACKWARD**（后向各向异性）和**MIEHG_FORWARD_RATIO**（前向和后向角度之间的比率）。 Geant4代码允许分别处理前向和后向角度。如果您的材料特性仅提供一个**各向异性**（= 散射角的平均余弦）数字，则下面是 Materials.xml 文件（部分）的示例：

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

<a id="荧光"></a>
### 荧光

荧光是一个 3 步过程：荧光团在吸收外部source（激光、灯）提供的光学光子后处于激发态。激发态的寿命约为 1-10ns，在此期间荧光团与其环境相互作用并最终处于松弛激发态。最后一步是发射能量/波长小于（大于）激发光学光子的荧光光子。

![Figure 1: OpticalFluorescence](../figures/OpticalFluorescence.gif)

*光学荧光*

Geant4 模拟高能物理实验中使用的 **W** ave **L** ength **S** 移位 (WLS) 纤维。例如，CMS强子EndCap量热计由嵌入WLS纤维的闪烁体瓦片制成。这些纤维收集/吸收瓷砖中产生的蓝光并重新发射绿光，以便尽可能多的光到达PMTs。 Gate 中的一个新类已被实现为继承自 G4OpWLS 类的物理构建器类。以下命令行启用光学光子荧光：

    /gate/physics/addProcess OpticalWLS

门用户需要提供四个参数/属性来定义荧光材料：**RINDEX**、**WLSABSLENGTH**、**WLSCOMPONENT** 和 **WLSTIMECONSTANT**。 **WLSABSLENGTH** 定义荧光吸收长度，即光子被荧光团吸收之前行进的平均距离。该距离可能非常小，但可能不会设置为 0，否则光子在进入荧光volume后将立即被吸收，并且荧光光子将仅从表面出现。 **WLSCOMPONENT** 通过给出不同光子能量之间的相对强度来描述荧光volume的发射光谱。通常这些数字取自测量结果（i.e.发射光谱）。 **WLSTIMECONSTANT** 定义了吸收和重新发射之间的时间延迟。

**Simulation 荧光素** [参见](http://en.wikipedia.org/wiki/Fluorescein)：

    We define the refractive index of the fluorophore’s environment (water or alcohol):
    <material name="Fluorescein">
    <propertiestable>
    <propertyvector name="RINDEX" energyunit="eV">
    <ve energy="1.0" value="1.4"/>
    <ve energy="4.13" value="1.4"/>
    </propertyvector> 

WLS过程具有吸收光谱和发射光谱。如果这些重叠，则WLS光子可能会被吸收并再次发射。如果您不希望这样，则需要避免这种重叠。 WLS过程不区分“原始”光子和WLS光子：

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

<a id="边界过程"></a>
### 边界过程

当光子到达介质边界时，其行为取决于在该边界处连接的两种材料的性质：

    /gate/physics/addProcess OpticalBoundary

在两种介电材料的情况下，光子可以经历全内反射、折射或反射，具体取决于光子的波长、入射角和边界两侧的折射率。在电介质和金属之间的界面的情况下，光子可以被金属吸收或反射回电介质中。当模拟完美光滑的表面时，用户不必提供G4Surface。唯一相关的属性是界面两侧两种材料的折射率 (RINDEX)。 Geant4 将根据斯涅尔定律计算折射和反射的概率。

<a id="定义表面"></a>
## 定义表面

![Figure 2: Surface-definition](../figures/Surface-definition.png)

*表面定义*

光子穿过两个 volumes **Volume 1 ** 和 **Volume 2 ** 之间的表面。要创建名称为 **Surface-From-Volume1-To-Volume2** 的光学表面，应使用以下命令：

    /gate/**Volume2**/surfaces/name   Surface-From-Volume1-To-Volume2
    /gate/**Volume2**/surfaces/insert **Volume1**

**Volume1** 和 **Volume2** 之间的表面与 Volume2 和 Volume1 之间的表面NOT相同；表面定义是有方向的。当两个方向上都有光传输时，应创建两个表面。加载存储在Surfaces.xml文件中的表面属性。 Surface_name 可以是 Surfaces.xml 文件中定义的任何表面：

    /gate/Volume2/surfaces/Surface-From-Volume1-To-Volume2/SetSurface Surface_name

在 Gate 中，有两个在边界处使用的simulation模型可用。最近实施的LUTDavis模型（GATEV8.0）和传统的UNIFIED模型（参见：source/geometry/src/GateSurface.cc）。

<a id="lut戴维斯模型"></a>
### LUT戴维斯模型

**请注意：** Geant4 中的必要修改要到 2017 年夏季才会实施。用户可以手动修改Geant4 代码。在此查找详细说明：`enabling_lut_davis_model-label`

GATE V8.0 中提供了一种光传输模型，称为 LUT Davis 模型 \[Roncali& Cherry(2013)\]。该模型基于测量的表面数据，并允许用户从可用表面光洁度列表中进行选择。提供了粗糙和抛光表面，可以在没有反射器的情况下使用，或者与镜面反射器（e.g.ESR）或朗伯反射器（e.g.Teflon）结合使用。镜面反射器可以通过空气或光学油脂耦合到晶体。特氟龙胶带缠绕在水晶周围 4 层。

|  | BARE | TEFLON | ESRAIR | ESRGREASE |
|----|----|----|----|----|
| POLISHED | Polished_LUT | PolishedTeflon_LUT | PolishedESR_LUT | PolishedESRGrease_LUT |
| ROUGH | Rough_LUT | RoughTeflon_LUT | RoughESR_LUT | RoughESRGrease_LUT |

可用LUTs的表面名称。

用户可以使用自定义测量的表面数据来扩展饰面列表。在GATEV8.0中，这可以通过联系LUTDavis模型的开发者来实现。在未来的版本中，将以图形用户界面的形式提供计算LUTs的工具。在LUT数据库中，提供了从测量中获得的典型粗糙度参数来表征建模表面的类型：

- **ROUGH** Ra=0.48 µm，σ=0.57 µm，Rpv=3.12 µm
- **POLISHED** Ra=20.8 nm，σ=26.2 nm，Rpv=34.7 nm

Ra = 平均粗糙度； σ = 均方根粗糙度，Rpv = 峰谷比。

所需的表面处理应在Surfaces.xml中定义（文件在<https://github.com/OpenGATE/GateContrib/tree/master/imaging/LUTDavisModel>中提供）：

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

运行simulation会在终端中产生输出，确认LUT数据已正确读取。用户应检查终端中是否存在这些线路。例如：

    ===== XML PATH ====: ./Surfaces.xml 
    ===== XML PATH ====: ...
    LUT DAVIS - data file: .../Rough_LUT.dat read in! 
    Reflectivity LUT DAVIS - data file: .../Rough_LUTR.dat read in! 
    ===== XML PATH ====: ./Surfaces.xml
    ===== XML PATH ====: ...
    LUT DAVIS - data file: .../Detector_LUT.dat read in! 
    Reflectivity LUT DAVIS - data file: .../Detector_LUTR.dat read in!

**光学光子的检测**

一旦simulation完成，光学光子数据可以在ROOT输出的命中树中找到。命中树由在定义为敏感探测器 (SD) 的几何结构中结束其路径的事件组成。因此，当设置为SD时，光子可以在晶体材料中被检测到或吸收。用户可以使用PDGEncoding（0代表光学光子）来识别光学光子与其他粒子。

**例子**

该示例 (<https://github.com/OpenGATE/GateContrib/tree/master/imaging/LUTDavisModel>) 包括与 3 mm x 3 mm 探测器区域耦合的 3 mm x 3 mm x 20 mm 闪烁晶体。 source 位于晶体侧面，以 10 毫米深度照射晶体。设置表面为RoughTeflon_LUT，与Detector_LUT组合作为光电检测器表面。

![Figure 3: Example_LUTDavisModel](../figures/Example_LUTDavisModel.png)

*LUT戴维斯模型*

**背景**

晶体形貌通过原子力显微镜 (AFM) 获得。根据AFM数据，通过计算确定反射概率 (1) 和反射方向 (2)，入射角范围为 0° 到 90°。每个LUT都是针对给定的表面和反射器配置计算的。 LUT中的反射概率结合了两种情况：从晶体表面直接反射的光子和传输到反射器表面然后重新进入晶体的光子。反射过程的关键操作如下： 计算入射光子（旧动量）与表面法线之间的角度。反射概率是从第一个LUT中提取的。伯努利测试确定光子是反射还是透射。在反射的情况下，从反射方向LUT绘制两个角度。

![Figure 4: FlowChartLUTModel](../figures/FlowChartLUTModel.png)

*FlowChartLUT型号*

旧动力到新动力。旧动量是描述入射光子的单位矢量。反射/透射光子是由两个角度 φ、𝛳 描述的新动量。

<a id="unified型号"></a>
### UNIFIED型号

UNIFIED模型允许用户**控制表面的辐射强度**：**镜面波瓣**、**镜面尖峰**、**反向散射尖峰**（在非常粗糙的表面上增强）和**反射率**（朗伯分布或漫反射分布）。四个常数的总和被限制为统一。在该模型中，微面法向量遵循由 **sigmaalpha** ($`\sigma_{\alpha}`$) 定义的高斯分布，以度为单位。该参数定义围绕平均表面法线的微面高斯分布的标准偏差。在完美抛光表面的情况下，G4BoundaryProcess 使用的法线是表面的法线。

![Figure 5: ReflectionTypes-and-Microfacets](../figures/ReflectionTypes-and-Microfacets.png)

*反射类型和微面*

要加载存储在 Surface.xml 文件中 **rough_teflon_wrapped** 下的表面属性：

    /gate/**Volume2**/surfaces/Surface-From-Volume1-To-Volume2/SetSurface rough_teflon_wrapped

表面定义的示例如下：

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

属性*type*可以是*dielectric_dielectric*或*dielectric_metal*，以模拟两个电介质之间或电介质和金属之间的表面。属性 *sigma-alpha* 对表面粗糙度进行建模，将在下一节中讨论。属性*finish*可以具有以下值之一：*ground*、*polish*、*ground-back-painted*、*polish-back-painted*、*ground-front-painted*和*polish-front-painted*。因此，可以使用**朗伯反射**反射光学光子的涂层覆盖内部或外部表面。如果表面的光洁度是“抛光”的，则使用表面法线来计算反射概率。如果表面的光洁度经过“研磨”，则表面将被建模为由小**微面**组成。当光学光子到达表面时，会为光学光子撞击的微面绘制一个随机角度 $`\alpha`$。使用光学光子相对于该微面的入射角和两种介质的折射率，可以计算反射概率。

如果光学光子被反射，可能有四种反射。前三个的概率由以下三个属性向量给出：

- **SPECULARSPIKECONSTANT** 给出关于平均表面法线的镜面反射的概率
- **SPECULARLOBECONSTANT** 给出关于微面的表面法线的镜面反射的概率
- **BACKSCATTERCONSTANT** 给出沿光学光子来源方向反射的概率

**LAMBERTIAN（漫反射）** 当其他三种类型的反射均未发生时，就会发生反射。因此，朗伯反射的概率由一减去其他三个常数之和得出。

![Figure 6: Reflections_Specular_Diffuse_Spread](../figures/Reflections_Specular_Diffuse_Spread.gif)

*反射镜面漫反射扩散*

当光子折射时，折射角是根据表面法线（*抛光*的平均表面和*粗糙*的微面）和两种介质的折射率计算的。

当光学光子到达绘画层时，反射概率由属性向量 **REFLECTIVITY** 给出。如果涂料位于表面内部，则忽略介质的折射率，并且当光子被反射时，它会发生朗伯反射。

当油漆位于表面外侧时，首先使用上一节中描述的方法计算光子是否在两种介质之间的界面上反射。然而，在这种情况下，使用由表面的属性向量 *RINDEX* 给出的折射率。当光子被折射时，它会使用朗伯反射以 *REFLECTIVITY* 的概率进行反射。然后它必须再次穿过两种介质之间的边界。为此，一次又一次地使用上一节中描述的方法，直到光子最终反射回第一介质或被油漆吸收。

**dielectric_dielectric** 表面可能具有波长相关属性 **TRANSMITTANCE**。如果为曲面指定此值，则会覆盖斯涅尔定律的概率。这允许simulation抗反射涂层。

**光学光子的检测**

可以使用**电介质-金属**边界来检测光学光子。在这种情况下，反射概率应由REFLECTIVITY属性向量给出。当光学光子被反射时，UNIFIED模型用于确定反射角。当它被吸收时，就可以检测到它。属性向量EFFICIENCY给出了在给定能量的情况下检测光子的概率，因此可以被认为给出了内部量子效率。请注意，量子效率的许多测量给出了外部量子效率，其中包括反射：外部量子效率 = 效率\*(1-反射率)。

光学光子检测产生的命中是在光学光子到达表面的volume处产生的。因此，volume应该是一个灵敏的探测器。

<a id="数字化仪"></a>
## 数字化仪

灵敏检测器中生成的命中首先通过*分析*进行处理。不幸的是，当存在大量点击时，“分析”非常慢，就像存在光传输时的情况一样。因此，创建了一种更快的替代方案，因此称为“快速分析”：

    /gate/output/analysis/disable

    /gate/output/fastanalysis/enable

打开两者对结果没有影响，但只会影响simulation的速度。使用分析例程之一处理命中后，应根据命中创建单曲。这通常是使用 **opticalladder** 来完成的，它将光学光子生成的所有命中相加。通过这种方式，可以创建包含光学光子生成的单粒子的数字转换器链：

    /gate/digitizer/Singles/insert opticaladder
    /gate/digitizer/Singles/insert readout
    /gate/digitizer/Singles/readout/setDepth your_detector_readout_level

可以使用 **threshold** 或​​ **uphold** 等数字化仪模块（请参阅`thresholder_upholder-label`）。例如，当您进行荧光体验时，这一点至关重要。如果您只想检测荧光光子，则需要应用能量削减（支持）以丢弃高能光子（非荧光光子比荧光光子具有更高的能量）：

    /gate/digitizer/Singles/insert upholder
    /gate/digitizer/Singles/upholder/setUphold 2.0 eV
    /gate/digitizer/Singles/insert thresholder
    /gate/digitizer/Singles/thresholder/setThreshold 1.0 eV

与该数字化仪关联的**投影**（参见`binary_output_of_projection_set-label`）仅记录与定义的能量窗口相对应的光子。因此，投影图像是荧光图像。

<a id="光学成像simulation输出"></a>
## 光学成像Simulation输出

<a id="根输出-2"></a>
### 根输出

当使用光学光子时，会创建一个额外的ROOT树：OpticalData。您可以使用以下命令决定是否填充此树：

    /gate/output/root/setRootOpticalFlag 0 or 1

OpticalData 树是使用以下信息生成的：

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

<a id="新的统一树输出-root-numpy-等-2"></a>
### 新的统一树输出（ROOT、numpy 等）

人们可以使用新系统保存前一节中的光学数据（参见`new_unified_tree_output_general_set-label`），如下所示：

    /gate/output/tree/enable
    /gate/output/tree/addFileName p.npy
    /gate/output/tree/optical/enable

并且也可以禁用要保存的变量，例如：

    /gate/output/tree/optical/branches/CrystalLastHitEnergy/disable

<a id="投影集的二进制输出"></a>
### 投影集的二进制输出

为了使用GATE中的光学系统创建投影集（参见`interfile_output_of_projection_set-label`），必须将以下行添加到宏中：

    /gate/output/projection/enable
    /gate/output/projection/setFileName        your_name
    /gate/output/projection/projectionPlane    XY
    /gate/output/projection/pixelSizeX          0.105 cm
    /gate/output/projection/pixelSizeY          0.105 cm
    /gate/output/projection/pixelNumberX        100
    /gate/output/projection/pixelNumberY        100

投影集的结果保存在二进制文件（.bin）中。还提供了包含以下信息的头文件 (.hdr)：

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

<a id="光学成像示例simulation"></a>
## 光学成像示例Simulation

在GateContrib存储库中，您将找到生物发光/荧光实验的简单示例。所有宏都位于*成像/光学*下。此外，还可以使用ROOT宏\[*DrawBranches.C*\]并将OpticalData树的所有分支绘制到postscript文件中。

![Figure 7: OpticalImaging-experiments](../figures/OpticalImaging-experiments.png)

*光学成像实验*

光学成像系统由像素阵列、电子板和限制光学系统可接受光线的角度范围的孔径角组成。该模型由一盒水和两层水、皮下组织或表皮组成。在生物发光实验中，肿瘤被描述为光学光子的体素化source，并位于体模的内层下方。在荧光实验中，我们将罗丹明 B 荧光团分配给体素化肿瘤的每个体素，并将其放置在体模的内层下方。荧光团由两束外部光束sources激发，向肿瘤发射光学光子。

这两个实验可通过以下宏在*成像/光学*中使用：bioluminescence.mac和fluorescence.mac。体素化source或体模可在*成像/光学/体素化-source-体模*中使用，并带有衰减文件和光通量文件。这些宏将生成启用了OpticalData树的根输出文件和对应于XY平面（i.e检测平面）上的GATEProjectionSet的二进制文件。使用根宏MakeBioluminescencePlots.C和MakeFluorescencePlots.C，您可以读取根输出文件并绘制光学系统检测到的生物发光/荧光。在荧光实验中，绘制两个图：所有检测到的光（任何波长）和荧光（波长截止）。可以使用 Anatomist 或 Imagej 直接查看投影二进制文件（.bin 和 .hdr）。在荧光实验中，通过数字化仪应用支撑物（支撑切割），以便二进制图像显示荧光。

Materials.xml 文件更新了特定波长下的多种组织特性（来自文献）：脑、肾、表皮和皮下组织，还更新了荧光素和罗丹明 B 的发射光谱。

<a id="参考书目"></a>
## 参考书目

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

<div id="compton_camera_imaging_simulations-标签">

康普顿相机成像模拟：CCMod (MOVED TO GENERAL DIGITIZER SINCE GATE 9.3) =========================================

</div>

<div class="contents" 深度="15" local="">

目录

</div>

<a id="介绍-6"></a>
# 介绍

康普顿相机成像系统被设计为actor（参见`tools_to_interact_with_the_simulation_actors-label`），用于收集系统不同层中的*Hits*信息。必须使用以下命令将 actor 添加并附加到包含整个系统的 volume：

    /gate/actor/addActor  ComptonCameraActor      [Actor Name]
    /gate/actor/[Actor Name]/attachTo             [Vol Name]            

康普顿相机的各层充当*敏感探测器*，存储*命中*（相当于在PET/SPECT系统中附加到crystalSD的volumes）。因此，`digitizer_and_readout_parameters-label`中描述的数字化仪模块可以应用于*Hits*和*Singles*。

CCMod的详细描述可以在文章<span class="title-ref">CCMod: a GATE module for Compton Camera imaging simulation \<https://doi.org/10.1088/1361-6560/ab6529\></span>中找到

<a id="定义系统-2"></a>
# 定义系统

康普顿相机系统通常由两种类型的探测器组成：散射体和吸收体。这些术语作为 actor 中的关键词。与吸收体和散射体*灵敏探测器*相关的volumes的行为相当于PET/SPECT系统中的crystalSD行为。敏感探测器通过以下命令指定：

    /gate/actor/[Actor Name]/absorberSDVolume      [absorber Name]
    /gate/actor/[Actor Name]/scattererSDVolume     [scatterer Name]

对于吸收体，可以预见单个volume，而可以模拟多个散射体层。预计至少有一个 volume 用于吸收体，一个 volume 用于散射体。还必须使用以下命令指定散射体层的总数：

    /gate/actor/[Actor Name]/numberOfTotScatterers [Num of scatterers]

当考虑多个散射层时，如果它们不是使用中继器（副本）创建的，则用户必须按照特定准则命名它们。一旦设置了其中一个volumes的名称，其余的必须共享相同的名称，后跟一个数字来识别它们。这些数字从 1 开始按递增顺序分配。例如，如果我们有三个散射体层，并且希望将它们命名为 scatterer，则这些 volumes 的名称必须为 scatterer、scatterer1 和 scatterer2。

几何形状没有限制。

对于DIGITIZER，请检查页面：`_digitizer_and_readout_parameters-label`。

<a id="分拣机"></a>
# 分拣机

GATE 中为PET 系统开发的分拣机已针对CCMod 进行了改造，请参阅`coincidence_sorter-label`。使用相同的命令：

    /gate/digitizer/Coincidences/setWindow [time value]

还包括一个附加选项，仅允许吸收层中的“单个”打开其自己的时间窗口，即。 e.吸收器重合触发器。默认情况下，此选项处于禁用状态。为了启用它，必须使用以下命令：

    /gate/digitizer/Coincidences/setTriggerOnlyByAbsorber 1

康普顿相机有不同的重合接受策略：*keepIfMultipleVolumeIDsInvolved*、*keepIfMultipleVolumeNamesInvolved*、*keepAll*。可以使用以下命令行选择它们：

    /gate/digitizer/Coincidences/setAcceptancePolicy4CC keepAll

*KeepAll* 政策接受所有巧合，不施加任何限制。

*KeepIfMultipleVolumeIDsInvolved*策略接受不同volumeID中至少有两个*单曲*的*巧合*。

*KeepIfMultipleVolumeNamesInvolved* 是默认的“巧合”接受策略。如果*巧合*内至少有两个*单个*以不同的SDvolume名称记录，则接受*巧合*。由中继器创建的Volumes具有相同的volume名称，但不同的VolumeID。

<a id="重合处理"></a>
# 重合处理

`coincidence_processing-label`中描述的用于处理PET系统中的重合（例如死区时间或内存缓冲区）的模块原则上可以使用相同的命令直接应用于CCMod：

    /gate/digitizer/name sequenceCoincidence  
    /gate/digitizer/insert coincidenceChain
    /gate/digitizer/sequenceCoincidence/addInputName Coincidences

然而，由于它们是为PET系统设计的，其中一些拒绝多个*巧合*（超过两个*单次*）。

CCMod 中包含了重合序列重建 (CSR) 模块。它是一个*巧合*处理器，它修改*巧合*内*单个*的顺序以生成*序列巧合*：

    /gate/digitizer/sequenceCoincidence/insert [name]

已经实施了不同的策略来在“重合”内对“单个”进行排序：随机地，通过增加单个时间戳值（理想）、到source的轴向距离（第一个散射体然后是吸收体）或沉积能量。可以使用以下命令选择这些策略：

    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy randomly
    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy singlesTime
    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy axialDist2Source
    /gate/digitizer/sequenceCoincidence/[name]/setSequencePolicy lowestEnergyFirst

此外，还包括基于 Megalib 的所谓 revan 分析器（Zoglauer 等人，2008 年）的策略，称为经典巧合序列重建 (CCSR)。 ..（由于能量和位置的错误未正确包含在脉冲中，因此从信使中禁用）

> /gate/digitizer/sequenceCoincidence/\[名称\]/setSequencePolicy revanC_CSR

<a id="数据输出-2"></a>
# 数据输出

使用以下命令保存输出数据：

    /gate/actor/[Actor Name]/save   [FileName]

数据可以保存为 .npy、.root 或 .txt 格式。该格式取自所选FileName中包含的扩展名。可以存储 *Hits*、*Singles*、*Coincidences* 和 Coincidence 链的信息：

    /gate/actor/[Actor Name]saveHitsTree         [1/0]                  
    /gate/actor/[Actor Name]/saveSinglesTree       [1/0]                 
    /gate/actor/[Actor Name]/saveCoincidencestTree     [1/0]              
    /gate/actor/[Actor Name]/saveCoincidenceChainsTree  [1/0] 

对于每种数据格式（*Hits*、*Singles*、*Coincidences*、已处理的重合名称），都会生成一个包含数据标签的新文件。例如，如果FileName是test.root，那么*单曲*将保存在名为test_singles.root的文件中。

输出文件中的大部分信息可由用户启用或禁用。例如，可以使用以下命令禁用能量沉积的信息：

    /gate/actor/[Actor Name]/enableEnergy 0

可以存储带有电子逃逸信息的附加文件：

    /gate/actor/CC_digi_BB/saveEventInfoTree            [1/0]

如果启用此选项并且所选的常规FileName例如为*test.root*，则会生成新文件*test_eventGlobalInfo.root*。对于穿过SD、volume的每个电子，存储一个指示电子是否进入或退出volume的标志、SD探测器volume名称、电子能量、事件ID和运行ID。

<a id="可选的附加source信息"></a>
## 可选的附加source信息

*热门歌曲*和*单曲*包含有关source、i.e的信息。能量和粒子类型（PDGEncoding）。当使用离子source时，与衰变中发射的粒子之一相关的信息而不是离子的信息可能是令人感兴趣的。 actor 中包含一个额外选项，允许指定将被视为 *source* 的粒子的 ParentID。默认情况下，此选项处于禁用状态。可以使用以下命令启用它：

    /gate/actor/[Actor Name]/specifysourceParentID 0/1

启用该选项（设置为 1）时，文本文件中必须包含一列整数，这些整数对应于将被视为原色的粒子的 ParentID：

    /gate/actor/[Actor Name]/parentIDFileName  [text file name]

例如，在 22Na source 的情况下，我们对 1274 keV 发射的伽马射线和湮灭光子感兴趣，这些光子可以分别使用 ParentID 值 2 和 4 进行识别（至少使用livermore 或 em opt4 物理列表）。

<a id="离线处理"></a>
# 离线处理

请注意，只有 .root 扩展名输出文件可以脱机处理。以下可执行文件：

- GateDigit_hits_digitizer
- GateDigit_singles_sorter
- GateDigit_coincidence_processor

分别进行离线数字化、离线排序和离线序列重合重建。为了在GATE编译期间使用这些可执行文件，GATE_COMPILE_GATEDIGIT必须设置为ON。

<!-- Source: third_party_reconstruction_software.rst -->

<a id="第三方重建软件"></a>
# 第三方重建软件

多个第三方软件可用于根据GATE模拟的输出重建图像。这是一个列表（没有任何特定顺序）。

- STIR
- 蓖麻
- OMEGA
- RTK

<!-- Source: radiotherapy_and_dosimetry_applications.rst -->

<a id="放射治疗和剂量测定应用"></a>
# 放射治疗和剂量测定应用

[练习](https://davidsarrut.pages.in2p3.fr/gate-exercices-site/) 和 [示例](https://github.com/OpenGATE/GateContrib/tree/master/dosimetry) 列表

<!-- Source: general_concept_radiotherapy.rst -->

<a id="放射治疗一般概念"></a>
# 放射治疗一般概念

<div class="contents" 深度="15" local="">

目录

</div>

<a id="一般概念-2"></a>
## 一般概念

放射治疗和剂量测定参考文件 *GATE V6：GATE simulation 平台的重大增强，可对 CT 和放射治疗*进行建模，可在[此处](http://www.opengatecollaboration.org/sites/default/files/Jan2011.pdf)获取。如果您对轻离子束放射治疗临床环境中的门模拟感兴趣，那么您可能需要看看 [GateRTion](http://www.opengatecollaboration.org/GateRTion)

**放射性核素清单**可在 [NUCLEIDE.ORG](http://www.nucleide.org/DDEP_WG/DDEPdata.htm) 处获取。

Actors 的概念对于放射治疗和剂量测定的simulation 非常重要。 `tools_to_interact_with_the_simulation_actors-label`和`filters-label`是允许与simulation交互的工具。他们可以在simulation期间收集信息，例如能量沉积、给定volume中产生的粒子数量等。他们还可以修改simulation的行为。 actors 有不同类型，它们收集不同类型的信息，但是某些命令和行为对于所有 actors 都是通用的。要使用选择标准，可以添加filters。

<a id="在治疗simulation中插入ct图像"></a>
## 在治疗simulation中插入CT图像

对于真实的放射治疗simulation，人们希望使用患者CT图像作为体素化模型。为此，必须遵循以下步骤。

<a id="步骤1-将dicom图像转换为analyze图像文件格式"></a>
### 步骤1：将Dicom图像转换为Analyze图像文件格式

[vv，4D Slicer](https://www.creatis.insa-lyon.fr/rio/vv) 软件可用于此目的。它打开DICOM图像并将其保存为标题和原始数据。它还可以对图像重新采样。

<a id="步骤2-定义hu到材料转换"></a>
### 步骤2：定义HU到材料转换

以下宏可用于生成亨斯菲尔德单位 (HU) 到材质的转换：

    /gate/HounsfieldMaterialGenerator/SetMaterialTable                       MaterialsTable.txt
    /gate/HounsfieldMaterialGenerator/SetDensityTable                        DensitiesTable.txt
    /gate/HounsfieldMaterialGenerator/SetDensityTolerance                    0.1 g/cm3
    /gate/HounsfieldMaterialGenerator/SetOutputMaterialDatabaseFilename   myimage-HUmaterials.db
    /gate/HounsfieldMaterialGenerator/SetOutputHUMaterialFilename            myimage-HUmat.txt
    /gate/HounsfieldMaterialGenerator/Generate

<a id="步骤3-插入图像作为volume"></a>
### 步骤3：插入图像作为volume

例子：

    /gate/world/daughters/name                    patient
    /gate/world/daughters/insert                  ImageNestedParametrisedVolume
    /gate/patient/geometry/SetImage               myimage.hdr
    /gate/geometry/setMaterialDatabase            myimage-HUmaterials.db
    /gate/patient/geometry/SetHUToMaterialFile    myimage-HUmat.txt
    /gate/patient/placement/setTranslation        0 0 0 mm

<a id="剂量分布-剂量测定"></a>
## 剂量分布（剂量测定）

GATE 允许模拟放射治疗（光子治疗）和强子治疗（强子治疗：质子、碳...）期间体模中的剂量分布。它还允许执行其他辐射模拟，例如近距离放射治疗、X 射线成像过程中沉积的剂量...`RadiotherapyWithGATE` 显示了在体模上进行放射治疗后获得的剂量分布图的示例。

![Figure 1: RadiotherapyWithGATE](../figures/RadiotherapyWithGATE.png)

*对体模进行放射治疗后的剂量分布。*

`dose_measurement_doseactor-label` 是用于将**沉积剂量存储在 3D 矩阵**中的工具，可以指定其大小和分辨率。它还可用于一维和二维剂量图。它可以存储*剂量*、*edep* 或*命中次数*并计算相关的统计不确定性。 **DoseActor** 附加到 volume，可以进行体素化，也可以不进行体素化。

<!-- Source: beam_modelling.rst -->

<a id="梁建模"></a>
# 梁建模

<div class="contents" 深度="15" local="">

目录

</div>

<a id="光子束-linac"></a>
## 光子束：LINAC

多层体模中的真实光子束可以使用GATE进行建模。用光子束照射模型，该光子束源自距模型表面一定距离的均匀点source，并使用`kill_track-label`在模型表面准直。例如，点 source 的能谱是使用 VARIAN Clinac 的配置进行建模的。沿中心轴使用 1D `dose_measurement_doseactor-label` 计算深度剂量分布。对于电子、正电子和光子，可以将生产阈值设置为现实世界和幻影中的不同值。

![Figure 1: LINAC](../figures/LINAC.png)

*LINAC*

<a id="强子治疗应用"></a>
## 强子治疗应用

作为强子治疗应用的一个例子，我们模拟了对患者CT图像内的人造球形目标的**C12**扫描**笔形束**照射。治疗计划包括不同的笔形束。 `DoseDepositedCarbonIonBeamInCT`说明了使用GATE测量的剂量沉积。

![Figure 2: DoseDepositedCarbonIonBeamInCT](../figures/DoseDepositedCarbonIonBeamInCT.png)

*碳离子束沉积在 CT 胸部图像内的剂量。色标是暖金属色标，高值（白色）对应于高剂量沉积，低值（蓝色）对应于低剂量沉积。*

<a id="光束内pet建模"></a>
## 光束内PET建模

GATE能够联合模拟放射治疗和发射断层扫描，以便使用PET成像监测C12治疗的沉积剂量，如`PETmonitoringOfDose`所示。它对碳束、核碎片、β+发射器、背靠背光子和剂量监测进行建模！

![Figure 3: PETmonitoringOfDose](../figures/PETmonitoringOfDose.png)

*使用 PET 成像监测 C12 治疗的沉积剂量。*

使用 4D CT 患者扫描来定义数字模型。三**射束治疗**计划通过总共产生 3 个 10e9 C12 离子束进行建模。每个光束由 195 个独立光点组成，具有 175 至 230 MeV/u 之间的 42 种不同入射能量。所有**强子和电磁过程**都包含在simulation中。考虑了正电子射程和湮灭光子对的共线性。 **西门子HR+PET系统**模型用于模拟照射后立即开始的 20 分钟静态采集。 PET数据被归一化，使用源自CT的衰减图校正衰减，并使用3D反投影重建。 simulation 在 1000 个 Intel Nehalem 2.93 GHz CPUs 集群上在不到 24 小时内完成。 `DoseDistributionCarbonAndOxygen` 显示重建的PET 图像。它表明 C11 活性分布包含有关展开布拉格峰 (SOBP) 位置的大部分信息，而 O15 活性可能与获取有关正常组织剂量的信息相关。

![Figure 4: DoseDistributionCarbonAndOxygen](../figures/DoseDistributionCarbonAndOxygen.png)

*(a) CT 胸部图像内 C12 照射模拟的剂量分布。 (b) 生成的 C11 同位素分布的模拟PET图像。 (c) O15 同位素分布的模拟PET图像。*

<!-- Source: thermal_therapy_application.rst -->

<a id="热疗应用"></a>
# 热疗应用

<!-- Source: nanoparticle_mediated_hyperthermia.rst -->

<a id="纳米粒子介导的热疗"></a>
# 纳米粒子介导的热疗

<div class="contents" 深度="15" local="">

目录

</div>

<a id="先决条件"></a>
## 先决条件

要使用GATE的纳米粒子介导的热疗功能，您必须安装ITK并使用ccmake在配置过程中将CMake标志GATE_USE_ITK转为ON。请在此处找到详细说明：`installation_guide-label`

<a id="理论"></a>
## 理论

<a id="光学光子沉积能量图"></a>
### 光学光子沉积能量图

照明光（i.e.激光）发射的光学光子将被组织（*OpticalAbsorption过程*）或/和负载一定浓度纳米粒子的组织吸收（*NanoAbsorption过程*）。

在GATE中，光学光子按照使用与光学光子相关的每个物理过程的平均自由程随机采样的步长进行传输。光学光子与*注入纳米颗粒*介质相互作用的平均自由程为$`L_a`$。吸收长度的倒数称为吸收系数 ($`\mu_a`$)，它是介质中纳米颗粒密度（N，以 m-3 为单位）和纳米颗粒吸收横截面积（$`C_{abs}`$，以 m² 为单位）的函数：$`\mu_a = N \times C_{abs}`$。

<a id="pennes生物热模型及解析解"></a>
### Pennes生物热模型及解析解

描述生物灌注组织中热行为的数学模型是 Pennes 生物热模型：

$`\frac{\partial T(x,y,z,t)}{\partial t} = \frac{k}{\rho c} \nabla^2 T(x,y,z,t) + \frac{\rho_b c_b}{\rho c} w_b [T_a(x,y,z,t)-T(x,y,z,t)] + Q(x,y,z,t)`$

其中$`Q`$表示任何外部热量source的能量沉积，例如组织中的代谢热产生，并被视为0。

方程的第一项描述了接触物体之间的能量传递（i.e.传导）；第二项解释了组织中血液灌注的影响。 $`k, \rho`$ 和$`c`$ 是生物组织的热导率、密度和比热。血液的价值由 $`\rho_b`$ 和 $`c_b`$ 给出； $`w_b`$ 是组织血液灌注率，代表每单位时间和每个组织volume通过的液体（i.e.血液）volume。 $`T_a`$ 是主动脉中的血液温度，$`T(x,y,z,t)`$ 是局部组织温度。 Pennes 方程通过傅立叶变换和Volume积定理进行解析求解。 Pennes 生物热方程的解析解为

$`T(x,y,z,t) = [T(x,y,z,0)-T_a] \otimes \frac{1}{(4\pi K_1 t)^{3/2}} e^{{x^2+y^2+z^2}/4K_1t} \times e^{-K_2t} + T_a`$

$`K_1 = \frac{k}{\rho c}`$ 为组织热扩散率。

扩散方程的解相当于将初始条件（3D 能量图）与标准差 $`\sigma = \sqrt{2t K_1}`$ 的高斯函数进行Volume积。血液灌注项显示为指数函数。 GATE 中的热扩散是使用 *Insight 分割和配准工具包* (ITK) 执行的，该工具包是一个开放式source、跨平台系统，为开发人员提供了广泛的图像分析工具套件。

<a id="混合蒙特卡罗和分析simulation-动态过程"></a>
### 混合蒙特卡罗和分析simulation：动态过程

在生物组织的光照射期间，由光学光子沉积能量产生的热量不会在组织中局部积聚；它在光照期间在生物组织中扩散。 GATE 代码中已考虑到这种动态效应。通过将simulation参数*setNumberOfTimeFrames*设置为p，将n秒光照明simulation采样为p个时间帧3D图像。每个 p 个样本图像的扩散持续时间为 \[1, 2, ..., p-1\] x n/p 秒。通过将所有漫射图像添加到最后 n/p 秒的照明图像中，获得说明照明时间结束时组织中的热量分布的最终体素化图像。然后，通过将simulation参数*setDiffusionTime*设置为感兴趣的值，该热能（或热量）图将在生物组织中扩散。在纳米颗粒引起初始温度升高后的某个时间点，组织的温度将由于扩散而回到其初始值。在GATEsimulation的后处理步骤中考虑了该边界条件。

<a id="thermalactor-获得的热扩散-3d-图的图示"></a>
## ThermalActor 获得的热扩散 3D 图的图示

在下面的示例中，由吸收长度 $`L_a`$ 和热扩散率定义的材料制成的立方模型被具有一定光子通量（i.e每秒计数）的光学光子source 的光照亮。 source方向设置为垂直并朝向模型表面定位。

![Figure 1: ValidationGateMatlab-benchmark-wiki](../figures/ValidationGateMatlab-benchmark-wiki.png)

*ThermalActor*

*ThermalActor* 提供了在照明过程中扩散的沉积光学光子能量的 3D 图。 actor 输出以下图像：

- FinalAbsorptionMap.img/hdr \<= 光照结束时的图像（光照期间光子能量扩散）
- FinalHeatDiffusionMap.img/hdr \<= 光照结束后一定扩散时间后的图像

<a id="命令行-3"></a>
## 命令行

例子：

    /gate/actor/addActor ThermalActor                 MyActor
    /gate/actor/MyActor/save                          3DMap.hdr
    /gate/actor/MyActor/attachTo                      phantom
    /gate/actor/MyActor/stepHitType                   random
    /gate/actor/MyActor/setPosition                   0. 0. 0. cm
    /gate/actor/MyActor/setVoxelSize                  0.5 0.5 0.5 mm

    Tissue thermal property : 
    /gate/actor/MyActor/setThermalDiffusivity         0.32 mm<sup>2</sup>/s

对于血液和组织来说，密度和热容量应该采用相同的单位。在以下示例中，密度单位为 kg/mm3，热容量单位为 mJ kg-1 C-1：

    /gate/actor/MyActor/setBloodDensity               1.06E-6
    /gate/actor/MyActor/setBloodHeatCapacity          3.6E6
    /gate/actor/MyActor/setTissueDensity              1.04E-6
    /gate/actor/MyActor/setTissueHeatCapacity         3.65E6
    /gate/actor/MyActor/setBloodPerfusionRate         0.004

    /gate/actor/MyActor/setDiffusionTime              5 s
    /gate/actor/MyActor/setNumberOfTimeFrames         5

<!-- Source: parallel_computing.rst -->

<a id="并行计算"></a>
# 并行计算

<!-- Source: how_to_use_gate_on_a_cluster.rst -->

<a id="如何在集群上使用-gate"></a>
# 如何在集群上使用 Gate

<div class="contents" 深度="15" local="">

目录

</div>

为了减少GATE实验的总体计算时间，开发了一个用于在计算机集群中运行模拟的并行计算平台，该平台显着缩短了设置时间并提供快速的数据输出处理。要在集群模式下使用 Gate，您需要 3 个组件：

- 作业分配器 (gjs)
- 文件合并(gjm)
- Gate 的集群感知版本

<a id="安装作业分配器-gjs"></a>
## 安装作业分配器 (gjs)

作业分割器可以安装在与 Gate 相同的目录中。用于编译 Gate 的环境文件中已经添加了两个环境变量（但您可以自定义它们）：

    export GC_DOT_GATE_DIR=/somedir/
    export GC_GATE_EXE_DIR=/somedir/bin/Linux-g++/

第一个变量指示名为 .Gate 的隐藏目录的位置。该目录将包含simulation每个部分的分割宏。即使多次分割同一个宏，也会为每个实例创建一个新目录（带有增量编号）。一般情况下，无需深究。如果出现错误，它可以用于再次运行simulation的特定部分（参见`what_about_errors-label`）。

第二个环境变量指示作业拆分器可执行文件的位置。由于 Gate 环境文件将用于编译作业分割器source代码，因此可执行文件可能位于与 Gate 可执行文件相同的目录中。

要安装，请加载 Gate/Geant4 环境变量，转到作业分割器目录（bash 示例）：

    source env_gate.sh
    cd jobsplitter
    make

默认情况下，可执行文件将在 jobsplitter 目录中创建。如果正确定义了GATEHOME变量，可执行文件也将被复制到与 Gate 可执行文件相同的目录中（动态库也相同）。

<a id="安装文件合并-gjm"></a>
## 安装文件合并（gjm）

安装也是同样的方法，进入文件合并目录并编译（bash示例）：

    cd filemerger
    make

文件合并可执行文件位于当前目录中（对于 gjs 程序，也将复制到 Gate bin 目录中）。

<a id="准备你的宏"></a>
## 准备你的宏

集群软件应该能够处理所有GATE宏。但是，目前仅支持 ROOT 作为 gjm 程序的输出格式。因此请注意，其他输出格式尚无法与 gjm 程序合并，您必须自己执行此操作（但通常非常简单〜大多数情况下是添加或意味着）。

如果模拟半衰期短于采集时间的同位素，则在宏中指定半衰期可能会很有用，如下所示：

    /gate/cluster/setTimeSplitHalflife 6600. s

这样，每个作业的 CPU 时间将大致相等。

在规划simulation时间时，重要的是要意识到门模拟目前似乎只能从物理CPUs的添加中受益。如果同时运行 8 个进程，则具有 8 个超线程物理 CPU 核心（16 个逻辑 CPUs）的计算机将具有与同时运行 16 个进程相同的计算效率。

<a id="使用作业分配器"></a>
## 使用作业分配器

要查看有关一般用法的信息，您可以运行作业拆分器可执行文件，不带任何选项：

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

目前支持的平台有：openMosix、openPBS、Condor 和 Xgrid。

我们以 openMosix 为例：

    gjs -numberofsplits 5 -clusterplatform openmosix macro.mac  

作业分割器会将simulation宏细分为完全解析的非参数化宏。在本例中，有 5 个这样的宏。它们位于 .Gate 目录中，由GC_DOT_GATE_DIR环境变量指定。

成功完成后会给出所有数据输出选项的列表，以及所有激活的actors的列表。要求用户明确启用每个所需的输出模块并为其提供输出文件名。 actors 也是如此。请记住，默认情况下，没有启用输出模块或actor。

如果输出文件需要别名但未提供，则输出选项列表中将提及该别名。将自动提供标准名称以及适当的编号。

每个子宏的时间是使用由 gjs 计算并由命令 /gate/application/startDAQCluster 使用的虚拟 timeStart 和虚拟 timeStop 进行管理的。所有定义的运行和几何更新都将得到完全尊重。使用 gjs 时唯一不一致的是使用投影输出时：virtualStop 减去 virtualStart 时间必须是 timeSlice 的倍数，否则 GateToProjectionSet 输出将导致错误。

.Gate 目录将有一个名为宏名称的子目录，其中包含以下文件：

    macro1.mac 
    macro2.mac 
    macro3.mac 
    macro4.mac 
    macro5.mac 
    macro.split  

列出了 5 个宏以及 .split 文件，该文件包含有关分割的 simulation 的信息，并将用于合并 simulation 之后的数据（使用 gjm 程序）。调用 jobsplitter 的当前目录现在包含集群提交文件。为了在集群上运行分割simulation，只需使用特定程序执行或调用该文件（取决于所使用的集群平台）。

.Gate目录支持自动编号。如果重复使用同一个宏，则后续目录将使用递增编号进行编号。

<a id="使用文件合并"></a>
## 使用文件合并

必须运行文件合并，并将分割文件作为输入。要查看有关一般用法的信息，只需运行不带任何选项的文件合并可执行文件：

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

要将输出文件合并为单个文件，只需将拆分文件提供给文件合并器即可。输出文件可以用作通常的单个CPU输出文件：

    gjm macro.split

    Combining: ./rootf1.root ./rootf2.root ./rootf3.root ./rootf4.root ./rootf5.root $->$ ./rootf.root 

如果不需要单个输出文件，可以使用选项 **fastMerge**。这样，输出文件中的 eventID 就会在本地得到纠正。 `Rootexample` 显示每个ROOT 文件中新创建的树。

![Figure 1: Rootexample](../figures/Rootexample.jpg)

*添加了集群事件 ID 的 ROOT 文件示例*

然后需要使用ROOT链（包含同一树的文件列表）将输出文件链接在一起以进行分析。单打链可以按如下方式制作（在名为chain.c的文件中）：

    \{ 
    gROOT->Reset(); 
    TChain chain("Singles"); 
    chain.Add("rootf1.root"); 
    chain.Add("rootf2.root"); 
    chain.Add("rootf3.root"); 
    chain.Add("rootf4.root"); 
    chain.Add("rootf5.root"); 
    \} 

一旦所有文件都添加到链中，就可以将该链用作常规 Ttree，并返回正常的ROOT提示：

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

<a id="文件合并的替代方案"></a>
## 文件合并的替代方案

还可以通过在命令行上使用 **hadd** 实用程序来合并根文件：

    hadd result.root file1.root file2.root ... filen.root

<a id="错误怎么办"></a>
## 错误怎么办？

如果在simulation期间出现问题并且ROOT文件已损坏或不完整，则文件合并将检测到这一点。有两种选择。首先，只能重新启动 simulation 中出错的特定部分。这很容易完成，因为ROOT 文件已编号，并且可以编辑提交文件，因此它仅启动该特定部分。或者，可以在 .Gate 目录中找到用于启动 simulation 部分的宏文件，并直接使用该宏文件及其相应的种子文件启动 simulation。

第二个选项是编辑位于 .Gate 目录中的拆分文件。一旦对损坏的根文件的引用被删除，就可以再次合并文件。此时，eventID 将不再有效。

<!-- Source: how_to_use_gate_on_a_gpu.rst -->

<a id="如何在-gpu-上使用-gate"></a>
# 如何在 GPU 上使用 Gate

**！！ GPU 模块已停产！！**

本次实验结束，代码已被删除。您仍然可以在这里找到一些详细信息：<https://github.com/OpenGATE/Gate/pull/322>。部分经验已转移至GGEMS代码：<https://ggems.fr>

<!-- Source: gate_tools.rst -->

<a id="gatetools"></a>
# GateTools

[GateTools](https://github.com/OpenGATE/GateTools) 存储库包含一系列 Python 命令行工具，以方便 Gate 模拟运行和分析。有关信息，请参阅相关的自述文件。

<!-- Source: vgate.rst -->

<a id="vgate-虚拟门"></a>
# vGate（虚拟门）

<div class="contents" 深度="15" local="">

目录

</div>

![Figure 1: vgate_9.0_scshot](../figures/vgate_9.0_scshot.png)

<a id="一般性"></a>
## 一般性

<a id="什么是vgate"></a>
### 什么是vGate？

vGate 代表虚拟门。它是一个运行 [Ubuntu](http://www.ubuntu.com/) 64 位操作系统的完整虚拟机，并使用免费软件 [Virtual Box](http://www.virtualbox.org/) 制作。该虚拟机可以在任何主机（Linux、Windows、MacOS...）上运行，前提是 Virtual Box 程序已安装并可供使用。注意：还要安装VirtualBox扩展包，该扩展包为USB2.0和USB3.0设备提供支持，并允许您在计算机和vGate之间创建共享文件夹。

使用 vGate，您只需几个步骤即可启动您的第一个 GATE simulation！不需要安装任何东西，不需要配置任何东西，也不需要花时间去理解编译和相关的东西。完整的 Linux 环境完全设置为能够通过启动一个简单的命令“Gate”来使用GATE。

本机上安装了以下软件（有关更多详细信息，请参阅此[文件](https://github.com/OpenGATE/Gate/blob/develop/source/docker/vGate.sh)）：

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

<a id="现在如何获得vgate"></a>
### 现在如何获得vGATE？

转至 [OpenGate 协作网站](http://opengatecollaboration.org/)。然后，您将能够在“下载/vGATE”菜单下下载虚拟机​​。下载链接也可以在[此处](http://dl.opengatecollaboration.org/vgate)找到。

请注意，您将下载的文件相当大（大约 15 GB），因此如果多个用户同时下载该文件，您的下载速度将受到限制，您必须要有耐心。

使用具有恢复功能的下载管理器（如 wget）。

<a id="现在如何使用vgate"></a>
### 现在如何使用vGATE？

由于 vGate 机器是使用 Virtual Box 软件构建的，因此您必须首先在主机上安装该软件。由于用于构建 vGate 的 Virtual Box 版本是 6.0.18 版本，因此您必须至少安装此版本才能运行虚拟机。

安装 Virtual Box 后，请按照以下步骤让虚拟机正常运行：

- 启动 Virtual Box，然后在“文件”菜单中选择“导入设备”。设备导入向导将显示在新窗口中。
- 单击黄色小文件夹图标“选择”，浏览到包含要导入的虚拟机的 *.ovf 或 *.ova 文件的位置，然后单击“打开”。将显示“设备导入设置”步骤。
- 单击“导入”。设备导入向导关闭，片刻之后，导入的虚拟机将列在 Oracle VM VirtualBox 管理器中。
- 导入后，选择导入的虚拟机，然后在工具栏中单击“设置”按钮。检查虚拟机设置以确保虚拟机具有运行所需的硬件。您可以调整要赋予 VM 的 CPUs 和 RAM 的数量。
- 查看设置后，选择导入的虚拟机，然后在工具栏中单击“开始”按钮。

就是这样！

登录凭据为（qwerty 键盘）：

- 用户： vgate
- 密码：虚拟
- （“门”是 sudo）

<a id="如何在-vgate-中找到并启动-gate"></a>
### 如何在 vGate 中找到并启动 GATE？

虚拟机中的所有内容均已配置完毕，可以毫无困难地启动 GATE。如果你想知道机器是如何配置的，你可以找到虚拟机内部的所有信息。

启动虚拟机后，您可以启动网络浏览器 Firefox。 Firefox 直接显示虚拟机内的文档页面（在HTML中）。所以请参考这个文档。

要启动 Gate，只需打开终端并输入：

    Gate

任何其他问题都可以发布在 Gate-Users 邮件列表上。

<a id="各种各样的"></a>
## 各种各样的

<a id="如何共享文件夹"></a>
### 如何共享文件夹？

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

重新启动来宾OS后，您的共享文件夹将自动安装。

<a id="如何让我的键盘正常工作"></a>
### 如何让我的键盘正常工作？

由于在 Ubuntu 安装过程中会自动检测键盘类型，因此暂时适合如何构建虚拟机！这可能很烦人。

因此，如果您希望键盘正常工作，请按以下步骤操作：

- 进入“系统”菜单，然后进入“首选项”，最后进入“键盘”。
- 进入“布局”选项卡并选择与您的键盘相对应的适当布局。

现在应该可以了。

<a id="如何让网络在我的虚拟机中正常工作"></a>
### 如何让网络在我的虚拟机中正常工作？

默认设置应该可以正常工作。

有多种方法可以在虚拟机中获取网络连接。这严格取决于主机网络的特性（公共网络、专用网络、dhcp 服务器策略、动态IP、静态IP，...）。因此，请询问您的网络管理员或您自己是否是管理员。

获得此信息后，您可以阅读有关 [网络部分](http://www.virtualbox.org/manual/ch03.html#settings-network) 的 Virtual Box 文档，或者至少在计算机设置菜单中查看建议的解决方案。正如他们所说：“在大多数情况下，此默认设置对您来说效果很好。”！

<a id="如何将文件从虚拟机传输到我的实际机器"></a>
### 如何将文件从虚拟机传输到我的实际机器？

有几种解决方案：

- 配置主机和来宾计算机之间的共享目录。 [Virtual Box 文档](http://www.virtualbox.org/wiki/Documentation) 对此进行了解释，因此请阅读[有关文件夹共享的文档部分](http://www.virtualbox.org/manual/ch04.html#sharedfolders)。
- 如果网络连接包括您拥有的计算机，您可以建立NFS（[网络文件系统](http://nfs.sourceforge.net/)），以便能够在虚拟机中挂载另一台计算机的现有文件系统。同样，您可以通过搜索 NFS（[Ubuntu 文档](https://help.ubuntu.com/community/SettingUpNFSHowTo)）来阅读相关文档。
- 如果您有互联网连接，则可以在您有权访问的外部FTP服务器上使用FTP访问（例如使用[FileZilla](http://filezilla-project.org/)）。
- 至少您可以通过电子邮件发送文件！

<a id="如何最小化vdi-虚拟磁盘映像-的大小"></a>
### 如何最小化VDI（虚拟磁盘映像）的大小？

首先，您必须强制对来宾系统进行 *fsck*（FileSystem 检查），将所有数据排列在虚拟磁盘的开头。为此，您必须在根级别 (/) 创建一个名为“forcefsck”的空文件，使用：

    sudo touch /forcefsck

然后您可以重新启动虚拟机，并且将在启动时强制执行 *fsck*。根据磁盘中使用的空间，这可能需要一些时间。

机器重新启动后，我们必须用 0（零）值填充所有剩余的可用空间。为此，只需运行以下命令，直到完全没有可用空间：

    sudo dd if=/dev/zero of=/dd_zero_file

这可能需要一段时间，因为在运行命令之前它将创建一个具有总可用空间大小的文件。

**请注意，主机中虚拟机VDI的大小也会增长！ （但不一定是线性的）'**

**它将增长到动态VDI允许的最大大小（默认为 20Gbytes）。**

**所以请检查您的可用空间。**

完成后，只需删除创建的“dd_zero_file”文件并关闭虚拟机和 Virtual Box 程序即可。然后在您的主机系统中，只需打开一个终端，进入您的VDI文件所在的目录，并使用以下命令最终压缩您的VDI文件：

    sudo VBoxManage modifyvdi /absolute/path/to/your/image.vdi compact

这也需要一段时间，但之后，您的 VDI 文件将比最初小。

<a id="如何将我的-vdi-的最大允许大小更新为更大的大小"></a>
### 如何将我的 VDI 的最大允许大小更新为更大的大小？

要做到这一点，诀窍是就像您想向计算机添加一个新的物理硬盘驱动器磁盘 (HDD) 一样。每个步骤都是相同的，只是我们将添加虚拟的 HDD，而不是添加真实的 HDD。

以下是为虚拟机提供更多空间的步骤：

- 第一步是创建新的虚拟磁盘映像 (VDI)。为此，请进入“文件”菜单中的 Virtual Box，然后单击“虚拟媒体管理器”。单击“新建”创建VDI，选择一个动态磁盘，为其指定名称、大小，然后单击“完成”。

- 然后关闭正在运行的计算机，然后进入“设置”菜单。进入“存储”部分，然后单击“添加硬盘”图标。并添加您刚刚创建的新VDI（在大多数情况下自动完成）。

- 现在打开您的虚拟机。并打开一个终端。

- 键入以下命令：

      ls -l /dev/sd*

您将看到名称为 *sdX* 的新设备，其中 *X* 是您在系统中插入的最后一个磁盘之后按字母顺序排列的下一个字母。因此，如果这是您第一次这样做，您的磁盘将是 *sdb*。

- 下一步是在这个新磁盘中创建一个分区。我们将使用 *fdisk* 程序。因此，输入以下命令：

      sudo fdisk /dev/sdX (where X is the appropriate letter of your disk)

- 然后在 *fdisk* 菜单中，您可以键入 **m** 来获取命令列表。在我们的例子中，输入 **n** 创建一个新分区，选择“主分区”作为数字 1。然后让默认值在整个磁盘上获得完整分区。

- 完成后，输入 **w** 写入分区表。程序 *fdisk* 将在完成后退出。

- 现在您必须格式化新分区。该分区在 *dev/* 中显示为 *sdX1*。为此，请使用以下命令：

      sudo mkfs.ext4 /dev/sdX1 (again where X is the appropriate letter of your disk)

- 您的磁盘已准备好使用，您只需将其安装到某个位置即可使用。例如，如果我们希望将此磁盘放在 */mnt/*（通常的做法）中，名称为 *my_new_disk*，请按以下步骤操作：

      sudo mkdir /mnt/my_new_disk (to create the directory where the disk will be mounted)
      sudo mount /mnt/sdX1 /mnt/my_new_disk/ (to mount the disk in the directory)

- 完成了！您可以在 */mnt/my_new_disk* 中访问和使用新磁盘。您可以键入命令 *df* 来查看您的新磁盘是否在这里。

- 另外，如果您希望每次重新启动计算机时自动安装新磁盘，则必须在文件 */etc/fstab* 中添加一个条目。 **请小心，因为该文件对错误非常敏感，如果您修改现有行或在其中引入错误，您的系统可能很难修复！**

- 但要在此文件中添加以下行以自动挂载磁盘：

      /dev/sdX1   /mnt/my_new_disk  ext4   defaults   0   3

- 当然，不要忘记将 *sdX1* 替换为您的分区的适当名称，并且对于 *my_new_disk*，您可以选择给它另一个名称。 *ext4* 是此处使用的文件系统的类型。

- 下次重新启动时，您的磁盘将自动安装。

<!-- Source: docker_gate.rst -->

<a id="gate-使用-docker"></a>
# GATE 使用 Docker

<div class="contents" 深度="15" local="">

目录

</div>

<a id="gate-9-2-在-docker-上"></a>
## GATE 9.2 在 docker 上

此处提供了 Gate 版本 9.2 的 docker 镜像：[点击此处下载 docker 上的 GATE 9.2](https://hub.docker.com/r/opengatecollaboration/gate)

在您的计算机（unix 系统）上使用 Docker 运行 GATE 的示例： --------------------------------------------------------------------------

我们认为您的计算机中已经有该宏，您可以执行以下操作：

    cd folder/containing/macFolder
    docker run -i --rm -v $PWD:/APP opengatecollaboration/gate mac/main.mac

如果你想在宏中使用别名，你可以这样设置参数：

    docker run -i --rm -v $PWD:/APP opengatecollaboration/gate "-a [nb,1000] mac/main.mac"

您可以在 [github](https://github.com/OpenGATE/Gate/tree/develop/source/docker) 上找到有关 docker 镜像的更多信息

在 Amazon Web Services (AWS) 上使用 Docker 安装GATE 的示例（Amazon Linux 计算机）： ------------------------------------------------------------------------------------------

例子：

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

在 Amazon Web Services (AWS) 上使用 Docker 安装GATE 的示例（Ubuntu Linux 计算机）： ------------------------------------------------------------------------------------------

例子：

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

孤儿

<a id="在某些特定平台上安装所需的依赖项"></a>
# 在某些特定平台上安装所需的依赖项

*注意：其中一些信息对于 8.1 版本可能已经过时。*

> 此列表可能会经常更改，最后更新：2015 年 12 月 31 日

<a id="ubuntu-18-04-2-lts-适用于-gate-v8-2-和-geant4-10-5-p01"></a>
## Ubuntu 18.04.2 LTS（适用于 GATE v8.2 和 Geant4 10.5 p01）

在终端中，**输入**：

    sudo apt-get update
    sudo apt-get install <package_1 here> <package_2 here> ... <package_N here>

安装软件包。将 \<package_X here\> 替换为正确的包。例如：

    sudo apt-get install cmake cmake-curses-gui build-essential libqt4-opengl-dev qt4-qmake libqt4-dev libx11-dev libxmu-dev libxpm-dev libxft-dev

**GATE v8.2 需要以下软件包，并且最小选项已开启ON（Qt5，OpenGL开启）**：

    cmake-curses-gui libqt5-default libxmu-dev

注意：如果 Ubuntu 存储库中不存在某个软件包，您可以通过键入以下内容来搜索潜在的替代品：

    sudo apt-cache search <search_term>

<a id="ubuntu-16-04-2-lts-适用于-gate-v8-0-和-geant4-10-3-p01-和-ubuntu-16-04-lts-适用于-gate-v7-2-和-geant4-10-2-p01"></a>
## Ubuntu 16.04.2 LTS（适用于 GATE v8.0 和 Geant4 10.3 p01）和 Ubuntu 16.04 LTS（适用于 GATE v7.2 和 Geant4 10.2 p01）

在终端中，**输入**：

    sudo apt-get update
    sudo apt-get install <package_1 here> <package_2 here> ... <package_N here>

安装软件包。将 \<package_X here\> 替换为正确的包。例如：

    sudo apt-get install cmake cmake-curses-gui build-essential libqt4-opengl-dev qt4-qmake libqt4-dev libx11-dev libxmu-dev libxpm-dev libxft-dev

**GATE v7.2/8.0 需要以下软件包，其中最少的选项变成ON（例如，GATE_USE_GPU = OFF）**：

    cmake cmake-curses-gui build-essential libqt4-opengl-dev qt4-qmake libqt4-dev libx11-dev libxmu-dev libxpm-dev libxft-dev

**GATE v8.0 需要以下软件包，其中 GATE_USE_OPTICAL 变为 ON**：

    libxml2-dev

注意：如果 Ubuntu 存储库中不存在某个软件包，您可以通过键入以下内容来搜索潜在的替代品：

    sudo apt-cache search <search_term>

<a id="ubuntu-14-04-3-lts-适用于-gate-v7-1-和-geant4-10-1-p02-和-ubuntu-12-04-5-lts-适用于-gate-v7-0-和-geant4-9-6-p04"></a>
## Ubuntu 14.04.3 LTS（适用于 GATE v7.1 和 Geant4 10.1 p02）和 Ubuntu 12.04.5 LTS（适用于 GATE v7.0 和 Geant4 9.6 p04）

在终端中，输入：

    sudo apt-get update
    sudo apt-get install <package_1 here> <package_2 here> ... <package_N here>

安装软件包。将 \<package_X here\> 替换为正确的包。例如：

    sudo apt-get install cmake cmake-curses-gui build-essential libqt4-opengl libqt4-opengl-dev libqt4-core qt4-qmake libqt4-dev libX11-dev libxmu-dev

**GATE v7.0/7.1 需要以下软件包，其中最少的选项变成ON（例如，GATE_USE_GPU = OFF）**：

    cmake cmake-curses-gui build-essential libqt4-opengl libqt4-opengl-dev libqt4-core qt4-qmake libqt4-dev libX11-dev libxmu-dev

注意：如果 Ubuntu 存储库中不存在某个软件包，您可以通过键入以下内容来搜索潜在的替代品：

    sudo apt-cache search <search_term>

**WARNING：对于GATE验证，请参阅** <http://wiki.opengatecollaboration.org/index.php/Validating_Installation>

**GATE 基准测试结果** <http://www.opengatecollaboration.org/PETBenchmark> **似乎已过时。**

<a id="软呢帽"></a>
## 软呢帽

使用：

    sudo yum install <packages here>

安装软件包。将 \<packages here\> 替换为正确的包。

需要以下包：

    freeglut freeglut-devel gtkglext-devel gtkglext-libs gcc gcc-gfortran gcc-c++ compat-libgfortran-41
    libgfortran glibc-kernheaders glibc-headers glibc-devel glibc glibc-static openmotif openmotif-devel
    libXaw-devel libXaw libXpm-devel libXpm libxml2-devel libxml2 xerces-c-devel qt qt-devel qt-x11 binutils
    libX11-devel libXft-devel libXext-devel ncurses-devel pcre-devel mesa-libGL-devel mesa-libGL gtkglarea2
    gtkglarea2-devel InventorXt InventorXt-devel lesstif lesstif-devel libfftw3-3 libfftw3-dev libfftw3-doc

<a id="科学linux-6"></a>
## 科学Linux 6

使用：

    sudo yum install <packages here>

安装软件包。将 \<packages here\> 替换为正确的包。

需要以下包：

    freeglut freeglut-devel gtkglext-devel gtkglext-libs gcc gcc-gfortran gcc-c++ compat-libgfortran-41
    libgfortran glibc-kernheaders compat-glibc-headers glibc-headers glibc-devel glibc glibc-static
    compat-libstdc++ compat-glibc openmotif openmotif-devel libXaw-devel libXaw libXpm-devel libXpm libxml2-devel
    libxml2 xerces-c-devel qt qt-devel qt-x11 binutils libX11-devel libXft-devel libXext-devel ncurses-devel
    pcre-devel mesa-libGL-devel mesa-libGL libxml2-dev libxml2 gtkglarea2 gtkglarea2-devel fftw-devel fftw2-devel
    fftw fftw2
