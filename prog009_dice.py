import random
import time

options = ["yes", "no"]

dice_art = {
    1: ("┌———————————┐\n"
        "│           │\n"
        "│           │\n"
        "│     ●     │\n"
        "│           │\n"
        "│           │\n"
        "└———————————┘"),
    2: ("┌———————————┐\n"
        "│           │\n"
        "│       ●   │\n"
        "│           │\n"
        "│   ●       │\n"
        "│           │\n"
        "└———————————┘"),
    3: ("┌———————————┐\n"
        "│        ●  │\n"
        "│           │\n"
        "│     ●     │\n"
        "│           │\n"
        "│  ●        │\n"
        "└———————————┘"),
    4: ("┌———————————┐\n"
        "│  ●     ●  │\n"
        "│           │\n"
        "│           │\n"
        "│           │\n"
        "│  ●     ●  │\n"
        "└———————————┘"),
    5: ("┌———————————┐\n"
        "│  ●     ●  │\n"
        "│           │\n"
        "│     ●     │\n"
        "│           │\n"
        "│  ●     ●  │\n"
        "└———————————┘"),
    6: ("┌———————————┐\n"
        "│  ●     ●  │\n"
        "│           │\n"
        "│  ●     ●  │\n"
        "│           │\n"
        "│  ●     ●  │\n"
        "└———————————┘")
}

while True:
    user_input = input('Wanna roll the dice? (yes or no): ').lower()
    if user_input == "yes":
        res = random.randint(1, 6)
        print(f"You rolled a {res}:")
        print(dice_art[res])
    elif user_input == "no":
        print("Exiting...")
        time.sleep(2)
        break
    elif user_input not in options:
        print("Please choose between yes and no")
