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
                "effect" : itemData["Effect"]
                }

        print(playerInv)