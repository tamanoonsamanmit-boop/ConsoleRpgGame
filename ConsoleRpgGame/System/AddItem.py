from Data.DataManager import DataManager

class AddItem:
    @staticmethod
    def AddItem(playerInv, itemName, amount):
        itemData = DataManager.loadedData["Item"][itemName]
        if itemName in playerInv:
            playerInv[itemName]["amount"] += amount
        else:
            playerInv[itemName] = {
                "itemName" : itemData["Name"],
                "amount" : amount,
                "description" : itemData["Description"],
                "tag" : itemData["Tag"],
                "effect" : itemData["Effect"],
                "interactable" : itemData["interactable"]
                }

    @staticmethod
    def checkEnoughItem(playerInv: object, itemList: list, amount: list) -> bool:
        for idx, item in enumerate(itemList):
            if not item in playerInv: return False
            if playerInv[item]["amount"] < amount[idx]:
                return False
            
        return True
    @staticmethod
    def deleteItem(playerInv: object, itemList: list, amount: list) -> None:
        for idx, item in enumerate(itemList):
            playerInv[item]["amount"] -= amount[idx]
            if playerInv[item]["amount"] <= 0:
                playerInv.pop(item)