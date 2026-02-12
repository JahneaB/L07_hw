import os
class Menu:
    def __init__(self):
        self._options = []
    def addOption(self,option):
        self._options.append(option)
    def display(self):
        print("\n--- Linux Utility Menu ---")
        for index, option in enumerate(self._options, start=1):
            print(f"{index}. {option}")
    def getUserInput(self):
        while True:
            choice = input("\n Enter your choice (1-4 or q to quit):").strip().lower()
            valid_choices = [str(i) for i in range(1, len(self._options) + 1)]
            valid_choices.append('q')

            if choice in valid_choices:
                return choice
            else:
                print(f"invalid entry: '{choice}'. Please enter a number between 1 and {len(self._options)}.")
                self.display()
