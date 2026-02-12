import os
from menu import Menu
def run_bash_cmd(choice):
    commands = {
        "1":"ls -l",
        "2": "pwd",
        "3": "whoami"
    }
    cmd = commands.get(choice)
    if cmd:
        print(f"Executing: {cmd}")
        os.system(cmd)

def main():
    my_menu = Menu()  #5a
    #5b
    my_menu.addOption("List files (ls-l)")
    my_menu.addOption("Show current directory (pwd)")
    my_menu.addOption("Show current user (whoami)")
    my_menu.addOption("Quit")

    #13
    while True:
        my_menu.display()
        choice = my_menu.getUserInput()
        if choice == '4' or choice == 'q':
            print ("GoodBye!")
            break
        run_bash_cmd(choice)
if __name__ == "__main__":
    main()