import random

a = int(input("Range from: "))
b = int(input("Range to: "))
secret = random.randint(a, b)
attempts = 0

while True:
    guess = int(input(f"Guess number between {a} and {b}:"))
    attempts += 1

    if guess < secret and attempts < 7:
        print("Too low")
    elif guess > secret and attempts < 7:
        print("Too high")
    elif guess == secret and attempts < 7:
        print(f"Correct!, You got it on the {attempts} attempts!")
        break
    else:
        print(f"Wrong, {attempts} attempts!")
        break
