class Print:
    @staticmethod
    def ListChoice(list: list) -> str:
        for idx, item in enumerate(list):
                print(f"[{idx + 1}] {item}")

        choice = input(">")
        if choice.isdigit() and 1 <= int(choice) <= len(list):
            selectedChoice = list[int(choice) - 1]
            return selectedChoice
        else:
            return False
            
    @staticmethod
    def yesOrNo(confirmText: str) -> bool:
        print(f"{confirmText} [Y] / [N]")
        choice = input(">")
        if choice.lower() == "y":
            return True
        else:
            return False