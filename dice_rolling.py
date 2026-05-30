import random
import time
# ASCII art for dice faces
dice_faces = {
    1: (
        "┌───────┐\n"
        "│       │\n"
        "│   ●   │\n"
        "│       │\n"
        "└───────┘"
    ),

    2: (
        "┌───────┐\n"
        "│ ●     │\n"
        "│       │\n"
        "│     ● │\n"
        "└───────┘"
    ),

    3: (
        "┌───────┐\n"
        "│ ●     │\n"
        "│   ●   │\n"
        "│     ● │\n"
        "└───────┘"
    ),

    4: (
        "┌───────┐\n"
        "│ ●   ● │\n"
        "│       │\n"
        "│ ●   ● │\n"
        "└───────┘"
    ),

    5: (
        "┌───────┐\n"
        "│ ●   ● │\n"
        "│   ●   │\n"
        "│ ●   ● │\n"
        "└───────┘"
    ),

    6: (
        "┌───────┐\n"
        "│ ●   ● │\n"
        "│ ●   ● │\n"
        "│ ●   ● │\n"
        "└───────┘"
    )
}

print("🎲 DICE ROLLING SIMULATOR 🎲")

while True:
    print("Rolling the dice....")
    time.sleep(1)
    roll = random.randint(1, 6)

    print(f"\nYou rolled: {roll}")
    print(dice_faces[roll])

    choice = input("\nRoll again? (yes/no): ").lower()

    if choice != "yes":
        print("Thanks for playing! 🎉")
        break