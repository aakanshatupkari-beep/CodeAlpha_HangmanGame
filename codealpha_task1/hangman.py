import random

# 1. List of 5 predefined words
words = ["python", "coding", "intern", "logic", "script"]
secret_word = random.choice(words)

guessed_letters = []
attempts_left = 6

print("=== Welcome to Hangman Game ===")
print(f"You have {attempts_left} incorrect guesses allowed.\n")

# 2. Game loop
while attempts_left > 0:
    # Display current progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())
    print("Guessed letters:", ", ".join(guessed_letters) if guessed_letters else "None")

    # Check win condition
    if "_" not in display_word:
        print("\nCongratulations! You guessed the word:", secret_word)
        break

    # Take user input
    guess = input("Guess a letter: ").lower().strip()

    # Basic input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid alphabet.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.\n")
        continue

    guessed_letters.append(guess)

    # Check if guess is in the word
    if guess in secret_word:
        print("Good guess!\n")
    else:
        attempts_left -= 1
        print(f"Wrong guess! Attempts left: {attempts_left}\n")

# Loss condition
if attempts_left == 0:
    print("Game Over! Out of attempts. The word was:", secret_word)