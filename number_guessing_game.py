import random

def play():
    number = random.randint(1,50)
    attempts = 0
    print("I'm thinking of a number between 1 and 50.")

    while True:
        guess = input("Your guess: ")

        if not guess.isdigit():
            print("Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"\n Correct! You got it in {attempts} attempts.")
            break

    while True:
        play()
        again = input("Play again? (y/n):").lower()
        if again != "y":
            print("Thanks for playing!")
            break

        