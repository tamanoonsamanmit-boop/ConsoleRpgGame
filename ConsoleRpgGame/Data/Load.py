from Data.DataManager import DataManager
from System.Print import Print
from Data.Skill import SkillInstance
class loadSaves:
    def loadSaves(playerData: object, autoSave: bool) -> None:
        if autoSave == False:
            loadedData = DataManager.loadedData["Saves"]
            if loadedData == None: return
            savesName = []
            for name in loadedData:
                savesName.append(name)

            choice = Print.ListChoice(savesName)
            if choice == False: return
            saveData = loadedData[choice]
        else:
            saveData = loadedData["AutoSave"]
        for key, value in saveData.items():
            if key == "skill":
                playerSkill = []
                for skill in value:
                    createdSkill = SkillInstance(DataManager.loadedData["SkillData"][skill])
                    playerSkill.append(createdSkill)
                value = playerSkill
                
            setattr(playerData, key, value)

        playerData.hp = playerData.max_hp
        playerData.mana = playerData.max_mana

        print("Loaded a saved Successfully!")