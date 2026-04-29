import json
from pathlib import Path
from System.Print import Print
from Data.DataManager import DataManager

class Save:
    @staticmethod
    def SaveGame(playerData: object, autoSave: bool) -> None:
        playerSkill = []#สามารถขยายให้เป็น Dynamics ได้ภายหลัง
        for skill in playerData.skill:
            playerSkill.append(skill.name)
        currentPlayerData = {
            "max_hp" : playerData.max_hp,
            "name" : playerData.name,
            "attack" : playerData.attack,
            "magic_power" : playerData.magic_power,
            "max_mana" : playerData.max_mana,
            "defense" : playerData.defense,
            "crit_chance" : playerData.crit_chance,
            "crit_damage" : playerData.crit_damage,
            "speed" : playerData.speed,
            "level" : playerData.level,
            "exp" : playerData.exp,
            "req" : playerData.req,
            "skill" : playerSkill,
            "inv" : playerData.inv,
            "equiping" : playerData.equiping,
            "gold" : playerData.gold,
            "current_floor" : playerData.current_floor,
            "maximumUnlockedFloor" : playerData.maximumUnlockedFloor
        }
        loadedData = DataManager.loadedData["Saves"]

        if autoSave == False:
            print("Type a saves name for load later! (Type the exist name to overwrite)")

            if loadedData == {}:
                saveName = input(">")
            else:
                savesName = []
                for name in loadedData:
                    savesName.append(name)

                saveName = Print.ListChoice(savesName)
                if saveName == False:
                    saveName = input(">")
        else:
            saveName = "AutoSave"
            
        loadedData[saveName] = currentPlayerData

        savesFile = Path(__file__).resolve().parent.parent / "JsonData" / "Saves.json"
        with open(savesFile, "w", encoding="utf-8") as file:
            try:
                json.dump(loadedData, file, indent=4)
                print("SuccessFully Saved!")
            except Exception as e:
                print(f"Error : {e}")