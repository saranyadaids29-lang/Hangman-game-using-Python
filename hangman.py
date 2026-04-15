import random
words = ["apple", "banana", "grape", "mango", "orange"]

def play_hangman():
    word = random.choice(words)
    guessed_letters = []
    wrong_guesses = []
    attempts = 6

    print(" Welcome to Hangman!")

    while attempts > 0:
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word.strip())
        print("Wrong guesses:", ", ".join(wrong_guesses))
        print("Attempts left:", attempts)

        if "_" not in display_word:
            print("You guessed the word:", word)
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print(" Enter a single valid letter.")
            continue

        if guess in guessed_letters or guess in wrong_guesses:
            print("Already guessed!")
            continue

        # Check guess
        if guess in word:
            guessed_letters.append(guess)
            print("Correct!")
        else:
            wrong_guesses.append(guess)
            attempts -= 1
            print("Wrong!")

    else:
        print(" Game Over! The word was:", word)

play_hangman()
