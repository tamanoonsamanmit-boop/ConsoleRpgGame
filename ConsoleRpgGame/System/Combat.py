class Combat:
    @staticmethod
    def startCombat(playerData, enemy):
        print(f"DEBUG: enemy data is -> {enemy}")
        print(f"{playerData.name} has found {enemy['name']}")
        print("Battle Start!")