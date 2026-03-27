from Data.DataManager import DataManager
from System.RNGSystem import RNG

class Explore:
    @staticmethod
    def found_enemy():
        foundEnemy = DataManager.loadedData["EnemyTypeBase"][RNG.RNGCalculation(DataManager.loadedData["EnemyFoundTable"])]
        return {
            "status" : "foundEnemy",
            "enemy" : foundEnemy
                }
    
    @staticmethod
    def found_item():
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
        exploreResult = Explore.situation[randomSituation]()
        return exploreResult