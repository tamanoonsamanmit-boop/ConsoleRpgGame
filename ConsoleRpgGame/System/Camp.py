class Camp:
    @staticmethod
    def Camp(player :object) -> None:
        player.hp += player.max_hp / 2
        print(f"{player.name} take a break! and get recovery \n now have {player.hp} / {player.max_hp}")