from Data.BuffData import BuffData

class Buff:
    @staticmethod
    def InstantHeal(Target, BuffData):
        amount = BuffData.effect.get("HealAmount", 0)
        Target.hp += amount
        Target.hp = min(Target.hp, Target.max_hp)
        print(f"{Target.name} recovered {amount} HP!")

    @staticmethod
    def LooseGold(Target, BuffData):
        amount = BuffData.effect.get("GoldLoss", 0)
        Target.gold -= amount
        Target.stolenGold += amount
        print(f"{Target.name} lost {amount} gold!")
        
    buffType = {
        "Heal" : InstantHeal,
        "LooseGold" : LooseGold
    }
    @staticmethod
    def AddBuff(Target, buffName):
        buffInstance = BuffData(buffName)#ในอนาคตสามารถขยายให้ความแรงบัฟเป็นไปตามค่าต่างๆได้
        if buffInstance.session == "Instant":
            if buffInstance.type in Buff.buffType:
                Buff.buffType[buffInstance.type](Target, buffInstance)
        else:
            Target.buff[buffName] = buffInstance

    @staticmethod
    def decreaseBuffDuration(Target):
        expired_buffs = []

        for name, buff_obj in Target.buff.items():
            print(buff_obj.duration)
            buff_obj.duration -= 1
            if buff_obj.duration <= 0:
                expired_buffs.append(name)

        for buffName in expired_buffs:
            del Target.buff[buffName]
            print(f"{buffName} has expired!")