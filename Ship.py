from CrewMember import *



class EscapeShip:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.oxygen = 100
        self.points = 0
        #hysperdrives preogression
        self.hyperdriveSi = False
        self.hyperdriveSii = False
        self.hyperdriveSiii = False
    
    def ShipDamage(self, Pilotdamage, pointsD):
        #self.damage = damage
        self.Pilotdamage = Pilotdamage
        self.points += pointsD
        return f"{pilot.name} dealth {Pilotdamage} damage"
    
    
    def ShipOxygen(self, add_oxygen, damageO, pointsO):
        self.AddOxygen = add_oxygen
        self.damageO = damageO
        self.oxygen = max(0, min(100, self.oxygen + add_oxygen))
        self.health = max(0, min(100, self.health - damageO))
        self.points += pointsO
        
        return f"{Engineer.name} made repairs and added {add_oxygen} more oxygen to the ship"
    
    def ShipHealth(self, add_health, damageH, pointsH):
        self.AddHealth = add_health
        self.damageH = damageH
        self.health = max(0, min(100, self.health + add_health - damageH))
        self.points += pointsH
        return f"{Medic.name} added {add_health} health to {escapeShip.name}"
    
    def ShipNAV(self, damageN, pointsN):
        self.damageN = damageN
        self.health = max(0,min(100, self.health - self.damageN))
        self.points += pointsN
        return f"{Navigator.name} evades the hive advances but the ship is hit with {damageN} damage"


escapeShip = EscapeShip("The Esclipse") 