class AddItem:
    @staticmethod
    def AddItem(playerInv, itemName, amount):
        if itemName in playerInv:
            playerInv[itemName]["amount"] += amount
        else:
            playerInv[itemName] = {"amount" : amount}

        print(playerInv)