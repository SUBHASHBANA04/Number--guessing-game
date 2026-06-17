import random

number = random.randint(1, 100)
guess = None
max_attempts = 7
attempts = 0

print("Welcome to the number guessing game!")
print(f"You have {max_attempts} attempts to guess a number between 1 and 100.")

while guess != number and attempts < max_attempts:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1

    if guess < number:
        print("Too low, try again.")
    elif guess > number:
        print("Too high, try again.")

if guess == number:
    print(f"Correct! You win in {attempts} attempts.")
else:
    print(f"You lose. The number was {number}.")

while guess != number:
    while guess != number:
     guess = int(input("Guess a number between 1 and 100: "))
    if guess < number:
        print("Too low, try again.")
    elif guess > number:
        print("Too high, try again.")
    else:
        print("Correct! You guessed the number.")