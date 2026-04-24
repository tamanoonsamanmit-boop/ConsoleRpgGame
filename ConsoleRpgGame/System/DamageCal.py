class DamageCalculation:
    @staticmethod
    def buffCal(Target, BuffEffect):
        amountFromBuff = 0
        for _, BuffInstance in Target.buff.items():
            if BuffEffect in BuffInstance.effect:
                amountFromBuff += BuffInstance.effect.get(BuffEffect, 0)
        return amountFromBuff

    @staticmethod
    def defCal(Attacker, Target):
        defReduction = DamageCalculation.buffCal(Target, "DefenseDecrease")
        numerator = Attacker.level + 20

        denominator = (Target.level + 20) * (1 - defReduction) + (Attacker.level + 20)
        defMultiplier = numerator / denominator
        return defMultiplier
    
    @staticmethod
    def damageReductionCal(Target):
        damageReduction = 1
        dmrFromBuff = DamageCalculation.buffCal(Target, "DamageReduction")
        multiplier = max(0, 1 - dmrFromBuff)
        
        return multiplier

    @staticmethod
    def DamageCal(User, Target, baseDMG, isCrit):
        defMultiplier = DamageCalculation.defCal(User, Target)
        damageMultiplierFromBuff = DamageCalculation.buffCal(User, "DamageIncrease")
        damageMultiplier = 1 + damageMultiplierFromBuff

        if isCrit:
            critMultiplier = (User.crit_damage / 100)
        else:
            critMultiplier = 1
        finalDamage = baseDMG * critMultiplier * damageMultiplier * defMultiplier

        damageReduction = DamageCalculation.damageReductionCal(Target)

        dealtDamage = finalDamage * damageReduction
        
        actualDamage = round(dealtDamage)
        Target.hp -= actualDamage

        print(f"-> {Target.name} took {actualDamage} damage! (Remaining HP: {Target.hp})")  