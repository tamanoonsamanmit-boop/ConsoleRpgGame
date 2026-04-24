from Data.DataManager import DataManager
from System.AddItem import AddItem

class Shop:
    @staticmethod
    def openShop(playerData :object) -> None:
        print(f"Welcome To Shop {playerData.name}!")
        shopCurrentFloor = "ShopItemList" + str(playerData.current_floor)
        shopData = DataManager.loadedData["Shop"]
        if shopCurrentFloor in shopData:
            while True:
                itemInShop = shopData[shopCurrentFloor]
                exitChoice = len(itemInShop) + 1
                for i, item in enumerate(itemInShop):
                    currentItemPrice = shopData["ItemPrice"][item]
                    print(f"[{i + 1}] {item} : {currentItemPrice}$")
                    
                print(f"[{exitChoice}] Exit Shop")
                choice = input(">")

                if not choice.isdigit():
                    print("!!! Please enter a valid number !!!")
                    continue
                
                idx = int(choice)

                if idx == exitChoice:
                    print("Thanks for visiting! Come again.")
                    break   
                        
                if 1 <= idx <= len(itemInShop):
                    selectedItem = itemInShop[idx - 1]
                    itemPrice = shopData["ItemPrice"][selectedItem]
                    item_info = DataManager.loadedData["Item"][selectedItem]

                    print(f"{item_info["Name"]} : {itemPrice}")
                    print(f"Description : {item_info["Description"]}\n")
                    print(f"Now you have : {playerData.gold}$")
                    while True:
                        print("Do you want to purchase [Y] / [N]")
                        choice = input(">")
                        if choice.lower() == "y":
                            if playerData.gold >= itemPrice:
                                AddItem.AddItem(playerData.inv, item_info["Name"], 1)#สามารถขยายให้เพิ่มตามอัตราส่วนซื้อขายได้ หรือใส่ระบบให้ซื้อได้จำนวนเยอะๆได้พร้อมกัน
                                playerData.gold -= itemPrice
                                print(f"You bought {item_info["Name"]} for ${itemPrice}!")
                            else:
                                print(f"You not have enough gold!")
                        else:
                            break
                        
                else:
                    print(f"!!! Invalid choice! Please select 1 to {exitChoice} !!!")

        else:
            print("This floor not have any shop do you want to teleport to others floor?")
            print("Do you want to teleport [Y] / [N]")
            choice = input(">")
            if choice.lower() == "y":
                playerData.current_floor = 1