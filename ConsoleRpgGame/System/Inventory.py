from System.Buff import Buff
from Data.DataManager import DataManager
from System.Print import Print
from System.AddItem import AddItem

class Inventory:
    @staticmethod
    def sumSameItemTag(itemContainer, tag: str) -> list:
        sameItemTag = []
        for item, data in itemContainer.items():
            if data["tag"] == tag:
                sameItemTag.append(item)
        return sameItemTag
    
    @staticmethod
    def selectItemCategory(itemContainer):
        itemCategory = DataManager.loadedData["Item"]["itemCategory"]
        print("")#for better visual

        selectedCategory = Print.ListChoice(itemCategory)
        if selectedCategory == False: return False
        itemList = Inventory.sumSameItemTag(itemContainer, selectedCategory)
        return itemList
    
    @staticmethod
    def useItemWhileCombat(playerData: object) -> None:
        consumableItem = Inventory.sumSameItemTag(playerData.inv, "Consumable")

        while True:
            selectedItem = Print.ListChoice[consumableItem]
            if selectedItem == False: return False
            print(f"{selectedItem["itemName"]} | {selectedItem["amount"]}\nDescription : {selectedItem["description"]}")
            choice = Print.yesOrNo("Are you sure to use this item?")
            if choice:
                selectedItem["amount"] -= 1
                Buff.AddBuff(playerData, selectedItem["effect"][0])
                break
            else:
                continue


    @staticmethod
    def openInventory(playerData: object) -> None:
        while True:
            itemList = Inventory.selectItemCategory(playerData.inv)
            if itemList == False: break

            itemChoice = Print.ListChoice(itemList)
            if itemChoice == False: continue

            currentItem = playerData.inv[itemChoice]
            for data, info in currentItem.items():
                print(f"[{data}] : {info}")

            if currentItem["interactable"][0] == True:
                choice = Print.yesOrNo("Do you want to use this item?")
                if choice:
                    if currentItem["interactable"][1] == "Equipable":#ขยายตรงนี้ได้ อันนีแค่สำหรับ Demo
                        if playerData.equiping == None:
                            playerData.equiping = currentItem["itemName"]
                            playerData.attack += currentItem["effect"][1]
                        else:
                            playerData.attack -= playerData.inv[playerData.equiping]["effect"][1]
                            playerData.equiping = currentItem["itemName"]
                            playerData.attack += currentItem["effect"][1]

        
    @staticmethod
    def craftItem(playerData: object) -> None:
        craftingData = DataManager.loadedData["CraftingRecipe"]
        while True:
            itemList = Inventory.selectItemCategory(craftingData)
            if itemList == False: break

            itemChoice = Print.ListChoice(itemList)
            if itemChoice == False: continue

            for data, info in craftingData[itemChoice].items():
                if data == "Recipe":
                    print("Recipe :")
                    material = []
                    quantityNeed = []

                    for itemName, amountReq in info.items():
                        ownedItem = 0
                        if itemName in playerData.inv:
                            ownedItem = playerData.inv[itemName]["amount"]
                        print(f"{itemName} : {ownedItem} / {amountReq}")
                        material.append(itemName)
                        quantityNeed.append(amountReq)

                    craftable = AddItem.checkEnoughItem(playerData.inv, material, quantityNeed)
                    if craftable == True:
                        choice = Print.yesOrNo("Do you want to craft this item?")
                        if choice:
                            AddItem.AddItem(playerData.inv, itemChoice, craftingData[itemChoice]["quantity"])
                            print(f"Crafted {itemChoice} successfully!")
                        else:
                            continue
                else:
                    print(f"{data} : {info}")