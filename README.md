# SAHARA: Smart Autonomous Hybrid Assistive Robotic Architecture

![Status](https://img.shields.io/badge/status-FYP--1%20Final--1%20(Iteration%202)-blue)
![CAD](https://img.shields.io/badge/CAD-SolidWorks-red)
![Simulation](https://img.shields.io/badge/ROS%202-Humble%20%7C%20Gazebo%20Classic-green)

**Final Year Project, FAST School of Computing, NUCES Islamabad**
Supervisor: Dr. Suleman Khan | Co-Supervisor: Dr. Muhammad Rizwan

## About the Project

SAHARA is a vision-guided autonomous navigation and adaptive wheel-track mode-switching system for an assistive wheelchair. In developing regions, accessible infrastructure such as ramps and curb cuts is often missing, and commercial stair-climbing robotic wheelchairs (e.g., Scewo BRO, ~$32,000-$47,000) are out of reach for most users.

SAHARA's goal is a low-cost, open-architecture alternative: a high-fidelity **3D digital twin** of a dual-motion (wheel + tank-track) wheelchair, built around the Xsto X12 / CT250S mechanical base, with a simulated ROS 2 intelligence layer for autonomous navigation, terrain perception, and safe mode-switching.

> This repository has progressed from **FYP-1 Mid-1 (Iteration 1: initial CAD)** to **FYP-1 Final-1 (Iteration 2: Final 54-part CAD, URDF/Gazebo digital twin, mode-switch FSM, depth-slope perception, and safety arbitration)**.

## Team

| Member | Roll No. | Role in Iteration 1 | Role in Iteration 2 (Final-1) |
|---|---|---|---|
| Shahryar Ahmad | 22i-0939 | Component modeling + **full model assembly** | Group B CAD + Assemblies/BOM/PDF, `ros2_ws/` simulation, `perception/` baseline |
| Muhammad Awais | 22i-0930 | Component modeling | Group A CAD (frame, suspension, wheels), `fsm/` mode-switch module |
| Abdurrehman Ahmed | 22i-0988 | Component modeling | Repository structure, CI/BOM tests, Group C CAD (seating & controls), `arbitration/` safety multiplexer |

## Iteration 1 (Mid-1): Work Division

Each member independently designed their own set of components in SolidWorks and committed them to this repository. The final integrated assembly was built by Shahryar Ahmad from all contributed parts.

| Contributor | Components Modeled | Files |
|---|---|---|
| **Shahryar Ahmad** (22i-0939) | Arm components, leg components, track component | `aRM.SLDPRT`, `aRM 2.SLDPRT`, `leg 5.SLDPRT`, `LEG 122.SLDPRT`, `T 1.SLDPRT` |
| **Abdurrehman Ahmed** (22i-0988) | Main seating chair, foot pedal, and structural legs | `Chair 1.SLDPRT`, `Padel 1.SLDPRT`, `Leg 1.SLDPRT`, `Leg 4.SLDPRT` |
| **Shahryar Ahmad** (22i-0939) | Full wheelchair assembly (wheels, track deployment mechanism, mates) | `Assem1 wheels cair.SLDASM` |
| **Muhammad Awais** (22i-0930) | Leg component, additional leg component, and P1 component | `lan g.SLDPRT`, `LEG 12.SLDPRT`, `P 1.SLDPRT` |

Individual contributions can be verified in the [commit history](../../commits/cad_models), where every file was committed by the member who modeled it.

## Iteration 2 (Final-1): CAD Work Division (54 Parts)

The Final-1 SolidWorks model (`cad/final/`) comprises 54 `.SLDPRT` files divided evenly (18 parts each) across the team, plus the integrated assemblies, materials, BOM, and documentation:

| Group | Contributor | Scope | Count |
|---|---|---|---|
| **Group A** | **Muhammad Awais** (22i-0930) | Chassis, track frame, front/rear swing arms, axles, shocks, mounting hardware, wheels | 18 `.SLDPRT` |
| **Group B** | **Shahryar Ahmad** (22i-0939) | Track chain/drive/rollers/shell, battery drawer, seat lift, legrest, armrests, demo stairs + `Stair Climbing Wheelchair.SLDASM`, `URDF Stair Climbing Wheelchair.SLDASM`, `Materials/Wheelchair Materials.sldmat`, `SAHARA Wheelchair - BOM.xlsx`, `SAHARA Wheelchair - How It Works.pdf` | 18 `.SLDPRT` + 5 root/material files |
| **Group C** | **Abdurrehman Ahmed** (22i-0988) | Seat, backrest, recline mechanism, headrest assembly & knobs, joystick controls, adjustment keys | 18 `.SLDPRT` |

## Iteration 1 Highlights

- Partially articulated SolidWorks assembly of the wheelchair chassis, four-hub wheel drive, and track module
- Revolute mates on wheels (full 360-degree rotation)
- Linear (prismatic-style) mates letting the wheels translate vertically to deploy the track
- Track treads kept static by design, to keep the model clean for the upcoming URDF export
- Early validation with SolidWorks interference detection and kinematic clearance checks

## Renders

### Iteration 2 (Final-1) — Complete 54-Part Assembly

#### Photorealistic Studio Renders

| Studio Render (Light) | Studio Render (Dark 1) | Studio Render (Dark 2) |
|---|---|---|
| ![Studio render light](docs/images/final1-studio-render-light.jpg) | ![Studio render dark 1](docs/images/final1-studio-render-dark-1.png) | ![Studio render dark 2](docs/images/final1-studio-render-dark-2.png) |

#### Isometric & Reclining Kinematics

| Complete Wheelchair — Isometric View | Reclining Position 1 | Reclining Position 2 |
|---|---|---|
| ![Final-1 isometric view](docs/images/final1-isometric-view.png) | ![Final-1 reclining position 1](docs/images/final1-reclining-1.png) | ![Final-1 reclining position 2](docs/images/final1-reclining-2.png) |

#### Orthographic Engineering Views

| Front View | Rear View | Right-Side View |
|---|---|---|
| ![Final-1 front view](docs/images/final1-front-view.png) | ![Final-1 rear view](docs/images/final1-rear-view.png) | ![Final-1 right-side view](docs/images/final1-right-side-view.png) |

| Top View | Bottom View |
|---|---|
| ![Final-1 top view](docs/images/final1-top-view.png) | ![Final-1 bottom view](docs/images/final1-bottom-view.png) |

### Iteration 1 (Mid-1) — Initial Articulated Model

| Wheel-drive (Dimetric) | Wheel-drive (Right) | Track-deployed (Side) |
|---|---|---|
| ![Wheel mode dimetric](docs/images/assembly-wheel-mode-dimetric-view.jpeg) | ![Wheel mode right](docs/images/assembly-wheel-mode-right-view.jpeg) | ![Track deployed side](docs/images/assembly-track-deployed-side-view.jpeg) |

| Track-deployed (Isometric) | Wheel-drive (Uncolored Isometric) |
|---|---|
| ![Track deployed iso](docs/images/assembly-track-deployed-iso-view.jpeg) | ![Wheel mode iso uncolored](docs/images/assembly-wheel-mode-iso-view-uncolored.jpeg) |

## Repository Structure

```text
SAHARA/
├── .github/workflows/ci.yml   # GitHub Actions pytest CI
├── cad_models/                # Mid-1 (Iteration 1) SolidWorks files (preserved)
├── cad/final/                 # Final-1 (Iteration 2) 54-part CAD, assemblies, materials, BOM
│   ├── Materials/
│   └── Parts/
├── ros2_ws/src/               # ROS 2 Humble URDF/Xacro & Gazebo Classic simulation
├── arbitration/               # Priority command multiplexer & safety arbitration node
├── fsm/                       # Three-state wheel/track mode-switch FSM
├── perception/                # Depth-slope terrain perception baseline
├── tests/                     # Automated pytest suite (BOM, arbitration, FSM)
├── docs/
│   ├── images/                # Renders and CI screenshots
│   └── report/chapters/       # FYP-1 report chapters
├── THIRD_PARTY.md
├── requirements-test.txt
├── .gitignore
└── README.md
```

## Software & Simulation Architecture

- **`arbitration/`**: Deterministic priority command multiplexer (`ESTOP > MANUAL_JOYSTICK > MODE_FSM > AUTONOMOUS_NAV`) with stale-command expiry, E-stop latching/reset, and timestamped audit logging, wrapped in a ROS 2 `rclpy` node publishing to `/cmd_vel`.
- **`fsm/`**: Three-state mode-switching finite state machine (`WHEEL_MODE`, `TRANSITIONING`, `TRACK_MODE`).
- **`perception/`**: Depth-camera slope and step-detection baseline for triggering stair-climbing mode transitions.
- **`ros2_ws/src/`**: URDF/Xacro digital twin exported from SolidWorks, Gazebo Classic world, and RViz configuration.

## Running Tests Locally

```bash
python -m pip install -r requirements-test.txt
pytest -v
```

## Opening the Mid-1 CAD Model

1. Switch to the `cad_models` branch (or inspect `cad_models/` on `main`).
2. Keep **all files together in the same folder** (`cad_models/`).
3. Open `Assem1 wheels cair.SLDASM` in SolidWorks.

## Roadmap

| Iteration | Focus | Status |
|---|---|---|
| 1 | SolidWorks geometric modeling and mechanical articulation | Done (Mid-1) |
| 2 | Final-1 54-part CAD, URDF/Xacro digital twin, safety arbitration, FSM, perception baseline, CI | Completed (Final-1) |
| 3-5 | Nav2, perception integration, hardware-in-the-loop validation | FYP-2 |

## Tech Stack

SolidWorks · Python 3.10 · pytest · ROS 2 Humble · Gazebo Classic · Nav2 · Ubuntu 22.04

## Acknowledgments

Thanks to our supervisor Dr. Suleman Khan and co-supervisor Dr. Muhammad Rizwan for their guidance.
