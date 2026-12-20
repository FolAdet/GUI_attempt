"""Escape the Hive Ambush — standalone Tkinter edition.

Run: python game_gui_with_intro.py
No external game modules or third-party packages required.
Scenario damage and point values follow the previous GUI's scenario table.
"""
import tkinter as tk
from tkinter import ttk

SCENARIOS = [
    {
        "title": "Scenario 1 — The Pursuit Begins",
        "story": """The Eclipse separates from the wreckage of the Vanguard. Behind you, three alien fighters emerge from the debris field.

The proximity sensors detect incoming weapons fire. The ship's defensive shields are fluctuating, and oxygen circulation is unstable.

Structural damage is detected near the rear compartment. The crew has seconds to respond.""",
        "choices": [
            ("A", "Pilot", "Fire energy cannons at the closest fighter."),
            ("B", "Engineer", "Redirect power to the oxygen processor."),
            ("C", "Medic", "Seal the damaged rear compartment and repair the hull."),
            ("D", "Navigator", "Execute an emergency evasive maneuver."),
        ],
        "effects": {"A": (10, 0, 0, 10), "B": (0, 20, 20, 10), "C": (0, 0, 20, 10), "D": (0, 0, 5, 5)}
    },
    {
        "title": "Scenario 2 — The Hive Swarm",
        "story": """Enemy fighters communicate through a strange biological signal. Dozens of smaller drone organisms emerge from the darkness, attach themselves to the Eclipse, and attack its outer hull.

Multiple hull breaches are detected. Oxygen is escaping through damaged ventilation lines. The crew must act before the drones penetrate the main compartment.""",
        "choices": [
            ("A", "Pilot", "Fire a concentrated energy blast into the drone formation."),
            ("B", "Engineer", "Isolate damaged ventilation lines and restore oxygen circulation."),
            ("C", "Medic", "Repair the hull breaches caused by the attached drones."),
            ("D", "Navigator", "Perform a rotational maneuver to dislodge the drones."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 20, 10), "C": (0, 0, 20, 15), "D": (0, 0, 5, 10)}
    },
    {
        "title": "Scenario 3 — The Biological Missile",
        "story": """A large biological organism separates from the hive fleet. Sensors identify it as an organic missile accelerating toward the Eclipse.

It releases several explosive pods. The maneuvering thrusters are functional, although repeated evasive maneuvers could overheat them. The crew has very little time.""",
        "choices": [
            ("A", "Pilot", "Destroy the biological missile before it reaches the ship."),
            ("B", "Engineer", "Increase oxygen production while stabilizing life support."),
            ("C", "Medic", "Repair damaged maneuvering thruster connections."),
            ("D", "Navigator", "Execute a rapid evasive dive beneath the missile's trajectory."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 25, 10), "C": (0, 0, 25, 10), "D": (0, 0, 10, 10)}
    },
    {
        "title": "Scenario 4 — The Gravity Field",
        "story": """The Eclipse approaches a region of distorted space. A gravitational anomaly could conceal the ship from the hive's tracking systems, but unstable gravitational waves threaten the vessel.

The auxiliary power supply is unstable. Stabilizing it will make the first hyperdrive stage available.""",
        "choices": [
            ("A", "Pilot", "Fire at nearby alien scouts attempting to enter the anomaly."),
            ("B", "Engineer", "Stabilize auxiliary power and redirect energy to life support."),
            ("C", "Medic", "Reinforce the ship's structural frame against gravitational stress."),
            ("D", "Navigator", "Guide the ship through a narrow gravitational corridor."),
        ],
        "effects": {"A": (10, 0, 0, 10), "B": (0, 20, 20, 15), "C": (0, 0, 20, 15), "D": (0, 0, 5, 15)}
    },
    {
        "title": "Scenario 5 — The Hive Carrier",
        "story": """The Eclipse emerges from the anomaly and detects an enormous hive carrier ahead. The vessel appears to coordinate the ambush. Its weapons are charging, and the carrier launches a wave of interceptors.

The pilot identifies a weak point near the carrier's central energy core.""",
        "choices": [
            ("A", "Pilot", "Target the carrier's exposed energy core."),
            ("B", "Engineer", "Maximize oxygen production while conserving power."),
            ("C", "Medic", "Repair the defensive shield generator."),
            ("D", "Navigator", "Evade the interceptor formation by flying behind the carrier."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 25, 10), "C": (0, 0, 25, 15), "D": (0, 0, 10, 10)}
    },
    {
        "title": "Scenario 6 — The Boarding Organisms",
        "story": """A sudden impact shakes the Eclipse. Biological organisms have entered through a damaged external air intake and are moving inside the ventilation system.

The oxygen level begins falling rapidly. The organisms are consuming oxygen and interfering with circulation. The crew must contain the infestation.""",
        "choices": [
            ("A", "Pilot", "Activate internal defense turrets to eliminate the organisms."),
            ("B", "Engineer", "Purge contaminated ventilation channels and restore oxygen."),
            ("C", "Medic", "Seal the infected compartment and repair internal damage."),
            ("D", "Navigator", "Rotate the ship aggressively to dislodge external organisms."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 25, 15), "C": (0, 0, 25, 15), "D": (0, 0, 10, 5)}
    },
    {
        "title": "Scenario 7 — The Enemy Adaptation",
        "story": """The pilot fires an energy blast at an approaching fighter, but the alien vessel absorbs the attack. The Xytherians have adapted and developed energy-resistant outer plating.

The navigator detects another enemy formation approaching from behind. Meanwhile, the Eclipse reports a damaged power distribution network.""",
        "choices": [
            ("A", "Pilot", "Target the enemy fighter's exposed propulsion system instead of its armor."),
            ("B", "Engineer", "Redirect power and restore oxygen through the backup system."),
            ("C", "Medic", "Repair the damaged power distribution compartment."),
            ("D", "Navigator", "Lead the enemy fighters into gravitational turbulence."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 25, 15), "C": (0, 0, 25, 15), "D": (0, 0, 15, 10)}
    },
    {
        "title": "Scenario 8 — The Hyperdrive Coordinates",
        "story": """The navigator discovers the coordinates needed to reach the escape point, but the hyperdrive remains offline.

The computer identifies damaged connections between the hyperdrive control unit and the main power distribution network. Repairing these connections will make the second hyperdrive stage available.""",
        "choices": [
            ("A", "Pilot", "Destroy the enemy formation's command fighter."),
            ("B", "Engineer", "Restore oxygen and redirect power to the hyperdrive auxiliary system."),
            ("C", "Medic", "Repair the hyperdrive connections and damaged control compartment."),
            ("D", "Navigator", "Calculate a route through a debris field to conceal the ship."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 25, 15), "C": (0, 0, 25, 15), "D": (0, 0, 15, 10)}
    },
    {
        "title": "Scenario 9 — The Final Interception",
        "story": """The Eclipse reaches the outer edge of the gravitational anomaly. The hive carrier catches up and launches its remaining fighters.

The pilot reports that the energy cannons are overheating. Oxygen reserves are falling. The navigator identifies one final escape corridor. Completing the final navigation calculations will make the third hyperdrive stage available.""",
        "choices": [
            ("A", "Pilot", "Launch a full-power attack against the carrier's exposed command structure."),
            ("B", "Engineer", "Maximize oxygen reserves and stabilize life support."),
            ("C", "Medic", "Conduct emergency structural repairs before activation."),
            ("D", "Navigator", "Execute the final evasive trajectory and align the hyperdrive exit coordinates."),
        ],
        "effects": {"A": (15, 0, 0, 15), "B": (0, 20, 30, 15), "C": (0, 0, 30, 15), "D": (0, 0, 10, 15)}
    },
    {
        "title": "Scenario 10 — Escape the Hive",
        "story": """The Eclipse reaches the center of the gravitational anomaly.

WARNING: HIVE LOCK-ON DETECTED.

The Xytherian carrier has locked onto the Eclipse. Its central weapon begins charging.

Final activation requirements:
• Auxiliary power stabilized.
• Hyperdrive connections repaired.
• Navigation coordinates confirmed.
• Ship health above zero.
• Oxygen above zero.

The crew prepares for the final encounter.""",
        "choices": [
            ("A", "Pilot", "Fire every remaining energy cannon at the carrier."),
            ("B", "Engineer", "Overload the oxygen processor to stabilize life support."),
            ("C", "Medic", "Complete final emergency repairs to the hull."),
            ("D", "Navigator", "Execute the final evasive maneuver and maintain the escape trajectory."),
        ],
        "effects": {"A": (10, 0, 0, 10), "B": (0, 20, 20, 10), "C": (0, 0, 20, 10), "D": (0, 0, 5, 5)}
    },
]


# Each briefing is a separate screen. No console input is required.
BRIEFINGS = [
    ("Introduction: The Fall of the Vanguard", """Humanity's largest military vessel, the UNS Vanguard, was ambushed while patrolling the outer boundaries of the Orion Sector.

An advanced alien species known as the Xytherians had been hiding within a distant planetary system. Their civilization operated as a collective hive intelligence, coordinating thousands of biological warships through a shared neural network.

The attack was devastating.

The Vanguard's weapons were overwhelmed, its defensive shields collapsed, and its communication systems were destroyed. With the capital ship rapidly deteriorating, four surviving crew members escaped aboard a smaller reconnaissance spacecraft, the Eclipse.

The Eclipse has three primary capabilities:
• Offense: Energy cannons capable of attacking enemy vessels and disrupting incoming threats.
• Defense: Hull plating, shields, and emergency repair systems.
• Maneuver: Advanced thrusters for evading enemy attacks and navigating dangerous environments.

Unfortunately, the Eclipse was not designed for extended combat. Its oxygen reserves are limited, its hull is damaged, and its hyperdrive is offline.

The crew must reach a gravitational anomaly that can conceal their location long enough to activate the hyperdrive.

There are four people aboard, and each has a critical responsibility."""),
    ("Commander Alex Vance — Pilot", """Operates weapons systems and offensive capabilities.

Specialty: Attacks enemies, destroying threats before they can damage the ship."""),
    ("Marcus Chen — Engineer", """Maintains life-support systems and oxygen circulation.

Specialty: Restores oxygen and contributes to hyperdrive power stabilization."""),
    ("Dr. Elena Reyes — Medic", """Maintains the ship's structural integrity and emergency medical equipment.

Specialty: Repairs ship damage and restores hull health."""),
    ("Lieutenant Noah Okafor — Navigator", """Controls navigation, threat detection, and evasive flight paths.

Specialty: Evades incoming attacks, reducing damage at the expense of defensive coverage."""),
    ("Rule 1 — One decision per scenario", """Every scenario presents four choices:

A — Pilot: Attack
B — Engineer: Restore oxygen
C — Medic: Repair ship
D — Navigator: Evade

The player must select exactly one action. Once submitted, the decision is final."""),
    ("Rule 2 — Statistics carry over", """Health, oxygen, hyperdrive progress, and mission points persist between scenarios.

They do not reset after an encounter.
• Maximum health: 100 HP.
• Maximum oxygen: 100 O₂.
• Minimum health and oxygen: 0.
• Health and oxygen cannot exceed their maximum values."""),
    ("Rule 3 — Every encounter has consequences", """Every scenario has an incoming enemy threat. The selected action determines how much damage the ship receives.

Standard decision effects:
• Pilot — Destroys or disrupts enemies. Incoming damage: 0 HP in the current scenarios.
• Engineer — +20 oxygen. Incoming damage varies.
• Medic — +15 health. Incoming damage varies.
• Navigator — Evades the incoming attack. Remaining damage varies from 5 to 15 HP in the current scenarios.

The pilot is the only crew member who can completely eliminate an incoming threat in certain encounters. Choosing anyone besides the pilot means the enemy gets an opportunity to attack. Evasion reduces the incoming attack, but the ship remains vulnerable.

Damage is applied with the selected action. For example, if the medic repairs 15 HP and the enemy causes 15 HP damage, the net health change is zero."""),
    ("Rule 4 — Mission points", """Decision quality:
• Excellent: +15
• Good: +10
• Acceptable: +5
• Poor: 0
• Dangerous: −10

Points are awarded based on the tactical effectiveness of the decision in that particular encounter. Points do not restore health or oxygen.

The current ten scenarios use the +5, +10 and +15 awards from your scenario table."""),
    ("Rule 5 — Hyperdrive progression", """The hyperdrive requires 100 percent activation progress.

Stage 1 — Power stabilization (30%)
Engineer successfully redirects auxiliary power.

Stage 2 — System restoration (30%)
Medic successfully repairs hyperdrive connections.

Stage 3 — Navigation alignment (40%)
Navigator successfully calculates and confirms the escape route.

Total: all three stages, 100%.

These stages become available through the scenarios. Completing the relevant crew member's designated hyperdrive action advances the corresponding stage. The pilot cannot directly advance hyperdrive progress."""),
    ("Rule 6 — Mission failure", """The mission immediately ends if:
• Ship health reaches 0.
• Oxygen reaches 0.

If the crew survives all 10 scenarios but has not completed the hyperdrive requirements, they remain trapped in the hive-controlled region. The mission is not considered a successful escape."""),
    ("Rule 7 — Oxygen consumption", """The ship consumes oxygen throughout the journey.

• Every completed scenario: −5 oxygen.
• Engineer's successful action: +20 oxygen.
• Maximum oxygen: 100.

Oxygen consumption is applied after the crew member's action. Therefore the engineer produces a net gain of up to 15 oxygen per scenario, depending on remaining tank capacity."""),
]

CREW_NAMES = {
    "A": "Commander Alex Vance", "B": "Marcus Chen",
    "C": "Dr. Elena Reyes", "D": "Lieutenant Noah Okafor",
}

# Boolean flags represent completed objectives; weights define progress.
HYPERDRIVE_STAGES = (
    ("hyperdriveSi", 30, 4, "B", "Auxiliary power stabilized"),
    ("hyperdriveSii", 30, 8, "C", "Hyperdrive connections restored"),
    ("hyperdriveSiii", 40, 9, "D", "Navigation coordinates confirmed"),
)


class EscapeShip:
    """Ship mechanics, independent of the graphical interface."""

    def __init__(self, name="The Eclipse"):
        self.name = name
        self.health = 100
        self.oxygen = 100
        self.points = 0
        self.hyperdriveSi = False
        self.hyperdriveSii = False
        self.hyperdriveSiii = False

    def ShipDamage(self, Pilotdamage, pointsD):
        self.Pilotdamage = Pilotdamage
        self.points += pointsD
        return f"{CREW_NAMES['A']} dealt {Pilotdamage} damage to the enemy."

    def ShipOxygen(self, add_oxygen, damageO, pointsO):
        self.oxygen = min(100, max(0, self.oxygen + add_oxygen))
        self.health = max(0, self.health - damageO)
        self.points += pointsO
        return f"{CREW_NAMES['B']} restored life support; the ship took {damageO} HP damage."

    def ShipHealth(self, add_health, damageH, pointsH):
        self.health = max(0, min(100, self.health + add_health - damageH))
        self.points += pointsH
        return f"{CREW_NAMES['C']} performed repairs (+{add_health} HP before incoming damage of {damageH} HP)."

    def ShipNAV(self, damageN, pointsN):
        self.health = max(0, self.health - damageN)
        self.points += pointsN
        return f"{CREW_NAMES['D']} evaded the threat; the ship took {damageN} HP damage."

    @property
    def hyperdrive(self):
        return sum(weight for attr, weight, *_ in HYPERDRIVE_STAGES if getattr(self, attr))

    @property
    def operational(self):
        return self.health > 0 and self.oxygen > 0


class Game:
    """Applies one decision per encounter and determines success."""

    def __init__(self):
        self.ship = EscapeShip()
        self.completed = 0

    @property
    def finished(self):
        return not self.ship.operational or self.completed == len(SCENARIOS)

    @property
    def won(self):
        return self.completed == len(SCENARIOS) and self.ship.operational and self.ship.hyperdrive == 100

    def apply_choice(self, choice):
        if self.finished:
            raise ValueError("The mission has ended.")
        if choice not in ("A", "B", "C", "D"):
            raise ValueError("Select A, B, C or D.")
        scenario = SCENARIOS[self.completed]
        number = self.completed + 1
        ship = self.ship
        before = ship.health, ship.oxygen, ship.points
        enemy_damage, oxygen_added, damage, points = scenario["effects"][choice]
        if choice == "A":
            message = ship.ShipDamage(enemy_damage, points)
        elif choice == "B":
            message = ship.ShipOxygen(oxygen_added, damage, points)
        elif choice == "C":
            message = ship.ShipHealth(15, damage, points)
        else:
            message = ship.ShipNAV(damage, points)
        # Even at full health/oxygen, designated actions can unlock objectives.
        for attr, weight, stage_number, required, label in HYPERDRIVE_STAGES:
            if number == stage_number and choice == required:
                setattr(ship, attr, True)
                message += f"\n{label}: +{weight}% hyperdrive."
        ship.oxygen = max(0, ship.oxygen - 5)
        self.completed += 1
        deltas = (ship.health - before[0], ship.oxygen - before[1], ship.points - before[2])
        return message + f"\nNet change: Health {deltas[0]:+d} HP  |  Oxygen {deltas[1]:+d}  |  Points {deltas[2]:+d}"


# Tkinter interface. The model above can also be used in a console game.
BG = "#0b1220"
PANEL = "#142137"
FG = "#e6edf7"
MUTED = "#a9bdd4"
ACCENT = "#6ee7e0"


class EscapeHiveGUI:
    def __init__(self, root):
        self.root = root
        self.game = Game()
        self.briefing_index = 0
        self.choice_var = tk.StringVar(value="")
        self.action_committed = False
        root.title("Escape the Hive Ambush")
        root.geometry("980x800")
        root.minsize(760, 670)
        root.configure(bg=BG)
        self.build_layout()
        self.show_briefing()

    def build_layout(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TFrame", background=BG)
        style.configure("TLabel", background=BG, foreground=FG, font=("Segoe UI", 11))
        style.configure("TButton", font=("Segoe UI", 11, "bold"), padding=(14, 9))
        style.configure("Accent.TButton", background=ACCENT, foreground=BG)
        style.map("Accent.TButton", background=[("active", "#a7f3ef"), ("disabled", "#33445a")])
        style.configure("Health.Horizontal.TProgressbar", background="#54ce91", troughcolor="#2a3950", borderwidth=0)
        style.configure("Oxygen.Horizontal.TProgressbar", background="#63b8ee", troughcolor="#2a3950", borderwidth=0)
        style.configure("Drive.Horizontal.TProgressbar", background=ACCENT, troughcolor="#2a3950", borderwidth=0)

        main = ttk.Frame(self.root, padding=(24, 18))
        main.pack(fill="both", expand=True)
        tk.Label(main, text="ESCAPE THE HIVE AMBUSH", bg=BG, fg=FG,
                 font=("Segoe UI", 22, "bold"), anchor="w").pack(fill="x")
        self.context = tk.Label(main, bg=BG, fg=ACCENT, font=("Segoe UI", 10, "bold"), anchor="w")
        self.context.pack(fill="x", pady=(4, 10))

        self.stats = tk.Frame(main, bg=PANEL, padx=12, pady=10)
        self.stats.pack(fill="x", pady=(0, 12))
        self.stat_labels = {}
        self.bars = {}
        for col, (key, title, theme) in enumerate((
            ("health", "HULL HEALTH", "Health"), ("oxygen", "OXYGEN", "Oxygen"),
            ("hyperdrive", "HYPERDRIVE", "Drive"), ("points", "MISSION POINTS", None)
        )):
            self.stats.grid_columnconfigure(col, weight=1, uniform="stat")
            cell = tk.Frame(self.stats, bg=PANEL, padx=5)
            cell.grid(row=0, column=col, sticky="ew")
            tk.Label(cell, text=title, bg=PANEL, fg=MUTED, font=("Segoe UI", 9)).pack(anchor="w")
            label = tk.Label(cell, bg=PANEL, fg=FG, font=("Segoe UI", 19, "bold"))
            label.pack(anchor="w")
            self.stat_labels[key] = label
            if theme:
                bar = ttk.Progressbar(cell, maximum=100, style=f"{theme}.Horizontal.TProgressbar")
                bar.pack(fill="x", pady=(4, 0))
                self.bars[key] = bar

        self.heading = tk.Label(main, bg=BG, fg=FG, font=("Segoe UI", 17, "bold"), anchor="w")
        self.heading.pack(fill="x", pady=(2, 8))

        story_frame = tk.Frame(main, bg=PANEL)
        story_frame.pack(fill="both", expand=True)
        scroll = ttk.Scrollbar(story_frame, orient="vertical")
        scroll.pack(side="right", fill="y")
        self.story = tk.Text(story_frame, wrap="word", font=("Segoe UI", 12), height=8,
                             bg=PANEL, fg=FG, relief="flat", padx=16, pady=12,
                             spacing1=2, spacing3=5, yscrollcommand=scroll.set)
        self.story.pack(side="left", expand=True, fill="both")
        scroll.config(command=self.story.yview)
        self.story.config(state="disabled")

        self.choices = tk.Frame(main, bg=BG)
        self.choices.pack(fill="x", pady=(8, 0))

        self.feedback = tk.Label(main, text="", bg=BG, fg=ACCENT, font=("Segoe UI", 10),
                                 anchor="w", justify="left")
        self.feedback.pack(fill="x", pady=(8, 8))
        self.controls = ttk.Frame(main)
        self.controls.pack(fill="x")
        self.back_button = ttk.Button(self.controls, text="Back", command=self.previous_briefing)
        self.back_button.pack(side="left")
        self.next_button = ttk.Button(self.controls, text="Continue", style="Accent.TButton")
        self.next_button.pack(side="right")
        self.root.bind("<Return>", self.on_enter)
        main.bind("<Configure>", self.resize_text)

    def resize_text(self, event):
        width = max(380, event.width - 72)
        self.heading.config(wraplength=width)
        self.feedback.config(wraplength=width)
        for widget in self.choices.winfo_children():
            if isinstance(widget, tk.Radiobutton):
                widget.config(wraplength=width - 35)

    def on_enter(self, event):
        if str(self.next_button["state"]) != "disabled":
            self.next_button.invoke()
        return "break"

    def set_story(self, content):
        self.story.config(state="normal")
        self.story.delete("1.0", "end")
        self.story.insert("1.0", content)
        self.story.config(state="disabled")
        self.story.yview_moveto(0)

    def clear_choices(self):
        for widget in self.choices.winfo_children():
            widget.destroy()

    def refresh_stats(self):
        ship = self.game.ship
        for key, value in (("health", ship.health), ("oxygen", ship.oxygen),
                           ("hyperdrive", ship.hyperdrive), ("points", ship.points)):
            suffix = "%" if key == "hyperdrive" else "/100" if key in ("health", "oxygen") else ""
            self.stat_labels[key].config(text=f"{value}{suffix}")
            if key in self.bars:
                self.bars[key]["value"] = value

    def show_briefing(self):
        self.clear_choices()
        self.stats.pack_forget()
        self.back_button.pack(side="left")
        self.back_button.config(state="normal" if self.briefing_index else "disabled")
        self.feedback.config(text="")
        i = self.briefing_index
        title, body = BRIEFINGS[i]
        section = "MISSION INTRODUCTION" if i == 0 else f"CREW BRIEFING  {i}/4" if i <= 4 else f"GAMEPLAY RULES  {i-4}/7"
        self.context.config(text=section)
        self.heading.config(text=title)
        self.set_story(body)
        button_text = ("Meet the crew" if i == 0 else "Next crew member" if i < 4
                       else "Read gameplay rules" if i == 4 else "Start mission" if i == len(BRIEFINGS)-1
                       else "Next rule")
        self.next_button.config(text=button_text, state="normal", command=self.next_briefing)

    def previous_briefing(self):
        if self.briefing_index > 0:
            self.briefing_index -= 1
            self.show_briefing()

    def next_briefing(self):
        if self.briefing_index < len(BRIEFINGS) - 1:
            self.briefing_index += 1
            self.show_briefing()
        else:
            self.load_scenario()

    def load_scenario(self):
        if self.game.finished:
            self.finish_game()
            return
        self.stats.pack(fill="x", pady=(0, 12), before=self.heading)
        self.back_button.pack_forget()
        self.action_committed = False
        self.choice_var.set("")
        self.clear_choices()
        self.feedback.config(text="")
        scenario = SCENARIOS[self.game.completed]
        self.context.config(text=f"ENCOUNTER {self.game.completed+1} / {len(SCENARIOS)}")
        self.heading.config(text=scenario["title"].split(" — ", 1)[-1])
        self.set_story(scenario["story"])
        tk.Label(self.choices, text="Choose one action:", bg=BG, fg=FG,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(2, 4))
        for code, role, description in scenario["choices"]:
            tk.Radiobutton(self.choices, text=f"{code}  |  {role}: {description}",
                           variable=self.choice_var, value=code, bg=PANEL, fg=FG,
                           activebackground="#223650", activeforeground=FG, selectcolor=BG,
                           disabledforeground=MUTED, highlightthickness=0, anchor="w", justify="left",
                           font=("Segoe UI", 11), padx=10, pady=8,
                           wraplength=max(380, self.root.winfo_width()-110)).pack(fill="x", pady=2)
        self.refresh_stats()
        self.next_button.config(text="Submit action", command=self.submit_choice, state="normal")

    def submit_choice(self):
        if self.action_committed or self.game.finished:
            return
        choice = self.choice_var.get()
        if not choice:
            self.feedback.config(text="Select an action before continuing.")
            return
        self.action_committed = True
        message = self.game.apply_choice(choice)
        self.refresh_stats()
        for widget in self.choices.winfo_children():
            if isinstance(widget, tk.Radiobutton):
                widget.config(state="disabled")
        self.feedback.config(text=message)
        self.next_button.config(text="View mission result" if self.game.finished else "Next scenario",
                                command=self.finish_game if self.game.finished else self.load_scenario)

    def finish_game(self):
        self.clear_choices()
        self.refresh_stats()
        ship = self.game.ship
        self.context.config(text=f"MISSION REPORT  •  {self.game.completed}/{len(SCENARIOS)} ENCOUNTERS")
        if self.game.won:
            self.heading.config(text="Escape successful!")
            conclusion = "All three hyperdrive stages are complete. The Eclipse makes the jump and escapes the Xytherian hive."
        else:
            self.heading.config(text="Mission failed")
            if not ship.operational:
                conclusion = "The Eclipse can no longer continue. " + ("Hull integrity is depleted. " if ship.health <= 0 else "") + ("Oxygen reserves are depleted." if ship.oxygen <= 0 else "")
            else:
                conclusion = "The crew survived, but the hyperdrive is incomplete. The Eclipse remains trapped in hive-controlled space."
        report = [conclusion, "", "Hyperdrive diagnostic:"]
        for attr, weight, number, required, label in HYPERDRIVE_STAGES:
            status = "COMPLETE" if getattr(ship, attr) else f"INCOMPLETE (Scenario {number}, choice {required})"
            report.append(f"• {label} ({weight}%): {status}")
        report.extend(["", f"Final health: {ship.health}/100", f"Final oxygen: {ship.oxygen}/100",
                       f"Hyperdrive: {ship.hyperdrive}%", f"Total mission points: {ship.points}"])
        self.set_story("\n".join(report))
        self.feedback.config(text="")
        self.back_button.config(text="Exit", command=self.root.destroy, state="normal")
        self.back_button.pack(side="left")
        self.next_button.config(text="Play again", command=self.restart)

    def restart(self):
        self.game = Game()
        self.briefing_index = 0
        self.back_button.config(text="Back", command=self.previous_briefing)
        self.show_briefing()


if __name__ == "__main__":
    root = tk.Tk()
    EscapeHiveGUI(root)
    root.mainloop()
