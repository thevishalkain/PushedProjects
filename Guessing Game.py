# Import the random module to generate a random number
import random

# Generate a secret random number between 1 and 50
rd = random.randint(1, 50)

# Store the user's guess
guess = 0

# Counter to track the number of attempts
c = 0

# Continue the game until the user guesses correctly
# or chooses to exit
while guess != rd and guess != "exit":

    # Take input from the user
    guess = input(
        "Enter a guess between 1 and 50 "
        "(or type exit, quit, or stop): "
    )

    # Allow the user to quit the game at any time
    if guess in ["exit", "quit", "stop"]:
        print("Game exited.")
        break

    # Convert user input from string to integer
    guess = int(guess)

    # Increase attempt count
    c += 1

    # Check if the guess is lower than the secret number
    if guess < rd:
        print("Too low")

    # Check if the guess is higher than the secret number
    elif guess > rd:
        print("Too high")

    # User guessed the correct number
    else:
        print("Right!")
        print("You took only", c, "tries!")

# Keep the console window open until Enter is pressed
input("Press Enter to exit...")