from System.Print import Print
from System.Inventory import Inventory
from System.LevelCalculator import LevelCal

class Camp:
    @staticmethod
    def Camp(player :object) -> None:
        player.hp += player.max_hp / 2
        player.hp = min(player.hp, player.max_hp)
        player.mana = player.max_mana
        player.req = LevelCal.getLevelReq(player.level)
        print(f"{player.name} take a break! and get recovery \n now have {player.hp} / {player.max_hp} and fully recovery mana")
        
        campChoice = ["Open Inventory", "Craft Item", "Check Your Self Stats"]
        choice = Print.ListChoice(campChoice)
        if choice == campChoice[0]:
            Inventory.openInventory(player)
        elif choice == campChoice[1]:
            Inventory.craftItem(player)
        elif choice == campChoice[2]:
            print(f"Lvl : {player.level} [{player.exp} / {player.req}]\nAttack : {player.attack}\nDefense : {player.defense}")