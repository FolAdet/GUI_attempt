import Ship
import intro
import userChoice
from userChoice import *
from CrewMember import *
from Ship import escapeShip

def scenario_1():
    print("Scenario 1 — The Pursuit Begins")


    print("""The Eclipse separates from the wreckage of the Vanguard. Behind you, three alien fighters emerge from the debris field.

    The proximity sensors detect incoming weapons fire. The ship's defensive shields are fluctuating, and Marcus reports that oxygen circulation is unstable.

    Elena discovers structural damage near the rear compartment.

    The crew has seconds to respond.
    """)
    print("")
    print("Choose one action:")
    print("A	Pilot	Fire energy cannons at the closest fighter.")
    print("B	Engineer	Redirect power to the oxygen processor.")
    print("C	Medic	Seal the damaged rear compartment and repair the hull.")
    print("D	Navigator	Execute an emergency evasive maneuver.")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 10
    pointsD = 10
    AddOxygen = 20
    pointsO = 10
    damageO = 20
    AddHealth = 15
    pointsH = 10
    damageH = 20
    damageN = 5
    pointsN = 5

    if choice == "A":
        print(escapeShip.ShipDamage(Pilotdamage, pointsD))
        print(f"{pilot.name}destroyed the fighter advancing on you and make your way forward")

    elif choice =="B":
        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} prioritze the oxygen level of the ship but you left yourself exposed to the fighter who damages the ship's sail")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"The team brace for impact as a hive ship hurls missles at the ship causing damage to the vessle")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} out manuver the heat seeking missles chasing the ship and was able to avoid most of them but shockwave disorient the ship")


def scenario_2():
    print("Scenario 2 — The Hive Swarm")
    print("")
    print("""
    The enemy fighters begin communicating through a strange biological signal.

    Suddenly, dozens of smaller drone organisms emerge from the darkness. They attach themselves to the Eclipse and begin attacking its outer hull.

    Multiple hull breaches are detected.

    The oxygen supply is falling because damaged ventilation lines are releasing breathable air into space.

    The crew must act before the drones penetrate the main compartment.""")
    print("")
    print("Choose one action:")
    print("")
    print("A	Pilot	Fire a concentrated energy blast into the drone formation.")
    print("B	Engineer	Isolate damaged ventilation lines and restore oxygen circulation.")
    print("C	Medic	Repair the hull breaches caused by the attached drones.")
    print("D	Navigator	Perform a rotational maneuver to dislodge the drones.")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 10
    damageO = 20
    AddHealth = 15
    pointsH = 15
    damageH = 20
    damageN = 5
    pointsN = 10

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} destroyed the drones")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} prioritze the damaged vents. The ship takes external damage")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} repairs the hull")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} spins the ship to dislodge the drones")


def scenario_3():
    print("")
    print("Scenario 3 — The Biological Missile")
    print("")
    print("")
    print("""A large biological organism separates from the hive fleet.

    Your sensors identify it as an organic missile. It begins accelerating toward the Eclipse.

    The pilot attempts to lock onto the target, but the organism releases several explosive pods.

    The ship's maneuvering thrusters are functional, although repeated evasive maneuvers could overheat them.

    The crew has very little time.

    Choose one action:""")
    print("")
    print("A	Pilot	Destroy the biological missile before it reaches the ship.")
    print("B	Engineer	Increase oxygen production while stabilizing life support.")
    print("C	Medic	Repair damaged maneuvering thruster connections.")
    print("D	Navigator	Execute a rapid evasive dive beneath the missile's trajectory.")
    print("")
    print("")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 10
    damageO = 25
    AddHealth = 15
    pointsH = 10
    damageH = 25
    damageN = 10
    pointsN = 10

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"Biological missile destroyed by {pilot.name} before it reaches the ship.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} increases oxygen production while stabilizing life support.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} repair damaged maneuvering thruster connections.")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} executes a rapid evasive dive beneath the missile's trajectory.")


def scenario_4():
    print("")
    print("Scenario 4 — The Gravity Field")
    print("")#Hyperdrive Stage 1 available Engineer's decision B stabilizes the auxiliary power supply.
    print("""The Eclipse approaches a region of distorted space.

    The navigator identifies a gravitational anomaly that could conceal the ship from the hive's tracking systems.

    Unfortunately, the anomaly is surrounded by unstable gravitational waves.

    The ship begins shaking violently as its internal systems struggle to compensate.

    Marcus discovers that the auxiliary power supply is unstable. The hyperdrive's first activation requirement is now accessible.

    The crew must decide whether to stabilize the power system or prioritize survival.

    Choose one action:""")
    print("")
    print("A	Pilot	Fire at nearby alien scouts attempting to enter the anomaly.")
    print("B	Engineer	Stabilize auxiliary power and redirect energy to life support.")
    print("C	Medic	Reinforce the ship's structural frame against gravitational stress.")
    print("D	Navigator	Guide the ship through a narrow gravitational corridor.")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 10
    pointsD = 10
    AddOxygen = 20
    pointsO = 15
    damageO = 20
    AddHealth = 15
    pointsH = 15
    damageH = 20
    damageN = 5
    pointsN = 15

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} fires at nearby alien scouts attempting to enter the anomaly.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} stabilizes auxiliary power and redirect energy to life support.")
            print(f"HYPERDRIVE IS {escapeShip.hyperdriveSi}% FULL")
            

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} reinforces the ship's structural frame against gravitational stress")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} guides the ship through a narrow gravitational corridor.")


def scenario_5():
    print("Scenario 5 — The Hive Carrier")
    print("")
    print("""The Eclipse emerges from the anomaly.

    Unfortunately, the navigator detects something enormous directly ahead.

    A hive carrier.

    The massive alien vessel appears to coordinate the entire ambush. Its biological surface is covered in defensive structures, and its weapons are beginning to charge.

    The pilot identifies a weak point near the carrier's central energy core.

    However, the carrier launches a wave of interceptors.

    Choose one action:""")
    print("")
    print("A	Pilot	Target the carrier's exposed energy core.")
    print("B	Engineer	Maximize oxygen production while conserving power.")
    print("C	Medic	Repair the defensive shield generator.")
    print("D	Navigator	Evade the interceptor formation by flying behind the carrier")
    print("")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 10
    damageO = 25
    AddHealth = 15
    pointsH = 15
    damageH = 25
    damageN = 10
    pointsN = 10

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} targets the carrier's exposed energy core.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} maximizes oxygen production while conserving power.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} repairs the defensive shield generator.")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} evades the interceptor formation by flying behind the carrier.")


def scenario_6():
    print("Scenario 6 — The Boarding Organisms")
    print("")
    print("""A sudden impact shakes the Eclipse.

    Something has attached itself to the underside of the ship.

    Before anyone can react, emergency sensors detect biological movement inside the ventilation system.

    Small organisms have entered through a damaged external air intake.

    The ship's oxygen level begins falling rapidly.

    Marcus identifies the problem: the organisms are consuming oxygen and interfering with the circulation system.

    Elena prepares emergency equipment while the pilot arms the internal defense turrets.

    Choose one action:""")
    print("")
    print("A	Pilot	Activate internal defense turrets to eliminate the organisms.")
    print("B	Engineer	Purge contaminated ventilation channels and restore oxygen.")
    print("C	Medic	Seal the infected compartment and repair internal damage.")
    print("D	Navigator	Rotate the ship aggressively to dislodge external organisms")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 15
    damageO = 25
    AddHealth = 15
    pointsH = 15
    damageH = 25
    damageN = 10
    pointsN = 5

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} ativates internal defense turrets to eliminate the organisms.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} purges contaminated ventilation channels and restore oxygen.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} seals the infected compartment and repair internal damage.")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} rotates the ship aggressively to dislodge external organisms")


def scenario_7():
    print("Scenario 7 — The Enemy Adaptation")
    print("")
    print("""The pilot fires another energy blast at an approaching enemy fighter.

    This time, the alien vessel absorbs the attack.

    The Xytherians have adapted.

    Their ships begin developing energy-resistant outer plating, making conventional attacks less effective.

    The navigator detects a new formation approaching from behind.

    Meanwhile, the Eclipse reports a damaged power distribution network.

    The crew must find a new way to survive.

    Choose one action:""")
    print("")
    print("A	Pilot	Target the enemy fighter's exposed propulsion system instead of its armor.")
    print("B	Engineer	Redirect power and restore oxygen through the backup system.")
    print("C	Medic	Repair the damaged power distribution compartment.")
    print("D	Navigator	Lead the enemy fighters into gravitational turbulence.")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 15
    damageO = 25
    AddHealth = 15
    pointsH = 15
    damageH = 25
    damageN = 15
    pointsN = 10

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} targets the enemy fighter's exposed propulsion system instead of its armor.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} redirects power and restore oxygen through the backup system.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} repairs the damaged power distribution compartment.")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} leads the enemy fighters into gravitational turbulence.")


def scenario_8():
    print("Scenario 8 — The Hyperdrive Coordinates")
    print("")#Hyperdrive Stage 2 available Medic's decision C repairs the hyperdrive connections.
    print("""The navigator finally discovers the coordinates needed to reach the escape point.

    However, the hyperdrive remains offline.

    The computer identifies damaged connections between the hyperdrive control unit and the main power distribution network.

    Elena believes she can repair these connections, but doing so will leave the ship exposed to incoming fire.

    The hive fleet has detected your location.

    Choose one action:""")
    print("")
    print("A	Pilot	Destroy the enemy formation's command fighter.")
    print("B	Engineer	Restore oxygen and redirect power to the hyperdrive auxiliary system.")
    print("C	Medic	Repair the hyperdrive connections and damaged control compartment.")
    print("D	Navigator	Calculate a route through a debris field to conceal the ship.")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 15
    damageO = 25
    AddHealth = 15
    pointsH = 15
    damageH = 25
    damageN = 15
    pointsN = 10

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} destroys the enemy formation's command fighter.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} restores oxygen and redirect power to the hyperdrive auxiliary system.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} repairs the hyperdrive connections and damaged control compartment.")
            print(f"HYPERDRIVE IS {escapeShip.hyperdriceSii}% FULL")

    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} calculates a route through a debris field to conceal the ship.")


def scenario_9():
    print("Scenario 9 — The Final Interception")
    print("")#Hyperdrive Stage 3 available Navigator's decision D completes the escape route alignment.
    print("""The Eclipse reaches the outer edge of the gravitational anomaly.

    The hyperdrive computer reports that activation is almost possible.

    But the hive carrier has caught up.

    A massive alien vessel emerges from behind the anomaly and launches its remaining fighters.

    The ship's warning systems activate simultaneously.

    The pilot reports that the energy cannons are overheating.

    The engineer confirms that oxygen reserves are falling.

    The navigator identifies one final escape corridor.

    The final navigation calculations must be completed before the ship can jump.

    Choose one action:""")
    print("")
    print("A	Pilot	Launch a full-power attack against the carrier's exposed command structure.")
    print("B	Engineer	Maximize oxygen reserves and stabilize life support.")
    print("C	Medic	Conduct emergency structural repairs before activation.")
    print("D	Navigator	Execute the final evasive trajectory and align the hyperdrive exit coordinates.")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 15
    pointsD = 15
    AddOxygen = 20
    pointsO = 15
    damageO = 30
    AddHealth = 15
    pointsH = 15
    damageH = 30
    damageN = 10
    pointsN = 15

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} fires every remaining energy cannon at the carrier to disrupt its targeting system.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} overloads the oxygen processor to stabilize life support.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} completes final emergency repairs to the hull.")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} executes the final evasive maneuver and maintain the escape trajectory.")
        print(f"HYPERDRIVE IS {escapeShip.hyperdriveSiii}% FULL")



def scenario_10():
    print("Scenario 10 — Escape the Hive")
    print("")
    print("""The Eclipse reaches the center of the gravitational anomaly.

    The hyperdrive computer begins its final diagnostic sequence.
    WARNING: HIVE LOCK-ON DETECTED
    The Xytherian carrier has locked onto the Eclipse.

    Its central weapon begins charging.

    The computer displays the final activation requirements:
    - Auxiliary power stabilized.
    - Hyperdrive connections repaired.
    - Navigation coordinates confirmed.
    - Ship health above zero.
    - Oxygen above zero.
    The crew prepares for the final encounter.""")
    print("")
    print("A	Pilot	Fire every remaining energy cannon at the carrier to disrupt its targeting system.")
    print("B	Engineer	Overload the oxygen processor to stabilize life support.")
    print("C	Medic	Complete final emergency repairs to the hull.")
    print("D	Navigator	Execute the final evasive maneuver and maintain the escape trajectory.")
    print("")
    print("")
    print("")

    #collects the user selction
    choice = user_choice()

    #consequences
    Pilotdamage = 10
    pointsD = 10
    AddOxygen = 20
    pointsO = 10
    damageO = 20
    AddHealth = 15
    pointsH = 10
    damageH = 20
    damageN = 5
    pointsN = 5

    if choice == "A":
        escapeShip.ShipDamage(Pilotdamage, pointsD)
        print(f"{pilot.name} fires every remaining energy cannon at the carrier to disrupt its targeting system.")
    elif choice =="B":

        if escapeShip.oxygen == 100:
            print(f"OXYGEN LEVEL is currently full")
        else:
            escapeShip.ShipOxygen(AddOxygen, damageO, pointsO)
            print(f"{engineer.name} overloads the oxygen processor to stabilize life support.")

    elif choice == "C":
        if escapeShip.health == 100:
            print(f"Health full")
        else:
            escapeShip.ShipHealth(AddHealth, damageH, pointsH)
            print(f"{medic.name} completes final emergency repairs to the hull")
    elif choice == "D":
        escapeShip.ShipNAV(damageN, pointsN)
        print(f"{navigator.name} executes the final evasive maneuver and maintain the escape trajectory.")

