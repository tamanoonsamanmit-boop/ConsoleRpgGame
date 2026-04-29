from System.DamageCal import DamageCalculation
from System.RNGSystem import RNG
from System.Buff import Buff
from System.Inventory import Inventory

class CombatAction:
    @staticmethod
    def critCheck(Attacker):
        normalHitChance = 100 - Attacker.crit_chance
        critChance = 100 - normalHitChance
        critTable = {
            "NormalHit" : normalHitChance,
            "CriticalHit" : critChance
        }
        critHit = RNG.RNGCalculation(critTable)
        if critHit == "NormalHit":
            return False
        else:
            print("CriticalHit!")
            return True

    @staticmethod
    def Attack(User, Target):
        print(f"{User.name} Attacked To {Target.name}")
        baseNormalAttack = User.attack * 0.65
        isCrit = CombatAction.critCheck(User)
        DamageCalculation.DamageCal(User, Target, baseNormalAttack, isCrit)

    @staticmethod
    def UseItems(User, _):
        print(f"{User.name} Picking Items!")
        Inventory.useItemWhileCombat(User)

    @staticmethod
    def Skill(User, Target, Skill):
        for target in Target:
            if Skill.type == "Buff" or Skill.type == "Debuff":
                Buff.AddBuff(target, Skill.effect)
            print(f"{User.name} Used {Skill.name} To {target.name}")
            magicPower = (User.magic_power * 1.15) / 20
            skillDamage = Skill.damage * (1 + magicPower)
            DamageCalculation.DamageCal(User, target, skillDamage, False)
        

    @staticmethod
    def Run(User, Target):
        targetSpeed = sum(target.speed for target in Target)
        RunSuccessRNG = User.speed / targetSpeed
        RunFailRNG = targetSpeed / User.speed
        RNGTable = {
            "Success" : round(RunSuccessRNG),
            "Fail" : round(RunFailRNG)
        }
        result = RNG.RNGCalculation(RNGTable)
        if result == "Success":
            print(f"{User.name} Ran away")
            return True
        else:
            print(f"{User.name} Not Fast Enough To Run")
            return False

    actionTable = {
        "1" : Attack,
        "2" : UseItems,
        "3" : Skill,
        "4" : Run
    }

    @staticmethod
    def endTurn(Target):
        Buff.decreaseBuffDuration(Target)

    @staticmethod
    def Action(actionNum, User, Target):
        action = CombatAction.actionTable[str(actionNum)]
        result = action(User, Target)
        if str(action) == "Run" and result == True:
            return True