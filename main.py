from scenarios import *
import tkinter as tk

#stats for the sim
#health = 100
#oxygen = 100
hyperdrive = 0
missionPoints = 0

def display_statistics(health, oxygen, hyperdrive, missionPoints):
    print(f"Ship Health: {health}/100")
    if escapeShip.health < 20:
        print(f"WARNING: SHIP HEALTH CRITICAL")
    elif escapeShip.health < 50:
        print("CAUTION: SHIP'S HEALTH AT 50%. PROCEED CAREFULLY")
    elif escapeShip.health > 80:
        print(f"SHIP'S HEALTH IS OPTIMAL")
    print(f"OXYGEN: {oxygen}/100")
    if escapeShip.oxygen < 30:
        print(f"OXYGEN LEVEL CRITICALLY LOW. CONSERVE YOUR ENERGY")
    elif escapeShip.oxygen < 50:
        print(f"HALF OXYGEN LEFT IN RESERVES")
    elif escapeShip.oxygen  > 75:
        print(f"OXYGEN LEVEL OPTIMAL")
    print(f"HYPERDRIVE: {hyperdrive}%")
    if hyperdrive > 25:
        print(f"HYPERDRIVE QUARTER FULL")
    elif hyperdrive > 50:
        print(f"HYPERDRIVE HALF FULL")
    elif hyperdrive > 75:
        print(f"HYPERDRIVE A QUARTER FROM FULL")
    elif hyperdrive == 100:
        print(f"HYPERDRIVE FULL")
    print(f"Mission Points: {missionPoints}")

if __name__ == "__main__":
    scenario_1()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_2()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_3()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_4()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_5()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_6()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_7()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_8()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_9()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )
    scenario_10()
    display_statistics(
        escapeShip.health,
        escapeShip.oxygen,
        hyperdrive,
        escapeShip.points
    )


###################################### CREATING THE GUI ######################################
#main window for the GUI
root = tk.Tk()

#Title
root.title("Escape the Hive Ambush")
#Creates label for the stats
status = tk.Label(root, font =("arial", 12, "bold"))
#places the label in the GUI window
status.pack(pady = 10)
#create a text box to display the crew members
listbox = tk.Listbox(root, width = 80, height = 20, font = ("Courier", 10), exportselection=False)
listbox.pack(pady=10)
log = tk.Text(root, width = 60, height = 10, bg = "black", fg = "lime")
#puts log into the GUI
log.pack(pady=10)

#Updates status
def refresh(message):
    #chosen crew member
    pick = listbox.curselection()
    #clear the list and updates them
    listbox.delete(0, tk.end)