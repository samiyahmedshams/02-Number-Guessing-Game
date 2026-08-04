import random 

print ("=" * 40)
print("    NUMBER GUESSING GAME")
print("=" * 40)

secret_number = random.randint(1,100)

attempts = 0 

print("I have chosen a number between 1 and 100.")
print("Can you guess it?")

while True:

    guess = int(input("Enter Your Guess: "))

    attempts += 1 

    if guess < secret_number: 
        print("TOO LOW!")

    elif guess > secret_number:
        print("TOO HIGH")

    else: 
        print("Congratulations!")
        print("You guessed the correct number.")
        print("Attempts:", attempts)
        break 