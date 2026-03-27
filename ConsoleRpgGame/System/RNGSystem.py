import random

class RNG:
    @staticmethod
    def RNGCalculation(RNGTable):
        totalWeight = 0
        for _, weight_value in RNGTable.items():
            totalWeight += weight_value

        randomNum = random.randrange(0, totalWeight)
        currentWeight = 0
        for itemName, weight_value in RNGTable.items():
            currentWeight += weight_value
            if randomNum <= currentWeight:
                return itemName
            
    @staticmethod
    def RandomNumInRange(min, max):
        return random.randrange(min, max)