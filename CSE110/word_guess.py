#Added a restart to continue game

"""
    Author: Sister Abulu Tare Jennifer
    Purpose: Create a word based game
"""
print()
print("Welcome to the word guessing game!")
print()

word = "Jehovah"

hint = "Your hint is: "
underscore = ""

for letter in word:
    underscore += "_ "

print(hint + underscore)

word_length = len(word)

keep_playing = "yes"
user_plays = 0

while keep_playing.lower() == "yes":

    user_guess = input("What is your guess? ")
    user_guess = user_guess.lower()
    user_plays = user_plays + 1

    if user_guess.lower() == word.lower():
        print("Congratulations! You guessed it!")
        print(f"It took you {user_plays} guesses.")
        keep_playing = input("Do you want to continue playing(Yes/No)?: ")
        if keep_playing.lower() == "no":
           keep_playing = "no"
        else:
            keep_playing = "yes"
            user_plays = 0

    elif len(user_guess) != word_length:
        print("Sorry, the guess must have the same number of letters as the secret word.")

    else:
        underscore = ""

        for i in range(word_length):
            if user_guess[i].lower() == word[i].lower():
                underscore += user_guess[i].upper() + " "
            elif user_guess[i].lower() in word.lower():
                underscore += user_guess[i] + " "
            else:
                underscore += "_ "

        print("Your hint is:", underscore)