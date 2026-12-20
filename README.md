# Escape the Hive Ambush

## Project Overview

Escape the Hive Ambush is a Python-based, science-fiction survival adventure game that combines object-oriented programming, strategic decision-making, resource management, and graphical user interface development using Tkinter.

The player commands four surviving crew members aboard the Eclipse, a reconnaissance spacecraft escaping an advanced alien civilization known as the Xytherians. Across ten encounters, the player must manage ship health, oxygen reserves, mission points, and hyperdrive activation to escape hostile territory.

## Storyline

Humanity's largest military vessel, the UNS Vanguard, is ambushed while patrolling the Orion Sector. With its defenses overwhelmed, four crew members escape aboard the Eclipse. Pursued by a coordinated alien hive fleet, they must reach a gravitational anomaly, survive incoming threats, and restore the hyperdrive before making their final escape.

## Features

- Ten interactive science-fiction scenarios with four choices per encounter.
- Four crew roles with distinct responsibilities.
- Persistent ship health, oxygen, mission points, and hyperdrive progress.
- Scenario-dependent damage and scoring.
- Three hyperdrive activation objectives.
- Console input validation and graphical action selection.
- Tkinter interface with mission briefings, status displays, action feedback, and final mission diagnostics.
- Replay functionality in the standalone GUI edition.

## Crew Members and Controls

| Choice | Character | Role | Responsibility |
| --- | --- | --- | --- |
| A | Commander Alex Vance | Pilot | Attack incoming enemies and disrupt threats. |
| B | Marcus Chen | Engineer | Restore oxygen and stabilize auxiliary power. |
| C | Dr. Elena Reyes | Medic | Repair the hull and hyperdrive connections. |
| D | Lieutenant Noah Okafor | Navigator | Evade attacks and align escape coordinates. |

In the console edition, enter A, B, C, or D and press Enter. In the GUI editions, select an action and submit it. Only one action is taken per scenario.

## Gameplay Mechanics

The following rules describe the standalone GUI edition, which implements the most complete game logic.

### Starting Statistics

| Statistic | Initial value | Maximum |
| --- | ---: | ---: |
| Ship health | 100 HP | 100 HP |
| Oxygen | 100 | 100 |
| Hyperdrive | 0% | 100% |
| Mission points | 0 | No explicit cap |

### Action Effects

| Role | Benefit | Incoming ship damage |
| --- | --- | --- |
| Pilot | Deals 10–15 enemy damage | 0 HP |
| Engineer | Adds 20 oxygen before consumption | 20–30 HP |
| Medic | Adds 15 HP before damage | 20–30 HP |
| Navigator | Reduces exposure through evasion | 5–15 HP |

Health and oxygen are bounded between 0 and 100. Every completed encounter consumes 5 oxygen after the selected action. Statistics carry over between encounters.

### Mission Points

The implemented scenario table awards 5, 10, or 15 points depending on the selected action. The introductory rules also describe poor (0) and dangerous (-10) decisions, although these awards are not used in the current scenario table. Points measure decision effectiveness and do not restore resources or determine victory directly.

### Hyperdrive Activation (Gameplay Spoilers)

| Stage | Scenario | Required choice | Progress |
| --- | --- | --- | ---: |
| Power stabilization | 4 — The Gravity Field | B — Engineer | 30% |
| System restoration | 8 — The Hyperdrive Coordinates | C — Medic | 30% |
| Navigation alignment | 9 — The Final Interception | D — Navigator | 40% |
| Total | | | 100% |

### Mission Outcomes

Victory requires completing all ten encounters with positive health and oxygen and all three hyperdrive stages activated. The mission fails immediately if health or oxygen reaches zero. Surviving all ten encounters without completing the hyperdrive leaves the crew trapped.

## Scenarios

1. The Pursuit Begins
2. The Hive Swarm
3. The Biological Missile
4. The Gravity Field
5. The Hive Carrier
6. The Boarding Organisms
7. The Enemy Adaptation
8. The Hyperdrive Coordinates
9. The Final Interception
10. Escape the Hive

## Project Structure

```text
Escape-the-Hive-Ambush/
├── CrewMember.py          # Crew base class and specialized subclasses
├── Ship.py                # Shared spacecraft state and action methods
├── intro.py               # Console introduction and gameplay rules
├── userChoice.py          # Console input validation
├── scenarios.py           # Console encounters and decision logic
├── main.py                # Console execution and statistics display
├── game_gui.py            # Modular Tkinter interface using Ship.py
├── game_gui_with_intro.py # Standalone GUI, game model, and introduction
└── README.md              # Project documentation
```

## Object-Oriented Design

The modular edition uses a `Crew` base class and four subclasses: `Pilot`, `Engineer`, `Medic`, and `Navigator`. Each inherits the crew member's name. The `EscapeShip` class manages spacecraft state and provides the following methods:

| Method | Responsibility |
| --- | --- |
| `ShipDamage()` | Records enemy damage and awards points. |
| `ShipOxygen()` | Restores oxygen, applies incoming damage, and awards points. |
| `ShipHealth()` | Applies repairs and incoming damage, and awards points. |
| `ShipNAV()` | Applies reduced incoming damage and awards points. |

The standalone edition defines its own `EscapeShip`, `Game`, and `EscapeHiveGUI` classes. `Game.apply_choice()` processes decisions, updates hyperdrive objectives, consumes oxygen, and advances encounters. The GUI handles presentation and user interaction separately from the game model.

## Requirements

- Python 3
- Tkinter (included with many Python installations; some Linux distributions require a separate system package)
- A graphical desktop environment for GUI execution

No third-party Python packages are required for the standalone edition.

## Installation and Execution

Download the project files and place them in one directory. Rename uploaded copies with numeric suffixes to the filenames shown in the project structure so that imports resolve correctly.

Open a terminal in the project directory.

### Recommended: Standalone GUI

```bash
python game_gui_with_intro.py
```

This version includes the introduction, crew briefings, gameplay rules, interactive scenarios, status updates, mission results, and replay controls. It does not require the other project modules.

### Modular GUI

```bash
python game_gui.py
```

This version requires `Ship.py` and `CrewMember.py`. It starts directly with the encounters.

### Original Console Prototype

```bash
python main.py
```

This version uses the console modules and displays statistics after each scenario. It also contains unfinished Tkinter code, so the standalone GUI is recommended for complete gameplay.

## Known Limitations

- The original console prototype does not fully implement oxygen consumption, hyperdrive activation, or mission-ending checks.
- The modular GUI displays hyperdrive progress as three equally weighted stages rather than the intended 30/30/40 weighting and does not deduct oxygen after every encounter.
- The original `Ship.py` contains class-name references in action feedback that can raise attribute errors; the standalone edition avoids these references.
- The console scenario file skips some engineer or medic actions when resources are full.
- Scenarios follow a fixed sequence with predetermined action effects.
- No persistent save system, automated test suite, or audio assets are included in the supplied files.

## Planned Development

- Consolidate the console and GUI editions around a shared game model.
- Add automated unit tests for ship mechanics, hyperdrive progression, and mission outcomes.
- Introduce randomized encounters and difficulty settings.
- Add branching storylines, additional spacecraft systems, and inventory management.
- Implement save/load functionality and mission score tracking.
- Enhance the interface with spacecraft illustrations, animations, and sound effects.

## Learning Objectives

This project demonstrates Python classes and inheritance, state management, conditional logic, input validation, modular programming, event-driven GUI development, and separation of game logic from presentation.
