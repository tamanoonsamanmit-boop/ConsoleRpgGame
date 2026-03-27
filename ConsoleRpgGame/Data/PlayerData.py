class Player:
    def __init__(self, Name):
        self.hp = 100
        self.name = Name
        self.attack = 10
        self.mana = 100
        self.max_mana = 100
        self.defense = 5
        self.crit_chance = 5
        self.crit_damage = 150
        self.level = 0
        self.exp = 100
        self.req = 0
        self.skill = {}
        self.inv = {}