from Data.DataManager import DataManager
from Data.Skill import SkillInstance

class Player:
    def __init__(self, Name):
        self.max_hp = 25
        self.hp = self.max_hp
        self.name = Name
        self.attack = 10
        self.magic_power = 1
        self.max_mana = 20
        self.mana = self.max_mana
        self.defense = 11
        self.crit_chance = 5
        self.crit_damage = 150
        self.speed = 6
        self.level = 1
        self.exp = 100
        self.req = 0
        self.skill = [
            SkillInstance(DataManager.loadedData["SkillData"]["Slash"]),
            ]
        self.inv = {}
        self.equiping = None
        self.gold = 100
        self.stolenGold = 0
        self.buff = {}
        self.current_floor = 1
        self.maximumUnlockedFloor = 1