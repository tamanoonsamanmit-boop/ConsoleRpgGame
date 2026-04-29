from Data.DataManager import DataManager
from Data.Skill import SkillInstance

from System.RNGSystem import RNG

import math

class Enemy:
    def __init__(self, enemyData, currentFloor):
        self.name = enemyData["name"]
        self.type = enemyData["type"]
        self.max_hp = enemyData["hp"]
        self.hp = enemyData["hp"]
        self.defense = enemyData["defense"]
        self.attack = enemyData["attack"]
        self.crit_chance = 0
        self.speed = enemyData["speed"]
        self.skill = [
            SkillInstance(DataManager.loadedData["SkillData"][enemyData["skill"][0]]),
            SkillInstance(DataManager.loadedData["SkillData"][enemyData["skill"][1]])
            ]
        self.magic_power = enemyData["magic_power"]
        self.mana = enemyData["mana"]
        self.max_mana = enemyData["mana"]
        enemyLevel = DataManager.loadedData["EnemyLevel"][str(currentFloor)]
        self.level = RNG.RandomNumInRange(enemyLevel[0], enemyLevel[1])
        self.buff = {}
        self.enemyPowerScaling()

    def enemyPowerScaling(self) -> None:
        level_factor = self.level - 1
        
        # HP: 12% growth
        self.max_hp = math.floor(self.max_hp * (1.12 ** level_factor))
        self.hp = self.max_hp
        
        # Defense: +2 per level
        self.defense = self.defense + (level_factor * 2)
        
        # Attack: 8% growth
        self.attack = math.floor(self.attack * (1.08 ** level_factor))
        
        # Magic Power & Mana: 8% growth
        self.magic_power = math.floor(self.magic_power * (1.08 ** level_factor))
        self.max_mana = math.floor(self.max_mana * (1.08 ** level_factor))
        self.mana = self.max_mana
        
        # Speed: +1 every 5 levels
        self.speed = self.speed + (self.level // 5)