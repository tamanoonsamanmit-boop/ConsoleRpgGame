from Data.DataManager import DataManager
from System.RNGSystem import RNG

class Explore:
    @staticmethod
    def found_enemy(currentFloor):
        result = {
            "status" : "foundEnemy",
            "enemy" : [],
                }
        foundEnemyType = DataManager.loadedData["EnemyTypeBase"][RNG.RNGCalculation(DataManager.loadedData["EnemyFoundTable"][str(currentFloor)])]
        foundHowMuch = RNG.RandomNumInRange(1, DataManager.loadedData["TowerFloorFoundableEnemyQuantity"][str(currentFloor)])
        if foundEnemyType["type"] == "Boss":
            result["enemy"].append(foundEnemyType)
        else:
            for i in range(0, foundHowMuch): #แก้ไขในไฟล์json โดยจำนวนที่เจอได้มากสุดในชั้นนั้นๆ + 1
                result["enemy"].append(foundEnemyType)
        return result

    @staticmethod
    def found_item(currentFloor):#สามารถเพิ่ม RNG ให้สุ่มเจอของแรร์ตามชั้นต่างๆได้
        foundItem = RNG.RNGCalculation(DataManager.loadedData["ExploreLootTable"])
        print(f'You have found "{foundItem}"')
        return {
            "status" : "foundItem",
            "itemName" : foundItem,
            "amount" : 1
                }
    
    situation = [found_enemy, found_item]
    @staticmethod
    def startExplore(playerData):
        print(f'{playerData.name} Starting Explore...')
        randomSituation = RNG.RandomNumInRange(0, len(Explore.situation))
        exploreResult = Explore.situation[randomSituation](playerData.current_floor)
        return exploreResult