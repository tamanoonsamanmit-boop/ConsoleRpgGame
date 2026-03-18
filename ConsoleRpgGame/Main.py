from Data.PlayerData import Player
from System.ExploreSystem import Explore

playerData = Player("Macus")
print(playerData.name)
Explore.startExplore(playerData.name)