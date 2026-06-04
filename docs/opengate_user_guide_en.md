# OpenGATE User Guide

Source: https://github.com/OpenGATE/opengate/tree/master/docs/source/user_guide
Commit: `952f38add2b89ae48f4bc4203f4036c428bad1df`

## Table of Contents

- [OpenGATE User Guide](#opengate-user-guide)
- [User Guide](#user-guide)
  - [Getting started](#getting-started)
- [How to: Installation](#how-to-installation)
- [The Motivation Behind GATE 10](#the-motivation-behind-gate-10)
  - [Background](#background)
  - [As Time Goes By](#as-time-goes-by)
  - [Towards New Frontiers](#towards-new-frontiers)
- [Teaching Resources and Examples](#teaching-resources-and-examples)
- [Opengate meetings and hackathons](#opengate-meetings-and-hackathons)
  - [How to setup a simulation](#how-to-setup-a-simulation)
- [Set up a first simulation](#set-up-a-first-simulation)
  - [The Simulation object](#the-simulation-object)
  - [Components of a simulation](#components-of-a-simulation)
  - [Units](#units)
  - [References](#references)
- [How to: Geometry and volumes](#how-to-geometry-and-volumes)
  - [Create a volume](#create-a-volume)
  - [Set the parameters of a volume](#set-the-parameters-of-a-volume)
  - [Examples of volumes](#examples-of-volumes)
  - [Volume hierarchy](#volume-hierarchy)
  - [Utility properties](#utility-properties)
  - [Materials](#materials)
  - [Parallel worlds](#parallel-worlds)
  - [Volume voxelization](#volume-voxelization)
  - [Examples of complex geometries: Linac, SPECT, PET, phantoms](#examples-of-complex-geometries-linac-spect-pet-phantoms)
- [How to: Physics](#how-to-physics)
  - [Physics List and Decay](#physics-list-and-decay)
  - [Radioactive Decay](#radioactive-decay)
  - [Electromagnetic Parameters](#electromagnetic-parameters)
  - [Production cuts](#production-cuts)
  - [Limit the step size](#limit-the-step-size)
- [How to: Sources](#how-to-sources)
  - [How to add a source](#how-to-add-a-source)
  - [How to set the number of primaries](#how-to-set-the-number-of-primaries)
  - [How to position the source in space](#how-to-position-the-source-in-space)
- [Dynamic parametrisations](#dynamic-parametrisations)
  - [Run timing intervals](#run-timing-intervals)
  - [General user interface](#general-user-interface)
  - [Dynamic geometry](#dynamic-geometry)
    - [Moving a volume](#moving-a-volume)
    - [Rotating a volume](#rotating-a-volume)
  - [Dynamic image volumes](#dynamic-image-volumes)
  - [Dynamic voxel source](#dynamic-voxel-source)
    - [Aligning activity and CT images](#aligning-activity-and-ct-images)
  - [Automatic changers](#automatic-changers)
  - [Per-run output](#per-run-output)
  - [See also](#see-also)
- [How to: Actors and Filters](#how-to-actors-and-filters)
  - [Introduction](#introduction)
  - [Attach the actor to a volume](#attach-the-actor-to-a-volume)
  - [Filtering Actor Data](#filtering-actor-data)
  - [Auxiliary attributes](#auxiliary-attributes)
  - [Actor output](#actor-output)
    - [Configure the output filename](#configure-the-output-filename)
      - [Actors with a single output](#actors-with-a-single-output)
      - [Actors with multiple outputs](#actors-with-multiple-outputs)
    - [Accessing output data via file](#accessing-output-data-via-file)
    - [Accessing output data via directly from memory](#accessing-output-data-via-directly-from-memory)
    - [Actor output in simulations with multiple runs](#actor-output-in-simulations-with-multiple-runs)
  - [References](#references-2)
    - [Common parameters and functions](#common-parameters-and-functions)
    - [Actor output](#actor-output-2)
- [How to: Electromagnetic fields](#how-to-electromagnetic-fields)
  - [Quick example](#quick-example)
  - [Available field types](#available-field-types)
    - [Magnetic fields](#magnetic-fields)
    - [Electric fields](#electric-fields)
    - [Electromagnetic fields](#electromagnetic-fields)
  - [Integration accuracy parameters](#integration-accuracy-parameters)
  - [Attaching fields to volumes](#attaching-fields-to-volumes)
  - [Visualizing fields](#visualizing-fields)
  - [Performance: native vs custom fields](#performance-native-vs-custom-fields)
  - [Examples](#examples)
  - [Class reference](#class-reference)
  - [Detailed description of components](#detailed-description-of-components)
- [Details: Simulation object](#details-simulation-object)
  - [Random Number Generator](#random-number-generator)
  - [Run and timing](#run-and-timing)
  - [Verbosity](#verbosity)
  - [Visualisation](#visualisation)
    - [Qt](#qt)
    - [VRML](#vrml)
    - [GDML](#gdml)
  - [Multithreading](#multithreading)
  - [Multiprocessing (advanced use)](#multiprocessing-advanced-use)
  - [User hooks](#user-hooks)
- [Details: Volumes](#details-volumes)
  - [Common parameters](#common-parameters)
  - [Image volume](#image-volume)
    - [Description](#description)
    - [Reference](#reference)
  - [CSG Volumes](#csg-volumes)
    - [Description](#description-2)
    - [Reference](#reference-2)
  - [Tesselated (mesh) volumes](#tesselated-mesh-volumes)
    - [Description](#description-3)
    - [Reference](#reference-3)
  - [Repeated volumes](#repeated-volumes)
    - [Description](#description-4)
    - [Reference](#reference-4)
  - [Repeat Parametrised Volumes](#repeat-parametrised-volumes)
    - [Reference](#reference-5)
  - [Boolean volumes](#boolean-volumes)
    - [Description](#description-5)
    - [Reference](#reference-6)
- [Details: Actors](#details-actors)
  - [Overview: Types of actors](#overview-types-of-actors)
    - [Hits-related actors (digitizers)](#hits-related-actors-digitizers)
  - [SimulationStatisticsActor](#simulationstatisticsactor)
    - [Description](#description-6)
    - [Reference](#reference-7)
  - [KillActor](#killactor)
    - [Description](#description-7)
    - [Reference](#reference-8)
  - [DoseActor](#doseactor)
    - [Description](#description-8)
    - [Reference](#reference-9)
  - [LETActor](#letactor)
    - [Description](#description-9)
    - [Reference](#reference-10)
  - [REActor](#reactor)
    - [Description](#description-10)
    - [Reference](#reference-11)
  - [RBEActor](#rbeactor)
    - [Description](#description-11)
    - [Reference](#reference-12)
  - [FluenceActor](#fluenceactor)
    - [Description](#description-12)
    - [Reference](#reference-13)
  - [DepositedChargeActor](#depositedchargeactor)
    - [Description](#description-13)
    - [Reference](#reference-14)
  - [TLEDoseActor](#tledoseactor)
    - [Description](#description-14)
    - [Reference](#reference-15)
  - [VoxelDepositActor](#voxeldepositactor)
  - [PhaseSpaceActor](#phasespaceactor)
    - [Description](#description-15)
    - [Reference](#reference-16)
  - [DigitizerHitsCollectionActor](#digitizerhitscollectionactor)
    - [Reference](#reference-17)
  - [ProcessDefinedStepInVolumeAttributeLegacy](#processdefinedstepinvolumeattributelegacy)
    - [Description](#description-16)
    - [Usage](#usage)
    - [Filtering](#filtering)
  - [DigitizerAdderActor](#digitizeradderactor)
    - [Description](#description-17)
    - [Reference](#reference-18)
  - [DigitizerReadoutActor](#digitizerreadoutactor)
    - [Description](#description-18)
    - [Reference](#reference-19)
  - [DigitizerBlurringActor](#digitizerblurringactor)
    - [Description](#description-19)
    - [Reference](#reference-20)
  - [DigitizerSpatialBlurringActor](#digitizerspatialblurringactor)
    - [Description](#description-20)
    - [Reference](#reference-21)
  - [DigitizerEnergyWindowsActor](#digitizerenergywindowsactor)
    - [Description](#description-21)
    - [Reference](#reference-22)
  - [DigitizerProjectionActor](#digitizerprojectionactor)
    - [Description](#description-22)
    - [Reference](#reference-23)
  - [DigitizerEfficiencyActor](#digitizerefficiencyactor)
    - [Description](#description-23)
    - [Reference](#reference-24)
  - [DigitizerPileupActor](#digitizerpileupactor)
    - [Description](#description-24)
    - [Reference](#reference-25)
  - [Coincidence Sorter](#coincidence-sorter)
    - [Reference](#reference-26)
  - [CCMod offline tools](#ccmod-offline-tools)
    - [Ideal singles](#ideal-singles)
    - [Ideal coincidences](#ideal-coincidences)
    - [Create cones](#create-cones)
  - [ARFActor and ARFTrainingDatasetActor](#arfactor-and-arftrainingdatasetactor)
    - [Description](#description-25)
    - [Step 1: Creating the Training Dataset](#step-1-creating-the-training-dataset)
    - [Step 2: Training the ARF Model](#step-2-training-the-arf-model)
    - [Step 3: Using the Trained ARF Model in Simulation](#step-3-using-the-trained-arf-model-in-simulation)
    - [Reference](#reference-27)
  - [LETActor](#letactor-2)
  - [BremsstrahlungSplittingActor](#bremsstrahlungsplittingactor)
    - [Description](#description-26)
    - [Reference](#reference-28)
  - [Free Flight Actors and Directional Biasing](#free-flight-actors-and-directional-biasing)
    - [Description](#description-27)
    - [GammaFreeFlightActor](#gammafreeflightactor)
    - [Angular Acceptance and Forced Direction Policies](#angular-acceptance-and-forced-direction-policies)
    - [ScatterSplittingFreeFlightActor](#scattersplittingfreeflightactor)
    - [Merging and Uncertainty Calculation](#merging-and-uncertainty-calculation)
    - [Reference](#reference-29)
  - [Voxelized Prompt-Gamma Actors](#voxelized-prompt-gamma-actors)
    - [Description](#description-28)
    - [Reference](#reference-30)
- [Reference: Auxiliary Attributes](#reference-auxiliary-attributes)
  - [Overview](#overview)
  - [InteractionCounterAttribute](#interactioncounterattribute)
    - [Description](#description-29)
    - [Reference](#reference-31)
  - [ProcessDefinedStepInVolumeAttributeLegacy](#processdefinedstepinvolumeattributelegacy-2)
    - [Description](#description-30)
  - [LastProcessDefinedStepInVolumeAttribute](#lastprocessdefinedstepinvolumeattribute)
    - [Description](#description-31)
    - [Reference](#reference-32)
  - [LastInteractionPositionInVolumeAttribute](#lastinteractionpositioninvolumeattribute)
    - [Description](#description-32)
    - [Reference](#reference-33)
  - [UnscatteredPrimaryAttribute](#unscatteredprimaryattribute)
    - [Description](#description-33)
    - [Reference](#reference-34)
- [Details: Sources](#details-sources)
- [Common parameters](#common-parameters-2)
  - [Coordinate system](#coordinate-system)
  - [Reference](#reference-35)
- [Generic source](#generic-source)
  - [Description](#description-34)
  - [Particle type](#particle-type)
  - [Particle initial position](#particle-initial-position)
  - [Source position visualization](#source-position-visualization)
  - [Particle initial direction](#particle-initial-direction)
  - [Polarization](#polarization)
  - [Acceptance Angle](#acceptance-angle)
  - [Half-life](#half-life)
  - [Time Activity Curves (TAC)](#time-activity-curves-tac)
  - [Energy](#energy)
    - [Mono](#mono)
    - [Range](#range)
    - [Gauss](#gauss)
    - [Spectra](#spectra)
    - [Predefined energy spectrum for beta+](#predefined-energy-spectrum-for-beta)
  - [Confined source](#confined-source)
  - [Reference](#reference-36)
- [Confine Source to Detector Volumes](#confine-source-to-detector-volumes)
  - [Reference Implementation](#reference-implementation)
- [Voxelized source](#voxelized-source)
  - [Description](#description-35)
  - [Reference](#reference-37)
- [Ion Pencil Beam Source](#ion-pencil-beam-source)
  - [Description](#description-36)
  - [Reference](#reference-38)
- [Treatment Plan Pencil Beam source](#treatment-plan-pencil-beam-source)
  - [Description](#description-37)
  - [Additional functionality](#additional-functionality)
  - [Reference](#reference-39)
- [GAN sources (Generative Adversarial Network)](#gan-sources-generative-adversarial-network)
  - [Description](#description-38)
    - [Installation Requirements](#installation-requirements)
    - [Workflow Overview](#workflow-overview)
    - [Training the GAN](#training-the-gan)
    - [Using the GAN Source in GATE](#using-the-gan-source-in-gate)
  - [Reference](#reference-40)
- [PHID source (Photon from Ion Decay)](#phid-source-photon-from-ion-decay)
  - [Description](#description-39)
  - [Command line tools](#command-line-tools)
  - [Reference](#reference-41)
- [Phase Space Source](#phase-space-source)
  - [Description](#description-40)
  - [Reference](#reference-42)
- [Details: Electromagnetic fields](#details-electromagnetic-fields)
  - [Base class reference](#base-class-reference)
  - [G4 Field Manager class reference](#g4-field-manager-class-reference)
- [Details: Filters](#details-filters)
  - [Overview](#overview-2)
  - [Syntax and Logic](#syntax-and-logic)
    - [Attribute Comparison](#attribute-comparison)
    - [Logical Combination](#logical-combination)
    - [Available Attributes](#available-attributes)
  - [Special Filters](#special-filters)
    - [Unscattered Primary Filter](#unscattered-primary-filter)
  - [Reference](#reference-43)
- [Details: Physics](#details-physics)
  - [Physics lists](#physics-lists)
  - [Radioactive Decay](#radioactive-decay-2)
  - [Production cuts](#production-cuts-2)
  - [User limits](#user-limits)
  - [Acollinearity of Annihilation Photons (APA)](#acollinearity-of-annihilation-photons-apa)
    - [Ion or e+ source](#ion-or-e-source)
      - [Geant4 default material](#geant4-default-material)
      - [Material defined in <span class="title-ref">GateMaterials.db</span>](#material-defined-in-gatematerials-db)
      - [Material created dynamically](#material-created-dynamically)
    - [Back-to-back source](#back-to-back-source)
  - [Material Ionisation Potential](#material-ionisation-potential)
  - [Background information on physics lists in Geant4 and GATE](#background-information-on-physics-lists-in-geant4-and-gate)
- [Details: Optical photons](#details-optical-photons)
  - [Optical Photon Generation](#optical-photon-generation)
  - [Optical photon physics](#optical-photon-physics)
  - [Defining material properties](#defining-material-properties)
  - [Scintillation](#scintillation)
  - [Cerenkov photons](#cerenkov-photons)
  - [Absorption](#absorption)
  - [Mie Scattering](#mie-scattering)
  - [Rayleigh Scattering](#rayleigh-scattering)
  - [Fluorescence / Wavelength shifting (WLS)](#fluorescence-wavelength-shifting-wls)
  - [Boundary Processes](#boundary-processes)
    - [Defining surfaces](#defining-surfaces)
    - [LUT_Davis model](#lut-davis-model)
      - [Background](#background-2)
    - [UNIFIED Model](#unified-model)
      - [Detection of optical photons](#detection-of-optical-photons)
  - [Method 1 - Running OptiGAN with Simulation](#method-1-running-optigan-with-simulation)
  - [Method 2 - Running OptiGAN After Simulation](#method-2-running-optigan-after-simulation)
  - [Workflow of OptiGAN module in Gate 10](#workflow-of-optigan-module-in-gate-10)
- [Details: Volume and source voxelization](#details-volume-and-source-voxelization)
  - [From volumes to voxels](#from-volumes-to-voxels)
  - [From voxelization to ImageVolumes](#from-voxelization-to-imagevolumes)
  - [From activity source to voxelized source](#from-activity-source-to-voxelized-source)
  - [Complete example with the NEAM IEC volume + command line](#complete-example-with-the-neam-iec-volume-command-line)
- [Details: Attenuation image](#details-attenuation-image)
  - [Preconfigured complex components](#preconfigured-complex-components)
- [Contributions](#contributions)
- [Dose rate computation](#dose-rate-computation)
- [Phantoms](#phantoms)
  - [Phantom: IEC 6 spheres NEMA phantom](#phantom-iec-6-spheres-nema-phantom)
  - [Phantom: cylinder phantom for PET NECR](#phantom-cylinder-phantom-for-pet-necr)
- [Radiation therapy linac](#radiation-therapy-linac)
  - [Elekta Synergy (no collimator)](#elekta-synergy-no-collimator)
  - [Elekta Versa HD](#elekta-versa-hd)
- [SPECT imaging systems](#spect-imaging-systems)
  - [GE Discovery 670 SPECT](#ge-discovery-670-spect)
  - [Siemens Symbia Intevo Bold SPECT](#siemens-symbia-intevo-bold-spect)
  - [Gate to PyTomography Reconstruction](#gate-to-pytomography-reconstruction)
    - [Part 1: Quick Start](#part-1-quick-start)
    - [Part 2: Under the Hood](#part-2-under-the-hood)
- [PET imaging systems](#pet-imaging-systems)
  - [Philips Vereos Digital PET](#philips-vereos-digital-pet)
  - [Siemens Biograph Vision PET](#siemens-biograph-vision-pet)
  - [How to migrate from GATE 9 to 10](#how-to-migrate-from-gate-9-to-10)
- [From GATE 9 to 10: Intro](#from-gate-9-to-10-intro)
- [From GATE 9 to 10 - Example Proton CT](#from-gate-9-to-10-example-proton-ct)
  - [Initialization](#initialization)
    - [GATE 9](#gate-9)
    - [GATE 10](#gate-10)
  - [Geometry](#geometry)
    - [GATE 9](#gate-9-2)
    - [GATE 10](#gate-10-2)
  - [Phantom](#phantom)
    - [GATE 9](#gate-9-3)
    - [GATE 10](#gate-10-3)
  - [Beam](#beam)
    - [GATE 9](#gate-9-4)
    - [GATE 10](#gate-10-4)
  - [Physics list](#physics-list)
    - [GATE 9](#gate-9-5)
    - [GATE 10](#gate-10-5)
  - [Phase spaces](#phase-spaces)
    - [GATE 9](#gate-9-6)
    - [GATE 10](#gate-10-6)
  - [Particles stats](#particles-stats)
    - [GATE 9](#gate-9-7)
    - [GATE 10](#gate-10-7)
  - [Main](#main)
    - [GATE 9](#gate-9-8)
    - [GATE 10](#gate-10-8)
- [From GATE 9 to 10 - Example Optical Physics](#from-gate-9-to-10-example-optical-physics)
- [Geometry](#geometry-2)
  - [Gate 9](#gate-9-9)
  - [Gate 10](#gate-10-9)
  - [Gate 9](#gate-9-10)
  - [Gate 10](#gate-10-10)
  - [Gate 9](#gate-9-11)
  - [Gate 10](#gate-10-11)
  - [Gate 9](#gate-9-12)
  - [Gate 10](#gate-10-12)
  - [Gate 9](#gate-9-13)
  - [Gate 10](#gate-10-13)
- [Physics](#physics)
  - [Gate 9](#gate-9-14)
  - [Gate 10](#gate-10-14)
- [Optical Surfaces](#optical-surfaces)
  - [Gate 9](#gate-9-15)
  - [Gate 10](#gate-10-15)
  - [Gate 9](#gate-9-16)
  - [Gate 10](#gate-10-16)
  - [Gate 9](#gate-9-17)
  - [Gate 10](#gate-10-17)
  - [Gate 9](#gate-9-18)
  - [Gate 10](#gate-10-18)
  - [Gate 9](#gate-9-19)
  - [Gate 10](#gate-10-19)
  - [Gate 9](#gate-9-20)
  - [Gate 10](#gate-10-20)
- [Electron Source](#electron-source)
  - [Gate 9](#gate-9-21)
  - [Gate 10](#gate-10-21)
- [Actor](#actor)
  - [Gate 9](#gate-9-22)
  - [Gate 10](#gate-10-22)
  - [Command line tools](#command-line-tools-2)
- [Additional Functionalities](#additional-functionalities)

<a id="opengate-user-guide"></a>
# OpenGATE User Guide

Source: https://github.com/OpenGATE/opengate/tree/master/docs/source/user_guide

Commit: `952f38add2b89ae48f4bc4203f4036c428bad1df`

Merge order: recursive expansion of `index.rst` toctree entries.



<!-- Source: index.rst -->


<a id="user-guide"></a>
# User Guide


<a id="getting-started"></a>
## Getting started



<!-- Source: user_guide_installation.rst -->


<a id="how-to-installation"></a>
# How to: Installation

Install GATE with:

``` bash
python -m venv opengate_env
source opengate_env/bin/activate
pip install --upgrade pip
pip install opengate
```

Then, you can create a simulation using the <span class="title-ref">opengate</span> module (see below). For **developers**, please check the [developer guide](developer_guide/index.html) for the developer installation.

> [!TIP]
> We highly recommend creating a specific Python environment to 1) ensure all dependencies are handled properly, and 2) avoid mixing with your other Python modules. For example, you can use <span class="title-ref">venv</span>.

If you already have <span class="title-ref">opengate</span> installed, upgrade it with:

``` bash
pip install --upgrade opengate
```

Once installed, we recommend checking the installation by printing GATE information and running the tests:

``` bash
opengate_info
opengate_tests
```

The first time a simulation is executed, Geant4 data must be downloaded and installed. This step is automated but may take some time depending on your bandwidth. Note that this is only done once. Running <span class="title-ref">opengate_info</span> will display details and the path of the data.

For some systems (clusters or older computers), the main <span class="title-ref">opengate_core</span> cannot be used due to the lack of libGL or other visualization libraries. For Linux systems, we offer a version without visualization and using older libraries. You can install it with:

``` bash
python -m venv opengate_env
source opengate_env/bin/activate
pip install --upgrade pip
pip install opengate
pip install --force-reinstall "opengate[novis]"
```

Note that the option <span class="title-ref">--force-reinstall</span> is only needed if you already installed the conventional <span class="title-ref">opengate</span> before.

Additional help : ["Installing Gate 10 in Ubuntu 22 in WSL2 in Windows 11 AMD64"](https://drive.google.com/file/d/1lQW2u-935ev0l5oqt5MUDaLGhYRlanVB/view?usp=drive_link)


<!-- Source: user_guide_intro.rst -->


<a id="the-motivation-behind-gate-10"></a>
# The Motivation Behind GATE 10

<a id="background"></a>
## Background

The GATE project is more than 15 years old, and it has evolved significantly over that time. The software, in its version 9.x, can perform a wide range of particle transport simulations, especially in medical physics, including various imaging systems (PET, SPECT, Compton Cameras, X-ray, etc.) and dosimetry calculations (external and internal radiotherapy, ion beam therapy, nuclear medicine, etc.). GATE has been instrumental in numerous academic research projects and industrial developments, resulting in hundreds of scientific publications since its inception.

GATE fully relies on [Geant4](http://www.geant4.org) for the Monte Carlo engine and provides: 1) easy access to Geant4 functionalities, 2) additional features (e.g., variance reduction techniques), and 3) collaborative development to share source code.

Traditionally, GATE users configured simulations using "macro" files (<span class="title-ref">.mac</span>). These static configuration files contained Geant4-style commands, enabling users to set up simulations without directly implementing any C++ Geant4 code. Other projects, such as Gamos or Topas, follow similar principles.

<a id="as-time-goes-by"></a>
## As Time Goes By

Since GATE's inception, significant changes have occurred in computer science and medical physics, including the rise of machine learning. The Python programming language has become widely used for various tasks in medical physics-oriented research and applications. Moreover, the Geant4 project remains very active and is guaranteed to be maintained for at least ten more years (as of 2020).

Despite its utility and unique features (collaborative, open-source, dedicated to medical physics), the legacy GATE software is beginning to show its age from a software development perspective. The source code has evolved over nearly 20 years, shaped by contributions from hundreds of developers. The current GitHub repository lists around 70 unique [contributors](https://github.com/OpenGATE/Gate/blob/develop/AUTHORS), although this repository was only established around 2012, so early contributors are not all listed. This diversity has fostered innovation and experimentation, but it has also led to maintenance challenges. Some parts of the code are "abandoned," and others are duplicated. Additionally, the C++ language has evolved significantly over the past 20 years, introducing efficient and convenient concepts like smart pointers, lambda functions, and the <span class="title-ref">auto</span> keyword, which enhance code robustness and maintainability.

<a id="towards-new-frontiers"></a>
## Towards New Frontiers

Mindful of GATE's core principles (community-based, open-source, and oriented towards medical physics), we embarked on a project to propose a new way of performing Monte Carlo simulations in medical physics. The goal of GATE 10 is to provide a simple-to-use yet flexible Python-based interface through which users can set up Geant4 simulations. Internally, GATE 10 aims to offer developers and contributors structures and interfaces that simplify implementing and maintaining new features.

We undertook this (ambitious?) experiment, fully aware of the substantial effort it would require. Initially, we were uncertain if the goal was feasible. Today, we are proud that GATE 10 is a fully functional Monte Carlo software capable of (almost) replacing the legacy GATE 9.x code. This has been possible thanks to the group of developers who have tirelessly worked on the new software and the courageous users who tried GATE 10 at early stages and provided invaluable feedback.

Many exciting and fun features are awaiting development and implementation, so take a seat and hop on board.

Never stop exploring!

\(2024\)


<!-- Source: user_guide_resources.rst -->


<a id="teaching-resources-and-examples"></a>
# Teaching Resources and Examples

*Warning*: These resources are only updated infrequently, you may need to adapt them to changes in the Opengate version.

- [Exercises](https://gitlab.in2p3.fr/davidsarrut/gate_exercices_2) (initially developed for DQPRM, French medical physics diploma)
- [Training](https://drive.google.com/drive/folders/1bcIS5OPLOBzhLo0NvrLJL5IxVQidNYCF) (initially developed for Opengate teaching)
- [Introduction to GATE10](https://www.dropbox.com/scl/fi/zk6z48yuihyx7dhuuuqyd/python-gate-10.pdf?rlkey=stkcdgygudp265qu4sh4gcni2&dl=0) (end of 2025, warning may not be up to date)
- [Slides (very raw!) from some technical meetings](https://www.dropbox.com/scl/fo/dv9dh8rl54h70esu7z5n2/AJzMLceFVT62eZZI5Rlzy9s?rlkey=uc6kccwlarrs25o0uoxqaonxo&st=pi7y8z9j&dl=0) (more some notes than real ressources)
- [Geant 4 66th Forum end 2025](https://indico.cern.ch/event/1615896/timetable/?view=standard) Geant4 information
- [Geant 4 events](https://geant4.web.cern.ch/collaboration/events) Geant4 events
- [Geant 4 past events](https://geant4.web.cern.ch/collaboration/events?past) Geant4 past events


<!-- Source: user_guide_meetings.rst -->


<a id="opengate-meetings-and-hackathons"></a>
# Opengate meetings and hackathons

You should find a lot of presentations and materials in the following events:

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


<a id="how-to-setup-a-simulation"></a>
## How to setup a simulation



<!-- Source: user_guide_first_simulation.rst -->


<a id="set-up-a-first-simulation"></a>
# Set up a first simulation

<a id="the-simulation-object"></a>
## The Simulation object

Any simulation starts by defining the `~.opengate.managers.Simulation` object. A script can only contain **one** such `~.opengate.managers.Simulation` object.

``` python
import opengate as gate
sim = gate.Simulation()
```

You can set general options via the `~.opengate.managers.Simulation` object, for example:

``` python
import opengate as gate

sim = gate.Simulation()
sim.g4_verbose = False
sim.visu = False
sim.random_seed = 'auto'
sim.number_of_threads = 1
```

To know all input parameters and their default values, you can do:

``` python
import opengate as gate
gate.help_on_user_info(gate.Simulation)
```

To get help about a specific input parameter, you can do:

``` python
import opengate as gate
gate.help_on_user_info(gate.Simulation.number_of_threads)
```

<a id="components-of-a-simulation"></a>
## Components of a simulation

A simulation usually contains four kinds of main components that will be described in more detail further down:

- **Geometry**: all geometrical elements that compose the scene, such as phantoms, detectors, etc. These are referred to as *Volumes*.
- **Sources**: all sources of primary particles.
- **Physics**: the physics models used by Geant4 and their parameters.
- **Actors**: these are the building blocks that actually extract information from the simulation and generate output, or that interact and steer the simulation. Typical examples are actors that calculate dose deposition on a voxel grid or detect particles and their properties. Note: other Monte Carlo use the term 'scorer'.

The general structure of a GATE 10 simulation script follows this simple example:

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

``` python
sim.run(start_new_process=True)
```

This is necessary if a simulation is run multiple times from the same script, e.g., in a loop, or when working in an interactive python terminal or notebook.

> [!IMPORTANT]
> You **should always** place the part of the script that actually executes the simulation in a block protected by `if __name__ == "__main__":`, as in the example above. Key functionalities of GATE 10 will not work otherwise.

<a id="units"></a>
## Units

Geant4 physics units are collected in <span class="title-ref">opengate.g4_units</span> and you can assign the ones you need to a variable inside your script for convenience:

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

<a id="references"></a>
## References

<div class="autoclass">

opengate.managers.Simulation

</div>

<div class="automethod">

opengate.managers.Simulation.run

</div>


<!-- Source: user_guide_volumes.rst -->


<a id="how-to-geometry-and-volumes"></a>
# How to: Geometry and volumes

Gate fundamentally relies on the geometry principles of Geant4, but provides the user with an easy-to-use interface to set up the geometry of a simulation. In this part of the Gate user guide, we explain how a simulation geometry is set up in Gate.

Under the hood, geometry is handled and parametrized by Geant4. GATE just sets it up for you. Therefore, it might be worthwhile looking at the [Geant4 user guide](http://geant4-userdoc.web.cern.ch/geant4-userdoc/UsersGuides/ForApplicationDeveloper/html/Detector/Geometry/geomSolids.html#constructed-solid-geometry-csg-solids) as well.

Volumes are the components that make up the simulation geometry. Following Geant4 logic, a volume contains information about its shape, its placement in space, its material, and possibly settings about physics modeling within that volume. In Gate, all these properties are stored and handled in a single volume object, e.g.a `opengate.geometry.volumes.BoxVolume`, `opengate.geometry.volumes.SphereVolume`, `opengate.geometry.volumes.ImageVolume`.

<a id="create-a-volume"></a>
## Create a volume

Volumes are managed by the VolumeManager and can be created in two ways:

1)  … with the `add_volume` command, providing the type of volume as string argument. It is mandatory to provide a unique name as well. A volume is created according to the specified volume type and the volume object is returned. Example:

``` python
import opengate as gate
sim = gate.Simulation()
myboxvol = sim.add_volume('Box', name='mybox')
```

Most users will opt for this way of creating volumes.

2)  … by calling the volume class. In this case, the volume is created, but not yet added to the simulation. It has to be added to the simulation explicitly. Example:

``` python
import opengate as gate
sim = gate.Simulation()
myspherevol = gate.geometry.volumes.SphereVolume(name='mysphere')
sim.add_volume(myspherevol)
```

This second way of creating volumes is useful in cases where the volume is needed but should not be part of the simulation. For example, if it serves as basis for a `boolean operation <boolean_vol>`, e.g. to be intersected with another volume.

Note that the `add_volume` command in the second example does not require the `name` because the volume already exists and already has a name. For the same reason, the `add_volume` command does not return anything, i.e. it returns `None`.

Note: Every simulation has a default volume called `world` (lowercase) which is automatically created.

<a id="set-the-parameters-of-a-volume"></a>
## Set the parameters of a volume

The parameters of a volume can be set as follows:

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

``` python
print(vol)
```

In an interactive python console, e.g. ipython, you can also type `help(vol)` to get an explanation of the parameters.

To dump a list of all available volume types:

``` python
print('Volume types :')
print(sim.volume_manager.dump_volume_types())
```

<a id="examples-of-volumes"></a>
## Examples of volumes

These are examples of how to add and configure volumes in Gate. A more detailed description is in section `volumes-reference-label`. A test with all available volumes is available in [test0089_geometries.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test089_geometries.py).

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

<a id="volume-hierarchy"></a>
## Volume hierarchy

All volumes have a parameter `mother` which contains the name of the volume to which they are attached. You can also pass a volume object to the `mother` parameter and Gate will extract its name from it. By default, a volume’s mother is the world volume (which has the name `world`). Gate creates a hierarchy of volumes based on each volume’s `mother` parameter, according to Geant4’s logic of hierarchically nested volumes. The volume hierarchy can be inspected with the function `opengate.managers.VolumeManager.dump_volume_tree` of the volume manager. Example:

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

<a id="utility-properties"></a>
## Utility properties

Volume objects come with several properties which allow you to extract information about the volume. The following description assumes that you have created a volume already, i.e.

``` python
import opengate as gate
sim = gate.Simulation()
mysphere = sim.add_volume('SphereVolume', name='mysphere')
```

You can use the following properties to obtain information about the volume `mysphere`: - `mysphere.volume_depth_in_tree`: this yields the depth in the hierarchy tree of volumes where *0* is the world, *1* is a volume attached to the world, *2* the first-level subvolume of another volume, and so forth. - `mysphere.world_volume`: returns the world volume to which this volume is linked through the volume hierarchy. Useful in a simulation with [parallel worlds](#parallel-worlds). - `mysphere.volume_type`: returns the volume type, e.g. “BoxVolume”, “BooleanVolume”, “ImageVolume”. Technically speaking, it yields the name of the volume’s class. - `mysphere.bounding_limits`: returns the corner coordinates (3 element list: (x,y,z)) of the bounding box of the volume - `mysphere.bounding_box_size`: returns the size of the bounding box along x, y, z

Note that the above properties are read-only - you cannot set their values.

<a id="materials"></a>
## Materials

From the simulation point of view, a material is a set of parameters describing its chemical composition and physical properties such as its density.

Geant4 defines a set of default materials which are also available in GATE. A prominent example is “G4_WATER”. The full list of Geant4 materials is available [here](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/Appendix/materialNames.html).

On top of that, Gate provides different mechanisms to define additional materials. One option is via a text file which can be loaded with

``` python
sim.volume_manager.add_material_database("GateMaterials.db")
```

All material names defined in the “GateMaterials.db” can then be used for any volume. Please check the file in `tests/data/GateMaterials.db` for the required format of database file.

A material can also be described using isotopes. An example is available in `tests/data/GateMaterials_Isotopes.db`. The format is similar to the one used for elements, but with the addition of a line starting with `[Isotopes]`.


<a id="parallel-worlds"></a>
## Parallel worlds

In Geant4, volumes must not overlap; any intersection between volumes can lead to undefined behavior since Geant4 cannot reliably determine which volume a particle belongs to. However, certain scenarios, such as those encountered in SPECT simulations with body-contour trajectories, require describing volumes that intersect. For example, simulating a patient represented by a voxelized CT image might result in an overlap with detector components. Such overlaps could produce inaccurate simulations due to ambiguity in volume assignments.

The concept of “parallel worlds” in Geant4 addresses this issue by allowing overlapping volumes to exist in separate, independent worlds. Each “world” operates without interference from the others, enabling accurate simulation while maintaining the required geometric relationships. When a particle is tracked in both volumes at the same time, the second world is chosen.

The following example demonstrates how to simulate a clinical scenario with a voxelized CT patient overlapping detector blocks using parallel worlds:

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

<a id="volume-voxelization"></a>
## Volume voxelization

Tools to convert any volume into voxelized image (a matrix of voxels) is provided. It is described in `Voxelization <voxelization>`.

<a id="examples-of-complex-geometries-linac-spect-pet-phantoms"></a>
## Examples of complex geometries: Linac, SPECT, PET, phantoms

Examples of complex nested geometries, partly relying on boolean and repeat operations, can be found in the subpackages `opengate.contrib.pet`, `opengate.contrib.spect`, `opengate.contrib.linacs`, `opengate.contrib.phantoms`. Also have a look at some of the tests that use these geometries, e.g. `test015` (iec phantom), `test019` (linac Elekta), `test028` (SPECT GE NM670), `test037` (Philips Vereos PET).


<!-- Source: user_guide_physics.rst -->


<a id="how-to-physics"></a>
# How to: Physics

The management of physics in Geant4 is rich and complex, with hundreds of options. OPENGATE proposes a subset of available options.

<a id="physics-list-and-decay"></a>
## Physics List and Decay

With GATE, you can (and should) use Geant4 physics lists, i.e. pre-defined sets of physics processes. You can set the physics list via the <span class="title-ref">physics_manager</span> like this:

``` python
sim = gate.Simulation()
# ...
sim.physics_manager.physics_list_name = 'QGSP_BERT_EMZ'
```

The default physics list is QGSP_BERT_EMV. You find more details about physics lists and processes in the detailed part of this used guide in section `physics-lists-details-label` and in the [Geant4 guide](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html).

You can use the following python command to get a list of all physics lists available in GATE:

``` python
print(sim.physics_manager.dump_available_physics_lists())
```

You can also activate additional sets of processes bundled in so-called "special physics constructors". To see which are available and which are active, use:

``` python
print(sim.physics_manager.special_physics_constructors)
```

If you want to activate one of them, say G4EmDNAPhysics, you add this line to your script:

``` python
sim.physics_manager.special_physics_constructors.G4EmDNAPhysics = True
```

<a id="radioactive-decay"></a>
## Radioactive Decay

Not all Geant4 physics lists include radioactive decay. If you want to enable radioactive decay regardless of the list, use:

``` python
sim.physics_manager.enable_decay = True
```

> [!IMPORTANT]
> This will **not** turn off radioactive decay if the physics list actually includes it. Think of the option as a light switch that turns on the light, but does not turn it off.

<a id="electromagnetic-parameters"></a>
## Electromagnetic Parameters

Specific electromagnetic parameters can be turned on or off like this:

``` python
sim.physics_manager.em_parameters.fluo = True
sim.physics_manager.em_parameters.auger = True
sim.physics_manager.em_parameters.auger_cascade = True
sim.physics_manager.em_parameters.pixe = True
sim.physics_manager.em_parameters.deexcitation_ignore_cut = True
```

<a id="production-cuts"></a>
## Production cuts

Geant4 allows you to tune the conditions under which it should actually produce anbd track secodnary particles, i.e. particles produced as the results of interactions of an existing particles with the target (or from fragmentation). More specifically, you can set the production cut in terms of range for a given particle. For example, a 10 mm cut applied to electrons means that secondary electrons are only produced if their energy gives them a range of at least 10 mm in the material where they are. As a rule of thumb: the higher the cut value the faster but also the less accurate the simulation.

You can set production cuts globally, i.e. apply them to the entire world, either like this:

``` python
sim.physics_manager.global_production_cuts.electron = 10 * gate.g4_units.mm
```

or like this:

``` python
sim.physics_manager.set_production_cut("world", "electron", 10 * gate.g4_units.mm)
```

Both of the above commands are equivalent.

If you want to apply a cut only to a certain volume, you can either do:

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
sim.physics_manager.set_production_cut("my_vol", "electron", 10 * gate.g4_units.mm)
```

or set the cut via the volume like this:

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
my_vol.set_production_cut("electron", 10 * gate.g4_units.mm)
```

Both of the above commands are equivalent.

> [!IMPORTANT]
> Geant4 only applies production cuts to electron, positrons, gammas, and protons. Use "all" instead of a specific particle to apply the cuts to all four particles.

Have a look at section `production-cuts-details-label` in the detailed part of this user guide for more information.

<a id="limit-the-step-size"></a>
## Limit the step size

Geant4 automatically determines the best step size to be used in given circumstances while it transports a particle. Generally speaking, if interactions are not likely to occur close to the current position of the particle, Geant4 takes a large step. If a next interaction is likely to occur close by the current position, the step size will be small. Clearly, this not only depends on the particle properties, but also on the material, e.g. on its density.

You can impose a maximum step size that Geant4 may use, e.g. to guarantee a certain level of accuracy, in a specific volume in your simulation. There are two equivalent ways to achieve this. You can either do:

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
sim.physics_manager.set_max_step_size(my_vol.name, 1 * gate.g4_units.mm)
```

or

``` python
my_vol = sim.add_volume("SphereVolume", name="my_vol")
my_vol.set_max_step_size(1 * gate.g4_units.mm)
```

Additionally, you need to tell GATE to which particles you want to apply the step limit. To apply the 1 mm limit to electrons and positrons, you need this line:

``` python
sim.physics_manager.set_user_limits_particles(['electron', 'positron'])
```

There are other user limits like ''maximum track length'' and ''minimium kinetic energy'', that are used in analogy to the ''maximum step size''. You can also use Regions if your geometry is complex. Have a look at the section `user-limits-details-label` in the detailed part of this user guide for more info.


<!-- Source: user_guide_sources.rst -->


<a id="how-to-sources"></a>
# How to: Sources

Sources are the objects that create the primary particles in a simulation. A GATE simulation can contain multiple sources at the same time.

Information about the available sources may be displayed with:

``` python
# Print all types of source
print(sim.dump_source_types())

# Print information about all sources
print(sim.dump_sources())
```

Look at the section `sources-detailed-label` in the detailed part of the user guide for a description of all available sources and their parameters.

<a id="how-to-add-a-source"></a>
## How to add a source

You can add a to the simulation like this:

``` python
sim = gate.Simulation()
# ...
source1 = sim.add_source('GenericSource', 'MyFirstSource')
source2 = sim.add_source('VoxelSource', 'MySecondSource')
```

<a id="how-to-set-the-number-of-primaries"></a>
## How to set the number of primaries

You will obviously want to specify how many primary particles the source should produce. The preferred way to do that is by specifying the activity, i.e. how many particles per time interval are produced. Continuing the example above:

``` python
source2.activity = 10 * gate.g4_units.Bq
```

The total number of particles is given by this activity and the length of the run timing interval(s) of the simulation. **Be default, a GATE simulation has one run timing interval that is 1 second long**. The source `source2` above will therefore produce (about) 10 particles on total. The activity is stochastic so it will be 10 on average.

In simulations with multiple run timing intervals, e.g. in moving geometries, the number of primary particles per run is the source activity times the length of each run timing interval.

Alternatively, you can specify the fixed number of primary particles to be generated, e.g.

``` python
source1.n = 100
```

Note, however, that certain functionality regarding simulations with multiple runs is currently not supported when sources specify the fixed number of particles as above.

<a id="how-to-position-the-source-in-space"></a>
## How to position the source in space

Geant4 creates primary particles *ex nihilo*, i.e. out of nothing anywhere in the simulation geometry. It is often convenient, however, to have a source follow a volume, e.g. if the source is actually inside the gantry of a linac in radiotherapy. Therefore, you can attach the source to a volume. For the `source2` from above, this would be:

``` python
my_gantry = sim.add_volume("BoxVolume", name="my_gantry")
source2.attached_to = my_gantry
```

Whenver the volume `my_gantry` moves, the source will move with it.

If you want the source itself to change from run to run, for example by using a different activity image in a `VoxelSource`, see `user_guide_dynamic_parametrisations`.


<!-- Source: user_guide_dynamic_parametrisations.rst -->


<a id="dynamic-parametrisations"></a>
# Dynamic parametrisations

Dynamic parametrisations provide a user-facing way to change parts of a simulation from one run to the next. They are used for dynamic geometry, such as moving or rotating volumes, and also for dynamic sources, such as a `VoxelSource` whose activity image changes over time.

The key idea is simple:

- a simulation is split into several internal runs,
- each run corresponds to one time interval,
- a dynamic object provides one value per run for each dynamic parameter.

<a id="run-timing-intervals"></a>
## Run timing intervals

The temporal structure of a dynamic simulation is defined by `sim.run_timing_intervals`.

Example:

``` python
sec = gate.g4_units.s

sim.run_timing_intervals = [
    (0.0 * sec, 0.5 * sec),
    (0.5 * sec, 1.0 * sec),
    (1.5 * sec, 2.0 * sec),
]
```

Each tuple corresponds to one Geant4 run. The intervals do not need to be continuous: gaps are allowed.

For dynamic parametrisations, the important rule is:

- if there are `N` run timing intervals, there must be `N` values for each dynamic parameter.

<a id="general-user-interface"></a>
## General user interface

Dynamic objects use the method:

``` python
obj.add_dynamic_parametrisation(...)
```

The arguments of this method are the dynamic parameters and their values for each run.

For example, a translation evolving over three runs could be specified as:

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

<a id="dynamic-geometry"></a>
## Dynamic geometry

<a id="moving-a-volume"></a>
### Moving a volume

Volumes can be moved dynamically by providing one translation per run:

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

<a id="rotating-a-volume"></a>
### Rotating a volume

Rotations follow the same pattern. One rotation matrix is provided per run:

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

<a id="dynamic-image-volumes"></a>
## Dynamic image volumes

`ImageVolume` also supports a dynamic `image` parameter. This allows, for example, the use of a 4D CT where the image changes from run to run.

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

<a id="dynamic-voxel-source"></a>
## Dynamic voxel source

`VoxelSource` supports a dynamic `image` parameter for the activity map. This means that the source distribution can change from one run to the next while keeping the same source object.

The image is used as a relative spatial activity distribution for position sampling. Scaling all voxel values by the same constant does not change the total emitted activity; it leaves the same normalized spatial distribution. The total source strength is controlled separately by `activity`, `half_life`, TAC parameters, or `n`.

Example:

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

<a id="aligning-activity-and-ct-images"></a>
### Aligning activity and CT images

When the activity image and the CT image share the same image coordinate system, the voxel source should usually be translated so that both image centers match in the GATE convention.

This can be done with:

``` python
source.position.translation = gate.image.get_translation_between_images_center(
    patient.image, "activity_0.mhd"
)
```

See also the voxel source reference page for additional details on image alignment.

<a id="automatic-changers"></a>
## Automatic changers

In the normal user workflow, no extra setup is needed beyond `add_dynamic_parametrisation(...)`. For supported dynamic parameters, GATE creates and configures the required runtime changer automatically.

So for most users, dynamic parametrisations are simply:

1.  define `sim.run_timing_intervals`,
2.  call `add_dynamic_parametrisation(...)`,
3.  provide one value per run.

Advanced users can also create custom changers manually, but this is typically not needed for standard moving-geometry or dynamic-voxel-source use cases.

<a id="per-run-output"></a>
## Per-run output

When a simulation contains dynamic components, it is often useful to retrieve actor outputs separately for each run.

Many outputs support this with:

``` python
actor_output.keep_data_per_run = True
```

This is particularly useful to inspect how a moving geometry or changing source affects the result from one run to the next.

<a id="see-also"></a>
## See also

- `user_guide_reference_simulation`
- `user_guide_reference_volumes`
- `user_guide_reference_sources_voxel_source`


<!-- Source: user_guide_actors.rst -->


<a id="how-to-actors-and-filters"></a>
# How to: Actors and Filters

> [!NOTE]
> This section is a general guide on how to use actors in GATE. A detailed description of all actors is here: `actors-label`.

<a id="introduction"></a>
## Introduction

The "Actors" are scorers that can store information during simulation, such as dose map or phase-space (like a "tally" in MCNPX). They can also be used to modify the behavior of a simulation without actually scoring any quantity. For example, the `~.opengate.actors.miscactors.KillActor` removes particles ad-hoc from tracking when they reach some defined regions. This is why GATE uses the term "actors" rather than "scorers".

In analogy to other components, an actor can be added to a simulation via the command `~.opengate.managers.ActorManager.add_actor`. Example:

``` python
import opengate as gate
sim = gate.Simulation()
dose_actor_patient = sim.add_actor("DoseActor", name="dose_actor_patient")
```

This creates a dose actor, adds it to the internal registry of actors of the simulation `sim` under the name ''dose_actor_patient'' dose and returns a python object that we chose to call `dose_actor_patient`. Note: The name passed as argument to the function `add_actor()` dose not need to match the variable name of the returned actor object, but it makes the script clearer. The actor in this example can be configured via the object `dose_actor_patient`.

<a id="attach-the-actor-to-a-volume"></a>
## Attach the actor to a volume

Many actors need to be attached to a certain volume in the simulation geometry because the actions of the actor are triggered when a particle enters, exits, or moved inside the volume, depending on the actor.

In the example above, you might want to attach the dose actor to an `~.opengate.geometry.volumes.ImageVolume` containing the patient anatomy via a CT image. You can achieve this with the parameter `~.opengate.actors.base.ActorBase.attached_to`. Continuing the above example:

``` python
import opengate as gate
sim = gate.Simulation()
dose_actor_patient = sim.add_actor("DoseActor", name="dose_actor_patient")
patient = sim.add_volume("ImageVolume", name="patient")
dose_actor_patient.attached_to = patient
```

<a id="filtering-actor-data"></a>
## Filtering Actor Data

You can attach filters to an actor to select which data should be processed or stored. For example, you might want a `PhaseSpaceActor` to record only Gamma particles, or a `DoseActor` to score dose only from electrons.

``` python
# Create the filter factory
F = gate.GateFilterBuilder()

# Define the filter: Accept only gammas with energy > 100 keV
my_filter = (F.ParticleName == "gamma") & (F.KineticEnergy > 100 * keV)

# Apply to the actor
dose_actor_patient.filter = my_filter
```

For a complete list of available attributes and logical operators, see `filters-label`.

<a id="auxiliary-attributes"></a>
## Auxiliary attributes

Auxiliary attributes are simulation-level attributes that are computed by tracking logic extending beyond the information natively available from the current Geant4 step alone. They are useful for quantities such as:

- how many times a given process has occurred so far along a track
- the last process seen in a given volume
- the last interaction position in a volume

In practice, an auxiliary attribute is first added to the simulation and configured, and can then be used by actors in the same way as other attributes.

Example: count how often Compton scattering occurred in a given volume and store the value in a `~.opengate.actors.digitizers.PhaseSpaceActor`:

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

``` python
F = gate.GateFilterBuilder()
phsp.filter = F(aux.name) > 0
```

This is especially useful when a quantity depends on the track history rather than only on the current step.

Some auxiliary attributes can also be used by non-ROOT-based actors internally through their C++ runtime getter API. From a user point of view, however, the main workflow is:

1.  add and configure the auxiliary attribute in the simulation
2.  use its name in an actor attribute list and/or a filter

<a id="actor-output"></a>
## Actor output

Many actors generate at least one kind of output. Some of them generate multiple outputs. The `~.opengate.actors.doseactors.DoseActor`, for example, can score deposited energy (`~.opengate.actors.doseactors.DoseActor.edep`), dose (`~.opengate.actors.doseactors.DoseActor.dose`), the uncertainty of the deposited energy (`~.opengate.actors.doseactors.DoseActor.edep_uncertainty`) and of the dose (`~.opengate.actors.doseactors.DoseActor.dose_uncertainty`), the number of deposits per voxels, (`~.opengate.actors.doseactors.DoseActor.counts`), and it can provide the density map on the same grid as used for scoring (`~.opengate.actors.doseactors.DoseActor.density`).

Other actors, e.g. many digitizers and the `~.opengate.actors.digitizers.PhaseSpaceActor`, only provide a single ROOT output, e.g. (`~.opengate.actors.digitizers.PhaseSpaceActor.root_output`).

You can configure the output of an actor in different ways, depending whether the actor has one or multiple outputs.

<a id="configure-the-output-filename"></a>
### Configure the output filename

<a id="actors-with-a-single-output"></a>
#### Actors with a single output

The `~.opengate.actors.digitizers.PhaseSpaceActor` has only a single output, namely a ROOT file.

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

``` python
from pathlib import Path
subfolder = Path('phsp')
phsp_actor1.output_filename = subfolder / 'phsp1.root'
phsp_actor2.output_filename = subfolder / 'phsp2.root'
```

This will create a subfolder ''phsp'' in your preferred output folder defined via `sim.output_dir = "/my/preferred/location/"` and save the ROOT files in there.

> [!NOTE]
> We highly recommend the pathlib library to work with paths. It makes things very easier and platform independent.

You can also decide not to write data to disk, if you wish so. In the above example, set `~.opengate.actors.digitizers.PhaseSpaceActor.write_to_disk` to `False`:

``` python
phsp_actor1.write_to_disk = False
```

<a id="actors-with-multiple-outputs"></a>
#### Actors with multiple outputs

If your actor handles more than one output, you can configure each output individually. The `~.opengate.actors.doseactors.DoseActor` is a good example. If you want to score deposited energy as well as dose and dose uncertainty, you can do this:

``` python
import opengate as gate
sim = gate.Simulation()
sim.output_dir = "/my/preferred/location/"

dose_actor_patient = sim.add_actor("DoseActor", name="dose_actor_patient")

dose_actor_patient.dose.active = True
dose_actor_patient.dose_uncertainty.active = True
```

This turns on dose and dose_uncertainty, which are inactive by default. Deposited energy scoring, `~.opengate.actors.doseactors.DoseActor.edep`, is always active.

You can specify the filename individually per output, e.g.

``` python
dose_actor_patient.edep.output_filename = "patient_deposited_energy.mhd"
dose_actor_patient.dose.output_filename = "patient_dose.mhd"
dose_actor_patient.dose_uncertainty.output_filename = "patient_dose_uncertainty.mhd"
```

or, you can set a filename via the actor:

``` python
dose_actor_patient = "dose_actor_patient.mhd"
```

In this latter case, GATE will automatically append a suffix to each output corresponding to the output name, i.e. ''dose_actor_patient-edep.mhd'', ''dose_actor_patient-dose.mhd'',m and ''dose_actor_patient-dose_uncertainty.mhd''.

<a id="accessing-output-data-via-file"></a>
### Accessing output data via file

The common way of accessing actor output is by opening the file(s) the actor wrote to your disk. To this end, the most convenient way to get the output path is to ask the actor.

In case your actor handles a single output, as for example the `~.opengate.actors.digitizers.PhaseSpaceActor`, you can do:

``` python
# this gives you an absolute path as a pathlib.Path object
path_to_root_file = phsp_actor1.get_output_path()
# if you need the string, do
path_to_root_file_string = str(path_to_root_file)
```

In case your actor handles multiple outputs, get the path for the output you want. For the `~.opengate.actors.doseactors.DoseActor`, for example:

``` python
path_to_dose = dose_actor_patient.dose.get_output_path()
path_to_dose_uncertainty = dose_actor_patient.dose_uncertainty.get_output_path()
```

<a id="accessing-output-data-via-directly-from-memory"></a>
### Accessing output data via directly from memory

The nice thing about GATE 10 is that your simulation actually runs in a python session. So you might might want to do some post-processing right after the end of your simulation. In this case, you can directly access the output data from your actor **without** reading any file from disk.

If your actor supports this, like e.g. the `~.opengate.actors.doseactors.DoseActor`, you can do:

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

The property `~.opengate.actors.actoroutput.UserInterfaceToActorOutputImage.image` is a shortcut specific to image-like output that is equivalent to

``` python
# these are ITK images
dose_image = dose_actor_patient.dose.get_data()
dose_uncertainty_image = dose_actor_patient.dose_uncertainty.get_data()
```

> [!NOTE]
> Currently, actors with ROOT output do not support access to the ROOT structure via memory. You have to load the file from disk, e.g. with `uproot`.

<a id="actor-output-in-simulations-with-multiple-runs"></a>
### Actor output in simulations with multiple runs

You simulation might have multiple internal runs (G4Runs), e.g. because part of the geometry is dynamic (moving volumes, 4D CT image). In this case, many actors can store the output data per run additionally to the output data corresponding to the entire simulation. To activate that for specific output, use:

``` python
dose_actor_patient.dose.keep_data_per_run = True
dose_actor_patient.dose_uncertainty.keep_data_per_run = True
```

Alternatively, you can apply the setting to all outputs of the actor:

``` python
dose_actor_patient.keep_data_per_run = True
print(dose_actor_patient.dose.keep_data_per_run)
print(dose_actor_patient.dose_uncertainty.keep_data_per_run)
```

To access data from a specific run, you need to use the `~.opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_data` method with the keyword argument `which`:

``` python
# This is the dose image from the second run because indexing starts at 0
dose_runindex_1 = dose_actor_patient.dose.get_data(which=1)
```

<a id="references-2"></a>
## References

<a id="common-parameters-and-functions"></a>
### Common parameters and functions

<div class="automethod">

opengate.managers.ActorManager.add_actor

</div>

<div class="automethod">

opengate.managers.ActorManager.remove_actor

</div>

<div class="autoproperty">

opengate.actors.base.ActorBase.attached_to

</div>

<div class="autoproperty">

opengate.actors.base.ActorBase.priority

</div>

<a id="actor-output-2"></a>
### Actor output

<div class="automethod">

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_data

</div>

<div class="automethod">

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.get_output_path

</div>

<div class="autoproperty">

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.output_filename

</div>

<div class="autoproperty">

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.write_to_disk

</div>

<div class="autoproperty">

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.keep_data_per_run

</div>

<div class="autoproperty">

opengate.actors.actoroutput.BaseUserInterfaceToActorOutput.active

</div>

<div class="autoproperty">

opengate.actors.digitizers.PhaseSpaceActor.root_output

</div>

<div class="autoproperty">

opengate.managers.Simulation.output_dir

</div>

<div class="autoproperty">

opengate.actors.digitizers.PhaseSpaceActor.output_filename

</div>

<div class="autoproperty">

opengate.actors.digitizers.PhaseSpaceActor.write_to_disk

</div>

<div class="autoproperty">

opengate.actors.actoroutput.UserInterfaceToActorOutputImage.image

</div>


<!-- Source: user_guide_fields.rst -->


<a id="how-to-electromagnetic-fields"></a>
# How to: Electromagnetic fields

GATE provides an interface to define electromagnetic fields within simulation volumes. Under the hood, GATE configures Geant4's field tracking machinery (equation of motion, Runge-Kutta stepper, chord finder) for you.

Fields are defined as standalone objects, then attached to one or more volumes with `~opengate.geometry.volumes.VolumeBase.add_field`. Each volume can hold at most one field. A single field object can be shared across multiple volumes.

<a id="quick-example"></a>
## Quick example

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

<a id="available-field-types"></a>
## Available field types

<a id="magnetic-fields"></a>
### Magnetic fields

**UniformMagneticField** -- Constant magnetic field throughout the volume. Uses the native Geant4 `G4UniformMagField` under the hood.

``` python
field = fields.UniformMagneticField(name="B_uniform")
field.field_vector = [0, 0, 2 * tesla]   # [Bx, By, Bz]
box.add_field(field)
```

**QuadrupoleMagneticField** -- Quadrupole magnetic field defined via a field gradient. Uses the native Geant4 `G4QuadrupoleMagField` under the hood.

``` python
field = fields.QuadrupoleMagneticField(name="B_quad")
field.gradient = 10 * tesla / m   # field gradient (T/m)
box.add_field(field)
```

**CustomMagneticField** -- Arbitrary magnetic field defined by a Python callback. The function receives `(x, y, z, t)` in Geant4 internal units and must return `[Bx, By, Bz]`.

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

<a id="electric-fields"></a>
### Electric fields

**UniformElectricField** -- Constant electric field. Uses the native Geant4 `G4UniformElectricField` under the hood.

``` python
volt = gate.g4_units.volt
m = gate.g4_units.m

field = fields.UniformElectricField(name="E_uniform")
field.field_vector = [1e6 * volt / m, 0, 0]   # [Ex, Ey, Ez]
box.add_field(field)
```

**CustomElectricField** -- Arbitrary electric field defined by a Python callback. The function receives `(x, y, z, t)` in Geant4 internal units and must return `[Ex, Ey, Ez]`.

``` python
def my_E_field(x, y, z, t):
    return [1e6 * volt / m, 0, 0]

field = fields.CustomElectricField(name="E_custom")
field.field_function = my_E_field
box.add_field(field)
```

<a id="electromagnetic-fields"></a>
### Electromagnetic fields

Combined magnetic and electric fields.

**CustomElectroMagneticField** -- Arbitrary combined field. The callback must return all six components `[Bx, By, Bz, Ex, Ey, Ez]`.

``` python
def my_EM_field(x, y, z, t):
    return [0, 1 * tesla, 0, 1e6 * volt / m, 0, 0]

field = fields.CustomElectroMagneticField(name="EM_custom")
field.field_function = my_EM_field
box.add_field(field)
```

<a id="integration-accuracy-parameters"></a>
## Integration accuracy parameters

All field types inherit the following parameters that control the numerical integration of the equation of motion. The defaults are suitable for most cases, but they can be tuned for better accuracy or performance.

| Parameter | Default | Description |
|----|----|----|
| `step_minimum` | 0.01 mm | Minimum step size for the chord finder. |
| `delta_chord` | 0.001 mm | Maximum sagitta (miss distance between the chord approximation and the true curved trajectory). |
| `delta_one_step` | 0.001 mm | Positional accuracy per integration step. |
| `delta_intersection` | 0.0001 mm | Positional accuracy at volume boundaries. |
| `min_epsilon_step` | 1e-7 | Minimum relative integration accuracy. |
| `max_epsilon_step` | 1e-5 | Maximum relative integration accuracy. |

Example:

``` python
field = fields.UniformMagneticField(name="B")
field.field_vector = [0, 0, 1 * tesla]
field.delta_chord = 0.01 * mm
field.step_minimum = 0.1 * mm
box.add_field(field)
```

<a id="attaching-fields-to-volumes"></a>
## Attaching fields to volumes

Use `~opengate.geometry.volumes.VolumeBase.add_field` to attach a field to a volume. The volume must already be added to the simulation.

``` python
box = sim.add_volume("Box", "my_box")
# ...configure box and define field
box.add_field(field)
```

**One field per volume.** Attempting to attach a second field raises an error.

**Shared fields.** The same field object can be attached to multiple volumes. This is useful when several volumes should have the same field configuration:

``` python
field = fields.UniformMagneticField(name="B_shared")
field.field_vector = [0, 0, 1 * tesla]
box1.add_field(field)
box2.add_field(field)
```

**Unique names.** Field names must be unique across the simulation. Two different field objects with the same name will raise an error.

**Propagation to daughter volumes.** A field attached to a volume automatically propagates to all of its daughter volumes. A daughter volume can override this by attaching its own field. In that case, the parent's field stops at the daughter's boundary and the daughter's field is used inside. This mirrors standard Geant4 behaviour.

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

<a id="visualizing-fields"></a>
## Visualizing fields

Geant4 can overlay field arrows on the visualization of the geometry. The Geant4 command is `/vis/scene/add/magneticField <arrow density> <arrow type>` (or `/vis/scene/add/electricField` for electric fields). It can be passed to GATE via the `visu_commands` parameter:

``` python
sim.visu = True
sim.visu_type = "qt"
sim.visu_commands.append("/vis/scene/add/magneticField 20 lightArrow")
```

<a id="performance-native-vs-custom-fields"></a>
## Performance: native vs custom fields

Native field types (`UniformMagneticField`, `UniformElectricField`, `QuadrupoleMagneticField`) are evaluated entirely in C++ by Geant4. They have no Python overhead and are the recommended choice when they match your use case.

Custom fields (`CustomMagneticField`, `CustomElectricField`, `CustomElectroMagneticField`) call a Python function for **every evaluation** of `GetFieldValue` during tracking. This means that the GIL is acquired and released on every call, which can significantly slow down the simulation, especially in multithreaded mode where all threads serialize through the Python callback.

**Recommendation:** Use native types whenever possible.

<a id="examples"></a>
## Examples

The field implementation is covered by the `test099_fields_*` tests in `opengate/tests/src/geometry/`. These tests can be used as examples of how to define and use fields in GATE. They include:

- `test099_fields_analytical_B` -- Uniform B field vs analytical cyclotron radius.
- `test099_fields_analytical_E` -- Uniform E field vs analytical energy gain.
- `test099_fields_custom_vs_native_B` -- Custom trampoline B vs native G4 (bit-identical).
- `test099_fields_custom_vs_native_E` -- Custom trampoline E vs native G4 (bit-identical).
- `test099_fields_serialization` -- Round-trip serialization for all non-custom types.
- `test099_fields_api` -- API guards.

<a id="class-reference"></a>
## Class reference

<div class="autoclass" members="" noindex="">

opengate.geometry.fields.FieldBase

</div>

<div class="autoclass" members="">

opengate.geometry.fields.UniformMagneticField

</div>

<div class="autoclass" members="">

opengate.geometry.fields.QuadrupoleMagneticField

</div>

<div class="autoclass" members="">

opengate.geometry.fields.CustomMagneticField

</div>

<div class="autoclass" members="">

opengate.geometry.fields.UniformElectricField

</div>

<div class="autoclass" members="">

opengate.geometry.fields.CustomElectricField

</div>

<div class="autoclass" members="">

opengate.geometry.fields.CustomElectroMagneticField

</div>

<div class="automethod">

opengate.geometry.volumes.VolumeBase.add_field

</div>


<a id="detailed-description-of-components"></a>
## Detailed description of components



<!-- Source: user_guide_reference_simulation.rst -->


<a id="details-simulation-object"></a>
# Details: Simulation object

You can configure the general behavior of your simulation via the parameters of the `opengate.managers.Simulation` object.

<a id="random-number-generator"></a>
## Random Number Generator

The random number generator used by Geant4 can be set with `sim.random_engine = "MersenneTwister"`. The default one is "MixMaxRng" and not "MersenneTwister" because it is recommended by Geant4 for multithreading.

You can set the seed of the random number generator with `sim.random_seed = 123456789` to any number. Fixing the seed means that the results will be identical if you run the same simulation twice, which can be useful for testing. There are some exceptions to that behavior, for example when using PyTorch-based GAN. By default, it is set to "auto", which means that the seed is randomly chosen.

<a id="run-and-timing"></a>
## Run and timing

The simulation can be split into several runs, each of them with a given time duration. This is used for example for simulations with a dynamic geometry, e.g. a rotating gantry or a breathing patient. Gaps between the intervals are allowed. By default, the simulation has only one run with a duration of 1 second.

See also `user_guide_dynamic_parametrisations` for the user-facing dynamic parametrisation interface used by moving geometries, dynamic image volumes, and dynamic voxel sources.

Splitting a simulation into multiple runs is faster than executing a simulation multiple times because Geant4 is initialized only once at the beginning.

In the following example, we define 3 runs, the first has a duration of half a second and starts at 0, the 2nd run goes from 0.5 to 1 second. The 3rd run starts later at 1.5 seconds and lasts 1 second.

``` python
sim.run_timing_intervals = [
    [0, 0.5 * sec],
    [0.5 * sec, 1.0 * sec],
    # Watch out: there is (on purpose) a 'hole' in the timeline
    [1.5 * sec, 2.5 * sec],
]
```

<a id="verbosity"></a>
## Verbosity

The **verbosity**, i.e., the messages printed on the screen, are controlled via various parameters:

- <div class="autoproperty">

  opengate.Simulation.verbose_level

  </div>

- <div class="autoproperty">

  opengate.Simulation.running_verbose_level

  </div>

- <div class="autoproperty">

  opengate.Simulation.g4_verbose

  </div>

- <div class="autoproperty">

  opengate.Simulation.g4_verbose_level

  </div>

- <div class="autoproperty">

  opengate.Simulation.g4_verbose_level_tracking

  </div>

- <div class="autoproperty">

  opengate.Simulation.visu_verbose

  </div>

<a id="visualisation"></a>
## Visualisation

You can enable **visualisation** with `sim.visu = True`.

GATE 10 can visualize your simulation is different ways, namely using the native Geant4 Qt-based visualization, or via vrml or gdml files. You can select the type of visualization with

<div class="autoproperty">

opengate.Simulation.visu_type

</div>

<a id="qt"></a>
### Qt

![image](../figures/visu_qt.png)

If you set <span class="title-ref">visu_type='qt'</span>, you can customize the Geant4 visualization commands with

<div class="autoproperty">

opengate.Simulation.visu_commands

</div>

> [!NOTE]
> When the simulation contains an `opengate.geometry.volumes.ImageVolume`, the visualization displays the middle slices of the image. See [test009](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test009_voxels_visu.py) (and others).

<a id="vrml"></a>
### VRML

![image](../figures/visu_vrml.png)

You can choose VRML visualization with `sim.visu_type = "vrml"`. Opengate uses `pyvista` for the GUI, so you need to install it with:

`pip install pyvista`

Alternatively, if you want to use an external VRML viewer, you can save a VRML file with `sim.visu_type = "vrml_file_only"`. In such cases, the GUI is not opened, and you do not need `pyvista`. In both cases, you need to set `sim.visu_filename = "geant4VisuFile.wrl"` to save the VRML file.

If you want to personalize the `pyvista` GUI, you can set `sim.visu_type = "vrml_file_only"` and execute your own code in your Python script. You can find an example in [test004_simple_visu_vrml](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/others/test004_simple_visu_vrml.py) .

<a id="gdml"></a>
### GDML

![image](../figures/visu_gdml.png)

With GDML visualization, you can only view the geometry, not the paths of the particles. It is enabled with `sim.visu_type = "gdml"`. GDML visualization needs to be enabled in Geant4 with `GEANT4_USE_GDML=ON` during the compilation, but you need to have `xerces-c` available on your computer (install it with yum, brew, or apt-get, ...).

Opengate uses `pyg4ometry` for the GUI, so you need to install it with:

`pip install pyg4ometry`

`pyg4ometry` uses opencascade libraries, so install opencascade with your package manager. If you want to use an external GDML viewer, you can save the visualization to a GDML file with `sim.visu_type = "gdml_file_only"`. In such cases, the GUI is not open, and you do not need `pyg4ometry`. In both cases, you need to set `sim.visu_filename = "geant4VisuFile.gdml"` to save the GDML file. You can find an example in [test004_simple_visu_gdml](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/others/test004_simple_visu_gdml.py) .

<a id="multithreading"></a>
## Multithreading

<div class="autoproperty">

opengate.Simulation.number_of_threads

</div>

> [!WARNING]
> The speedup is not optimal in all situations. First, it takes time to start a new thread, so if the simulation is short, MT does not bring any speedup. Second, if the simulation contains several runs (e.g., for moving volumes), the master thread will wait for all threads to terminate the run before starting another one. This synchronization takes time and impacts the speedup.

However, for other cases, MT is very efficient and brings almost linear speedups, at least for a "low" number of threads (we tested it with 8 threads on dose computation, leading to almost x8 time gain).

<a id="multiprocessing-advanced-use"></a>
## Multiprocessing (advanced use)

The Geant4 kernel can only be executed once per process and cannot be reused in the same process. Therefore, you can (normally) not call <span class="title-ref">sim.run()</span> twice in the same script.

This could be a problem in certain scenarios, e.g. when using interactive Python terminal (ipython) or Python notebooks, or when you would need to run a simulation multiple times from a single script. To overcome this limitation, the simulation can be executed in a separate process (different from the one where your script is running). All you need to do is to set <span class="title-ref">start_new_process=True</span> when running the simulation:

``` python
sim.run(start_new_process=True)
```

When this option is used, the Geant4 engine will be created and run in a separate process, which will be terminated after the simulation is finished. The output of the simulation will be copied back to the main process that called the `run()` method. This allows for the use of Gate in Python Notebooks, as long as this option is not forgotten.

<a id="user-hooks"></a>
## User hooks

TODO


<!-- Source: user_guide_reference_volumes.rst -->


<a id="details-volumes"></a>
# Details: Volumes

This section describes the different volumes available in GATE 10 and their parameters.

<a id="common-parameters"></a>
## Common parameters

Some of the parameters are common to **all** volumes, while others are specific to a certain type of volume. Given a volume `vol`, use `print(vol)` to display the volume’s parameters and their default values.

Common parameters are:

- `mother`: the name of the mother volume (`world` by default) in the hierarchy of volumes. Volumes are always positioned with respect to the reference frame of the mother volume and therefore moves with the mother volume.

- `material`: the name of the material that composes the volume, e.g. `G4_WATER`. See section `Materials <materials_section>`

- `translation`: list of 3 numerical values, e.g. `[0, 2*cm, 3*mm]`. It defines the translation of the volume with respect to the reference frame of the mother volume. Note: the origin of the reference frame is always at the center of the shape in Geant4.

- `rotation`: a 3x3 rotation matrix. Rotation of the volume with respect to the mother volume. We advocate the use of `scipy.spatial.transform.Rotation` to manage the rotation matrix.

- `color`: a list of 4 values (Red, Green, Blue, Opacity) between 0 and 1, e.g. `[1, 0, 0, 0.5]`. Only used when visualization is on.

- `style`: forced visualization style for this volume. Can be `'solid'`,  
  or `'wireframe'`. Otherwise or not set, the volume will be displayed according to global visualization style. Only available with qt.

<a id="image-volume"></a>
## Image volume

<a id="description"></a>
### Description

An image volumes is essentially a box filled with a voxelized volumetric (3D) image. The box containing the image behaves pretty much like a `opengate.geometry.volumes.BoxVolume` and its size is automatically adjusted to match the size of the input image. The image should be provided in a format readable by the *itk* package and the path to the image file is set via the parameter `image`. In general, we advocate the use of the mhd/raw file format, but other itk-compatible file formats can be used as well. The image must be 3D, with any pixel type (float, int, char, etc.).

From the simulation point of view, a voxel is like a small box through which particles need to be transported. Therefore, in order for Gate/Geant4 to make use of the image, the image values need to be mapped to materials to be associated with the corresponding voxel. To this end, you need to provide a lookup table via the parameter `voxel_materials`, which is a list of 3-item-lists, each defining a value range (half-closed interval) and the material name to be used. Take the following example:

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

The frame of reference of an Image is linked to the bounding box and treated like other Geant4 volumes, i.e. by default, the center of the image box is positioned at the origin of the mother volume’s frame of reference. Important: Currently, the origin provided by the input image (e.g. in the DICOM or mhd file) is ignored. If you want to place the Image volume according to the origin and rotation provided by the input image, you need to extract that information and set it via the `translation` and `rotation` parameters of the image volume. A future version of Gate 10 might provide an option to do this automatically. If you are motivated, you can implement that feature and contribute it to the opengate package.

There is a helper function `HounsfieldUnit_to_material` to create an interval-material list that can be used as input to the `voxel_materials` parameter, specifically for CT images expressed in Hounsfield Units:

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

The input parameters of the function `HounsfieldUnit_to_material` are 1) An existing simulation (here `sim`) 2) The density tolerance (in g/cm3) 3) The path to a file containing a list of reference *materials* 4) The path to a file containing a list of reference *densities*

Examples of such files can be found in the `opengate/tests/data` folder. See test `test009` as example.

<a id="reference"></a>
### Reference

<div class="autoclass">

opengate.geometry.volumes.ImageVolume

</div>

<a id="csg-volumes"></a>
## CSG Volumes

<a id="description-2"></a>
### Description

CSG volumes have a shape that can be analytically described and parametrised, such as a sphere, a cone, a box. GATE provides the CSG volumes implemented in Geant4. They can be repeated.

<a id="reference-2"></a>
### Reference

<div class="autoclass">

opengate.geometry.volumes.BoxVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.HexagonVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.ConsVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.PolyhedraVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.SphereVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.TrapVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.TrdVolume

</div>

<div class="autoclass">

opengate.geometry.volumes.TubsVolume

</div>

<a id="tesselated-mesh-volumes"></a>
## Tesselated (mesh) volumes

<a id="description-3"></a>
### Description

It is possible to create a tessellated volume shape based on a mesh file: STL, OBJ, OFF, CTK, … full list available at <https://github.com/nschloe/meshio>.

To create such a volume add a volume of type “Tesselated”. Please keep in mind, that no material information is provided, it has to be specified by the user. A Tesselated volume inherits the same basic options as other solids described above such as translation or rotation. A basic example how to import a Standard Triangle Language (STL) file into a geometry “MyTesselatedVolume” and assign the material G4_WATER to it can be found below. In order to verify the correct generation of the solid, one could look at the volume.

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

<a id="reference-3"></a>
### Reference

<div class="autoclass">

opengate.geometry.volumes.TesselatedVolume

</div>

<a id="repeated-volumes"></a>
## Repeated volumes

<a id="description-4"></a>
### Description

The first method, described in this section, is controlled via the `translation` and `rotation` parameters. To instruct Geant4 to repeat a volume in multiple locations, it is sufficient to provide a list of translation vectors to the volume parameter `translation`. Gate will make sure that a G4PhysicalVolume is created for each entry. Consequently, the length of the list of translations determines the number of copies. If only a single rotation matrix is provided as volume parameter `rotation`, this will be used for all copies. If each copies requires a separate individual rotation, e.g. when repeating volume around a circle, then the volume parameter `rotation` should receive a list of rotation matrices. Obviously, the number of rotations and translation should match.

Each volume copy corresponds to a G4PhysicalVolume in Geant4 with its own unique name. Gate automatically generates this name. It can be obtained from a given copy index (counting starts at 0) via the method

`opengate.geometry.volumes.RepeatableVolume.get_repetition_name_from_index`

. Or vice versa, the copy index can be obtained from the copy name via

`opengate.geometry.volumes.RepeatableVolume.get_repetition_index_from_name`

Gate comes with utility functions to generate translation and rotation parameters for common types of volume repetitions - see below.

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

There are utility functions that help you to generate lists of translations and rotations. For example:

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

``` python
import opengate as gate
help(gate.geometry.utility.get_grid_repetition)
help(gate.geometry.utility.get_circular_repetition)
```

You can also have a look at the `philipsvereos.py` and `siemensbiograph.py` examples in the `opengate/contrib/pet/` folder.

You are obviously free to generate your own list of translations and rotations to suit your needs and they do not need to be regularly spaced and/or follow any spatial pattern such as a grid or ring. Just remember that Geant4 does not allow volumes to overlap and make sure that repetitions to not geometrically interfere (overlap) with each other.

Volume repetitions controlled via the `translation` and `rotation` parameter are a convenient and generic way to construct a “not too large” number of repeated objects. In case of “many” repetitions, the Geant4 tracking engine can become slow. In that case, it is better to use parameterised volumes described in the next section. It is not easy to quantify “not too many” repetitions. Based on our experience, a few hundred is still acceptable, but you might want to check in your case. Note that, if the volume contains sub-volumes (via their `mother` parameter, everything will be repeated, albeit in an optimized and efficient way.

<a id="reference-4"></a>
### Reference

<div class="autofunction">

opengate.geometry.volumes.RepeatableVolume.get_repetition_name_from_index

</div>

<div class="autofunction">

opengate.geometry.volumes.RepeatableVolume.get_repetition_index_from_name

</div>

<a id="repeat-parametrised-volumes"></a>
## Repeat Parametrised Volumes

In some situations, the repeater concept explained in the previous section is not sufficient and can be inefficient when the number of repetitions is large. A specific example is a collimator for SPECT imaging containing a large number of holes. `opengate.geometry.volumes.RepeatParametrisedVolume` is an alternative repeated volume type which suits this use case. See this example:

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

<a id="reference-5"></a>
### Reference

<div class="autoclass">

opengate.geometry.volumes.RepeatParametrisedVolume

</div>

<a id="boolean-volumes"></a>
## Boolean volumes

<a id="description-5"></a>
### Description

Geant4 provides a mechanism to combine volumetric shapes (Solids in Geant4) into new ones via boolean operations, i.e. `union`, `intersection`, and `subtraction`. In GATE, the details of this mechanism are taken care of under the hood and the user can directly combine compatible volumes. For example:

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

Only the finally resulting volume `final_vol` is actually added to the simulation while the others are only created as intermediate steps of the contruction.

Note that not all volumes are compatible with boolean operations. For example, image volumes cannot be combined. You will receive an error message when trying to apply booelan operations to incompatible volumes.

Boolean operations are a great tool to build complex shapes. The phantoms in `opengate.contrib.phantoms` are good examples. Also have a look at [test016](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test016_bool_volumes.py) . Be aware, however, that the Geant4 user guide warns that very extensive use of boolean operations can slow down particle tracking speed.

<a id="reference-6"></a>
### Reference

<div class="autoclass">

opengate.geometry.volumes.BooleanVolume

</div>

<div class="autofunction">

opengate.geometry.volumes.unite_volumes

</div>

<div class="autofunction">

opengate.geometry.volumes.subtract_volumes

</div>

<div class="autofunction">

opengate.geometry.volumes.intersect_volumes

</div>


<!-- Source: user_guide_reference_actors.rst -->


<a id="details-actors"></a>
# Details: Actors

<a id="overview-types-of-actors"></a>
## Overview: Types of actors

<a id="hits-related-actors-digitizers"></a>
### Hits-related actors (digitizers)

GATE contains a number of actors that work on a per-hit or per-event basis. A hit in Geant4 refers to a single interaction, i.e. with an associated position, potentially deposited energy, etc. Historically, these actors were developed to mimic the digitization chain in nuclear imaging scanners and are therefore called <span class="title-ref">digitizers</span>, but they are actually just actors.

Digitizers can store rich information about the particle involved in the hit, e.g. the type of particle, the kinetic properties, position, as well as information about the hit itself.

Most digitizers can be enchained so that the output of one digitizer provides the input to the next one. The `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` is usually the first one in such a processing chain. It simply collects every hit that occurs in a certain volume and stores in a ROOT file.

The `~.opengate.actors.digitizers.PhaseSpaceActor` is actually a special case of the `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` that stores only certain hits in a volume, rather than all, e.g. the first hit.

Most of the other digitizers process data per event, i.e. one entry in the data is related to one primary particle. The ''compression'' from per-hit to per-event data is for example achieved by the `~.opengate.actors.digitizers.DigitizerAdderActor`.

Most digitizers create a ROOT file as output (except `~.opengate.actors.digitizers.DigitizerProjectionActor`, which outputs an image). The output can be written to disk with `my_digitizer.root_output.write_to_disk = True`.

If your simulation contains repeated volumes, you need to decide whether you allow a digitizer to be attached to them or not. You can do that via the parameter `~.opengate.actors.digitizers.DigitizerBase.authorize_repeated_volumes`: Set this to True to work with repeated volumes, such as in PET systems. However, for SPECT heads, you may want to avoid recording hits from both heads in the same file, in which case, set the flag to False.

<a id="simulationstatisticsactor"></a>
## SimulationStatisticsActor

<a id="description-6"></a>
### Description

The SimulationStatisticsActor actor is a very basic tool that allows counting the number of runs, events, tracks, and steps that have been created during a simulation. Most simulations should include this actor as it gives valuable information. The <span class="title-ref">stats</span> object contains the <span class="title-ref">counts</span> dictionary that contains all results.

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

<a id="reference-7"></a>
### Reference

<div class="autoclass">

opengate.actors.miscactors.SimulationStatisticsActor

</div>

<a id="killactor"></a>
## KillActor

<a id="description-7"></a>
### Description

The KillActor enables the user to "kill", i.e. to stop this particle tracking, during its first step in a defined volume where this actor is attached. The number of killed particle can be retrieved printing the actor object.

``` python
kill_actor = sim.add_actor("KillActor", "KillAct")
kill_actor.attached_to = kill_plane
print(kill_actor)

# Example: Kill only electrons with energy below 10 keV in the volume
F = gate.GateFilterBuilder(sim)
kill_actor.filter = (F.ParticleName == "e-") & (F.KineticEnergy < 10 * keV)
```

Refers to the [test064](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test064_kill_actor_mt.py) for more details.

<a id="reference-8"></a>
### Reference

<div class="autoclass">

opengate.actors.miscactors.KillActor

</div>

------------------------------------------------------------------------

<a id="doseactor"></a>
## DoseActor

<a id="description-8"></a>
### Description

The DoseActor scores the energy deposition (edep) or absorbed dose map in a given volume. The dose map is a 3D matrix parameterized with: size (number of voxels), spacing (voxel size), and translation (according to the coordinate system of the attached volume) and rotation. By default, the matrix is centered according to the volume center. Note that this virtual scoring grid is independent of a potential geometric grid (e.g. simulation using a voxelized CT image as geometry). The dose map may also have singleton dimensions (dose.size values with 1) reducing its effecctive dimension.

A sample code to score the energy deposition (default) is shown below. Let's assume a geometry of type box with name "waterbox" is already defined and is `[200, 200, 200] * mm` big. The dose actor output would now cover the entire size of the "waterbox" and has the same center.

``` python
dose_act_obj = sim.add_actor("DoseActor", "dose_act_obj")
dose_act_obj.output_filename = "test008-edep.mhd"
dose_act_obj.attached_to = "waterbox"
dose_act_obj.size = [100, 100, 100]
mm = gate.g4_units.mm
dose_act_obj.spacing = [2 * mm, 2 * mm, 2 * mm]
```

Adding following lines

``` python
dose_act_obj.dose.active = True
dose_act_obj.dose_uncertainty.active = True
dose_act_obj.edep_uncertainty.active = True
```

to the dose actor object will trigger an additional image scoring the dose. The uncertainty tag will additionally provide an uncertainty image for each of the scoring quantities. Set user_output.edep.active False to disable the edep computation and only return the dose.

**Setting and Evaluating the Statistical Uncertainty Goal**

This section demonstrates how to monitor and enforce a statistical uncertainty goal during a Monte Carlo simulation, particularly in dose simulations using GATE10. It includes how to define the uncertainty criteria, how often to check it, and how to evaluate the final result based on the deposited energy distribution.

To ensure simulation efficiency, we may wish to stop early when a target uncertainty (e.g., 5%) is reached in the high-dose (high-edep) region.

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

``` python
dose.uncertainty_goal = unc_goal # 0.05
dose.uncertainty_first_check_after_n_events = 0.01 * n_planned # check statistical uncertainty every 1 MBq particles
dose.uncertainty_top_voxels_count = n_top_voxels # 20
dose.uncertainty_voxel_edep_threshold = thresh_voxel_edep_for_unc_calc # 0.7
```

Uncertainty is computed only in high-deposition voxels to focus on the clinically relevant region:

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

At the end of the simulation, the actual mean uncertainty and the number of events used are reported:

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

Like any image, the output dose map will have an origin, spacing and orientation. By default, it will consider the coordinate system of the volume it is attached to, so at the center of the image volume. The user can manually change the output origin using the option <span class="title-ref">output_origin</span> of the DoseActor. Alternatively, if the option <span class="title-ref">img_coord_system</span> is set to <span class="title-ref">True</span>, the final output origin will be automatically computed from the image the DoseActor is attached to. This option calls the function <span class="title-ref">get_origin_wrt_images_g4_position</span> to compute the origin.

![image](../figures/image_coord_system.png)

Several tests depict the usage of DoseActor: test008, test009, test021, test035, etc. The following would translate and rotate the scored image:

``` python
from scipy.spatial.transform import Rotation
mm = gate.g4_units.mm
dose_act_obj.translation = [2 * mm, 3 * mm, -2 * mm]
dose_act_obj.rotation = Rotation.from_euler("y", 90, degrees=True).as_matrix()
```

In this example a uniform scoring object was created for simplicity. To test trans- and rotations, non-uniform sized and spaced voxelized image are highly encouraged.

The DoseActor has the following output:

- `~.opengate.actors.doseactors.DoseActor.edep`
- `~.opengate.actors.doseactors.DoseActor.edep_uncertainty`
- `~.opengate.actors.doseactors.DoseActor.dose`
- `~.opengate.actors.doseactors.DoseActor.dose_uncertainty`
- `~.opengate.actors.doseactors.DoseActor.counts`
- `~.opengate.actors.doseactors.DoseActor.density`

Note: to report dose and uncertainty in radiation therapy, please refer to TG-268 report : <https://aapm.onlinelibrary.wiley.com/doi/10.1002/mp.12702>

<a id="reference-9"></a>
### Reference

<div class="autoclass">

opengate.actors.doseactors.DoseActor

</div>

<div class="autoproperty">

opengate.actors.doseactors.DoseActor.edep

</div>

<div class="autoproperty">

opengate.actors.doseactors.DoseActor.edep_uncertainty

</div>

<div class="autoproperty">

opengate.actors.doseactors.DoseActor.dose

</div>

<div class="autoproperty">

opengate.actors.doseactors.DoseActor.dose_uncertainty

</div>

<div class="autoproperty">

opengate.actors.doseactors.DoseActor.counts

</div>

<div class="autoproperty">

opengate.actors.doseactors.DoseActor.density

</div>

<a id="letactor"></a>
## LETActor

<a id="description-9"></a>
### Description

The LET Actor scores the fluence- (also referred to as track-) or dose averaged LET within a volume using a voxelizing parametrization identical to the Dose Actor. Hence, see the Dose Actor documentation for spatial commands like image resolution, origin etc. - the same commands apply for the LET Actor.

> [!NOTE]
> In most use cases of LET in literature, only a subset of particles is considered for the calculation of averaged LET, e.g. in proton radiotherapy, where often only protons are considered. Therefore, the LET actor often goes along with a particle filter. See [test050](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test050_let_actor_letd_mt.py) as an example.

> [!NOTE]
> Refer to test050 for a current example.

<a id="reference-10"></a>
### Reference

<div class="autoclass">

opengate.actors.doseactors.LETActor

</div>

<a id="reactor"></a>
## REActor

<a id="description-10"></a>
### Description

The REActor scores the dose-averaged relative effectiveness (RE) map within a given volume, according to [Herrmann et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21626919/). Spatial options are identical to those of `~.opengate.actors.doseactors.DoseActor`.

> [!NOTE]
> Refer to [test087_beam_quality_actor_re](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test087_beam_quality_actor_re.py) for a current example.

The actor reads a lookup table of RE values as a function of particle and kinetic energy, by <span class="title-ref">lookup_table_path</span>. The kinetic energy can be in the unit of either MeV/u or MeV, while remaining consistent with <span class="title-ref">energy_per_nucleon</span> option.

> [!NOTE]
> Particle species with atomic number from 1 to 10 are supported.

The actor has the following outputs:

- `~.opengate.actors.doseactors.REActor.RE_mix`

<a id="reference-11"></a>
### Reference

<div class="autoclass">

opengate.actors.doseactors.REActor

</div>

<div class="autoproperty">

opengate.actors.doseactors.REActor.RE_mix

</div>

<a id="rbeactor"></a>
## RBEActor

<a id="description-11"></a>
### Description

The RBEActor scores the relative biological effectiveness (RBE) map within a given volume. Spatial options are identical to those of `~.opengate.actors.doseactors.DoseActor`. The available values for the <span class="title-ref">model</span> option are: <span class="title-ref">mMKM</span>, <span class="title-ref">LEM1lda</span>.

- **mMKM**: The implementation of modified microdosimetric kinetic model (mMKM) was based on [Inaniwa et al., 2010](https://doi.org/10.1088/0031-9155/55/22/008). The actor reads a lookup table of saturation-corrected dose-averaged specific energy (z\*\_1D) values by <span class="title-ref">lookup_table_path</span>.
- **LEM1lda**: The implementation of local effect model I with low dose approximation (LEM1lda) was based on [Krämer and Scholz, 2006](https://doi.org/10.1088/0031-9155/51/8/001). The actor reads a lookup table of initial slope (alpha_z) values by <span class="title-ref">lookup_table_path</span>.

The format requirement of the lookup table is identical to that in `~.opengate.actors.doseactors.REActor`. By default, the actor uses the radiosensitivity parameters of aerobic <span class="title-ref">HSG</span> cells. In order to calculate RBE using the radiosentivity parameters of <span class="title-ref">Chordoma</span>, the user should specify by the <span class="title-ref">cell_type</span> option.

| Available cell types | alpha_ref | beta_ref |
|----------------------|-----------|----------|
| HSG                  | 0.764     | 0.0615   |
| Chordoma             | 0.1       | 0.05     |

The actor has the following outputs:

- `~.opengate.actors.doseactors.RBEActor.rbe` (if <span class="title-ref">write_RBE_dose_image</span> is set to <span class="title-ref">True</span>, which is the default setting)
- `~.opengate.actors.doseactors.RBEActor.rbe_dose` (if <span class="title-ref">write_RBE_dose_image</span> is set to <span class="title-ref">True</span>, which is the default setting)
- `~.opengate.actors.doseactors.RBEActor.alpha_mix`
- `~.opengate.actors.doseactors.RBEActor.beta_mix` (if <span class="title-ref">model</span> is set to <span class="title-ref">LEM1lda</span>)

The user can refer to [test087_beam_quality_actor_rbe_mMKM](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test087_beam_quality_actor_rbe_mMKM_mt.py) for an example. The test case simulates the central RBE profile (shown in the following figure) and alpha_mix profile of a quasi-monoenergetic carbon ion beam in water, using the <span class="title-ref">mMKM</span> model and z\*\_1D lookup table generated with SURVIVAL ([Manganaro et al., 2018](https://doi.org/10.1088/1361-6560/aab697)). The "reference" RBE profile was simulated using the same configurations, but better statistics (1e5 primaries). The "filter" `~.opengate.actors.doseactors.DoseActor.edep` profile is shown in arbituary unit to indicate the Bragg peak position, up to which the evaluation is conducted.

![image](../figures/test087-RBE_rbe_test.png)

> [!NOTE]
> This test case serves as a reference and does not prescribe specific choices or computations of lookup tables. A publication on the validation of `~.opengate.actors.doseactors.RBEActor` is planned.

<a id="reference-12"></a>
### Reference

<div class="autoclass">

opengate.actors.doseactors.RBEActor

</div>

<div class="autoproperty">

opengate.actors.doseactors.RBEActor.rbe

</div>

<div class="autoproperty">

opengate.actors.doseactors.RBEActor.rbe_dose

</div>

<div class="autoproperty">

opengate.actors.doseactors.RBEActor.alpha_mix

</div>

<div class="autoproperty">

opengate.actors.doseactors.RBEActor.beta_mix

</div>

<a id="fluenceactor"></a>
## FluenceActor

<a id="description-12"></a>
### Description

This actor scores the particle fluence on a voxel grid, essentially by counting the number of particles passing through each voxel. When a particle enters a voxel, it records either the counts or the kinetic energy of the incoming particle. If a particle is created within a voxel of the geometry to which the Fluence Actor is attached, this particle is not counted as part of the incoming flux for that voxel. A basic example of its usage is provided below:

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

``` python
fluence_actor.score_by_process = True
```

The activation of the squared counts (and energies) and their associated uncertainty maps is handled automatically, according to the global settings defined by the user for counts and energy scoring.

<a id="reference-13"></a>
### Reference

<div class="autoclass">

opengate.actors.doseactors.FluenceActor

</div>

<a id="depositedchargeactor"></a>
## DepositedChargeActor

<a id="description-13"></a>
### Description

The DepositedChargeActor accumulates the net electric charge deposited in a volume during a simulation. The result is expressed in elementary-charge units (Geant4's `eplus`).

Charge is counted at track endpoints: when a charged track is *born* inside the attached volume, its charge is subtracted from the running total; when a charged track *dies* inside the volume, its charge is added. This counting method is robust with respect to nested geometries and to particles whose tracks end mid-volume from range cuts or in-flight interactions. Each contribution is weighted by the track weight, so totals remain correct under biasing or weighted sources.

Two quantities are accumulated in parallel:

> - `deposited_nominal_charge`: uses the PDG charge from `G4ParticleDefinition::GetPDGCharge`.
> - `deposited_dynamic_charge`: uses the effective charge from `G4DynamicParticle::GetCharge`, which accounts for the ionisation state of heavy ions.

For leptons and ordinary protons the two are identical. They diverge only when a track's effective charge differs from its nominal charge, e.g. for partially-stripped ions.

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

> [!NOTE]
> Nested geometries are treated as a partition of space: the charge scored in a mother volume does **not** include the contribution from its daughters. To score the daughter region, attach a second `DepositedChargeActor` to the daughter, so that the totals from both actors add up to the charge deposited in the mother's full geometric extent.

> [!NOTE]
> For repeated volume placements, the actor will score the total charge deposited across all instances of the volume.

<a id="reference-14"></a>
### Reference

<div class="autoclass">

opengate.actors.miscactors.DepositedChargeActor

</div>

<a id="tledoseactor"></a>
## TLEDoseActor

<a id="description-14"></a>
### Description

This is a variant of the normal `~.opengate.actors.doseactors.DoseActor` which scores dose due to low-energy gammas through a Track Length Estimator (TLE) formulation. Most options and outputs are identical to those of the `~.opengate.actors.doseactors.DoseActor`.

It is based on the work of [Baldacci et al., 2014](https://doi.org/10.1016/j.zemedi.2014.04.001). It is designed to model a photon population instead of treating each photon as an isolated stochastic energy-deposition event. This enables efficient and accurate dose calculation by allowing a single photon track to contribute dose continuously along its path.

**How It Works** During a step, where a typical photon would interact and deposit its energy stochastically, a TLE photon deposits dose based on the material's mass energy-absorption coefficient (`mu_en`) and the step length. This implies a local dose deposition at the voxel scale, even though secondary electrons are emitted. The actor does not replace Geant4 tracking; it changes how dose is scored for tracks that enter the TLE mode.

Since the database does not take into account the radiative part during the TLE energy-deposition calculation, this method is applied to all photons, whether originating from the primary source or from secondary radiative processes. This approach offers a computationally efficient alternative to traditional dose calculation methods.

**Energy Threshold Option** A key feature of the TLE actor is the ability to activate or deactivate the TLE mechanism according to user-defined criteria:

- no threshold
- photon energy threshold
- maximum-range threshold
- average-range threshold

This provides flexibility in simulations, allowing users to tailor the behavior of the TLE actor to the energy ranges and materials of interest.

Here is a classical way to use the TLEDoseActor:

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

<a id="reference-15"></a>
### Reference

<div class="autoclass">

opengate.actors.doseactors.TLEDoseActor

</div>

<a id="voxeldepositactor"></a>
## VoxelDepositActor

This is a common base class used by the actors that scored quantities deposited on voxel grid like the `~.opengate.actors.doseactors.DoseActor`, `~.opengate.actors.doseactors.LETActor`, `~.opengate.actors.doseactors.FluenceActor`, `~.opengate.actors.doseactors.TLEDoseActor`.

> [!IMPORTANT]
> You cannot use this actor directly in your simulation.

<a id="phasespaceactor"></a>
## PhaseSpaceActor

<a id="description-15"></a>
### Description

A PhaseSpaceActor stores any set of particles reaching a given volume during the simulation. The list of attributes that are kept for each stored particle can be specified by the user.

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

The output is a ROOT file that contains a tree. It can be analyzed, for example, with <span class="title-ref">uproot</span>.

By default, the PhaseSpaceActor stores information about particles entering the volume. This behavior can be modified by the following options:

``` python
phsp.steps_to_store = "entering"  # this is the default
phsp.steps_to_store = "entering exiting first"  # other options (combined)
phsp.steps_to_store = "all"   # all steps (including secondary particles)
```

If `steps_to_store` includes `"exiting"` and `attached_to` contains multiple volumes, the actor resolves the exit condition independently for each attached physical volume. This allows repeated volumes and attached volumes with different mothers to be handled consistently.

The option “first” stores the particle information when it enters the volume to which the actor is attached for the first time. The variables to be used are the PrePosition, PreDirection, etc.

The option “entering” stores the particle information whenever it is at the boundary between the surrounding environment (world, another volume) and the volume to which the actor is attached. The variables to be used are the PrePosition, PreDirection, etc. For example: if a particle enters the volume only once, its information is stored only once; the option entering is equal to the option first. If a particle passes through a volume, performs n scattering outside of it, and re-enters the volume, its entry information will be stored n times. If a particle interacts with the volume interfaces without exiting the volume (e.g., the reflection of optical photons), the actor will store all instances when the particle is at the boundary (all reflections are stored).

The option “exiting” stores the particle information whenever, starting from within the volume, it is at the boundary between the volume to which the actor is attached and the surrounding environment (world, another volume). The variables to be used are the PostPosition, PostDirection, etc.

The option “all” stores the particle information for every step in the volume, including secondary particles generated in the volume. If you want to track all steps for both primary and secondary particles, use this option.

When using local coordinates such as `PrePositionLocal` or `PostPositionLocal` with multiple `attached_to` volumes, each stored position is expressed in the local frame of the volume touched by that step. To interpret these entries afterwards, it is useful to also store a volume-identifying attribute such as `PreStepUniqueVolumeID` or `PostStepUniqueVolumeID`. For simpler cases, `TrackVolumeName` together with `PreStepVolumeCopyNo` or `PostStepVolumeCopyNo` can also help distinguish the contributing volumes. If uniquely meaningful local coordinates are important for the analysis, it is often simpler to attach one `PhaseSpaceActor` per volume rather than combining several `attached_to` volumes in the same actor.

<a id="reference-16"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.PhaseSpaceActor

</div>

<a id="digitizerhitscollectionactor"></a>
## DigitizerHitsCollectionActor

The `~.opengate.actors.digitizers.DigitizerHitsCollectionActor` collects hits occurring in a given volume (or its daughter volumes). Every time a step occurs in the volume, a list of attributes is recorded. The list of attributes is defined by the user:

``` python
hc = sim.add_actor('DigitizerHitsCollectionActor', 'Hits')
hc.attached_to = ['crystal1', 'crystal2']
hc.output_filename = 'test_hits.root'
hc.attributes = ['TotalEnergyDeposit', 'KineticEnergy', 'PostPosition',
                 'CreatorProcess', 'GlobalTime', 'VolumeName', 'RunID', 'ThreadID', 'TrackID']
```

In this example, the actor is attached to (attached_to option) several volumes (crystal1 and crystal2 ) but most of the time, one single volume is sufficient. This volume is important: every time an interaction (a step) is occurring in this volume, a hit will be created. The list of attributes is defined with the given array of attribute names. The names of the attributes are as close as possible to the Geant4 terminology. They can be of a few types: 3 (ThreeVector), D (double), S (string), I (int), U (unique volume ID, see DigitizerAdderActor section). The list of available attributes is defined in the file <span class="title-ref">GateDigiAttributeList.cpp</span> and can be printed with:

``` python
import opengate_core as gate_core
am = gate_core.GateDigiAttributeManager.GetInstance()
print(am.GetAvailableDigiAttributeNames())
```

> [!WARNING]
> KineticEnergy, Position and Direction are available for PreStep and for PostStep, and there is a “default” version corresponding to the legacy Gate (9.X).

| Pre version      | Post version      | default version     |
|------------------|-------------------|---------------------|
| PreKineticEnergy | PostKineticEnergy | KineticEnergy (Pre) |
| PrePosition      | PostPosition      | Position (Post)     |
| PreDirection     | PostDirection     | Direction (Post)    |

Attribute correspondence with Gate 9.X for Hits and Singles:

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

At the end of the simulation, the list of hits can be written as a root file and/or used by subsequent digitizer modules (see next sections). The Root output is optional, if the output name is None nothing will be written. Note that, like in Gate, every hit with zero deposited energy is ignored. If you need them, you should probably use a PhaseSpaceActor. Several tests using DigitizerHitsCollectionActor are proposed: test025, test028, test035, etc.

The actors used to convert some <span class="title-ref">hits</span> to one <span class="title-ref">digi</span> are <span class="title-ref">DigitizerHitsAdderActor</span> and <span class="title-ref">DigitizerReadoutActor</span> (see next sections).

![image](../figures/digitizer_adder_readout.png)

<a id="reference-17"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerHitsCollectionActor

</div>

> [!NOTE]
> The `ProcessDefinedStepInVolumeAttribute` "hidden actor" was recently (May 2026) replaced by the `auxiliary` actor. These docs will get corresponding updates soon.

<a id="processdefinedstepinvolumeattributelegacy"></a>
## ProcessDefinedStepInVolumeAttributeLegacy

<a id="description-16"></a>
### Description

This is a helper class used to define a custom attribute for hits-related actors (such as `~.opengate.actors.digitizers.PhaseSpaceActor` or `~.opengate.actors.digitizers.DigitizerHitsCollectionActor`).

It creates a new integer attribute that **counts** the number of times a particle has undergone a specific physics process (e.g. Compton, Rayleigh) within a specific volume.

- **Value:** The attribute contains the cumulative number of interactions of the defined type that the track has experienced in the volume up to the current step.

This is useful for analyzing particle history, for example, to determine how many times a detected photon has scattered in a collimator or patient.

<a id="usage"></a>
### Usage

To use it, you must instantiate the class with the simulation object, the process name (as defined in Geant4), and the volume name. The instance provides a `.name` property that must be added to the actor's attribute list.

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

<a id="filtering"></a>
### Filtering

Once defined, this custom attribute behaves like any other standard attribute (e.g. `KineticEnergy`). This means you can use it in a filter to select specific particles.

``` python
# Create a filter using the custom attribute name
# Example: Keep only particles that have undergone at least one Compton scatter in the waterbox
F = gate.GateFilterBuilder(sim)
phsp.filter = F(att_compt.name) > 0
```

> [!NOTE]
> \* **Process Name:** Must match the internal Geant4 process name (e.g., `compt`, `phot`, `Rayl`, `eBrem`). \* **Volume Name:** Must be the name of a volume existing in the simulation.

<a id="digitizeradderactor"></a>
## DigitizerAdderActor

<a id="description-17"></a>
### Description

This actor groups the hits per different volumes according to the option <span class="title-ref">group_volume</span> (by default, this is the deeper volume that contains the hit). All hits occurring in the same event in the same volume are gathered into one single digi according to one of two available policies:

- **EnergyWeightedCentroidPosition**:
  - The final energy (<span class="title-ref">TotalEnergyDeposit</span>) is the sum of all deposited energy.
  - The position (<span class="title-ref">PostPosition</span>) is the energy-weighted centroid position.
  - The time (<span class="title-ref">GlobalTime</span>) is the time of the earliest hit.
- **EnergyWinnerPosition**:
  - The final energy (<span class="title-ref">TotalEnergyDeposit</span>) is the energy of the hit with the largest deposited energy.
  - The position (<span class="title-ref">PostPosition</span>) is the position of the hit with the largest deposited energy.
  - The time (<span class="title-ref">GlobalTime</span>) is the time of the earliest hit.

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

<a id="reference-18"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerAdderActor

</div>

<a id="digitizerreadoutactor"></a>
## DigitizerReadoutActor

<a id="description-18"></a>
### Description

This actor is similar to the `~.opengate.actors.digitizers.DigitizerAdderActor`, with one additional option: the resulting positions of the digi are set at the center of the defined volumes (discretized). The option `~.opengate.actors.digitizers.DigitizerReadoutActor.discretize_volume` indicates the volume name where the discrete position will be taken.

``` python
sc = sim.add_actor("HitsReadoutActor", "Singles")
sc.input_digi_collection = "Hits"
sc.group_volume = stack.name
sc.discretize_volume = crystal.name
sc.policy = "EnergyWeightedCentroidPosition"
```

Examples are available in test 037.

<a id="reference-19"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerReadoutActor

</div>

<a id="digitizerblurringactor"></a>
## DigitizerBlurringActor

<a id="description-19"></a>
### Description

This module applies blurring to an attribute, such as time or energy. The method can be Gaussian, InverseSquare, or Linear:

For Gaussian blurring, specify the sigma or FWHM with <span class="title-ref">blur_sigma</span> or <span class="title-ref">blur_fwhm</span>.

For InverseSquare blurring, specify the reference energy value with <span class="title-ref">blur_reference_value</span> and the FWHM (at the reference energy) with <span class="title-ref">blur_resolution</span> (equation TBD).

For Linear blurring, specify <span class="title-ref">blur_reference_value</span>, <span class="title-ref">blur_slope</span>, and <span class="title-ref">blur_reference_value</span> (equation TBD).

``` python
bc = sim.add_actor("DigitizerBlurringActor", "Singles_with_blur")
bc.output_filename = "output.root"
bc.input_digi_collection = "Singles_readout"
bc.blur_attribute = "GlobalTime"
bc.blur_method = "Gaussian"
bc.blur_fwhm = 100 * ns
```

<a id="reference-20"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerBlurringActor

</div>

<a id="digitizerspatialblurringactor"></a>
## DigitizerSpatialBlurringActor

<a id="description-20"></a>
### Description

> The blurring operation may cause points to fall outside the volume. If you want to forbud this, use the <span class="title-ref">keep_in_solid_limits</span> option. This will push the hits back to the closest edge of the crystal. Alternatively the <span class="title-ref">use_truncated_Gaussian</span> option can be used with <span class="title-ref">keep_in_solid_limits</span> to recreate a more realistic scenario. This option changes the common Gaussian distribution to a new truncated Gaussian that preserves the standard deviation of the distribution within the crystal. This variation is paramount when using big crystals with spatial resolution, since it is the only way to preserve the original standard deviation of the reconstructed distribution. This is useful for monolithic crystals, but should not be used for pixelated crystals.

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

<a id="reference-21"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerSpatialBlurringActor

</div>

<a id="digitizerenergywindowsactor"></a>
## DigitizerEnergyWindowsActor

<a id="description-21"></a>
### Description

The `~.opengate.actors.digitizers.DigitizerEnergyWindowsActor` is used in both PET and SPECT simulations to define energy windows that filter particles by energy range. This helps to reduce noise and select relevant events.

For PET, the window is centered around the 511 keV annihilation photon:

``` python
# EnergyWindows for PET
ew = sim.add_actor("DigitizerEnergyWindowsActor", "EnergyWindows")
ew.attached_to = hc.attached_to
ew.input_digi_collection = "Singles"
ew.channels = [{"name": ew.name, "min": 425 * keV, "max": 650 * keV}]  # 511 keV window
ew.output_filename = root_name
```

For SPECT, the windows can be more complex, with multiple channels:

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

<a id="reference-22"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerEnergyWindowsActor

</div>

<a id="digitizerprojectionactor"></a>
## DigitizerProjectionActor

<a id="description-22"></a>
### Description

The `~.opengate.actors.digitizers.DigitizerProjectionActor` generates 2D projections from digitized particle hits in SPECT or PET simulations. It takes input collections and creates a projection image based on predefined grid spacing and size.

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

<a id="reference-23"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerProjectionActor

</div>

<a id="digitizerefficiencyactor"></a>
## DigitizerEfficiencyActor

<a id="description-23"></a>
### Description

This module simulates detection with non-100% efficiency, which can be set as a float between 0 and 1 (where 1 means all digis are stored). For each digi, a random number determines if the digi is kept.

``` python
ea = sim.add_actor("DigitizerEfficiencyActor", "Efficiency")
ea.input_digi_collection = "Hits"
ea.efficiency = 0.3
```

Refer to [test057](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test057_digit_efficiency.py) for more details.

<a id="reference-24"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerEfficiencyActor

</div>

<a id="digitizerpileupactor"></a>
## DigitizerPileupActor

<a id="description-24"></a>
### Description

Pile‑up occurs when multiple detector interactions happen within a time interval shorter than the resolving/shaping time. As a result, their pulses overlap and cannot be distinguished as separate events. The `~.opengate.actors.digitizers.DigitizerPileupActor` simulates this by combining singles in the same volume (set by <span class="title-ref">group_volume</span>) if they occur in a time interval set by <span class="title-ref">time_window</span>.

The actor applies the following rules to combine singles:

- The first single occurring after a time period of at least <span class="title-ref">time_window</span> without singles opens a time window of duration <span class="title-ref">time_window</span>.

- Any additional single occurring in that time window is merged with the other singles in that window.

- Depending on the value of <span class="title-ref">time_window_policy</span>, the time window may be extended if new singles arrive before the end of the current time window:

  - NonParalyzable (default): the time window remains fixed in duration, starting from the first single.
  - Paralyzable: the time window is extended to end <span class="title-ref">time_window</span> after the most recent single.

  \* EnergyWinnerParalyzable: if the most recent single's deposited energy is higher than that of all preceding singles in the same time window, the time window is extended to end <span class="title-ref">time_window</span> after the most recent single.

- The resulting combined single gets an attribute value TotalEnergyDeposit that is the sum of the deposited energy of all singles in the window.

- The resulting combined single gets an attribute value PostPosition that depends on the value of \`position_attribute_policy\`:

  - EnergyWeightedCentroid (default): energy-weighted centroid of all singles in the window
  - EnergyWinner: position of the single with the highest deposited energy in the window

- All other attribute values of the resulting combined single are determined by the value of \`attribute_policy\`:  
  - First (default): attribute values are taken from the first single in the window.
  - EnergyWinner: attribute values are taken from the single with the highest deposited energy in the window.
  - Last: attribute values are taken from the last single in the window.

To obtain the same pile-up behavior as in GATE 9, set the following options:

``` python
time_window_policy = "EnergyWinnerParalyzable"
position_attribute_policy = "EnergyWinner"
attribute_policy = "EnergyWinner"
```

The `~.opengate.actors.digitizers.DigitizerPileupActor` can currently only be used in single-threaded simulations.

``` python
pu = sim.add_actor("DigitizerPileupActor", "Singles_with_pileup")
pu.input_digi_collection = "Singles"
pu.group_volume = crystal.name
pu.authorize_repeated_volumes = True
pu.time_window = 100.0 * ns
pu.output_filename = "singles.root"
```

Refer to test097 for an example.

<a id="reference-25"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.DigitizerPileupActor

</div>

<a id="coincidence-sorter"></a>
## Coincidence Sorter

Coincidence sorting finds pairs of coincident singles within a defined time window and groups them into coincidence events. Various policies are available for handling multiple coincidences.

It can be performed on-line during the simulation with the `~.opengate.actors.digitizers.CoincidenceSorterActor`, or off-line after the simulation with the <span class="title-ref">CoincidenceSorter</span> class.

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

The following policies are supported to deal with multiple coincidences in the same time window:

- **RemoveMultiples**: No multiple coincidences are accepted, even if there are good pairs.
- **TakeAllGoods**: Each good pair is considered.
- **TakeWinnerOfGoods**: From all good pairs, only the one with the highest energy is considered.
- **TakeIfOnlyOneGood**: If exactly one good pair exists, keep it, otherwise discard all pairs.
- **TakeWinnerIfIsGood**: If the highest energy pair is good, take it, otherwise discard all pairs.
- **TakeWinnerIfAllAreGoods**: If all pairs are good, then take the one with the highest energy, otherwise discard all pairs.

On-line coincidence sorting does not require saving singles to a file, which is more economical in terms of disk space if the singles are not needed after the simulation.

With off-line coincidence sorting, coincidences are returned from the <span class="title-ref">CoincidenceSorter.run()</span><span class="title-ref"> method as a pandas DataFrame. Alternatively, \`output_file_path</span> can be specified for saving the coincidences to a file. In this case, the run() method returns <span class="title-ref">None</span>. The output file format is ROOT, except when the extension of <span class="title-ref">output_file_path</span> indicates that HDF5 format should be used (<span class="title-ref">.hdf5</span> or <span class="title-ref">h5</span>). Saving coincidences to a file is recommended when processing large numbers of singles, to avoid running out of memory. A current limitation of off-line coincidence sorting is that a delayed time window is not supported.

Refer to [test072](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) and [test098](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) for examples of off-line and on-line coincidence sorting, respectively.

<a id="reference-26"></a>
### Reference

<div class="autoclass">

opengate.actors.digitizers.CoincidenceSorterActor

</div>

<a id="ccmod-offline-tools"></a>
## CCMod offline tools

A few functionalities from the Compton camera module (CCMod) have been added. These tools are currently available only for offline use.

<a id="ideal-singles"></a>
### Ideal singles

The `ccmod_ideal_singles` function uses as input a PhaseSpace file that stores all steps n the slected volume (Compton camera volume), including those with zero energy deposition. The following attributes are needed : "EventID", "PostPosition_X", "PostPosition_Y", "PostPosition_Z", "ProcessDefinedStep", "PreKineticEnergy", "PostKineticEnergy", "PDGCode", "ParentID". It filters hits with "PDGCode" = 22 and "ParentID" equals to 0 and "ProcessDefinedStep" different from "Transportation" and "Rayl". Therefore, for a gamma source, it stores only the photonic interactions (except Rayleigh) of the primary photons. In order to use this function for ion sources the "ParentID" corresponding to the primary photons should be selected. This function also creates a new attribute "IdealTotalEnergyDeposit" using the "PreKineticEnergy" and "PostKineticEnergy" of the photons at each interaction. Therefore, we can recover Compton and Photoelectric interactions with the correct position and the ideal energy deposition obtained from the energy lost by the photon in the interaction. Position information and "EventID" are needed for the following steps when coincidences or cones are created.

``` python
root_file = uproot.open(root_filename)
phSp_tree = root_file["PhaseSpace"]
data = phSp_tree.arrays(library="pd")
data_singles = ccmod_ideal_singles(data)
```

See [test096 step1](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) for an example simulation that generates the PhaseSpace file.

<a id="ideal-coincidences"></a>
### Ideal coincidences

The `ccmod_ideal_coincidences` sorts entries (hits or singles) by eventID and groups them into coincidence events by adding a coincidence identification attribute "CoincID". This function can be used with hits or singles (ideal or not). It adds the "CoincID" attribute to the data when more than two entries have the same eventID, and removes entries where the eventID value appears only once. The input and output are a pandas data frame.

``` python
data_coinc = ccmod_ideal_coincidences(data_singles)
```

<a id="create-cones"></a>
### Create cones

The `ccmod_make_cones` takes the pandas data frame for coincidences (i.e. with "CoincID" attribute). Attributes for position and energy must be present. The name of these attributes can be specified in the function. By default "TotalEnergyDeposit", "PostPosition_X", "PostPosition_Y" and "PostPosition_Z" are employed. This function creates a new data frame with the information needed to create Compton cones. The new attributes for each "CoincID" value (each entry) are "Energy1" (energy of the first interaction of the coincidence), "EnergyRest" (the energy corresponding to the rest of the interactions in the coincidence), and the position of the first ("X1", "Y1", "Z1") and second interaction ("X2", "Y2", "Z2").

In the following example cones are created using the "IdealTotalEnergyDeposit" attribute instead of "TotalEnergyDeposit".

``` python
data_cones = ccmod_make_cones(data_coinc,energy_key_name = "IdealTotalEnergyDeposit", posX_key_name = "PostPosition_X", posY_key_name = "PostPosition_Y",posZ_key_name = "PostPosition_Z")
```

Refer to [test096 step2](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors) for more details.

<a id="arfactor-and-arftrainingdatasetactor"></a>
## ARFActor and ARFTrainingDatasetActor

<a id="description-25"></a>
### Description

The Angular Response Function (ARF) is a method designed to accelerate SPECT simulations by replacing full particle tracking within the SPECT head (collimator and crystal) with an analytical function. This function provides the detection probability of a photon across all energy windows based on its direction and energy. Specifically, ARF estimates the probability that an incident photon will interact with or pass through the collimator and reach the detector plane at a specified energy window. By approximating the SPECT head’s behavior in this manner, ARF allows for faster planar and SPECT simulations. Using ARF involves three steps:

1.  Create a training dataset.
2.  Build the ARF function.
3.  Apply the trained ARF to enhance simulation efficiency.

> [!WARNING]
> Ensure that torch and garf (Gate ARF) packages are installed prior to use. Install them with: `pip install torch gaga_phsp garf`

<a id="step-1-creating-the-training-dataset"></a>
### Step 1: Creating the Training Dataset

The initial step involves creating a dataset for training. This can be implemented by following the example in [test043_garf_training_dataset.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/test043_garf_training_dataset.py) . Configure a simplified simulation to emit photons across the expected energy range (e.g., slightly above 140.5 keV for Tc99m) through the SPECT head, recording detected counts. The <span class="title-ref">ARFTrainingDatasetActor</span> is utilized here, with input from a detector plane positioned directly in front of the collimator. This actor stores detected counts per energy window in a ROOT file. For efficiency, a Russian roulette technique reduces the data size for photons with low detection probabilities due to large incident angles. Users must specify energy windows by referencing the name of the <span class="title-ref">DigitizerEnergyWindowsActor</span> associated with the SPECT system.

``` python
# arf actor for building the training dataset
arf = sim.add_actor("ARFTrainingDatasetActor", "my_arf_actor")
arf.attached_to = detector_plane.name
arf.output_filename = "arf_training_dataset.root"
arf.energy_windows_actor = ene_win_actor.name
arf.russian_roulette = 50
```

<a id="step-2-training-the-arf-model"></a>
### Step 2: Training the ARF Model

After generating the dataset, train the ARF model using garf_train, which trains a neural network to represent the ARF function. This requires the previous dataset as input, with training options specified in a JSON configuration file (e.g., <span class="title-ref">train_arf_v058.json</span> in <span class="title-ref">tests/data/test043</span>). A suitable GPU is recommended for training. The output is a .pth file containing the trained model and its associated weights.

``` bash
garf_train  train_arf_v058.json arf_training_dataset.root arf.pth
```

<a id="step-3-using-the-trained-arf-model-in-simulation"></a>
### Step 3: Using the Trained ARF Model in Simulation

With the trained model (.pth file), you can now substitute direct photon tracking in the SPECT head with the ARF model. This is accomplished with the <span class="title-ref">ARFActor</span>, which takes the trained .pth file, consider a detector plane, and generates a 2D projection image with estimated detection counts. Note that the values represent probabilities rather than integer counts, as this is a variance reduction method. Although the computation time per particle is comparable to full tracking, ARF accelerates convergence towards the mean counts across all pixels. Consequently, an ARF-based simulation can achieve the same noise level as a traditional simulation but with up to 5-10 times fewer particles. The <span class="title-ref">distance_to_crystal</span> parameter defines the spacing between the detector plane and the crystal center, allowing for positional correction in the 2D projection.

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

<a id="reference-27"></a>
### Reference

The source code for garf is here : <https://github.com/OpenGATE/garf> The associated publication is:

> Learning SPECT detector angular response function with neural network for accelerating Monte-Carlo simulations. Sarrut D, Krah N, Badel JN, Létang JM. Phys Med Biol. 2018 Oct 17;63(20):205013. doi: 10.1088/1361-6560/aae331. <https://www.ncbi.nlm.nih.gov/pubmed/30238925>

<div class="autoclass">

opengate.actors.arfactors.ARFTrainingDatasetActor

</div>

<div class="autoclass">

opengate.actors.arfactors.ARFActor

</div>

<a id="letactor-2"></a>
## LETActor

> [!NOTE]
> Documentation TODO. Refer to test050 \<https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test050_let_actor_letd_mt.py\>\`\_ for current examples.

<a id="bremsstrahlungsplittingactor"></a>
## BremsstrahlungSplittingActor

<a id="description-26"></a>
### Description

This actor replicates the behaviour of the bremsstrahlung splitting which can be used using GEANT4 command line. When an electron or a positron occurs a bremsstrahlung process, the interaction is split in splitting_factor particles, with a weight of 1/splitting_factor.

``` python
nb_split = 100
brem_splitting_actor = sim.add_actor("BremSplittingActor", "eBremSplittingW")
brem_splitting_actor.attached_to = W_tubs.name
brem_splitting_actor.splitting_factor = nb_split
brem_splitting_actor.particles = "e-", "e+"
```

To be noted that the GEANT4 command line is a more straightforward way to obtain the same result.

<a id="reference-28"></a>
### Reference

<div class="autoclass">

opengate.actors.biasingactors.BremsstrahlungSplittingActor

</div>

<a id="free-flight-actors-and-directional-biasing"></a>
## Free Flight Actors and Directional Biasing

<a id="description-27"></a>
### Description

Free Flight is a variance reduction technique (VRT) designed to accelerate simulations, particularly in SPECT imaging, by replacing stochastic particle transport with analytical probability calculations. Instead of tracking a photon step-by-step through a collimator or SPECT head, these actors analytically "project" the probability of a photon reaching a target volume (like a detector plane) without interaction. See [\[Sarrut et al, PMB, 2026\]](https://doi.org/10.1088/1361-6560/ae622a).

OpenGATE provides two main actors for this purpose:

- **GammaFreeFlightActor**: Primarily used for "primary" photons (unscattered) or those originating directly from the source.
- **ScatterSplittingFreeFlightActor**: Used to handle photons that undergo Compton or Rayleigh scattering within a volume, such as a patient phantom.

<a id="gammafreeflightactor"></a>
### GammaFreeFlightActor

This actor is typically attached to the world or a specific phantom volume. It ensures that photons directed towards the detector are accounted for analytically\[cite: 249\]. It is often used in conjunction with **Forced Direction** or **Angular Acceptance** source settings to focus the simulation on the detector's field of view.

``` python
# Add the actor to the simulation
ff = sim.add_actor("GammaFreeFlightActor", "ff")
ff.attached_to = "world"

# Optionally exclude specific volumes like the detector crystal
# to let standard Geant4 tracking take over once the particle reaches the detector.
ff.exclude_volumes = ["spect_1_crystal"]
```

<a id="angular-acceptance-and-forced-direction-policies"></a>
### Angular Acceptance and Forced Direction Policies

When configuring directional biasing, the choice of policy is important.

> [!WARNING]
> The **Rejection** policy should only be used when the acceptance probability is spatially uniform (e.g., for point sources or far-field approximations). When the acceptance probability varies spatially, as is common with volumetric sources near a detector, this policy introduces a systematic spatial bias by "warping" the simulated activity distribution.

For quantitative SPECT simulations, use one of the following:

- **ForceDirection (Recommended)**: This forces particles into the acceptance cone and adjusts their statistical weight (w = w_initial \* P_acc). This preserves the correct spatial activity distribution.
- **ZeroEnergy (or Kill)**: This maintains correct timing and event counts by simply terminating particles that fall outside the acceptance criteria, though it is less computationally efficient than weighting.

**Multi-Target Strategy**: For systems with multiple detector heads, use the "Copy Source" method. Create N copies of the source, each targeting a different detector. If the angular acceptance cones of the targets **do not overlap**, maintain the full activity A for each copy to ensure correct absolute counts in each detector head. If the cones **do overlap**, another strategy is needed to avoid double counting, such as splitting the activity A across the N copies (A/N) or using a single source with an acceptance cone that encompasses all targets. This is not currently implemented in OpenGATE but is planned for future releases.

<a id="scattersplittingfreeflightactor"></a>
### ScatterSplittingFreeFlightActor

The `ScatterSplittingFreeFlightActor` handles the calculation of scattered radiation contributions. When a photon interacts, this actor "splits" the interaction into multiple analytical paths directed toward the detector, weighted by the physics of the interaction (e.g., Klein-Nishina cross-section).

- **compton_splitting_factor / rayleigh_splitting_factor**: Defines how many analytical photons are generated per interaction.
- **kill_interacting_in_volumes**: Volumes where the original interacting particle should be stopped to avoid double counting.
- **angular_acceptance**: Filters the analytical scattered photons to only those heading toward the detector.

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

<a id="merging-and-uncertainty-calculation"></a>
### Merging and Uncertainty Calculation

Because Free Flight separates simulations into primary and scatter components, results must be merged offline. To obtain a statistically sound result, one must sum the mean counts per event from each step and propagate the variance.

The helper function `merge_freeflight_uncertainty` automates this by processing the `counts.mhd` and `squared_counts.mhd` files from each subfolder (e.g., primary, scatter).

**Statistical Equations:**

- Let \$C_i\$ be the raw counts and \$C2_i\$ the squared counts for step \$i\$ with \$N_i\$ events.
- Mean per event: \$E\[X_i\] = C_i / N_i\$.
- Variance of the mean: \$Var(E\[X_i\]) = (E\[X_i^2\] - (E\[X_i\])^2) / (N_i - 1)\$.
- Total Mean: \$E\[[X](){total}\] = sum E\[X_i\]\$.
- Final Relative Uncertainty: \$R = frac{sqrt{sum Var(E\[X_i\])}}{E\[[X](){total}\]}\$.

**Usage of Helpers:**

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

<a id="reference-29"></a>
### Reference

<div class="autoclass">

opengate.actors.biasingactors.GammaFreeFlightActor

</div>

<div class="autoclass">

opengate.actors.biasingactors.ScatterSplittingFreeFlightActor

</div>

<div class="autofunction">

opengate.contrib.spect.spect_freeflight_helpers.merge_freeflight_uncertainty

</div>

<a id="voxelized-prompt-gamma-actors"></a>
## Voxelized Prompt-Gamma Actors

<a id="description-28"></a>
### Description

There are two actors to compute the 4D prompt-gamma (PG) energy and time distributions:

- **VoxelizedPromptGammaAnalogActor** for the analog Monte Carlo,
- **VoxelizedPromptGammaTLEActor** for the track-length estimator (vpgTLE).

Both variations have boolean variables to activate the computation of the energy and/or time distribution for proton and/or neutron particles. For example for the analog:

``` python
vpg_analog = sim.add_actor("VoxelizedPromptGammaAnalogActor", "vpg_analog")
vpg_analog.prot_E.active = True
vpg_analog.neutr_E.active = True
vpg_analog.prot_tof.active = True
vpg_analog.neutr_tof.active = True
```

and for the vpgTLE:

``` python
vpg_tle = sim.add_actor("VoxelizedPromptGammaTLEActor", "vpg_tle")
vpg_tle.prot_E.active = True
vpg_tle.neutr_E.active = True
vpg_tle.prot_tof.active = True
vpg_tle.neutr_tof.active = True
```

In addition, the PG time distribution computed by the vpgTLE actor can be weigthed by a PG emission yield, a 1D vector indexed by the proton or neutron energy. It makes it possible to take into account the fact that when the proton kinetic energy is small (below a few tens of MeV), the prompt gamma yield can be small. These vectors should represent an composition-averaged human material, and they are computed off-line and stored in the PG database (ROOT file).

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

<a id="reference-30"></a>
### Reference

<div class="autoclass">

opengate.actors.pgactors.VoxelizedPromptGammaAnalogActor

</div>

<div class="autoclass">

opengate.actors.pgactors.VoxelizedPromptGammaTLEActor

</div>

<div class="autoproperty">

opengate.actors.digitizers.DigitizerBase.authorize_repeated_volumes

</div>

<div class="autoproperty">

opengate.actors.digitizers.DigitizerReadoutActor.discretize_volume

</div>

<div class="autoproperty">

opengate.sources.base.SourceBase.half_life

</div>

<div class="automethod">

opengate.managers.VolumeManager.dump_volume_tree

</div>


<!-- Source: user_guide_reference_auxiliary_attributes.rst -->


<a id="reference-auxiliary-attributes"></a>
# Reference: Auxiliary Attributes

<a id="overview"></a>
## Overview

Auxiliary attributes are simulation-level runtime attributes that expose values which may be consumed by ROOT-backed actors such as the `~.opengate.actors.digitizers.PhaseSpaceActor`, by generic filters, and by other actors internally.

Some auxiliary attributes are stateful and accumulate or propagate information along a track. Others are getter-only attributes that compute their value directly from the current Geant4 step.

In all cases, the user workflow is the same:

1.  activate the auxiliary attribute in the simulation
2.  configure its parameters
3.  use its name in an actor attribute list and/or a filter

Example:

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

<a id="interactioncounterattribute"></a>
## InteractionCounterAttribute

<a id="description-29"></a>
### Description

Counts how often the current track has undergone a configured Geant4 process.

The user must provide:

- `process_name`: name of the Geant4 process to count

Optional:

- `propagate_from_parent_track`: if `True`, secondaries inherit the current counter snapshot from their parent at creation time

Example:

``` python
aux = sim.activate_auxiliary_attribute(
    "InteractionCounterAttribute",
    "InteractionCount__compt",
)
aux.process_name = "compt"
```

<a id="reference-31"></a>
### Reference

<div class="autoclass">

opengate.auxiliary_attributes.InteractionCounterAttribute

</div>

> [!NOTE]
> The `ProcessDefinedStepInVolumeAttribute` "hidden actor" was recently (May 2026) replaced by the `auxiliary` actor. These docs will get corresponding updates soon.

<a id="processdefinedstepinvolumeattributelegacy-2"></a>
## ProcessDefinedStepInVolumeAttributeLegacy

<a id="description-30"></a>
### Description

Counts how often a configured process defined a step in a configured volume hierarchy for the current track.

The user must provide:

- `process_name`
- `volume_name`

Optional:

- `propagate_from_parent_track`

This attribute is the auxiliary-attribute replacement for the old actor-based `ProcessDefinedStepInVolumeAttributeLegacy` helper.

Example:

``` python
aux = sim.activate_auxiliary_attribute(
    "ProcessDefinedStepInVolumeAttribute",
    "ProcessDefinedStep__compt__water_box",
)
aux.process_name = "compt"
aux.volume_name = "water_box"
```

<a id="lastprocessdefinedstepinvolumeattribute"></a>
## LastProcessDefinedStepInVolumeAttribute

<a id="description-31"></a>
### Description

Stores the last non-transportation process that defined a step in the configured volume hierarchy for the current track.

The user must provide:

- `volume_name`

Optional:

- `propagate_from_parent_track`

Example:

``` python
aux = sim.activate_auxiliary_attribute(
    "LastProcessDefinedStepInVolumeAttribute",
    "LastProcess__water_box",
)
aux.volume_name = "water_box"
```

<a id="reference-32"></a>
### Reference

<div class="autoclass">

opengate.auxiliary_attributes.LastProcessDefinedStepInVolumeAttribute

</div>

<a id="lastinteractionpositioninvolumeattribute"></a>
## LastInteractionPositionInVolumeAttribute

<a id="description-32"></a>
### Description

Stores the last interaction position seen on the current track inside the configured volume hierarchy. The stored position is taken from the pre-step point of a step whose defining process is not `Transportation`. If no qualifying interaction has been seen yet, the attribute returns `(NaN, NaN, NaN)`.

The user must provide:

- `volume_name`

Optional:

- `propagate_from_parent_track`

Example:

``` python
aux = sim.activate_auxiliary_attribute(
    "LastInteractionPositionInVolumeAttribute",
    "LastInteractionPosition__water_box",
)
aux.volume_name = "water_box"
```

<a id="reference-33"></a>
### Reference

<div class="autoclass">

opengate.auxiliary_attributes.LastInteractionPositionInVolumeAttribute

</div>

<a id="unscatteredprimaryattribute"></a>
## UnscatteredPrimaryAttribute

<a id="description-33"></a>
### Description

Exposes a flag indicating whether the current step belongs to an unscattered primary particle.

Returned values:

- `1`: unscattered primary
- `0`: otherwise

This attribute is getter-only and does not use persistent track storage.

Example:

``` python
aux = sim.activate_auxiliary_attribute(
    "UnscatteredPrimaryAttribute",
    "UnscatteredPrimaryAuxFlag",
)

F = gate.GateFilterBuilder()
actor.filter = F(aux.name) == 1
```

<a id="reference-34"></a>
### Reference

<div class="autoclass">

opengate.auxiliary_attributes.UnscatteredPrimaryAttribute

</div>


<!-- Source: user_guide_reference_sources.rst -->


<a id="details-sources"></a>
# Details: Sources


<!-- Source: user_guide_reference_sources_common_params.rst -->


<a id="common-parameters-2"></a>
# Common parameters

Sources are the objects that create particles *ex nihilo*. The particles created from sources are called the *Event* in the Geant4 terminology, they got a *EventID* which is unique in a given *Run*.

Several sources can be defined and are managed at the same time. To add a source description to the simulation, you do:

``` python
source1 = sim.add_source('GenericSource', 'source1')
source1.n = 100

source2 = sim.add_source('VoxelSource', 'source2')
source2.activity = 10 * g4_units.Bq
```

There are several source types, each one with different parameter. In this example, `source1.n` indicates that this source will generate 100 Events. The second source manages the time and will generate 10 Events per second, so according to the simulation run timing, a different number of Events will be generated.

Information about the sources may be displayed with:

``` python
# Print all types of source
print(sim.dump_source_types())

# Print information about all sources
print(sim.dump_sources())
```

Some of the parameters are common to **all** types of sources, while others are specific to a certain type of source. Given a source `source`, use `print(source)` to display the source's parameters and their default values.

Common parameters are:

- `attached_to`: the name of the volume to which the source is attached (`world` by default) in the hierarchy of volumes.\
  See `volumes-reference-label` for more details.

- `position.translation`: list of 2 numerical values, e.g. `[0, 2 * cm, 3 * mm]`.\
  It defines the translation of the source with respect to the reference frame of the attached volume.\
  Note: the origin of the reference frame is always at the center of the shape in Geant4.

- `rotation`: a 3×3 rotation matrix.\
  Rotation of the volume with respect to the attached volume.\
  We advocate the use of <span class="title-ref">scipy.spatial.transform.Rotation</span> to manage the rotation matrix.

- `n`: the number (integer or a list) of particles to emit (the number of Geant4 Events).

- `activity`: the number (real, in Bq) of particle to emit per second.\
  The number of Geant4 Events will depend on the simulation time.

If you want to start a multi-run simulation using the parameter n, you can provide a list of the number of particles to simulate for each run (see [test096](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source/test096_multi_run_simulation_using_n_generic_source.py))

A minimal working example would be:

``` python
source = sim.add_source("GenericSource", "mySource")
source.n = [10000, 150000, 36]

sim.run_timing_intervals = [[0, 1 * sec], [2 * sec, 2.5 * sec], [4 * sec, 5 * sec]]
```

Please note that sim.run_timing_intervals must have the same length as source.n. By default, all particles of a given run will be emitted at a timestamp equal to the minimum time of the corresponding timing interval.

<a id="coordinate-system"></a>
## Coordinate system

The `~.opengate.sources.base.SourceBase.attached_to` option indicates the coordinate system of the source. By default, it is the world, but it is possible to attach a source to any volume. In that case, the coordinate system of all emitted particles will follow the given volume. Using `source.direction_relative_to_attached_volume = True` will make your source direction change following the rotation of that volume.

<a id="reference-35"></a>
## Reference

<div class="autoproperty">

opengate.sources.base.SourceBase.attached_to

</div>


<!-- Source: user_guide_reference_sources_generic_source.rst -->


<a id="generic-source"></a>
# Generic source

<a id="description-34"></a>
## Description

The most commonly used type of source is called ''GenericSource''. It can be used to describe a large range of simple source types. With ‘GenericSource’, user must describe 1) particle type, 2) position, 3) direction and 4) energy, see the following example:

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

The positions from where the particles will be generated are defined by a shape (‘box’, ‘sphere’, ‘point’, ‘disc’), defined by several parameters (‘size’, ‘radius’) and orientation (‘rotation’, ‘center’). The direction are defined with ‘iso’, ‘momentum’, ‘focused’ and ‘histogram’. The energy can be defined by a single value (‘mono’) or Gaussian (‘gauss’).

Available shapes are: "sphere", "point", "box", "disc" and "cylinder".

<a id="particle-type"></a>
## Particle type

The particle type can be set to any valid Geant4 name (e.g. `"gamma"`, `"e+"`, `"e-"`", `"proton"`):

``` python
source.particle = "gamma"
```

It is also possible to use ions with the key word "ion" followed by Z and A. Source of ion can be set with the following (see `test013`):

``` python
source1 = sim.add_source('GenericSource, 'ion1')
source1.particle = 'ion 9 18'  # Fluorine18
source2 = sim.add_source('GenericSource, 'ion2')
source2.particle = 'ion 53 124'  # Iodine 124
```

Source of ion can be set with the following (see `test013`)

``` python
source1 = sim.add_source('GenericSource, 'ion1')
source1.particle = 'ion 9 18'  # Fluorine18
source2 = sim.add_source('GenericSource, 'ion2')
source2.particle = 'ion 53 124'  # Iodine 124
```

Note that the ion will only be simulated if the decay is enabled.

``` python
sim.physics_manager.enable_decay = True
```

GATE also provide a `back_to_back` particle, which is an alias for colinear gamma pairs of 511 keV.

``` python
source.particle = "back_to_back"
```

<a id="particle-initial-position"></a>
## Particle initial position

The positions from were the particles will be generated are defined by a shape (e.g. "point", "box", "sphere", "disc", "cylinder"), defined by several parameters ("size", "radius") and orientation ("rotation", "center"). A translation relative to the `attached_to` volume can also be set.

Here are some examples (mostly from `test010_generic_source.py`):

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

<a id="source-position-visualization"></a>
## Source position visualization

A `GenericSource` can draw a point cloud sampled from its position distribution in the Geant4 visualization scene. This is useful to check the source shape, translation, rotation, or attachment before running a large simulation.

The same method is also available for source classes that inherit from `GenericSource`. See source definitions [here](https://github.com/OpenGATE/opengate/tree/master/opengate/sources) for source inheritance details.

The following figure is generated from test file `test010_generic_source_visu.py`. It shows the position distribution of 5 different sources with different color:

<img src="figures/source_visualization.png" class="align-center" style="width:70.0%" alt="image" />

Enable simulation visualization and set the source visualization parameters before `sim.run()`:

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

The `count` parameter controls the number of sampled positions. Values larger than 10000 are reduced to 2000. The `size` parameter controls the screen size of the markers and must be in the range `(0, 20)`; otherwise the default value `3` is used.

The `color` parameter can be one of `"white"`, `"grey"`, `"gray"`, `"black"`, `"brown"`, `"red"`, `"green"`, `"blue"`, `"cyan"`, `"magenta"`, or `"yellow"`. It can also be an RGB or RGBA list with components between 0 and 1:

``` python
source.visualization.color = [0.0, 0.5, 1.0, 0.7]
```

This point cloud only represents the source initial position distribution at initialization time. If the source is attached to a volume that moves during the run, this visualization does not show the updated source distribution after the volume movement.

<a id="particle-initial-direction"></a>
## Particle initial direction

- `direction.type = 'iso'` assigns directions to primary particles based on 𝜃 and 𝜙 angles in a [spherical coordinate system](https://en.wikipedia.org/wiki/Spherical_coordinate_system). By default, 𝜃 varies from 0° to 180° and 𝜙 varies from 0° to 360° (such that any direction is possible). You can define the 𝜃 and 𝜙 ranges with minimum and maximum values as follows:

  ``` python
  source.direction.type = "iso"
  source.direction.theta = [0, 10 * deg]
  source.direction.phi = [0, 90 * deg]
  ```

Geant4 defines the direction as: - x = -sin𝜃 cos𝜙; - y = -sin𝜃 sin𝜙; - z = -cos𝜃.

So 𝜃 is the angle in XOZ plane, from -Z to -X; and 𝜙 is the angle in XOY plane from -X to -Y.

<img src="figures/thetaphi.png" class="align-center" style="width:70.0%" alt="image" />

- `direction.type = 'momentum'` specifies a fixed direction for the primary particles using a momentum vector \[x, y, z\].

  ``` python
  source.direction.type = "momentum"
  source.direction.momentum = [0,0,1]
  ```

- `direction.type = 'focused'` configures the primary particles to be emitted such that they converge towards a specified focus point. The focus point is set using a coordinate array \[x, y, z\] that defines its position.

  ``` python
  source.position.type = "disc"
  source.position.radius = 2 * cm
  source.direction.type = "focused"
  source.direction.focus_point = [1 * cm, 2 * cm, 3 * cm]
  ```

- `direction.type = 'histogram'`, same as `'iso'`, but allows you to emit primary particles with directional distributions weighted by custom-defined histograms for 𝜃 (theta) and 𝜙 (phi) angles.

  ``` python
  source.direction.type = "histogram"
  source.direction.histogram_theta_weights = [1]
  source.direction.histogram_theta_angles = [80 * deg, 100 * deg]
  source.direction.histogram_phi_weights = [0.3, 0.5, 1, 0.5, 0.3]
  source.direction.histogram_phi_angles = [60 * deg, 70 * deg, 80 * deg, 100 * deg, 110 * deg, 120 * deg]
  ```

See figure below, left:

``` python
# Example A
source.direction.type = "histogram"
source.direction.histogram_phi_angles = [70 * deg, 110 * deg]
source.direction.histogram_phi_weights = [1]
```

See figure below, right:

``` python
# Example B
source.direction.type = "histogram"
source.direction.histogram_phi_angles = [70 * deg, 80 * deg, 90 * deg, 100 * deg, 110 * deg]
source.direction.histogram_phi_weights = [1, 0, 1, 0]
```

<img src="figures/generic_source_direction_histogram_a.png" style="width:49.6%" alt="image" />

<img src="figures/generic_source_direction_histogram_b.png" style="width:49.6%" alt="image" />

Using `source.direction_relative_to_attached_volume = True` will make your source direction change following the rotation of that volume.

<a id="polarization"></a>
## Polarization

`polarization = '[1, 0, 0]'` assigns a polarization to primary particles (gamma). The polarization is defined in the particle coordinate system with the [Stokes parameters](https://en.wikipedia.org/wiki/Stokes_parameters) \[Q, U, V\]. Do not forget to use an adequate physics list. You can define the polarization as follows:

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

<div class="autoproperty">

opengate.sources.generic.GenericSource.polarization

</div>

<a id="acceptance-angle"></a>
## Acceptance Angle

It is possible to configure an `angular_acceptance` on the direction of a source. This mechanism controls which particles are accepted based on their direction relative to one or more `target_volumes`. Two checks can be enabled independently and combined:

- `enable_intersection_check`: accepts the particle only if its trajectory intersects the target volume(s). This is useful for SPECT imaging to limit particle creation to those that have a chance of reaching the detector.
- `enable_angle_check`: accepts the particle only if its direction lies within a given angular tolerance relative to a reference vector.

The behavior when a particle fails a check is controlled by `policy`:

- `"Rejection"` with `skip_policy="ZeroEnergy"`: the particle is kept but its energy is set to 0 (not tracked). This preserves consistency with the required activity and timestamps — no solid angle scaling is needed.
- `"Rejection"` with `skip_policy="SkipEvents"`: the event is discarded and retried. Slightly faster but the total number of events becomes unpredictable.
- `"ForceDirection"`: the particle direction is forced toward the target volume.

Example using intersection check with rejection (ZeroEnergy):

``` python
source = sim.add_source("GenericSource", "mysource")
source.direction.angular_acceptance.policy = "Rejection"
source.direction.angular_acceptance.skip_policy = "ZeroEnergy"
source.direction.angular_acceptance.target_volumes = ["spect_detector"]
source.direction.angular_acceptance.enable_intersection_check = True
```

Example combining intersection and angle checks:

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

For details on how Geant4 defines particle directions using 𝜃 and 𝜙 angles, see the [Particle initial direction](#particle-initial-direction) section.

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

<a id="half-life"></a>
## Half-life

You can instruct GATE to decrease the activity according to an exponential decay by setting the parameter `~.opengate.sources.base.SourceBase.half_life`. Example:

``` python
source = sim.add_source('GenericSource, 'mysource')
source.half_life = 60 * gate.g4_units.s
```

Note1: If you set a run_timing_intervals starting at t \> 0, the activity set in the source is the activity at t=0.

Note2: If you do not set the half_life for an ion, G4 will use it's own value. Moreover, if you set a run_timing_intervals, by default you the source will decrease without taking into account the run_timing_intervals. To restrict the decay to the run_timing_intervals, you can set the parameter:

``` python
sim.run_timing_intervals = [[18 * sec, 28 * sec]]
source.user_particle_life_time = 0
```

<div class="autoproperty">

opengate.sources.generic.GenericSource.half_life

</div>

<a id="time-activity-curves-tac"></a>
## Time Activity Curves (TAC)

Alternatively, user can provide a TAC (Time Activity Curve) by means of two vectors (times and activities):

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

<div class="autoproperty">

opengate.sources.generic.GenericSource.tac_times

</div>

<div class="autoproperty">

opengate.sources.generic.GenericSource.tac_activities

</div>

<a id="energy"></a>
## Energy

<a id="mono"></a>
### Mono

`energy.type = "mono"` corresponds to a single energy value to be used for every particle.

``` python
source.energy.type = "mono"
source.energy.mono = 1 * MeV
```

<a id="range"></a>
### Range

`energy.type = "range"` corresponds to a range of energy values between `min_energy` and `max_energy` with a uniform random distribution.

``` python
source.energy.type = "range"
source.energy.min_energy = 3 * keV
source.energy.max_energy = 57 * keV
```

<a id="gauss"></a>
### Gauss

`energy.type = "gauss"` allows to produce particles according to a normal distribution with:

- μ = `source.energy.mono`
- σ = `source.energy.sigma_gauss`

``` python
source.energy.type = "gauss"
source.energy.mono = 140 * MeV
source.energy.sigma_gauss = 10 * MeV
```

<a id="spectra"></a>
### Spectra

**Discrete energy spectrum**

One can configure a generic source to produce particles with energies depending on weights. To do so, one must provide two lists of the same size: one for energies, one for weights. Each energy is associated to the corresponding weight. Probabilities are derived from weights simply by normalizing the weights list.

1252 isotopes spectra are provided through the <span class="title-ref">get_spectrum</span> function:

``` python
spectrum = gate.sources.utility.get_spectrum("Lu177", spectrum_type, database="icrp107")
```

where `spectrum_type` is one of "gamma", "beta-", "beta+", "alpha", "X", "neutron", "auger", "IE", "alpha recoil", "annihilation", "fission", "betaD", "b-spectra". From this list, only b-spectra is histogram based (see next section), the rest are discrete. `database` can be "icrp107" or "radar".

ICRP107 data comes from [\[ICRP, 2008. Nuclear Decay Data for Dosimetric Calculations. ICRP Publication 107. Ann. ICRP 38\]](https://www.icrp.org/publication.asp?id=ICRP%20Publication%20107) with the data from the [\[Supplemental material\]](https://journals.sagepub.com/doi/suppl/10.1177/ANIB_38_3). [\[Direct link to the zipped data\]](https://journals.sagepub.com/doi/suppl/10.1177/ANIB_38_3/suppl_file/P107JAICRP_38_3_Nuclear_Decay_Data_suppl_data.zip)

The source can be configured like this:

``` python
source = sim.add_source("GenericSource", "source")
source.particle = "gamma"
source.energy.type = "spectrum_discrete"
source.energy.spectrum_energies = spectrum.energies
source.energy.spectrum_weights = spectrum.weights
```

For example, using this:

``` python
source.energy.spectrum_energies = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8]
source.energy.spectrum_weights = [0.2, 0.4, 0.6, 0.8, 1.0, 0.8, 0.6, 0.4, 0.2]
```

The produced particles will follow this pattern:

<img src="figures/generic_source_spectrum_discrete.png" class="align-center" style="width:70.0%" alt="image" />

**Histogram for beta spectrum**

One can configure a generic source to produce particles with energies according to a given histogram. Histograms are defined in the same way as <span class="title-ref">numpy</span>, using bin edges and histogram values.

Several spectra are provided through the <span class="title-ref">get_spectrum</span> function. You can use icrp107 data, or radar data. Radar data comes from [\[doseinfo-radar\]](https://www.doseinfo-radar.com/RADARDecay.html) ([\[direct link to the excel file\]](https://www.doseinfo-radar.com/BetaSpec.zip)).

``` python
spectrum = gate.sources.utility.get_spectrum("Lu177", "beta-", database="radar")
```

The source can be configured like this:

``` python
source = sim.add_source("GenericSource", "source")
source.particle = "e-"
source.energy.type = "spectrum_histogram"
source.energy.spectrum_energy_bin_edges = spectrum.energy_bin_edges
source.energy.spectrum_weights = spectrum.weights
```

For example, using this (which is what you get from <span class="title-ref">get_spectrum("Lu177", "beta-", database="radar")</span>):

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

<img src="figures/generic_source_spectrum_histogram.png" class="align-center" style="width:70.0%" alt="image" />

**Interpolation**

Not yet available in GATE.

<a id="predefined-energy-spectrum-for-beta"></a>
### Predefined energy spectrum for beta+

There is some predefined energy spectrum of positron (e+):

``` python
source = sim.add_source('GenericSource, 'Default')
source.particle = 'e+'
source.energy.type = 'F18'  # F18 or Ga68 or C11 ...
```

It means the positrons will be generated following the (approximated) energy spectrum of the F18 ion. Source code is `GateSPSEneDistribution.cpp`. Energy spectrum for beta+ emitters are available : F18, Ga68, Zr89, Na22, C11, N13, O15, Rb82. See <http://www.lnhb.fr/nuclear-data/module-lara>. One example is available in `test031`.

<a id="confined-source"></a>
## Confined source

There is a `confine` option that allows to generate particles only if their starting position is within a given volume. See `phantom_nema_iec_body` in the contrib folder. Note that the source volume MUST be larger than the volume it is confined in. Also, note that no particle source will be generated in the daughters of the confine volume.

All options have a default values and can be printed with `print(source)`.

This example confines a Xe133 source within a Trd volume (see `volumes-reference-label`) named "leftLung":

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

<a id="reference-36"></a>
## Reference

<div class="autoclass">

opengate.sources.generic.GenericSource

</div>

<a id="confine-source-to-detector-volumes"></a>
# Confine Source to Detector Volumes

OpenGATE allows for the simulation of intrinsic radioactivity within detector materials, such as the natural background radiation arising from Lutetium-176 in LSO/LYSO crystals.

This functionality is achieved by defining a radioactive source and explicitly **confining** its spatial distribution to specific volumes within the detector geometry (e.g., the `Crystal` volume). Rather than defining a point source, the simulation generates events stochastically throughout the specified physical volume.

> [!NOTE]
> This strategy relies on defining the final layer of the geometry hierarchy as a single, non-repeated volume. This specific volume is then used as the target for source confinement, allowing the simulation to automatically generate the source within every repeated instance of the detector element throughout the entire scanner.

<a id="reference-implementation"></a>
## Reference Implementation

For a comprehensive demonstration of how to define a hierarchical PET scanner geometry and confine the source to crystal volumes, please refer to the following test script:

`tests/src/source/testXXX_source_confine_in_the_detector_volume.py`


<!-- Source: user_guide_reference_sources_voxel_source.rst -->


<a id="voxelized-source"></a>
# Voxelized source

<a id="description-35"></a>
## Description

A voxelized source can be created as follows:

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

The voxel image is therefore used as a relative spatial activity distribution for position sampling. Scaling all voxel values by the same constant does not change the total emitted activity; it leaves the same normalized spatial distribution. The total source strength is controlled separately by `activity`, `half_life`, or `n`.

The activity image can also be made dynamic from one run to the next with `source.add_dynamic_parametrisation(image=[...])`. See `user_guide_dynamic_parametrisations`.

Like all objects, by default, the source is located according to the coordinate system of its attached_to volume. For example, if the attached_to volume is a box, it will be the center of the box. If it is a voxelized volume (typically a CT image), it will the **center** of this image: the image own coordinate system (ITK’s origin) is not considered here. If you want to align a voxelized activity with a CT image that have the same coordinate system you should compute the correct translation. This is done by the function `opengate.image.get_translation_between_images_center`. See the contrib example `dose_rate.py`.

![image](../figures/image_coord_system.png)

<a id="reference-37"></a>
## Reference

<div class="autofunction">

opengate.image.get_translation_between_images_center

</div>


<!-- Source: user_guide_reference_sources_ion_pencil_beam_source.rst -->


<a id="ion-pencil-beam-source"></a>
# Ion Pencil Beam Source

<a id="description-36"></a>
## Description

The `~.opengate.sources.beamsources.IonPencilBeamSource` inherits from the `~.opengate.sources.generic.GenericSource` and retains therefore the same input parameters. The main difference consists in the sampling of the position and direction of the particles, which are not sampled independently, but are correlated. In fact, the Pencil Beam source is meant to describe a beam that can converge or diverge. This behaviour is modeled according to the Fermi-Eyges theory (Techniques of Proton Radiotherapy: Transport Theory B. Gottschalk May 1, 2012), that describes the correlated momentum spread of the particle with 4 parameters (each for x and y direction, assuming a beam directed as z):

- spot size 𝜎
- divergence 𝜃
- emittance 𝜀
- convergence flag \[1,0\]

The parameters must satisfy the condition:

``` python
pi * sigma * theta >= epsilon
```

<figure>
<img src="https://github.com/OpenGATE/opengate/assets/74096483/8b3d2077-b9e8-4d39-b027-3fa2089b597d" alt="image" />
<figcaption aria-hidden="true">image</figcaption>
</figure>

The user can set the beam parameters as shown in the example below, for a 120 MeV/n carbon ion beam.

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

Check all test044 for usage examples.

<a id="reference-38"></a>
## Reference

<div class="autoclass">

opengate.sources.beamsources.IonPencilBeamSource

</div>


<!-- Source: user_guide_reference_sources_treatment_plan_pencil_beam_source.rst -->


<a id="treatment-plan-pencil-beam-source"></a>
# Treatment Plan Pencil Beam source

<a id="description-37"></a>
## Description

In ion beam therapy, a target’s volume is irradiated by scanning a pencil beam across the transverse plane using steering magnets, while adjusting the beam energy to reach different depths within the target. The Treatment Plan source simulates the delivery of a scanned ion pencil beam treatment plan.

The treatment plan specifies, for each beam and each energy layer, the positions (x,y) of the spots to be irradiated and their weight, represented as either the number of particles or monitor units. Here, the (x,y) coordinates indicate where the beam intersects the plane of the room’s isocenter. The plan also includes the gantry angle for each beam.

The Treatment Plan source reads the treatment plan file provided by the user and generates a Pencil Beam source whose parameters are updated in order to cover the spots described in the plan. To determine the position and orientation of each pencil beam, essential beamline geometrical parameters are required, such as the position of the stearing magnets and the virtual source to isocenter distance. Moreover, the beamline energy dependent optics parameters and the energy spread should be characterized.

Note that the Treatment Plan source simulates only a single beam at a time. If the treatment plan includes multiple beams, each must be simulated individually. You can specify the beam to simulate by using the “beam_nr” property of the source, with beam numbering starting at 1.

<figure>
<img src="https://github.com/user-attachments/assets/6d7b68ec-6ecb-405e-8d6d-4a752ca8a189" alt="image" />
<figcaption aria-hidden="true">image</figcaption>
</figure>

To set up a Treatment Plan source, the user shall provide:

- a **treatment plan file path**: DICOM format or Gate 9 text file format. Alternatively, the user can provide a dictionary with the spots data (see opengate.contrib.tps.ionbeamtherapy -\> spots_info_from_txt).
- a **beamline model**: including geometrical and energy dependent parametrs’ description. (see opengate.contrib.beamlines.ionbeamline -\> BeamlineModel).
- the **gantry rotation axis**. Default is ‘z’.
- the **number of particles** to simulate.
- the **ion type**.

<a id="additional-functionality"></a>
## Additional functionality

- `flat_generation` flag: if True, the same number of particles is generated for each spot and the spot weight is applied to the energy deposition instead. Default is False.
- `sorted_spot_generation` flag: if True, the spots are irradiated one by one, following the order in the treatment plan. Otherwise the spots are selected by sampling from a probability density function. Default is False.

Here an example of how to set up a Treatment Plan source in the opengate simulation:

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

<a id="reference-39"></a>
## Reference

<div class="autoclass">

opengate.sources.beamsources.TreatmentPlanPBSource

</div>


<!-- Source: user_guide_reference_sources_gan_source.rst -->


<a id="gan-sources-generative-adversarial-network"></a>
# GAN sources (Generative Adversarial Network)

<a id="description-38"></a>
## Description

A Phase-Space (phsp) source typically uses a large file containing particle properties (e.g., energy, position, direction, time) to generate primary events in a simulation. This traditional phsp source can be replaced by a neural network-based particle generator that replicates similar distribution probabilities in a more compact form. GAN sources utilize Generative Adversarial Networks (GANs) trained to reproduce these particle properties based on an initial phsp. This approach, proposed in [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1), can be applied across various applications:

- Linac phsp: [test034](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1)
- SPECT: [test038](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) and [test047](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2021\]](https://doi.org/10.1088/1361-6560/abde9a) and [\[Saporta et al, PMB, 2022\]](https://doi.org/10.1088/1361-6560/aca068)
- PET: [test040](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source) [\[Sarrut et al, PMB, 2023\]](https://doi.org/10.1088/1361-6560/acdfb1)

<a id="installation-requirements"></a>
### Installation Requirements

To use GAN sources, first install the required <span class="title-ref">torch</span> and <span class="title-ref">gaga_phsp</span> libraries with:

``` bash
pip install torch gaga_phsp
```

The <span class="title-ref">gaga_phsp</span> library provides tools for training and using GAN models: <https://github.com/OpenGATE/gaga-phsp>.

<a id="workflow-overview"></a>
### Workflow Overview

The workflow to use a GAN source involves three main steps:

1.  Generate the training dataset.
2.  Train the GAN model.
3.  Use the GAN model as a source in GATE.

For Linac applications, a conventional Linac phsp can serve as the training dataset. In SPECT or PET applications, a conditional GAN is used to generate particles exiting the patient, conditioned on the activity distribution within the patient. In this case, the training dataset must include not only the particle properties at the patient exit (e.g., position and direction in a spheroid or cylinder around the patient) but also the initial emission point inside the patient (using <span class="title-ref">EventPosition</span> and <span class="title-ref">EventDirection</span>). An example can be found in [test038_gan_phsp_spect_training_dataset_mt.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/source/test038_gan_phsp_spect_training_dataset_mt.py).

<a id="training-the-gan"></a>
### Training the GAN

Once the training data is generated, train the GAN model outside of GATE using <span class="title-ref">gaga_phsp</span>. Example command:

``` bash
gaga_train my_phsp.root gaga_train_options.json -pi epoch 50 -o gan_source.pth
```

A sample JSON file for GAN options, <span class="title-ref">train_gaga_v124.json</span>, can be found in the <span class="title-ref">tests/data/test038</span> folder. Training can be resource-intensive, typically requiring a GPU and several hours. The resulting generator model is saved as a compact <span class="title-ref">.pth</span> file, containing the neural network weights (generally a few tens of MB).

<a id="using-the-gan-source-in-gate"></a>
### Using the GAN Source in GATE

Once trained, the generator can be used as a source in GATE using the `GANSource` type, as in the example below:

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

The GAN operates in batches, with the size defined by <span class="title-ref">batch_size</span>. In this case, a conditional GAN is used to control the emitted particles based on an internal activity distribution provided by a voxelized source (<span class="title-ref">myactivity.mhd</span> file). This approach can efficiently replicate complex spatial dependencies in the particle emission process.

The GAN-based source is an experimental feature in GATE. While it offers promising advantages in terms of reduced file size and simulation speed, users are encouraged to approach it cautiously. We strongly recommend thoroughly reviewing the associated publications [\[Sarrut et al, PMB, 2019\]](https://doi.org/10.1088/1361-6560/ab3fc1), [\[Sarrut et al, PMB, 2021\]](https://doi.org/10.1088/1361-6560/abde9a), and [\[Saporta et al, PMB, 2022\]](https://doi.org/10.1088/1361-6560/aca068) to understand the method’s assumptions, limitations, and best practices. This method is best suited for research purposes and may not yet be appropriate for clinical or regulatory applications without extensive validation.

<a id="reference-40"></a>
## Reference

<div class="autoclass">

opengate.sources.gansources.GANSource

</div>

<div class="autoclass">

opengate.sources.gansources.GANPairsSource

</div>


<!-- Source: user_guide_reference_sources_phid_source.rst -->


<a id="phid-source-photon-from-ion-decay"></a>
# PHID source (Photon from Ion Decay)

<a id="description-39"></a>
## Description

PHID (Photon from Ion Decay) is a virtual source model that generates photons emitted in the complex decay chain process of alpha-emitter radionuclides, typically for use during simulation of SPECT image acquisition. Given an alpha-emitter radionuclide, the model extracts from Geant4 databases the photon emission lines from all decaying daughters for both isometric transition and atomic relaxation processes. According to a given time range, abundances and activities in the decay chain are considered thanks to the Bateman equations, taking into account the decay rates and the initial abundances. It generates photons with the correct energy and temporal distribution, avoiding the costly Monte Carlo simulation of the complete decay chain. Photons emitted from Bremsstrahlung are ignored, but are not significant for SPECT imaging. Also, the model is not expected to be correct for gammas below 20-30 keV.

See [Sarrut et al 2024 Phys. Med. Biol.](https://doi.org/10.1088/1361-6560/ad3881).

To use such a source, declare a “PhotonFromIonDecaySource” with an ion as particle name, like the “GenericSource”. Only the gammas emitted by atomic relaxation and isomeric transition will be created and tracked. The timing is taken into account by using a TAC (Time Activity Curve) automatically computed from the start and end time of the simulation. The TAC is then binned and the number of bins can be modified. See [test053](https://github.com/OpenGATE/opengate/tree/master/opengate/tests/src/source/).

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

<a id="command-line-tools"></a>
## Command line tools

Also, several command lines tools are provided :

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

<a id="reference-41"></a>
## Reference

<div class="autoclass">

opengate.sources.phidsources.PhotonFromIonDecaySource

</div>


<!-- Source: user_guide_reference_sources_phase_space_source.rst -->


<a id="phase-space-source"></a>
# Phase Space Source

<a id="description-40"></a>
## Description

The Phase Space source is a source type within GATE that utilizes a prebuilt Phase Space to emit particles. Each particle emitted at the beginning of an event is based on the particle’s state (position, energy, direction, particle type, and weight) stored in the Phase Space file.

To use this source, declare a <span class="title-ref">PhaseSpaceSource</span> within the <span class="title-ref">add_source</span> method. The file path of the desired Phase Space source must be provided. Only ROOT files are supported as input for this source.

By default, the parameter names corresponding to the particle states align with the ROOT output generated by the `~.opengate.actors.digitizers.PhaseSpaceActor`. However, users can provide custom ROOT files and specify alternative parameter names for the particle state components. The Phase Space file is read sequentially starting from the beginning by default. The <span class="title-ref">entry_start</span> option allows users to specify a custom starting point within the file.

To optimize performance and reduce computational costs associated with event-by-event file access, a batch of (N) particles is preloaded into the computer’s RAM. The batch size (N) is user-definable, with 100,000 being a recommended trade-off between memory usage and performance.

Additionally, users can apply positional offsets or rotation matrices to the positions and directions read from the Phase Space file. By default, the positions and directions of particles are defined relative to the coordinates of the parent volume. Setting the <span class="title-ref">global_flag</span> option to <span class="title-ref">True</span> changes this behavior, allowing particles to be emitted according to the world coordinate system.

Below is an example Python script for defining a Phase Space source:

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

``` python
source.entry_start = np.random.randint(0, 10**9, sim.number_of_threads)
```

If any of the provided <span class="title-ref">entry_start</span> indices exceed the size of the Phase Space file, the index will be adjusted automatically using the modulo operator relative to the file size.

<a id="reference-42"></a>
## Reference

<div class="autoclass">

opengate.sources.phspsources.PhaseSpaceSource

</div>


<!-- Source: user_guide_reference_fields.rst -->


<a id="details-electromagnetic-fields"></a>
# Details: Electromagnetic fields

\[TO BE COMPLETED\]

<a id="base-class-reference"></a>
## Base class reference

<div class="autoclass" members="" show-inheritance="">

opengate.geometry.fields.FieldBase

</div>

<div class="autoclass" members="" show-inheritance="">

opengate.geometry.fields.MagneticField

</div>

<div class="autoclass" members="" show-inheritance="">

opengate.geometry.fields.ElectroMagneticField

</div>

<div class="autoclass" members="" show-inheritance="">

opengate.geometry.fields.ElectricField

</div>

> [!NOTE]
> The class documention of G4FieldManager is incomplete (lacking method signatures and descriptions of what they actually do). It's kind of a place holder and helps to get the number of Sphinx warnings to be zero.

<a id="g4-field-manager-class-reference"></a>
## G4 Field Manager class reference

>


<!-- Source: user_guide_reference_filters.rst -->


<a id="details-filters"></a>
# Details: Filters

<a id="overview-2"></a>
## Overview

Filters are objects attached to **Actors** that accept or reject a particle, track, or step based on specific criteria. If a filter rejects a step, the actor will ignore it (e.g., a `PhaseSpaceActor` will not record the particle, or a `KillActor` will not kill it).

Gate provides a "Pythonic" syntax to create and combine filters naturally using logical operators.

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

<a id="syntax-and-logic"></a>
## Syntax and Logic

The `GateFilterBuilder` factory (conveniently abbreviated as `F` in a user script) allows you to build filters based on simulation attributes.

<a id="attribute-comparison"></a>
### Attribute Comparison

You can compare attributes (like Energy, Time, Position) using standard Python comparison operators: `<`, `<=`, `>`, `>=`, `==`, `!=`. The results of the comparison statement is the actual filter to be attached to the actor.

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

<a id="logical-combination"></a>
### Logical Combination

Filters can be combined using bitwise operators:

- **AND** (`&`): Both conditions must be true.
- **OR** (`|`): At least one condition must be true.
- **NOT** (`~`): Invert the condition.

> [!WARNING]
> **Parentheses are mandatory!** Due to Python's operator precedence, you must wrap every comparison in parentheses when combining them.
>
> - **Correct:** `(F.KineticEnergy > 10) & (F.ParticleName == "gamma")`
> - **Wrong:** `F.KineticEnergy > 10 & F.ParticleName == "gamma"` (Raises a syntax error)

<a id="available-attributes"></a>
### Available Attributes

You can filter on any attribute available in the `GateDigiAttributeManager` (C++ class). Common attributes include:

- `KineticEnergy`, `TotalEnergyDeposit`
- `GlobalTime`, `LocalTime`
- `PostPosition_X`, `PostPosition_Y`, `PostPosition_Z`
- `PreDirection_X`, `PreDirection_Y`, `PreDirection_Z`
- `ParticleName`, `CreatorProcess`
- `TrackID`, `ParentID`, `RunID`, `EventID`

<a id="special-filters"></a>
## Special Filters

<a id="unscattered-primary-filter"></a>
### Unscattered Primary Filter

This filter accepts particles that are primary particles and have not yet undergone any interaction (scattering).

``` python
# Syntax 1: Using the property directly
f = F.UnscatteredPrimaryFlag

# Syntax 2: Explicit comparison
f = (F.UnscatteredPrimaryFlag == True)

# Syntax 3: Reject unscattered (keep only scattered)
f = ~F.UnscatteredPrimaryFlag
```

<a id="reference-43"></a>
## Reference

<div class="autoclass">

opengate.actors.filters.GateFilterBuilder

</div>

<div class="autoclass">

opengate.actors.filters.FilterBase

</div>

<div class="autoclass">

opengate.actors.filters.AttributeComparisonFilter

</div>

<div class="autoclass">

opengate.actors.filters.BooleanFilter

</div>

<div class="autoclass">

opengate.actors.filters.UnscatteredPrimaryFilter

</div>


<!-- Source: user_guide_advanced.rst -->


<a id="details-physics"></a>
# Details: Physics

<a id="physics-lists"></a>
## Physics lists

The names of the Geant4 physics lists are composed of a first part concerning hadronic physics:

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

In GATE, you can also select the electromagnetic part of a physics list only, e.g.

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics_option4"
```

The simulation will then not consider any hadronic (nuclear) interactions. For the seasoned Geant4 users: Technically speaking, G4EmStandardPhysics_option4 is not a physics list in Geant4, but a PhysicsConstructor. GATE is implemented in a way that you can use it as if it were a phsyics list, which makes usage much easier.

Have a look at the [Geant4 guide](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html) for more details. Note that the Geant4 physics lists can change according to the Geant4 version (those above are for Geant4 10.7).

<a id="radioactive-decay-2"></a>
## Radioactive Decay

Under the hood, the setting `sim.physics_manager.enable_decay = True` will add two processes to the Geant4 list of processes: G4DecayPhysics and G4RadioactiveDecayPhysics. These processes are required particularly if a decaying generic ion (such as F18) is used as a source. Additional information can be found here:

- [Geant4 Particle Decay Process](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/physicsProcess.html#particle-decay-process)
- [Geant4 Decay Physics](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsReferenceManual/html/decay/decay.html)
- [Physics List](https://geant4-userdoc.web.cern.ch/UsersGuides/PhysicsListGuide/html/physicslistguide.html)
- [Nuclear Data Table](http://www.lnhb.fr/nuclear-data/nuclear-data-table/)

<a id="production-cuts-2"></a>
## Production cuts

[Geant4 User Guide: Tracking and Physics](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/thresholdVScut.html)

[Cuts per Region](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/cutsPerRegion.html)

<a id="user-limits"></a>
## User limits

[User Limits](https://geant4-userdoc.web.cern.ch/UsersGuides/ForApplicationDeveloper/html/TrackingAndPhysics/userLimits.html)

<a id="acollinearity-of-annihilation-photons-apa"></a>
## Acollinearity of Annihilation Photons (APA)

Without modifications, most annihilation photon pairs from positron-electron annihilation will be collinear. For water between 20–30°C, the deviation of APA follows a 2D Gaussian distribution with a FWHM of 0.5° ([Colombino et al. 1965](https://link.springer.com/article/10.1007/BF02748591)).

<a id="ion-or-e-source"></a>
### Ion or e+ source

To enable this behavior in a simulation, the user needs to set the <span class="title-ref">MeanEnergyPerIonPair</span> of all the materials where APA is desired to 0.5 eV ([Geant4 Release note](https://www.geant4.org/download/release-notes/notes-v10.7.0.html)). This is done differently depending on whether the material is defined by Geant4, in <span class="title-ref">GateMaterials.db</span> or created dynamically. Note: not all physics lists simulate APA (em_standard does but not Penelope).

<a id="geant4-default-material"></a>
#### Geant4 default material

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

<a id="material-defined-in-gatematerials-db"></a>
#### Material defined in <span class="title-ref">GateMaterials.db</span>

``` python
# Provide the location of GateMaterials.db to the volume manager.
sim.volume_manager.add_material_database(path_to_gate_materials_db)

# Set the MeanEnergyPerIonPair of the material in the physics manager
# material_of_interest is the name of the material of interest, which should be defined in GateMaterials.db located at path_to_gate_materials_db
sim.physics_manager.mean_energy_per_ion_pair[material_of_interest] = 5.0 * eV
```

<a id="material-created-dynamically"></a>
#### Material created dynamically

``` python
# Provide a description of the material to the volume manager
# material_of_interest is the name of the material of interest
sim.volume_manager.material_database.add_material_nb_atoms(material_of_interest, ex_elems, ex_nbAtoms, ex_density)

# Set the MeanEnergyPerIonPair of the material in the physics manager
# material_of_interest is the name of the material of interest, which should be defined in GateMaterials.db located at path_to_gate_materials_db
sim.physics_manager.mean_energy_per_ion_pair[material_of_interest] = 5.0 * eV
```

**Further considerations**

The property needed to simulate APA, as expected in PET imaging, is defined at the level of materials, not at the volume level. In other words, if one needs a water volume where annihilation photons will have acollinearity and another water volume without it in the simulation, two materials (e.g., water_aco and water_colin) need to be defined, with only the former using the code previously shown.

More recently, [\[Shibuya et al. 2007\]](https://iopscience.iop.org/article/10.1088/0031-9155/52/17/010) have shown that the deviation of APA in a human subject follows a double Gaussian distribution with a combined FWHM of 0.55°. While the double Gaussian distribution currently cannot be reproduced in GATE, setting the <span class="title-ref">MeanEnergyPerIonPair</span> of the material to 6.0 eV results in a 2D Gaussian with a FWHM of 0.55°.

**WARNING:** Currently, it is unknown if setting the <span class="title-ref">MeanEnergyPerIonPair</span> parameter to a non-zero value has an impact on other facets of Geant4 physics and thus on the GATE simulation.

<a id="back-to-back-source"></a>
### Back-to-back source

For a source defined as a <span class="title-ref">back_to_back</span> particle, activation of APA is straightforward: .. code-block:: python

> \# Assuming that 'your_source' is a source defined as a 'back_to_back' particle your_source.direction.accolinearity_flag = True

By default, the deviation of APA is defined as a 2D Gaussian distribution with a FWHM of 0.5°. If the user desire to modify the FWHM of the APA deviation, it can be done with the following: .. code-block:: python

> \# Assuming that 'your_source' is a source defined as a 'back_to_back' particle your_source.direction.accolinearity_flag = True \# Assuming that a FWHM of 0.55 deg is desired your_source.direction.accolinearity_fwhm = 0.55 \* deg

**WARNING:** The implementation of APA for <span class="title-ref">back_to_back</span> sources is based on assuming that its deviation follows a 2D Gaussian distribution. This is a simplification of the true physical process.

<a id="material-ionisation-potential"></a>
## Material Ionisation Potential

The ionisation potential is the energy required to remove an electron to an atom or a molecule. By default, the ionization potential is calculated thanks to the Bragg’s additivity rule. Users can modify the <span class="title-ref">MeanExcitationEnergy</span> of a material, and therefore the material's ionisation potential, similarly to how described for the <span class="title-ref">MeanEnergyPerIonPair</span>. **WARNING:** changing this value for G4_WATER will not affect the simulation, as the default value will be used.

``` python
# Provide the location of GateMaterials.db to the volume manager.
sim.volume_manager.add_material_database(path_to_gate_materials_db)

# Set the MeanExcitationEnergy of the material in the physics manager
# material_of_interest is the name of the material of interest, which should be defined in GateMaterials.db located at path_to_gate_materials_db
sim.physics_manager.material_ionisation_potential[material_of_interest] =  75.0 * eV
```

<a id="background-information-on-physics-lists-in-geant4-and-gate"></a>
## Background information on physics lists in Geant4 and GATE

This section provides you with background information on the way GATE and Geant4 handle physics lists. To go in depth, you can also read the \[guide from Geant4\](<https://geant4.web.cern.ch/documentation/dev/plg_html/PhysicsListGuide/physicslistguide.html>).

Geant4 knows "processes" as the basic concept (C++ class) that handles physics interactions. It groups processes that describe logically related interactions into so-called Physics Constructors. G4EmStandardPhysics is such a constructor. It groups processes that describe electromagnetic interactions. G4OpticalPhysics is another such grouping. There are also constructors related to hadron physics, or nuclear decay, etc.

A physics list is a grouping at yet another logical level. It combines physics constructors, and it provides the user with functionality to combine them while attempting to keep to whole list coherent. There can only be 1 physics list per simulation. Internally, Geant4 distinguishes between physics constructors in terms of physics type and mutually excludes constructors with the same physics type. For example: a physics list can only contain physics constructor for elastic hadron physics (physics type 5). There are, however, physics constructors that can be added to a list without requiring another constructor to be removed, e.g. Optical physics, because the processes grouped in the constructor do not compete with processes from another constructor. Constructors that do not impose a compatibility check have physics type 0. Mutually exclusive constructors have physics type \>0, e.g. bHadronElastic = 5, bHadronInelastic = 6, etc.

Now to GATE: Geant4 pre-implements reference physics lists with different hadron physics constructors, and with and without additional electronic magnetic constructors (see above). It does not, however, pre-implement pure electromagnetic physics lists. To allow users to say:

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
```

GATE dynamically creates a physics list class around the G4EmStandardPhysics physics constructor. Additionally, GATE allows users to add other physics constructors to the physics list, e.g. "G4OpticalPhysics". So technically, when you write:

``` python
sim.physics_manager.physics_list_name = "G4EmStandardPhysics"
sim.physics_manager.special_physics_constructors = ["G4OpticalPhysics"],
```

You get a physics list created based on G4EmStandardPhysics extended by the processes from the G4OpticalPhysics constructor.

If you write

``` python
sim.physics_manager.physics_list_name = "G4OpticalPhysics"
```

You get a physics list created based on G4OpticalPhysics, that's it. No process from G4EmStandardPhysics, unless also present in the G4OpticalPhysics constructor.


<!-- Source: user_guide_optical_photons.rst -->


<a id="details-optical-photons"></a>
# Details: Optical photons

Before discussing how to use the optical photon tracking, it has to be mentioned that there are a few disadvantages in using optical transport. First, the simulation time will increase dramatically. For example, most scintillators used in PET generate in the order of 10,000 optical photons at 511 keV, which means that approximately 10,000 more particles have to be tracked for each annihilation photon that is detected. Although the tracking of optical photons is relatively fast, a simulation with optical photon tracking can easily be a factor thousand slower than one without. Finally, in order to perform optical simulations, many parameters are needed for the materials and surfaces, some of which may be difficult to determine.

<a id="optical-photon-generation"></a>
## Optical Photon Generation

Optical photon source can be implemented as any particle source using the GenericSource class. The particle type should be set to <span class="title-ref">opticalphoton</span>. Optical photon polarization is not yet implemented. A random polarization is therefore assumed.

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

<a id="optical-photon-physics"></a>
## Optical photon physics

To enable optical physics in Gate10, one must add the following line:

``` python
sim.physics_manager.special_physics_constructors.G4OpticalPhysics = True
```

This allows the following processes:

- OpticalAbsorption
- OpticalRayleigh
- OpticalBoundary
- OpticalMie
- OpticalWLS
- Scintillation
- Cerenkov

<a id="defining-material-properties"></a>
## Defining material properties

The optical properties of materials are stored in a material property table. In this table each of the properties of a material is identified by a name. There are two kinds of properties. The first are constant properties, these contain only one value. The second are property vectors, these contain properties that depend on the energy of the optical photon. Such a vector is a list of energy-value pairs.

The property tables for the materials used in a simulation are to be stored in a file separate from the material database. This makes it easier to change the properties without having to change the material database. This file should be named *Materials.xml*. When GATE reads in a material from the materials database, it also checks if the Materials.xml file contains a property table for this material. If so, this table is read in and coupled to the material.

This file can be imported in your Python script using the following line:

``` python
sim.physics_manager.optical_properties_file = "path_to_file/Materials.xml"
```

The following sections describe the properties that can be defined in the *Materials.xml* file for the various optcial processes.

<a id="scintillation"></a>
## Scintillation

A scintillator is characterized by its photon emission spectrum. The scintillation follows an exponential decay with up to three time constants. The relative strength of the components as a fraction of the total scintillation yield is given by <span class="title-ref">SCINTILLATIONYIELD1</span>, <span class="title-ref">SCINTILLATIONYIELD2</span> and <span class="title-ref">SCINTILLATIONYIELD3</span>. The emission spectra of the decays are given by the property vectors <span class="title-ref">SCINTILLATIONCOMPONENT1</span>, <span class="title-ref">SCINTILLATIONCOMPONENT2</span> and <span class="title-ref">SCINTILLATIONCOMPONENT3</span> and the time constants <span class="title-ref">SCINTILLATIONTIMECONSTANT1</span>, <span class="title-ref">SCINTILLATIONTIMECONSTANT2</span> and <span class="title-ref">SCINTILLATIONTIMECONSTANT3</span>. These vectors specify the probability that a photon with the given energy is emitted. The sum of each of the vectors should therefore be one.

In order to have scintillation in a material, the first parameter that has to be specified is the <span class="title-ref">SCINTILLATIONYIELD</span> (1/Mev, 1/keV), which gives the number of photons that is emitted per amount of energy absorbed, or, more precisely, it gives the expectation value of this number, since the real number of emitted photons follows a normal distribution. The variance of this normal distribution is <span class="title-ref">RESOLUTIONSCALE</span> times this expectation value. Thus, for example, when a gamma photon deposits amount of energy in the scintillator, optical photons are emitted with an expectation value of:

``` math
\mu_N = E \cdot SCINTILLATIONYIELD
```

...

and a standard deviation of :

``` math
\sigma_N = RESOLUTIONSCALE \cdot \sqrt{E \cdot SCINTILLATIONYIELD}.
```

The parameters <span class="title-ref">RESOLUTIONSCALE</span> can be calculated from the energy resolution of the scintillator. The energy resolutions specified in the literature may contain contributions of electronic noise. The energy resolution needed to calculate the RESOLUTIONSCALE should be the intrinsic energy resolution of the scintillator.

``` math
RESOLUTIONSCALE = \frac{R}{2 \sqrt{2 \cdot \log(2)}} \cdot \sqrt{E \cdot SCINTILLATIONYIELD},
```

where <span class="title-ref">R</span> is the energy resolution (FWHM - Full width at half maximum) at energy \`E\`:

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

<a id="cerenkov-photons"></a>
## Cerenkov photons

The radiation of Cerenkov light occurs when a charged particle moves through a dispersive medium faster than the group velocity of light in that medium. Photons are emitted on the surface of a cone, whose opening angle with respect to the particle’s instantaneous direction decreases as the particle slows down. To generate Cerenkov optical photons in a material, refractive index must be specified using the material property name <span class="title-ref">RINDEX</span>.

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

**Warning about Cherenkov process:** Only activating the Cherenkov process is not enough to add the Cerenkov process in a volume. One also need to define an appropriate physics cut in the volume of interest, for the particule type of interest. For instance a cut in the order of 0.1 mm is required for electrons in order to generate Cerenkov photons.

``` python
sim.physics_manager.set_production_cut(my_volume.name, "e-", 0.1*mm)
```

<a id="absorption"></a>
## Absorption

This process kills the particle. It requires the Material.xml properties filled by the user with the Absorption length ABSLENGTH (average distance traveled by a photon before being absorbed by the medium):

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

<a id="mie-scattering"></a>
## Mie Scattering

Mie Scattering is an analytical solution of Maxwell’s equations for scattering of optical photons by spherical particles. It is significant only when the radius of the scattering object is of order of the wave length.The analytical expressions for Mie Scattering are very complicated. One common approximation (followed by Geant4) made is called Henyey-Greenstein (HG).

The Geant4 implementation of this model defines the differential cross section by:

``` math
\frac{d\sigma}{d\Omega} = r\frac{d\sigma(\theta_f, g_f)}{d\Omega} + (1-r)\frac{d\sigma(\theta_b, g_b)}{d\Omega},
```

where the forward (repectively backward) anisotropy is defined by the parameter $`g_f`$ (respectively $`g_b`$). It corresponds to:

``` math
g_{f,b} = <\cos[\theta_{f, b}]>,
```

the average cosine of the forward and backward scatterings angle $`\theta_{f,b}`$. These forward and backward anisotropies are defined in GATE in the *Materials.xml* file as the parameters <span class="title-ref">MIEHG_FORWARD</span> and <span class="title-ref">MIEHG_BACKWARD</span>. The parameter $`r`$ is the ratio of forward to total scattering. It is defined in GATE in the *Materials.xml* file as the parameter <span class="title-ref">MIEHG_FORWARD_RATIO</span>. Finally the energy-dependant scattering length is defined in the *Materials.xml* file as the parameter <span class="title-ref">MIEHG</span>.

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

<a id="rayleigh-scattering"></a>
## Rayleigh Scattering

Rayleigh scattering is the scattering of light by particles much smaller than the wavelength of the light. It is implemented in Geant4 as a special case of Mie scattering. It is defined in GATE as a energy-dependant scattering length vector in the *Materials.xml* file with the parameter <span class="title-ref">RAYLEIGH</span>.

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

<a id="fluorescence-wavelength-shifting-wls"></a>
## Fluorescence / Wavelength shifting (WLS)

Fluorescence is a 3 step process: The fluorophore is in an excited state after the absorption of an optical photon provided by an external source (laser, lamp). The life time of the excited state is of order of 1-10ns during which the fluorophore interacts with its environment and ends-up in a relaxed-excited state. The last step is the emission of a fluorescent photon which energy/wave length is smaller(larger) than the one of the excitation optical photon.

![image](../figures/optical_fluorescence.gif)

Gate user needs to provide four parameters/properties to define the fluorescent material: <span class="title-ref">RINDEX</span>, <span class="title-ref">WLSABSLENGTH</span>, <span class="title-ref">WLSCOMPONENT</span> and <span class="title-ref">WLSTIMECONSTANT</span>. The <span class="title-ref">WLSABSLENGTH</span> defines the fluorescence absorption length which is the average distance travelled by a photon before it is absorbed by the fluorophore. This distance could be very small but probably not set to 0 otherwise the photon will be absorbed immediately upon entering the fluorescent volume and fluorescent photon will appear only from the surface. The <span class="title-ref">WLSCOMPONENT</span> describes the emission spectrum of the fluorescent volume by giving the relative strength between different photon energies. Usually these numbers are taken from measurements (i.e. emission spectrum). The <span class="title-ref">WLSTIMECONSTANT</span> defines the time delay between the absorption and re-emission. The WLS process has an absorption spectrum and an emission spectrum. If these overlap then a WLS photon may in turn be absorpted and emitted again. If you do not want that you need to avoid such overlap. The WLS process does not distinguish between "original" photons and WLS photons:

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

<a id="boundary-processes"></a>
## Boundary Processes

When a photon arrives at a medium boundary its behavior depends on the nature of the two materials that join at that boundary.

In the case of two dielectric materials, the photon can undergo total internal reflection, refraction or reflection, depending on the photon’s wavelength, angle of incidence, and the refractive indices on both sides of the boundary. In the case of an interface between a dielectric and a metal, the photon can be absorbed by the metal or reflected back into the dielectric. When simulating a perfectly smooth surface, the user doesn’t have to provide a G4Surface. The only relevant property is the refractive index (RINDEX) of the two materials on either side of the interface. Geant4 will calculate from Snell’s Law the probabilities of refraction and reflections.

<a id="defining-surfaces"></a>
### Defining surfaces

![image](../figures/surface-definition.png)

The photon travels through the surface between the two volumes Volume1 and Volume2. The surface between Volume1 and Volume2 is NOT the same surface as that between Volume2 and Volume1; the surface definition is directional. When there is optical transport in both directions, two surfaces should be created.

To create optical surfaces from Volume1 to Volume2 and *vice versa*, the following commands should be used:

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

``` python
sim.physics_manager.surface_properties_file = "path_to/SurfaceProperties.xml"
```

*Note: a \`SurfaceProperties.xml \<https://github.com/OpenGATE/opengate/blob/master/opengate/data/SurfaceProperties.xml\>\`\_ file already containing many surfaces type is loaded by default when imortint the opengate module. It is located in the Gate installation directory in the \`data\` folder.*

Surfaces can be defined in this file in two ways corresponding to two boundary models: - The **LUT_Davis model** ; - The **Unified model**.

<a id="lut-davis-model"></a>
### LUT_Davis model

This is a model for optical transport called the LUT Davis model \[Roncali& Cherry(2013)\]. The model is based on measured surface data and allows the user to choose from a list of available surface finishes. Provided are a rough and a polished surface that can be used without reflector, or in combination with a specular reflector (e.g. ESR) or a Lambertian reflector (e.g. Teflon). The specular reflector can be coupled to the crystal with air or optical grease. Teflon tape is wrapped around the crystal with 4 layers.

``` XML
<surface model="DAVIS" name="RoughTeflon_LUT" type="dielectric_LUTDAVIS" finish="RoughTeflon_LUT">
</surface>
```

The above example show how the <span class="title-ref">RoughTeflon_LUT</span> surface name is defined. Surface names of available LUTs are:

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

The user can extend the list of finishes with custom measured surface data. In GATE, this can be achieved by utilising [this](https://github.com/LUTDavisModel/Standalone-Application-Installers) tool to calculate LUTs. In the LUT database, typical roughness parameters obtained from the measurements are provided to characterize the type of surface modelled:

- ROUGH: $`Ra=0.48 µm`$, $`\sigma=0.57 µm`$, $`Rpv=3.12 µm`$
- POLISHED: $`Ra=20.8 nm`$, $`\sigma=26.2 nm`$, $`Rpv=34.7 nm`$

with $`Ra`$ the average roughness ; $`\sigma`$ the roughness rms and $`Rpv`$ the peak-to-valley ratio.

In addition, the detector surface, called **Detector_LUT**, defines a polished surface coupled to a photodetector with optical grease or a glass interface (similar index of refraction 1.5). Any surface can be used as a detector surface when the Efficiency is set according to the following example:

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

<a id="background-2"></a>
#### Background

The crystal topography is obtained with atomic force microscopy (AFM). From the AFM data, the probability of reflection (1) and the reflection directions (2) are computationally determined, for incidence angles ranging from 0° to 90°. Each LUT is computed for a given surface and reflector configuration. The reflection probability in the LUT combines two cases: directly reflected photons from the crystal surface and photons that are transmitted to the reflector surface and later re-enter the crystal. The key operations of the reflection process are the following: The angle between the incident photon (Old Momentum) and the surface normal are calculated. The probability of reflection is extracted from the first LUT. A Bernoulli test determines whether the photon is reflected or transmitted. In case of reflection two angles are dcoden from the reflection direction LUT.

![image](../figures/flowchart_lut_model.png)

Old Momentum to New Momentum. The old momentum is the unit vector that describes the incident photon. The reflected/transmitted photon is the New Momentum described by two angles $`\phi`$, $`\theta`$.

<a id="unified-model"></a>
### UNIFIED Model

The UNIFIED model allows the user to control the radiant intensity of the surface: Specular lobe, Specular spike, Backscatter spike (enhanced on very rough surfaces) and Reflectivity (Lambertian or diffuse distribution). The sum of the four constants is constrained to unity. In that model, the micro-facet normal vectors follow a Gaussian distribution defined by sigmaalpha ($`\sigma_{\alpha}`$) given in degrees. This parameter defines the standard deviation of the Gaussian distribution of micro-facets around the average surface normal. In the case of a perfectly polished surface, the normal used by the G4BoundaryProcess is the normal to the surface.

![image](../figures/reflection_types-and-microfacets.png)

An example of a surface definition looks like:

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

is dcoden for the micro facet that is hit by the optical photon. Using the angle of incidence of the optical photon with respect to this micro facet and the refractive indices of the two media, the probability of reflection is calculated.

In case the optical photon is reflected, four kinds of reflection are possible. The probabilities of the first three are given by the following three property vectors: - SPECULARSPIKECONSTANT gives the probability of specular reflection about the average surface normal - SPECULARLOBECONSTANT gives the probability of specular reflection about the surface normal of the micro facet - BACKSCATTERCONSTANT gives the probability of reflection in the direction the optical photon came from

LAMBERTIAN (diffuse) reflection occurs when none of the other three types of reflection happens. The probability of Lambertian reflection is thus given by one minus the sum of the other three constants.

![image](../figures/reflections_specular_diffuse_spread.gif)

When the photon is refracted, the angle of refraction is calculated from the surface normal (of the average surface for polished and of the micro facet for rough) and the refractive indices of the two media.

When an optical photon reaches a painted layer, the probability of reflection is given by the property vector <span class="title-ref">REFLECTIVITY</span>. In case the paint is on the inside of the surface, the refractive indices of the media are ignored, and when the photon is reflected, it undergoes Lambertian reflection.

When the paint is on the outside of the surface, whether the photon is reflected on the interface between the two media is calculated first, using the method described in the previous section. However, in this case the refractive index given by the property vector RINDEX of the surface is used. When the photon is refracted, it is reflected using Lambertian reflection with a probability <span class="title-ref">REFLECTIVITY</span>. It then again has to pass the boundary between the two media. For this, the method described in the previous section is used again and again, until the photon is eventually reflected back into the first medium or is absorbed by the paint.

A dielectric_dielectric surface may have a wavelength dependent property <span class="title-ref">TRANSMITTANCE</span>. If this is specified for a surface it overwrites the Snell’s law’s probability. This allows the simulation of anti-reflective coatings.

<a id="detection-of-optical-photons"></a>
#### Detection of optical photons

Optical photons can be detected by using a dielectric-metal boundary. In that case, the probability of reflection should be given by the <span class="title-ref">REFLECTIVITY</span> property vector. When the optical photon is reflected, the UNIFIED model is used to determine the reflection angle. When it is absorbed, it is possible to detect it. The property vector <span class="title-ref">EFFICIENCY</span> gives the probability of detecting a photon given its energy and can therefore be considered to give the internal quantum efficiency. Note that many measurements of the quantum efficiency give the external quantum efficiency, which includes the reflection: $`external quantum efficiency = EFFICIENCY \cdot(1-REFLECTIVITY)`$.

The hits generated by the detection of the optical photons are generated in the volume from which the optical photons reached the surface. This volume should therefore contain a digitizer.

<a id="optigan"></a>
##### OptiGAN

Refer to this [testcase](https://github.com/OpenGATE/opengate/blob/6cd98d3f7d76144889b1615e28a00873ebc28f81/opengate/tests/src/source/test081_simulation_optigan_with_random_seed.py) for a simulation example.

In the default optical simulations of Gate v10, each optical photon generated is treated as a separate track, which can be quite resource-intensive. For instance, approximately one second is required to simulate the spatial distribution of optical photons detected from a single 511 keV gamma ray interaction in a 20 mm thick layer of bismuth germanate (BGO), which has a light yield of about 8500 photons per MeV. Recent advancements in Monte Carlo simulations using deep learning, particularly with Generative Adversarial Networks (GANs), have shown significant potential in reducing simulation times. We have adopted a specific type of GAN known as Wasserstein GAN to enhance the efficiency of generating optical photons in scintillation crystals, which we have named OptiGAN. For more detailed information, you can refer to this [research paper](https://iopscience.iop.org/article/10.1088/2632-2153/acc782).

The OptiGAN model trained with 3 x 3 x 3 mm<sup>3</sup> BGO crystal is already included with Gate 10. More models will be added in the future.

Users can utilize OptiGAN in two ways: they can integrate it into the simulation file, or they can use it after running the simulation.

<a id="method-1-running-optigan-with-simulation"></a>
## Method 1 - Running OptiGAN with Simulation

``` python
optigan = OptiGAN(input_phsp_actor=phsp_actor)
```

<a id="method-2-running-optigan-after-simulation"></a>
## Method 2 - Running OptiGAN After Simulation

``` python
optigan = OptiGAN(root_file_path=hc.get_output_path())
```

Method 1 can be used when a user wants to run OptiGAN within the same simulation file. The `input_phsp_actor` parameter must be set to the phase space actor attached to the crystal in the simulation. The output will then be saved in the folder specified by `sim.output_dir`.

Method 2 can be used when a user wants to use OptiGAN in a file outside their main simulation file. In this case, the `root_file_path` must be set to the path of the root file obtained from the simulation.

<a id="workflow-of-optigan-module-in-gate-10"></a>
## Workflow of OptiGAN module in Gate 10

![image](../figures/optigan_working.png)

OptiGAN requires two pieces of input information: the position of gamma interaction in the crystal and the number of optical photons emitted. This information is automatically parsed from the root files when users utilize OptiGAN.

- **Position of gamma interaction:** This refers to the coordinate information of gamma interaction with the scintillation crystal.
- **Number of optical photons emitted:** This indicates the total number of optical photons emitted per gamma event.

Obtaining the number of optical photons emitted without modifying Geant4 is challenging. As a workaround for now, we ask users to use a kill actor and add a filter in the test case to eliminate optical photons.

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

![image](../figures/kill_actor.png)

The analysis of computation time gained by using OptiGAN in GATE 10 is still under investigation by the team at UC Davis.


<!-- Source: user_guide_voxelization.rst -->


<a id="details-volume-and-source-voxelization"></a>
# Details: Volume and source voxelization

Voxelization refers to converting Geant4 volumes, composed of analytical shapes such as boxes, spheres, and cylinders, into a 3D image represented as a matrix of voxels. Although particle tracking is generally slower in voxelized volumes (images), voxelization is valuable in several scenarios, such as computing the attenuation map of volumes for image reconstruction.

The example <span class="title-ref">test015_iec_phantom_voxelize_5</span> illustrates the different steps with complete voxelization of the NEMA IEC 6 spheres phantom.

<a id="from-volumes-to-voxels"></a>
## From volumes to voxels

To voxelize a specified volume, including all its sub-volumes, use the function call <span class="title-ref">voxelize_geometry</span>. This function requires as input a simulation object that contains the volumes to be voxelized. The second parameter, <span class="title-ref">extent</span>, defines the sub-portion of the scene to be voxelized. By default, it is set to <span class="title-ref">auto</span>, in which case GATE automatically determines the sub-portion to include all volumes within the simulation. Alternatively, <span class="title-ref">extent</span> can be specified as either a tuple of two 3-vectors indicating the diagonally opposite corners of a box-shaped sub-portion of the geometry to be extracted, or as a volume or list of volumes. In the latter scenario, the box is automatically adjusted to encompass the specified volume(s). The third parameter is <span class="title-ref">spacing</span>, which defines the resolution of the output image in millimeters. Additionally, an optional parameter <span class="title-ref">margin</span> can be set to add extra padding (in pixels) around the extracted box-shaped sub-portion specified by <span class="title-ref">extent</span>.

This algorithm creates an empty image corresponding to the defined <span class="title-ref">extent</span>, iterates over all the voxels within this image, and checks which volume is located at the center of each voxel within the simulation scene. For each distinct volume encountered, a label (an integer) is assigned to the voxel. The correspondence between each label and its associated volume along with its material is recorded.

``` python
# voxelize
volume_labels, image = voxelize_geometry(sim, extent=my_phantom, spacing=(3*mm, 3*mm, 3*mm, margin=1)

# write all output
filenames = write_voxelized_geometry(sim, volume_labels, image, "voxelized_scene.mhd")
```

The output of <span class="title-ref">voxelize_geometry</span> is an image in ITK format and <span class="title-ref">volume_labels</span>, a dictionary structure that describes the correspondence between image voxel values (or labels), the volume name in the scene, and the corresponding material. The second helper function, named <span class="title-ref">write_voxelized_geometry</span>, will write all necessary files for subsequent reading and usage of the voxelized image as a volume in GATE (see the next section). There are four different written files:

- \`volume_labels\`: A JSON file containing label, volume names, and material correspondence.
- \`image\`: The voxelized image in MHD file format.
- \`labels\`: A list of labels with material correspondence (3 values
- \`material_database\`: A list of all materials used.

The <span class="title-ref">filenames</span> parameter will contain the automatically generated filenames for these four elements (alternatively, the user can set their own filenames).

<a id="from-voxelization-to-imagevolumes"></a>
## From voxelization to ImageVolumes

Once created, the image can be used in a simulation just like any other <span class="title-ref">ImageVolume</span> object. The previously written files are used to retrieve the correspondence between voxels and materials.

``` python
sim.volume_manager.add_material_database("voxelized_materials.db")
vox = sim.add_volume("ImageVolume", "my_vox")
vox.image = "voxelized_image.mhd"
vox.read_label_to_material("voxelized_labels.json")
```

Here, the three files "voxelized_materials.db", "voxelized_image.mhd" and "voxelized_labels.json" are the ones stored in the previous section.

<a id="from-activity-source-to-voxelized-source"></a>
## From activity source to voxelized source

We also provide a convenient function for creating a voxelized source. This function requires the following inputs: - An image - A dictionary that describes the correspondence between labels and volumes (like in previous version) - A dictionary that maps volumes to activity values

The function generates an image in which each voxel is assigned an activity value.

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

<a id="complete-example-with-the-neam-iec-volume-command-line"></a>
## Complete example with the NEAM IEC volume + command line

The example <span class="title-ref">test015_iec_phantom_voxelize_5</span> demonstrates the complete voxelization process of the NEMA IEC 6-sphere phantom. Additionally, a specific command line facilitates generating various versions of the IEC phantom, as shown below:

``` bash
voxelize_iec_phantom --spacing 1 -a 1 2 3 4 5 6.6 --bg 0.1 --cyl 0.5  --no_shell -o iec_1mm.mhd --output_source iec_1mm_activity.mha
```

This command will generate a voxelized version of the IEC phantom with a resolution of 1mm, saved in the <span class="title-ref">iec_1mm.mhd</span> file. Additionally, three other files related to volumes, labels, and material properties will be generated. In this example, a voxelized source of activity is also stored, with specified activities in the six spheres (1, 2, 3, 4, 5, and 6.6), background (0.1), and the central cylinder (0.5). The specified activities will then be normalized when used as a voxel source.


<!-- Source: user_guide_attenuation.rst -->


<a id="details-attenuation-image"></a>
# Details: Attenuation image

An attenuation map image can be generated from a voxelized volume and its associated materials using the <span class="title-ref">AttenuationImageActor</span>. The example below illustrates how to insert an image as a Geant4 volume and establish a correspondence between pixels and materials. Using this image, the actor creates an attenuation image that matches the dimensions of the <span class="title-ref">ImageVolume</span>, where each pixel is replaced by the linear attenuation coefficient of the respective material. This coefficient, referred to as mu, is derived from the NIST or EPDL database for a specified energy.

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

There is a corresponding command line tools:

``` bash
opengate_photon_attenuation_image -i my_image.mhd -l labels.json --mdb materials.db -o mumap.mhd
```

The inputs of the command line are: 1) the image, 2) the label to material correspondance, 3) a database of material.


<a id="preconfigured-complex-components"></a>
## Preconfigured complex components



<!-- Source: user_guide_contrib.rst -->


<a id="contributions"></a>
# Contributions

The [contrib folder](https://github.com/OpenGATE/opengate/tree/master/opengate/contrib) contains additional utilities and functionalities that extend the core capabilities of OpenGATE. These contributions include commonly used tools and configurations, such as:

- Standard imaging phantoms (e.g., NEMA, IEC)
- Linac models
- Predefined SPECT and PET imaging systems

Several tests within OpenGATE make use of these contributions to facilitate specific applications.

If you would like to propose a new contribution, please contact the development team. Your additions can help enhance the functionality of OpenGATE for the entire community.


<!-- Source: user_guide_contrib_dose_rate.rst -->


<a id="dose-rate-computation"></a>
# Dose rate computation

Dose rate computations can be performed using Monte Carlo simulations, especially in the context of dosimetry for targeted radionuclide therapy. To run the simulations, you need to use the following command:

``` bash
dose_rate dose_rate_test1.json -o outputFolder/
```

The <span class="title-ref">dose_rate_test1.json</span> file contains the input parameters for the simulation: SPECT image, CT image, activity to simulate, radionuclide used, number of threads, and visualization settings.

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

``` python
sim.run_timing_intervals = [[0, 3600 * sec]] for a total duration of one hour.
```

An alternative option is to account for radioactive decay by providing the radionuclide’s half-life. If the simulation starts at t=4s, with 10 MBq simulated, and the half-life of 4s, the simulation will consider 5 MBq instead of 10. The half-life can be added with the following line. More details in the section “Half-life and Time Activity Curve (TAC)” of the page “Source”.

``` python
source.half_life = 60 * sec
```

At present, only four radionuclides can be used in these simulations: 177Lu, 90Y, 111In, and 131I. To speed up the calculations, it is possible to increase the number of threads used. More information in the section “Multithreading” in the page “Description of the simulation object”. However, you can look at the source code of this tool, the file [doserate.py](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/dose/doserate.py) to create your own simulation.

The simulation generates five files: the dose rate map (<span class="title-ref">dose_edep.mhd</span>), the energy deposition map (<span class="title-ref">edep.mhd</span>), the uncertainties (<span class="title-ref">edep_uncertainty.mhd</span>), the labels of the CT image to material correspondance (labels.mhd), and the statistics from the simulation (<span class="title-ref">stats.txt</span>, simulation time, number of tracks, number of events, etc.).


<!-- Source: user_guide_contrib_phantom.rst -->


<a id="phantoms"></a>
# Phantoms

<a id="phantom-iec-6-spheres-nema-phantom"></a>
## Phantom: IEC 6 spheres NEMA phantom

An analytical model of the 6 spheres IEC NEMA phantom is provided. It can be used as follows:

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

![image](../figures/iec_6spheres.png)

Examples can be found in [test015](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test015_iec_phantom_1.py) (and others).

<a id="phantom-cylinder-phantom-for-pet-necr"></a>
## Phantom: cylinder phantom for PET NECR

An analytical model of the simple NECR phantom (cylinder and linear source) is provided. It can be used as follows:

``` python
import opengate as gate
import opengate.contrib.phantoms.necr as gate_necr

sim = gate.Simulation()
necr_phantom = gate_necr.add_necr_phantom(sim, 'necr_phantom')
necr_source = gate_necr.add_necr_source(sim, 'necr_phantom')
necr_source.activity = 1000 * Bq
```

Example can be found in [test049](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/actors/test049_pet_digit_blurring_v1.py) (and others).


<!-- Source: user_guide_contrib_linac.rst -->


<a id="radiation-therapy-linac"></a>
# Radiation therapy linac

**Important Notice**: Please be aware that the models provided within the OpenGate toolkit are based on approximate simulations. Users are strongly encouraged to independently verify these models against empirical data to ensure their applicability and accuracy for specific use cases.

<a id="elekta-synergy-no-collimator"></a>
## Elekta Synergy (no collimator)

This example comes without a patient-specific collimation system.

``` python
import opengate as gate
import opengate.contrib.linacs.elektasynergy as synergy

sim = gate.Simulation()
linac = synergy.add_linac(sim)
```

<a id="elekta-versa-hd"></a>
## Elekta Versa HD

This linac is with the Agility multileaf collimator (160 leaves) and back-up jaws.

``` python
import opengate as gate
import opengate.contrib.linacs.elektaversa as versa

sim = gate.Simulation()
linac = versa.add_linac(sim)
```

Each LINAC head is simulated with a z-axis translation relative to the world center. This translation aligns the machine's isocenter with the world center, with a user-defined Source-Axis Distance (SAD). The "translation_from_sad" function (example in [test019_linac_elekta_versa.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test019_linac_elekta_versa.py)) can be used to move the LINAC head with a translation relative to the SAD.

![image](../figures/linac_versa_reference.png)

The "rotation_around_user_point" function enables LINAC head rotation around either the world center (i.e., the isocenter) or a user-defined point. Axis and angle lists for each axis must be defined in a way consistent with [Rotation.from_euler](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_euler.html). An example illustrating how to use this function is available in [test019_elekta_versa.py](https://github.com/OpenGATE/opengate/blob/master/opengate/tests/src/geometry/test019_linac_elekta_versa.py).


<!-- Source: user_guide_contrib_spect.rst -->


<a id="spect-imaging-systems"></a>
# SPECT imaging systems

**Important Notice**: Please be aware that the models provided within the OpenGate toolkit are based on approximate simulations. Users are strongly encouraged to independently verify these models against empirical data to ensure their applicability and accuracy for specific use cases.

<a id="ge-discovery-670-spect"></a>
## GE Discovery 670 SPECT

The GE Discovery NM670 SPECT system can be simulated using the following commands:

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

Detail of the head description is [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/spect/ge_discovery_nm670.py#L53)

**Note**: the digitizer is still a very simple one, validation are still in progress.

<a id="siemens-symbia-intevo-bold-spect"></a>
## Siemens Symbia Intevo Bold SPECT

The Siemens Symbia Intevo Bold SPECT system can be simulated with the following commands:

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

Detail of the head description is [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/spect/siemens_intevo.py#L19)

**Note**: the digitizer is still a very simple one, validation are still in progress.

<a id="gate-to-pytomography-reconstruction"></a>
## Gate to PyTomography Reconstruction

OpenGate provides a dedicated interface to reconstruct simulated SPECT projection data using the **PyTomography** library. This is achieved via the <span class="title-ref">GateToPyTomographyAdapter</span>, which handles the coordinate transformations, unit conversions (mm to cm), and grid alignments.

The integration is demonstrated in the <span class="title-ref">test094</span> series of scripts, which simulates a NEMA IEC phantom with primary and scatter estimates.

<a id="part-1-quick-start"></a>
### Part 1: Quick Start

A complete simulation and reconstruction pipeline is typically split into four stages:

1.  **Primary Simulation** (<span class="title-ref">test094a_spect_simu_prim.py</span>): Simulate the unscattered photons (with FFAA)
2.  **Scatter Simulation** (<span class="title-ref">test094b_spect_simu_scatter.py</span>): Simulate the scattered photons (with FFAA)
3.  **Sinogram Generation** (<span class="title-ref">test094c_build_sinogram.py</span>): Merge the primary and scatter data, and organize the raw detector projections into continuous, energy-separated sinograms using `build_sinograms_from_files()`.
4.  **Reconstruction** (<span class="title-ref">test094d_reconstruction.py</span>): Feed the sinograms into PyTomography.

Here is a minimal example of how to configure the adapter and run the reconstruction:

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

<a id="part-2-under-the-hood"></a>
### Part 2: Under the Hood

**Coordinate Systems & Unit Conversion** Gate and SimpleITK operate in **millimeters**, while PyTomography natively computes in **centimeters**. Furthermore, the array axes (Z, Y, X) and rotation directions differ. The adapter automatically intercepts all data (spacings, radii, PSF distances) and transforms it to PyTomography's expected format, before rotating the final output array back to the standard Gate physical space.

**The "Working Grid" vs. "Final Grid"** Running OSEM reconstruction on an anisotropic or mismatched voxel grid with PyTomography can introduce mathematical artifacts. The adapter decouples the physics from the output: \* **Working Grid:** During the OSEM iterations, the adapter forces PyTomography to reconstruct the object on an isotropic "physics grid" that matches the physical spacing of the detector pixels. \* **Final Grid:** Once reconstruction is complete, the adapter uses `sitk.ResampleImageFilter` (with B-Spline interpolation) to cast the result onto the final geometry defined by `ad.reconstruction.template_filename`.

**Physical Isocenter Alignment**

PyTomography operates under the mathematical assumption that the scanner's axis of rotation (the isocenter) is located at the coordinate origin `(0,0,0)` of the image. Gate, however, allows for flexible configurations where the phantom and the gantry's rotation axis can be placed anywhere in the simulated world space.

To resolve this discrepancy, the data must be mathematically aligned. By providing the physical coordinates of the Gate rotation axis via `ad.acquisition.isocenter`, the adapter dynamically shifts the origin of the PyTomography "Working Grid." This guarantees that the attenuation maps (mu-maps) and the emission projections are co-registered to the mechanical axis of rotation, without requiring the user to manually translate the raw image arrays.

- **Coordinate System Transformations (The Axis Swap)**

Gate and SimpleITK operate in **millimeters**, while PyTomography natively computes in **centimeters**. Furthermore, the array axes and directional conventions differ. The adapter manages these spatial conversions automatically during the data hand-off:

- **Memory Mapping (ITK to NumPy):** SimpleITK defines images using continuous spatial coordinates ordered as (X, Y, Z). When converted to a NumPy array, the data is mapped into C-contiguous memory (from slowest-varying to fastest-varying dimension), resulting in a shape of (Z, Y, X).
- **The Transposition:** PyTomography requires the input object tensors to be ordered by their spatial dimensions: (X, Y, Z). The adapter applies a standard transposition to convert the (Z, Y, X) arrays back into (X, Y, Z).
- **The Y-Axis Inversion:** GATE and PyTomography use opposite conventions for the orientation of the anterior-posterior axis relative to the gantry's center of rotation. The adapter inverts the data along the new Y-axis. This ensures the physical geometries align correctly during the forward and back-projection mathematical steps.

**Serialization** The adapter state can be saved to JSON using `ad.dump("recon_param.json")`. This is useful for debugging or cluster-based reconstruction, as it captures the exact geometries, scaling factors, and energy window widths passed to PyTomography. Warning : sigma_fit custom lambda function cannot be serialized.


<!-- Source: user_guide_contrib_pet.rst -->


<a id="pet-imaging-systems"></a>
# PET imaging systems

**Important Notice**: Please be aware that the models provided within the OpenGate toolkit are based on approximate simulations. Users are strongly encouraged to independently verify these models against empirical data to ensure their applicability and accuracy for specific use cases.

<a id="philips-vereos-digital-pet"></a>
## Philips Vereos Digital PET

The Philips Vereos Digital PET model can be included in your simulation using the following command:

``` python
import opengate as gate
import opengate.contrib.pet.philipsvereos as pet_vereos
sim = gate.Simulation()
pet = pet_vereos.add_pet(sim, "my_pet")
```

This command will include the whole PET head as described in [\[Salvadori2020, EJNMMI\]](http://doi.org/10.1186/s40658-020-00288-w). It comprises 18 modules, each containing 4x5 stacks of 4x4 die, with each die consisting of 2x2 crystals.

Details of the head description are [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/pet/philipsvereos.py#L39)

> [!NOTE]
> A validated digitizer for this PET model is not yet available. Development is ongoing. For examples, refer to the test037 test case.

<a id="siemens-biograph-vision-pet"></a>
## Siemens Biograph Vision PET

To include the Siemens Biograph Vision PET model in your simulation, use the following commands:

``` python
import opengate as gate
import opengate.contrib.pet.siemensbiograph as pet_biograph
sim = gate.Simulation()
pet = pet_biograph.add_pet(sim, "my_pet")
singles = pet_biograph.add_digitizer(sim, pet.name, "singles.root", hits_name="Hits", singles_name="Singles")
```

This command will include the whole PET head as described in [\[Salvadori2024, PMB\]](http://doi.org/10.1088/1361-6560/ad638c) or [\[O'Briain 2022 MedPhys\]](http://doi.org/10.1002/mp.16032).

Detail of the head description is [available here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/pet/siemensbiograph.py#L15)

**Note**: The provided digitizer is an illustrative example and has not yet been validated. For additional context, refer to the test049 test case.


<a id="how-to-migrate-from-gate-9-to-10"></a>
## How to migrate from GATE 9 to 10



<!-- Source: user_guide_how_to_convert_intro.rst -->


<a id="from-gate-9-to-10-intro"></a>
# From GATE 9 to 10: Intro

If you are a long standing user of GATE, you will likely have multiple nicely set up simulations with several mac files and scripts working together to make your simulation work. And you will likely sit there and say to yourself: How on earth will I convert all this stuff to GATE 10?

The feedback from people who have switched to GATE 10 over a year ago already is: It's easier than it seems and actually quite enjoyable. This part of the user guide is supposed to help you with the migration task. The idea is simple: We (as a GATE community) collect examples of simulations that have been converted from GATE 9 to 10. The longer the collection, the more likely you will find something familiar. And while you convert your simulation, you automatically learn how to use GATE 10 - nice.

So once you have tackled your first conversion, please give back to the community and share your set of mac files and python script to let this collection grow.

Ah, one last remark: Many have asked us if there will be a conversion tool to migrate from GATE 9 to GATE 10. Probably not. It is pretty tricky to get such a tool to work properly and frustrating if it doesn't. Therefore, we think that a good collection of examples is actually more helpful. And who knows, maybe some LLM will learn how to convert our simulations at some point.


<!-- Source: user_guide_how_to_convert_example_1.rst -->


<a id="from-gate-9-to-10-example-proton-ct"></a>
# From GATE 9 to 10 - Example Proton CT

This is an example of a proton beam with a spiral phantom placed in between two proton detectors. The spiral phantom was used in the article [Filtered backprojection proton CT reconstruction along most likely paths by Rit et al](https://doi.org/10.1118/1.4789589). A complete example of GATE proton CT simulation can be found [here](https://github.com/OpenGATE/opengate/blob/master/opengate/contrib/protonct/protonct.py), which can be run using the [protonct](https://github.com/OpenGATE/opengate/blob/master/opengate/bin/protonct.py) executable. The data generated by this simulation can be processed by the [PCT software](https://github.com/RTKConsortium/PCT).

![image](../figures/proton_ct.png)

<a id="initialization"></a>
## Initialization

<a id="gate-9"></a>
### GATE 9

``` 
/gate/run/initialize

/gate/random/setEngineName MersenneTwister
/gate/random/setEngineSeed auto

/gate/application/setTimeSlice              1 s
/gate/application/setTimeStart              0 s
/gate/application/setTimeStop               360 s

/gate/application/setTotalNumberOfPrimaries 720000
```

<a id="gate-10"></a>
### GATE 10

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

<a id="geometry"></a>
## Geometry

<a id="gate-9-2"></a>
### GATE 9

``` 
/gate/geometry/setMaterialDatabase  data/GateMaterials.db
/gate/world/setMaterial             Air
/gate/world/geometry/setXLength     4 m
/gate/world/geometry/setYLength     4 m
/gate/world/geometry/setZLength     4 m
```

<a id="gate-10-2"></a>
### GATE 10

``` python
sim.volume_manager.add_material_database(path_to_gate_materials)
sim.world.material = "Air"
sim.world.size = [4 * m, 4 * m, 4 * m]
```

<a id="phantom"></a>
## Phantom

<a id="gate-9-3"></a>
### GATE 9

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

<a id="gate-10-3"></a>
### GATE 10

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

<a id="beam"></a>
## Beam

<a id="gate-9-4"></a>
### GATE 9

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

<a id="gate-10-4"></a>
### GATE 10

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

<a id="physics-list"></a>
## Physics list

<a id="gate-9-5"></a>
### GATE 9

``` 
/control/execute mac/physicslist_EM_std.mac
/control/execute mac/physicslist_HAD_std.mac
```

<a id="gate-10-5"></a>
### GATE 10

``` python
sim.physics_manager.physics_list_name = "QGSP_BIC_EMZ"
```

<a id="phase-spaces"></a>
## Phase spaces

<a id="gate-9-6"></a>
### GATE 9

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

<a id="gate-10-6"></a>
### GATE 10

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

<a id="particles-stats"></a>
## Particles stats

<a id="gate-9-7"></a>
### GATE 9

``` 
/gate/actor/addActor  SimulationStatisticActor stat
/gate/actor/stat/save output/protonct.txt
```

<a id="gate-10-7"></a>
### GATE 10

``` python
stat = sim.add_actor("SimulationStatisticsActor", "stat")
stat.output_filename = "protonct.json"
```

<a id="main"></a>
## Main

<a id="gate-9-8"></a>
### GATE 9

``` 
/gate/application/start
```

<a id="gate-10-8"></a>
### GATE 10

``` python
sim.run()
```


<!-- Source: user_guide_how_to_convert_example_2.rst -->


<a id="from-gate-9-to-10-example-optical-physics"></a>
# From GATE 9 to 10 - Example Optical Physics

This section walks you through Gate 9 and Gate 10 versions of a simulation file used to create optical transport dataset for training OptiGAN.

<a id="geometry-2"></a>
# Geometry

<a id="gate-9-9"></a>
## Gate 9

``` 
/gate/world/geometry/setXLength       10. cm
/gate/world/geometry/setYLength       10. cm
/gate/world/geometry/setZLength       15. cm
/gate/world/setMaterial               Air
```

<a id="gate-10-9"></a>
## Gate 10

``` python
sim.world.size = [10 * cm, 10 * cm, 15 * cm]
```

The material of the world volume is set to 'Air' by default.

<a id="gate-9-10"></a>
## Gate 9

``` 
/gate/world/daughters/name                      OpticalSystem
/gate/world/daughters/insert                    box
/gate/OpticalSystem/geometry/setXLength         10. cm
/gate/OpticalSystem/geometry/setYLength         10. cm
/gate/OpticalSystem/geometry/setZLength         14.0 cm
/gate/OpticalSystem/placement/setTranslation    0 0 0.0 cm
/gate/OpticalSystem/setMaterial                 Air
```

<a id="gate-10-10"></a>
## Gate 10

``` python
optical_system = sim.add_volume("Box", "optical_system")
optical_system.size = [10 * cm, 10 * cm, 14 * cm]
optical_system.material = "G4_AIR"
optical_system.translation = [0 * cm, 0 * cm, 0 * cm]
```

<a id="gate-9-11"></a>
## Gate 9

``` 
/gate/OpticalSystem/daughters/name              crystal
/gate/OpticalSystem/daughters/insert            box
/gate/crystal/geometry/setXLength               3.0 mm
/gate/crystal/geometry/setYLength               3.0 mm
/gate/crystal/geometry/setZLength               3.0 mm
/gate/crystal/placement/setTranslation          0 0 10 mm
/gate/crystal/setMaterial                       BGO
```

<a id="gate-10-11"></a>
## Gate 10

``` python
crystal = sim.add_volume("Box", "crystal")
crystal.mother = optical_system.name
crystal.size = [3 * mm, 3 * mm, 20 * mm]
crystal.translation = [0 * mm, 0 * mm, 10 * mm]
crystal.material = "BGO"
```

<a id="gate-9-12"></a>
## Gate 9

``` 
/gate/OpticalSystem/daughters/name              grease
/gate/OpticalSystem/daughters/insert            box
/gate/grease/geometry/setXLength                3.0 mm
/gate/grease/geometry/setYLength                3.0 mm
/gate/grease/geometry/setZLength                0.015 mm
/gate/grease/setMaterial                        Epoxy
/gate/grease/placement/setTranslation           0 0 20.0075 mm
```

<a id="gate-10-12"></a>
## Gate 10

``` python
grease = sim.add_volume("Box", "grease")
grease.mother = optical_system.name
grease.size = [3 * mm, 3 * mm, 0.015 * mm]
grease.material = "Epoxy"
grease.translation = [0 * mm, 0 * mm, 20.0075 * mm]
```

<a id="gate-9-13"></a>
## Gate 9

``` 
/gate/OpticalSystem/daughters/name              pixel
/gate/OpticalSystem/daughters/insert            box
/gate/pixel/geometry/setXLength                 3 mm
/gate/pixel/geometry/setYLength                 3 mm
/gate/pixel/geometry/setZLength                 0.1 mm
/gate/pixel/setMaterial                         SiO2
/gate/pixel/placement/setTranslation            0 0 20.065 mm
```

<a id="gate-10-13"></a>
## Gate 10

``` python
pixel = sim.add_volume("Box", "pixel")
pixel.mother = optical_system.name
pixel.size = [3 * mm, 3 * mm, 0.1 * mm]
pixel.material = "SiO2"
pixel.translation = [0 * mm, 0 * mm, 20.065 * mm]
```

<a id="physics"></a>
# Physics

<a id="gate-9-14"></a>
## Gate 9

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

<a id="gate-10-14"></a>
## Gate 10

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

<a id="optical-surfaces"></a>
# Optical Surfaces

<a id="gate-9-15"></a>
## Gate 9

``` 
/gate/crystal/surfaces/name                        surface1
/gate/crystal/surfaces/insert                      OpticalSystem
/gate/crystal/surfaces/surface1/setSurface         Customized3_LUT
```

<a id="gate-10-15"></a>
## Gate 10

``` python
opt_surf_optical_system_to_crystal = sim.physics_manager.add_optical_surface(
    volume_from="optical_system",
    volume_to="crystal",
    g4_surface_name="Customized3_LUT",
)
```

<a id="gate-9-16"></a>
## Gate 9

``` 
/gate/OpticalSystem/surfaces/name                  surface2
/gate/OpticalSystem/surfaces/insert                crystal
/gate/OpticalSystem/surfaces/surface2/setSurface   Customized3_LUT
```

<a id="gate-10-16"></a>
## Gate 10

``` python
opt_surf_crystal_to_optical_system = sim.physics_manager.add_optical_surface(
    "crystal", "optical_system", "Customized3_LUT"
)
```

<a id="gate-9-17"></a>
## Gate 9

``` 
/gate/crystal/surfaces/name                  surface5
/gate/crystal/surfaces/insert                grease
/gate/crystal/surfaces/surface5/setSurface   Customized2_LUT
```

<a id="gate-10-17"></a>
## Gate 10

``` python
opt_surf_grease_to_crystal = sim.physics_manager.add_optical_surface("grease", "crystal", "Customized2_LUT")
```

<a id="gate-9-18"></a>
## Gate 9

``` 
/gate/grease/surfaces/name                   surface6
/gate/grease/surfaces/insert                 crystal
/gate/grease/surfaces/surface6/setSurface    Customized2_LUT
```

<a id="gate-10-18"></a>
## Gate 10

``` python
opt_surf_crystal_to_grease = sim.physics_manager.add_optical_surface("crystal", "grease", "Customized2_LUT")
```

<a id="gate-9-19"></a>
## Gate 9

``` 
/gate/grease/surfaces/name                     Detection1
/gate/grease/surfaces/insert                   pixel
/gate/grease/surfaces/Detection1/setSurface    Customized4_LUT
```

<a id="gate-10-19"></a>
## Gate 10

``` python
opt_surface_pixel_to_grease = sim.physics_manager.add_optical_surface("pixel", "grease", "Customized4_LUT")
```

<a id="gate-9-20"></a>
## Gate 9

``` 
/gate/pixel/surfaces/name                       Detection2
/gate/pixel/surfaces/insert                     grease
/gate/pixel/surfaces/Detection2/setSurface      Customized4_LUT
```

<a id="gate-10-20"></a>
## Gate 10

``` python
opt_surf_grease_to_pixel = sim.physics_manager.add_optical_surface("grease", "pixel", "Customized4_LUT")
```

<a id="electron-source"></a>
# Electron Source

<a id="gate-9-21"></a>
## Gate 9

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

<a id="gate-10-21"></a>
## Gate 10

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

<a id="actor"></a>
# Actor

<a id="gate-9-22"></a>
## Gate 9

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

<a id="gate-10-22"></a>
## Gate 10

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


<a id="command-line-tools-2"></a>
## Command line tools



<!-- Source: user_guide_addons.rst -->


<a id="additional-functionalities"></a>
# Additional Functionalities

The command line tool `opengate_info` prints information about the current installation (Geant4 version, ITK version, etc.).

The command line tool `opengate_tests` runs all GATE tests. With the option `-r`, only the last 10 tests and 1/4 of the remaining tests are run. With the option `-i XX`, it runs the tests from XX. Each test dumps logs in the <span class="title-ref">tests/log</span> folder.
