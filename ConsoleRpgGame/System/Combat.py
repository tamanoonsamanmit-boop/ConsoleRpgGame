from System.CombatAction import CombatAction
from System.RobotTurn import Robot
import time
class Combat:
    INCOMBAT = True
    @staticmethod
    def endBattle():
        Combat.INCOMBAT = False

    @staticmethod
    def select_target(enemy_list):
        for i, en in enumerate(enemy_list):
            print(f"[{i + 1}] {en.name} (HP: {en.hp}/{en.max_hp})")
        
        try:
            target_idx = int(input("Select Target Index: ")) - 1
            return enemy_list[target_idx]
        except (ValueError, IndexError):
            print("Invalid target! Selecting the first enemy by default.")
            return enemy_list[0]
    
    @staticmethod
    def select_skill(User, enemy_list):
        for i, en in enumerate(User.skill):
            print(f"[{i + 1}] {en.name} Cost : {en.mana_cost}")

        try:
            selected_skill = int(input("Select Skill Index: ")) - 1
            skill = User.skill[selected_skill]
            if skill.target == "SingleTarget":
                target = Combat.select_target(enemy_list)
                return {
                    "Skill" : skill,
                    "Target" : target
                }
            elif skill.target == "Self":
                return {
                    "Skill" : skill,
                    "Target" : User
                }

            else:
                return {
                    "Skill" : skill,
                    "Target" : enemy_list
                }
        except (ValueError, IndexError):
            print("Invalid skill!")
            
    @staticmethod
    def speedOrderCal(playerData, enemy_list):  
        allUnits = [playerData] + enemy_list

        sorted_units = sorted(allUnits, key=lambda unit: unit.speed, reverse=True)
        #print("--- Turn Order ---")
        #for unit in sorted_units:
            #print(f"{unit.name}: Speed {unit.speed}")

        return sorted_units

    @staticmethod
    def playerTurn(playerData, enemy_list):
        print(f"{playerData.name}'s Turn")
        InvalidChoice = True
        while InvalidChoice:
            print(f" Type Number To Action | Example : 3")
            print(f" '1' : Attack, '2' : UseItems,\n '3' : Skill, '4' : Run")
            
            choice = input()
            if choice == "1":
                target = Combat.select_target(enemy_list)
                CombatAction.Action(choice, playerData, target)
                InvalidChoice = False

            elif choice == "3":
                result = Combat.select_skill(playerData, enemy_list)

                target = result["Target"]
                selected_skill = result["Skill"]
                if playerData.mana >= selected_skill.mana_cost:
                    CombatAction.Skill(playerData, target, selected_skill)
                    playerData.mana -= selected_skill.mana_cost
                    print(f"{playerData.name} now remaining {playerData.mana} mana!")
                else:
                    continue
                InvalidChoice = False


            elif str.isdigit(choice) and int(choice) <= 4:
                result = CombatAction.Action(choice, playerData, enemy_list)
                InvalidChoice = False
                if result == True:
                    Combat.endBattle()
        
    @staticmethod
    def enemyTurn(enemy, playerData):
        print(f"[LV{enemy.level}] {enemy.name} Got Turn")
        choice = Robot.RobotChoice(1, 3)
        if choice == 2:
            skillChoice = Robot.RobotChoice(0, 2)
            CombatAction.Skill(enemy, [playerData], enemy.skill[skillChoice])
        else:
            CombatAction.Action(choice, enemy, playerData)

    @staticmethod
    def startCombat(playerData, enemy_list):
        print("Battle Start!")
        Combat.INCOMBAT = True

        time.sleep(1)
        print(f"{playerData.name} vs {len(enemy_list)} {enemy_list[0].name}(s)")

        while Combat.INCOMBAT:
            
            TurnOrderList = Combat.speedOrderCal(playerData, enemy_list)

            for unit in TurnOrderList:
                if len(enemy_list) == 0 or playerData.hp <= 0:
                    Combat.endBattle()
                    if playerData.hp <= 0:
                        return "EnemyWin"
                    else:
                        return "PlayerWin"
                
                if unit is playerData:
                    Combat.playerTurn(unit, enemy_list)
                else:
                    if unit.hp <= 0:
                        enemy_list.remove(unit)
                        continue
                    Combat.enemyTurn(unit, playerData)

                CombatAction.endTurn(unit)
                time.sleep(2)

                

                

                