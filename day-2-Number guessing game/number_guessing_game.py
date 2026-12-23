import random
number_to_guess = random.randint(1, 100)
while True:
    
    guess_input = input("Guess a number between 1 and 100: ")
    try:
        guess = int(guess_input)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        continue
    if guess == number_to_guess:
        print("Congratulations! You've guessed the correct number!")
        break
    elif guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
