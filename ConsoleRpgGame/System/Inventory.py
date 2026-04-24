from System.Buff import Buff

class Inventory:
    @staticmethod
    def sumSameItemTag(playerInv: object, tag: str) -> list:
        sameItemTag = []
        for item in playerInv:
            if item["tag"] == tag:
                sameItemTag.append(item["name"])
        return sameItemTag
    @staticmethod
    def useItemWhileCombat(playerData: object) -> None:
        consumableItem = Inventory.sumSameItemTag(playerData.inv, "Consumable")
        for idx, usableItem in enumerate(consumableItem):
            print(f"[{idx + 1}] {usableItem}")
        while True:
            print("Select available item")
            choice = input(">")
            if choice.isdigit() and 1 <= int(choice) <= len(consumableItem):
                selectedItem = playerData.inv[consumableItem[int(choice) - 1]]
                print(f"{selectedItem["itemName"]} | {selectedItem["amount"]}\nDescription : {selectedItem["description"]}")
                print("Are you sure to use this item? [Y] / [N]")
                choice = input(">")
                if choice.lower() == "y":
                    selectedItem["amount"] -= 1
                    Buff.AddBuff(playerData, selectedItem["effect"][0])
                else:
                    continue


    #@staticmethod
    #def Inventory(playerData):
        