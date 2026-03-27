from Data.PlayerData import Player
from Data.DataManager import DataManager

from System.ExploreSystem import Explore
from System.ExploreAftermath import ExploreAftermath
from System.AddItem import AddItem

DataManager.loadStartFile()

playerData = Player("Macus")
def explore():
    exploreResult = Explore.startExplore(playerData)
    ExploreAftermath.ExploreAftermath(exploreResult, playerData)

explore()