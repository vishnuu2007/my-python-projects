import random
min_number = int(input("Enter the minimum number for the guessing range: "))
max_number  = int(input("Enter the maximum number for the guessing range: "))
count = 0
limit = int(input("Enter the maximum number of attempts allowed: "))
number_to_guess = random.randint(min_number, max_number)
while True:
    if count >= limit:
        print(f"Sorry, you've used all {limit} attempts. The number was {number_to_guess}.")
        break
    count += 1
    guess_input = input(f"Guess a number between {min_number} and {max_number}: ")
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
