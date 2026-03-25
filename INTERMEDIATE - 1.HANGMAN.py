import random

words_with_hints = {
    "python": "A popular programming language",
    "engineer": "A person who designs and builds things",
    "computer": "An electronic device",
    "hangman": "This game's name",
    "college": "A place for higher education"
}

hangman_stages = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]

def play_hangman():
    word, hint = random.choice(list(words_with_hints.items()))
    guessed_letters = []
    incorrect_guesses = 0
    max_attempts = len(hangman_stages) - 1

    print("\nWelcome to Hangman!")
    print("Hint:", hint)

    while True:
        # Display hangman stage
        print(hangman_stages[incorrect_guesses])

        # Display current word progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print("Word:", display_word.strip())

        # Check win condition
        if all(letter in guessed_letters for letter in word):
            print("Congratulations! You guessed the word:", word)
            break

        # Check loss condition
        if incorrect_guesses >= max_attempts:
            print("You lost! The word was:", word)
            break

        guess = input("Enter a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print("Wrong guess!")

def main():
    while True:
        play_hangman()
        again = input("\nDo you want to play again? (yes/no): ").lower()
        if again not in ["yes", "y"]:
            print("Thanks for playing!")
            break

main()
