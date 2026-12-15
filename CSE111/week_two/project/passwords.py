# Added Option to list the password the tried and response they got
# Created a list to store user passwords and reviews

"""
    Name: Abulu Tare Jennifer
    Purpose: Write a password strength checker program
"""

def main ():
    """
        Call the password strength function
        Parameters: none
        Return: nothing
    """
    check = "password"

    passwords = []
    reviews = []

    while check != "q" and check != "Q":
        check = input("Enter your password to check it's strength (q to quit): ")

        check = check.lower() 
        passwords.append(check)

        result = password_strength(check)
        reviews.append(result)

        print(result)

    password_check = input("Do you want to review the passwords you checked for their strength: ")

    if password_check.lower() == "yes":
        for i in range(len(passwords)):
            password = passwords[i]
            review = reviews[i]
            print(f"Your Password: {password}; Your Review: {review}")
    elif password_check.lower() == "no":
        print("Thanks for reviewing with us.")
    else:
        print("Invalid Input.")
   
def word_in_file(word, filename, case_sensitive=False):
    """ 
        Compare words with information on a file.
        Parameters: 
            word: word to find in file
            filename: file to check
            case_sensitive: default value is False
        Return: True or False depending on the result
    """

    with open(filename, "r", encoding="utf-8") as word_list:
        for words in word_list:
            words = words.strip()

            if case_sensitive:
                if words == word:
                    return True
            else:
                if words.lower() == word.lower():
                    return True

        return False
           

def word_has_character(word, character_list):
    """
        Compare the characters found in a word
        Parameters:
            word: word to search
            character_list: List of available characters
        Return: True or False depending on result
    """

    for letter in word:
        if letter in character_list:
            return True
    return False


def word_complexity(word):

    """
        Check a word complexity score
        Parameter:
            word: The word to check it's complexity
        Return: The complexity score in a word
    """

    LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    DIGITS=["0","1","2","3","4","5","6","7","8","9"]
    SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "\\","`", "~"]
    
    complexity = 0

    if word_has_character(word, LOWER):
        complexity += 1

    if word_has_character(word, UPPER):
        complexity += 1

    if word_has_character(word, DIGITS):
        complexity += 1

    if word_has_character(word, SPECIAL):
        complexity += 1

    return complexity

def password_strength(password, min_length=10, strong_length=16):

    """
        Check the strength of a password
        Parameters:
            password: password user entered
            min_length: default value minimum length of password, 10
            strong_length: default value strong length of a password
        Return: the value of each password strength
    """

    if word_in_file(password, "wordlist.txt"):
        print("Password is a dictionary word and is not secure.")
        return 0

    if word_in_file(password, "toppasswords.txt", True):
        print("Password is a commonly used password and is not secure.")
        return 0

    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1

    if len(password) >= strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5

    complexity = word_complexity(password)
    strength = 1 + complexity

    return strength

if __name__ == "__main__":
    main()

