from System.AddItem import AddItem
from System.Combat import Combat

class ExploreAftermath:
    @staticmethod
    def ExploreAftermath(exploreResult, playerData):
        status = exploreResult["status"]
        if status == "foundEnemy":
            Combat.startCombat(playerData, exploreResult["enemy"])
        elif status == "foundItem":
            AddItem.AddItem(playerData.inv, exploreResult["itemName"], exploreResult["amount"])