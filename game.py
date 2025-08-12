import random
def play_game():
    number_to_guess = random.randint(1, 100)
    print("\nI have selected a number between 1 and 100. Can you guess it?")

    while True:
        guess = int(input("Enter your guess: "))
        if guess < number_to_guess:
            print("Too low! Try again.")
        elif guess > number_to_guess:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the number correctly!")
            break
while True:
    print("\n===== NUMBER GUESSING GAME =====")
    print("1. Play Game")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        print("Thank you for playing! Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1 or 2.")
