
import tkinter as tk
from tkinter import ttk, messagebox

from Ship import escapeShip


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


class EscapeHiveGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Escape the Hive — The Eclipse")
        self.root.geometry("950x720")
        self.root.minsize(760, 600)

        self.scenario_index = 0
        self.choice_var = tk.StringVar(value="")
        self.game_over = False

        self._build_layout()
        self.load_scenario()

    def _build_layout(self):
        style = ttk.Style()
        style.configure("Title.TLabel", font=("Arial", 18, "bold"))
        style.configure("Heading.TLabel", font=("Arial", 12, "bold"))
        style.configure("Choice.TRadiobutton", font=("Arial", 11), padding=7)

        main = ttk.Frame(self.root, padding=18)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="ESCAPE THE HIVE", style="Title.TLabel").pack(anchor="w")
        ttk.Label(main, text="A survival mission aboard the Eclipse").pack(anchor="w", pady=(0, 12))

        stats = ttk.LabelFrame(main, text="Ship Status", padding=10)
        stats.pack(fill="x", pady=(0, 12))

        self.health_label = ttk.Label(stats, text="Health: --")
        self.oxygen_label = ttk.Label(stats, text="Oxygen: --")
        self.points_label = ttk.Label(stats, text="Mission points: --")
        self.hyperdrive_label = ttk.Label(stats, text="Hyperdrive: --")

        for widget in (self.health_label, self.oxygen_label, self.points_label, self.hyperdrive_label):
            widget.pack(side="left", padx=14)

        self.progress_label = ttk.Label(main, text="", style="Heading.TLabel")
        self.progress_label.pack(anchor="w", pady=(0, 6))

        story_frame = ttk.LabelFrame(main, text="Mission Briefing", padding=10)
        story_frame.pack(fill="both", expand=True)

        self.story_text = tk.Text(story_frame, height=12, wrap="word", font=("Arial", 11), padx=8, pady=8)
        self.story_text.pack(fill="both", expand=True)
        self.story_text.configure(state="disabled")

        choices_frame = ttk.LabelFrame(main, text="Choose one action", padding=10)
        choices_frame.pack(fill="x", pady=12)
        self.choices_frame = choices_frame

        self.feedback_label = ttk.Label(main, text="", wraplength=880, foreground="#245b35")
        self.feedback_label.pack(anchor="w", pady=(0, 8))

        controls = ttk.Frame(main)
        controls.pack(fill="x")
        self.submit_button = ttk.Button(controls, text="Submit Action", command=self.submit_choice)
        self.submit_button.pack(side="right")

    def _set_story(self, text):
        self.story_text.configure(state="normal")
        self.story_text.delete("1.0", "end")
        self.story_text.insert("1.0", text)
        self.story_text.configure(state="disabled")

    def _refresh_stats(self):
        health = getattr(escapeShip, "health", 0)
        oxygen = getattr(escapeShip, "oxygen", 0)
        points = getattr(escapeShip, "points", 0)

        stage1 = bool(getattr(escapeShip, "hyperdriveSi", False))
        stage2 = bool(getattr(escapeShip, "hyperdriveSii", False))
        stage3 = bool(getattr(escapeShip, "hyperdriveSiii", False))
        stages = sum((stage1, stage2, stage3))
        percent = round(stages / 3 * 100)

        self.health_label.config(text=f"Health: {health}/100")
        self.oxygen_label.config(text=f"Oxygen: {oxygen}/100")
        self.points_label.config(text=f"Mission points: {points}")
        self.hyperdrive_label.config(text=f"Hyperdrive: {percent}% ({stages}/3)")

    def load_scenario(self):
        if self.scenario_index >= len(SCENARIOS):
            self.finish_game()
            return

        # Reset the button for the newly loaded scenario.
        self.submit_button.config(text="Submit Action", command=self.submit_choice)

        scenario = SCENARIOS[self.scenario_index]
        self.choice_var.set("")
        self.feedback_label.config(text="")
        self.progress_label.config(text=f"Mission {self.scenario_index + 1} of {len(SCENARIOS)} — {scenario['title']}")
        self._set_story(scenario["story"])

        for widget in self.choices_frame.winfo_children():
            widget.destroy()

        for code, role, description in scenario["choices"]:
            text = f"{code}  |  {role}: {description}"
            ttk.Radiobutton(
                self.choices_frame,
                text=text,
                variable=self.choice_var,
                value=code,
                style="Choice.TRadiobutton"
            ).pack(anchor="w", fill="x")

        self._refresh_stats()

    def submit_choice(self):
        if self.game_over:
            return

        selected = self.choice_var.get()
        if not selected:
            messagebox.showwarning("No action selected", "Please select an action before continuing.")
            return

        scenario_number = self.scenario_index + 1
        scenario = SCENARIOS[self.scenario_index]
        selected_option = next(item for item in scenario["choices"] if item[0] == selected)
        _, role, description = selected_option

        # Effects are stored as: enemy damage, oxygen added, ship damage, mission points.
        enemy_damage, oxygen_added, ship_damage, points = scenario["effects"][selected]

        if selected == "A":
            escapeShip.ShipDamage(enemy_damage, points)

        elif selected == "B":
            if oxygen_added:
                escapeShip.ShipOxygen(oxygen_added, ship_damage, points)

        elif selected == "C":
            if ship_damage:
                escapeShip.ShipHealth(15, ship_damage, points)

        elif selected == "D":
            escapeShip.ShipNAV(ship_damage, points)

        # Hyperdrive stages are unlocked by the designated story decisions.
        if scenario_number == 4 and selected == "B":
            escapeShip.hyperdriveSi = True
        elif scenario_number == 8 and selected == "C":
            escapeShip.hyperdriveSii = True
        elif scenario_number == 9 and selected == "D":
            escapeShip.hyperdriveSiii = True

        self._refresh_stats()
        self.feedback_label.config(text=f"Action selected: {role} — {description}")

        # A ship with no health or oxygen cannot continue.
        if escapeShip.health <= 0 or escapeShip.oxygen <= 0:
            self.finish_game()
            return

        self.scenario_index += 1
        if scenario_number == 10:
            self.finish_game()
        else:
            self.submit_button.config(text="Continue to Next Scenario", command=self.load_scenario)

    def finish_game(self):
        self.game_over = True
        self._refresh_stats()

        stages_complete = all((
            getattr(escapeShip, "hyperdriveSi", False),
            getattr(escapeShip, "hyperdriveSii", False),
            getattr(escapeShip, "hyperdriveSiii", False),
        ))
        ship_operational = escapeShip.health > 0 and escapeShip.oxygen > 0

        for widget in self.choices_frame.winfo_children():
            widget.destroy()

        if stages_complete and ship_operational:
            result = (
                "ESCAPE SUCCESSFUL!\n\n"
                "All three hyperdrive stages are complete, and the Eclipse has enough "
                "health and oxygen to make the jump. You escaped the hive."
            )
            title = "Mission Complete"
        else:
            missing = []
            if not getattr(escapeShip, "hyperdriveSi", False):
                missing.append("Auxiliary power stabilization (Scenario 4 — Engineer)")
            if not getattr(escapeShip, "hyperdriveSii", False):
                missing.append("Hyperdrive connection repair (Scenario 8 — Medic)")
            if not getattr(escapeShip, "hyperdriveSiii", False):
                missing.append("Navigation alignment (Scenario 9 — Navigator)")
            if escapeShip.health <= 0:
                missing.append("Ship health is depleted")
            if escapeShip.oxygen <= 0:
                missing.append("Oxygen is depleted")

            result = "ESCAPE FAILED.\n\nIncomplete requirements:\n• " + "\n• ".join(missing)
            title = "Mission Failed"

        self._set_story(result)
        self.progress_label.config(text=title)
        self.feedback_label.config(text=f"Final mission points: {getattr(escapeShip, 'points', 0)}")
        self.submit_button.config(text="Close Game", command=self.root.destroy)


if __name__ == "__main__":
    root = tk.Tk()
    game = EscapeHiveGUI(root)
    root.mainloop()
