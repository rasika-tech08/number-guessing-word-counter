
import random
import string

# Number Guessing Game
def guessing_game():
    print("\n--- Number Guessing Game ---")

    secret = random.randint(1, 100)
    attempts = 0
    score = 100

    while True:
        try:
            guess = int(input("Guess a number (1-100): "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret:
                print("Correct! You won!")
                print("Total attempts:", attempts)
                print("Final score:", score)
                break

            elif guess < secret:
                print("Too low!")
            else:
                print("Too high!")

            score = max(0, score - 10)

        except ValueError:
            print("Enter a valid number.")


# Word Counter
def word_counter():
    print("\n--- Word Counter ---")

    filename = input("Enter file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

        words = text.split()
        frequency = {}

        for word in words:
            word = word.strip(string.punctuation)

            if word:
                frequency[word] = frequency.get(word, 0) + 1

        print("Total words:", sum(frequency.values()))
        print("Unique words:", len(frequency))

        print("\nMost Common Words:")

        sorted_words = sorted(
            frequency.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for word, count in sorted_words:
            print(word, ":", count)

        if not words:
            print("The file is empty.")

    except FileNotFoundError:
        print("File not found!")


# Main Menu
while True:
    print("\n===== PROJECT 02 =====")
    print("1. Number Guessing Game")
    print("2. Word Counter")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        guessing_game()
    elif choice == "2":
        word_counter()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
