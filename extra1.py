import random

secret = random.randint(1, 50)

for i in range(5):
    guess = int(input("Guess a number between 1 and 50: "))

    if guess == secret:
        print("Congratulations! You guessed the number!")
        break
    elif guess < secret:
        print("Hint: Guess a higher number.")
    else:
        print("Hint: Guess a lower number.")

else:
    print("Game Over! The secret number was", secret)