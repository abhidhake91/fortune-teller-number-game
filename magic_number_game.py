import random

# Generate random number between 1 and 100
magic_number = random.randint(1, 100)

print("🔮 Welcome to the Magic Number Game!")
print("I have chosen a number between 1 and 100.")
print("Can you guess it?")

while True:
    guess = int(input("Enter your guess: "))

    if guess < magic_number:
        print("Too low! 🔻")
    elif guess > magic_number:
        print("Too high! 🔺")
    else:
        print("✨ Correct! You guessed the magic number!")
        break