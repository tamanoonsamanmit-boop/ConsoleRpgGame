from Data.DataManager import DataManager

class BuffData:
    def __init__(self, buff):
        currentBuff = DataManager.loadedData["Buff"][buff]
        self.name = currentBuff["BuffName"]
        self.duration = currentBuff["Duration"]
        self.session = currentBuff["Session"]
        self.effect = currentBuff["Effect"]
        self.description = currentBuff["Description"]
        self.type = currentBuff["BuffType"]