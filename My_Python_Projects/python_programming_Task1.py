
"""Simple text-based Hangman game.

Features:
- Five predefined words
- Up to six incorrect guesses
- Console input/output only

Used concepts: random, while loop, if/else, strings, lists
"""

import random


WORDS = [
    "Dreams",
    "Brave",
    "Police",
    "Focus",
    "Python",
]


def play_hangman():
    word = random.choice(WORDS)
    word_letters = list(word)
    display = ["_" for _ in word_letters]
    guessed_letters = set()
    incorrect_guesses = 0
    max_incorrect = 6

    print("Welcome to Hangman!")
    print(f"You have {max_incorrect} incorrect guesses. Good luck!\n")

    while incorrect_guesses < max_incorrect and "_" in display:
        print("Word:", " ".join(display))
        print(
            f"Guessed: {', '.join(sorted(guessed_letters)) if guessed_letters else '(none)'}")
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")

        guess = input("Guess a letter: ").strip().lower()
        if not guess:
            print("Please enter a letter.\n")
            continue
        if len(guess) != 1 or not guess.isalpha():
            print("Enter a single alphabetic character.\n")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another.\n")
            continue

        guessed_letters.add(guess)

        if guess in word_letters:
            for i, ch in enumerate(word_letters):
                if ch == guess:
                    display[i] = ch
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            incorrect_guesses += 1
            print(f"Sorry, '{guess}' is not in the word.\n")

    if "_" not in display:
        print("Congratulations! You guessed the word:", "".join(display))
    else:
        print("Game over. You've used all your guesses.")
        print("The word was:", word)


if __name__ == "__main__":
    play_hangman()
