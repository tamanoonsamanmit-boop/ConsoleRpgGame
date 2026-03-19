enemyTypeTable = {
    "goblin" : {"hp" : 6, "attack" : 11, },
}

class Enemies:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.hp = enemyTypeTable[type]