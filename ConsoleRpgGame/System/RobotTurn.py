from System.RNGSystem import RNG

class Robot:
    @staticmethod
    def RobotChoice(min, max):
        choice = RNG.RandomNumInRange(min, max)
        return choice