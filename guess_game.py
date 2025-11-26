import random

secret_number = random.randint(1, 10)
guess = 0

print("---Number Guessing game---")
print("Maine 1 se 10 ke beech ek number socha hai.")

while guess != secret_number:
    guess = int(input("Apna guess dalo: "))

    if guess < secret_number:
        print("Thoda bada number socho!")
    elif guess > secret_number:
        print("Thoda chota number socho!")
    else:
        print("Sahi pakde hain! Jeet gaye!")
print("Game Over.")