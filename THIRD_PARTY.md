# Third-Party Components & References

This document tracks external mechanical references, ROS 2 packages, Gazebo plugins, and configuration assets used in **SAHARA**.

## 1. SolidWorks / Mechanical Reference

| Asset / Reference | Source | Usage in SAHARA | License / Notes |
|---|---|---|---|
| Xsto X12 / CT250S Stair-Climbing Wheelchair | Commercial reference geometry | Baseline dimensional & kinematic reference for the dual-mode (wheel + track) chassis | Reference only; all SolidWorks `.SLDPRT` / `.SLDASM` models in `cad_models/` and `cad/final/` were authored by the SAHARA team |

## 2. ROS 2 / Gazebo Simulation Packages

> **Note for Shahryar:** Please complete the table below with exact package versions, upstream URLs, and licenses when pushing `ros2_ws/src/`.

| Package / Asset | Upstream Source | Usage in SAHARA | License |
|---|---|---|---|
| `neuronbot2_slam` (RViz config) | TBD (fill in upstream repo) | Visualization & SLAM RViz configuration | TBD |
| Gazebo plugins (diff-drive / skid-steer / IMU / depth camera) | TBD (`ros-humble-gazebo-ros-pkgs`, etc.) | Physics & sensor simulation in Gazebo Classic | TBD (Apache-2.0 / BSD) |
| `nav2` stack | Open Navigation / ROS 2 Humble | Autonomous navigation & path planning | Apache-2.0 |
