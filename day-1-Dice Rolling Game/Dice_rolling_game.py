import random
counter = 0
while True:
    answer = input("Do you want to roll the dice? (y/n): ").lower()

    if answer == 'y':
        number_of_dice = int(input("How many number of dice do you want to be rolled: "))
        rolls = []
        for i in range(number_of_dice):
            roll = random.randint(1,6)
            rolls.append(roll)

        print(tuple(rolls))
            
        counter += 1
        

    elif answer == 'n':
        print(f'The dice were rolled {counter} times in this session!')
        print("Thanks for playing!")
        break

    else:
        print("Invalid input.")
        continue
