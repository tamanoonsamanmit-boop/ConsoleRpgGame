import math

class LevelCal:
    @staticmethod
    def getLevelReq(playerLvl):
        levelUpReq = math.floor(((playerLvl*(playerLvl - 1))/15) * 100) + 100
        return levelUpReq
    @staticmethod
    def levelUpCal(player: object) -> None:

        while True:
            levelUpReq = LevelCal.getLevelReq(player.level)
            if player.exp >= levelUpReq:
                player.level += 1
                print(f"✨ LEVEL UP! You are now Level {player.level} ✨")
                player.exp -= levelUpReq
                player.max_hp += 5
                player.hp += player.max_hp
                player.attack += 2
                player.defense += 2
                player.speed += 1
            else:
                break