#Creates the adventure sim
#diplay the title of the sim
print("=" * 150)
print("                         ESCAPE THE HIVE AMBUSH                         ")
print("=" * 150)



#print the introduction for the sim
print("Introduction: The Fall of the Vanguard")
print("")
print("Humanity's largest military vessel, the UNS Vanguard, was ambushed while patrolling the outer boundaries of the Orion Sector.")
print("")
print("An advanced alien species known as the Xytherians had been hiding within a distant planetary system. Their civilization ")
print("operated as a collective hive intelligence, coordinating thousands of biological warships through a shared neural network.")
print("")
print("The attack was devastating.")
print("")
print("")
print("The Vanguard's weapons were overwhelmed, its defensive shields collapsed, and its communication systems were destroyed. ")
print("With the capital ship rapidly deteriorating, four surviving crew members escaped aboard a smaller reconnaissance spacecraft, the Eclipse.")
print("")
print("The Eclipse has three primary capabilities:")
print("")
print("""
- Offense: Energy cannons capable of attacking enemy vessels and disrupting incoming threats.
- Defense: Hull plating, shields, and emergency repair systems.
- Maneuver: Advanced thrusters for evading enemy attacks and navigating dangerous environments.""")
print("")
print("")
print("Unfortunately, the Eclipse was not designed for extended combat.")

print("Its oxygen reserves are limited, its hull is damaged, and its hyperdrive is offline.")
print("")
print("The crew must reach a gravitational anomaly that can conceal their location long enough to activate the hyperdrive.")
print("")
print("")
print("There are four people aboard, and each has a critical responsibility.")
input("\nPress ENTER to meet the team onboard")

print("""
Commander Alex Vance — Pilot
Operates weapons systems and offensive capabilities.
Specialty: Attacks enemies, destroying threats before they can damage the ship.""")

input("\nPress ENTER to meet another team member")
print("")
print("")
print("""Marcus Chen — Engineer
Maintains life-support systems and oxygen circulation.
Specialty: Restores oxygen and contributes to hyperdrive power stabilization.""")

input("\nPress ENTER to meet the next team member")
print("")
print("")
print("""Dr. Elena Reyes — Medic
Maintains the ship's structural integrity and emergency medical equipment.
Specialty: Repairs ship damage and restores hull health.""")

input("\nPress ENTER to meet the final team member")
print("")
print("")
print("""Lieutenant Noah Okafor — Navigator
Controls navigation, threat detection, and evasive flight paths.
Specialty: Evades incoming attacks, reducing damage at the expense of defensive coverage.""")

print("")

input("\nPress ENTER to read the rules")

print("-"*50)


print("Gameplay Rules")
print("""Rule 1 — One decision per scenario
Every scenario presents four choices:
Choice	Crew member	Action
A	Pilot	    Attack
B	Engineer	Restore oxygen
C	Medic	    Repair ship
D	Navigator	Evade
The player must select exactly one action. Once selected, the decision is final.""")
print("")
input("\nPress ENTER to read the rules - 1/7")

print("")
print("""
Rule 2 — Statistics carry over
Health, oxygen, hyperdrive progress, and mission points persist between scenarios.

They do not reset after an encounter.
- Maximum health: 100 HP.
- Maximum oxygen: 100 O₂.
- Minimum health and oxygen: 0.
- Statistics cannot exceed their maximum values.""")
print("")
print("")
input("\nPress ENTER to read the rules - 2/7")

print("")
print("""
Rule 3 — Every encounter has consequences
Every scenario has an incoming enemy threat.

The selected action determines how much damage the ship receives.

Standard decision effects:
Crew member	    Positive effect	                Incoming damage
Pilot	        Destroys or disrupts enemies	0 - 10 HP
Engineer	    +20 oxygen	                    VARIES
Medic	        +15 health	                    VARIES
Navigator	    Prevents 15 damage          	5 HP
The pilot is the only crew member who can completely eliminate an incoming threat in certain encounters.

Choosing anyone besides the pilot means the enemy gets an opportunity to attack.

The navigator is an exception to ordinary damage because evasion reduces the incoming attack, but the ship remains vulnerable.

Damage is applied after the selected action. For example, if the medic repairs 15 HP and the enemy causes 15 HP damage, the net health change is zero.""")
print("")
print("")
input("\nPress ENTER to read the rules - 3/7")

print("")
print("")
print("""
Rule 4 — Mission points
Decision quality	Points
Excellent	        +15
Good	            +10
Acceptable	        +5
Poor	            0
Dangerous	        -10
Points are awarded based on the tactical effectiveness of the decision in that particular encounter.

Points do not restore health or oxygen.""")
print("")
input("\nPress ENTER to read the rules - 4/7")

print("")
print("")
print("""
Rule 5 — Hyperdrive progression
The hyperdrive requires 100 percent activation progress.

The crew must complete three separate stages:
Stage	                Requirement	                                                        Progress
1. Power stabilization	Engineer successfully redirects auxiliary power	                    30%
2. System restoration	Medic successfully repairs hyperdrive connections	                30%
3. Navigation alignment	Navigator successfully calculates and confirms the escape route	    40%
Total	                All three stages	                                                100%
These stages become available through the scenarios. Completing the relevant crew member's designated hyperdrive action advances the corresponding stage.

The pilot cannot directly advance hyperdrive progress.""")
print("")
input("\nPress ENTER to read the rules - 5/7")

print("")
print("""Rule 6 — Mission failure
The mission immediately ends if:
- Ship health reaches 0.
- Oxygen reaches 0.
If the crew survives all 10 scenarios but has not completed the hyperdrive requirements, they remain trapped in the hive-controlled region.
The mission is not considered a successful escape.""")
print("")
input("\nPress ENTER to read the rules - 6/7")

print("")
print("""Rule 7 — Oxygen consumption
The ship consumes oxygen throughout the journey.
- Every completed scenario: -5 oxygen.
- Engineer's successful action: +20 oxygen.
- Maximum oxygen: 100.
The oxygen consumption is applied after the crew member's action. Therefore, the engineer produces a net gain of 15 oxygen per scenario.""")
print("")
print("")
input("\nPress ENTER to conclude reading the  rules - 7/7")

print("")
print("")