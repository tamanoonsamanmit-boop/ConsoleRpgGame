class SkillInstance:
        def __init__(self, data):
            self.name = data["Name"]
            self.damage = data["Damage"]
            self.base_cooldown = data["Cooldown"]
            self.current_cooldown = 0
            self.mana_cost = data["ManaCost"]
            self.target = data["Target"]
            self.type = data["Type"]
            self.effect = data["Effect"]

        def use(self):
            self.current_cooldown = self.base_cooldown