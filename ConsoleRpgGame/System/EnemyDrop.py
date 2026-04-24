from Data.DataManager import DataManager

from System.RNGSystem import RNG
from System.AddItem import AddItem
from System.LevelCalculator import LevelCal

class EnemyDrop:
    @staticmethod
    def EnemyDropCal(enemy_list):
        dropList = []

        for enemy in enemy_list:
            RNGLoot = RNG.RNGCalculation(DataManager.loadedData["EnemyDropTable"][enemy.name]["ChangeDrops"])
            AlwaysDrop = DataManager.loadedData["EnemyDropTable"][enemy.name]["AlwaysDrop"]

            dropList.append(RNGLoot)
            for item in AlwaysDrop:
                dropList.append(item)

        return dropList
    @staticmethod
    def GiveDrop(playerData, DropResult):
        for loot in DropResult:
            checkItem = loot.split(" ")
            itemName = checkItem[1]
            amount = int(checkItem[0])
            if itemName == "None":
                continue
            elif itemName == "Gold":
                playerData.gold += amount
                playerData.gold += playerData.stolenGold
                playerData.stolenGold = 0
            elif itemName == "EXP":
                playerData.exp += amount
                LevelCal.levelUpCal(playerData)
            else:
                AddItem.AddItem(playerData.inv, itemName, amount)