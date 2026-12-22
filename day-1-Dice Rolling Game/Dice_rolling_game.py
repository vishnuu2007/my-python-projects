import random
while True:
    answer = input("Do you want to roll the dice? (y/n): ").lower()

    if answer == 'y':
        roll_1 = random.randint(1,6)
        roll_2 = random.randint(1,6)
        print(f'({roll_1}, {roll_2})')

    elif answer == 'n':
        print("Thanks for playing!")
        break

    else:
        print("Invalid input.")
        continue