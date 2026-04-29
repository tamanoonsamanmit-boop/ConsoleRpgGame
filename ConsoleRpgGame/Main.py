from Data.PlayerData import Player
from Data.DataManager import DataManager
from Data.EnemyData import Enemy
from Data.Save import Save
from Data.Load import loadSaves

from System.ExploreSystem import Explore
from System.AddItem import AddItem
from System.Combat import Combat
from System.EnemyDrop import EnemyDrop
from System.Camp import Camp
from System.Shop import Shop

DataManager.loadStartFile()

playerData = Player("Macus")
def explore():
    exploreResult = Explore.startExplore(playerData)
    
    status = exploreResult["status"]
    if status == "foundEnemy":
        
        unlockAnotherFloor = 0
        enemy_list = []
        for i in exploreResult["enemy"]:
            createdEnemy = Enemy(i, playerData.current_floor)
            if createdEnemy.type == "Boss":
                unlockAnotherFloor += 1
            enemy_list.append(createdEnemy)

        Save.SaveGame(playerData, True)
        expectedLoot = EnemyDrop.EnemyDropCal(enemy_list)
        combatResult = Combat.startCombat(playerData, enemy_list)
        if combatResult == "PlayerWin":
            EnemyDrop.GiveDrop(playerData, expectedLoot)
            if unlockAnotherFloor > 0:
                playerData.maximumUnlockedFloor += unlockAnotherFloor
                print("Congratulations Now You Unlocked Next Tower's Floor!")
        elif combatResult == "EnemyWin":
            loadSaves.loadSaves(playerData, True)

    elif status == "foundItem":
        AddItem.AddItem(playerData.inv, exploreResult["itemName"], exploreResult["amount"])
    

PlayingGame = True
while PlayingGame:
    print(f"Good Morning [Lvl {playerData.level}] {playerData.name}!")
    print(f"What do you need to do today?")
    print(f"[1] : Explore | [2] : Camp \n[3] : Town(Market) | [4] : Choose Tower Floor\n[5] : Save Game | [6] : Load Game")
    while True:
        choice = input(">")
        if choice == "1":
            explore()
            break
        elif choice == "2":
            Camp.Camp(playerData)
            break
        elif choice == "3":
            Shop.openShop(playerData)
            break
        elif choice ==  "4":
            print(f"what floor do you want to go?")
            floor = input(">")
            if floor.isdigit() and int(floor) <= playerData.maximumUnlockedFloor:
                playerData.current_floor = floor
            else:
                print(f"Invalid floor or not unlocked yet!\nNow you can go upto 1 - {playerData.maximumUnlockedFloor}")
            break
        elif choice == "5":
            Save.SaveGame(playerData, False)
            break
        elif choice == "6":
            loadSaves.loadSaves(playerData, False)
            break