class Crew:
    def __init__(self,name):
        self.name = name

class Pilot(Crew):
    def __init__(self, name):
        super().__init__(name)

class Engineer(Crew):
    def __init__(self, name):
        super().__init__(name)

class Medic(Crew):
    def __init__(self, name):
        super().__init__(name)

class Navigator(Crew):
    def __init__(self, name):
        super().__init__(name)

pilot = Pilot(" Commander Alex Vance")
engineer = Engineer("Marcus Chen")
medic = Medic("Dr. Elena Reyes")
navigator = Navigator("Lieutenant Noah Okafor")