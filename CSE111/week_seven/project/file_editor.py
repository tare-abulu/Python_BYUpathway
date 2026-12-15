"""
    Author: Tare Jennifer Abulu
    Purpose: A file editor program that reads data in a file and keep records of the data to allow accessibility and ease of access.
"""
import csv
import re
from datetime import datetime


def main():

    print("Welcome to the File Editor Program.")
    print()
    print("You can make edits to a file, find the number of times a word appears in a file and get a file that shows the changes made.")

    print("This program is case sensitive. Make sure to find words using the correct cases.")
    print()

    file_extension = "t"

    while file_extension.lower() not in ["txt", "csv"]:
        file_extension = input("What is your file extension? ")
    quest = input("Enter File Name: ")

    try:
        word_count = read_file(quest, file_extension)
        print(word_count)

    except FileNotFoundError:
        print("File not found.")
        return

    except PermissionError:
        print("You do not have permission to access this file.")
        return

    except OSError as error:
        print("File error:", error)
        return


    word_change = input("Do you want to replace a word? ").lower()

    while word_change not in ["yes", "no"]:
        print("Invalid response. Enter yes or no.")
        word_change = input("Do you want to replace a word? ").lower()

    if word_change == "yes":
        word = input("Enter the word to replace: ")
        word_replacement = input("Replacement word: ")

        replace_word_in_file(word, word_replacement, quest)

        # Read the file again to get updated word counts.
        word_count = read_file(quest, file_extension)

    else:
        print("Thank you for using our services.")

    save_word_counts(word_count)


def read_file(filename, extension):
    """
    Purpose:
        Read file data and count the words.

    Parameters:
        filename: Name of the file to read.
        extension: File extension (TXT or CSV).

    Return:
        Dictionary containing words and their counts.
    """

    words = {}

    if extension.lower() == "txt":

        with open(filename, "r") as file:
            content = file.read()
            count_words(content, words)

    elif extension.lower() == "csv":

        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)

            next(reader, None)
            
            for row in reader:
                for field in row:
                    count_words(field, words)

    return words


def count_words(field, words):
    """
    Purpose:
        Count words found in a file and store them in a dictionary.

    Parameters:
        field: Text containing words.
        words: Dictionary used to store word counts.
    """

    fields = field.split()

    for item in fields:

        word = item.strip(",.!?'\";:()[]{}")

        if word:
            if word in words:
                words[word] += 1
            else:
                words[word] = 1

    return words




def save_word_counts(word_count):
    """
    Purpose:
        Save word counts to a separate file.

    Parameter:
        word_count: Dictionary containing words and their counts.
    """

    try:
        with open("word_count.txt", "w") as file:

            for word, count in word_count.items():
                file.write(f"'{word}' occurred {count} times.\n")

        print("Word counts saved successfully.")

    except PermissionError:
        print("You do not have permission to save the word counts.")

    except OSError as error:
        print("Unable to save word counts:", error)
        

def replace_word_in_file(word, word_replacement, filename):
    """
    Purpose:
        Replace a whole word in the original file.

    Parameters:
        word: Word to be replaced.
        word_replacement: New word.
        filename: Name of the original file.
    """

    try:
        now = datetime.now()
        formatted_time = now.strftime("%d-%m-%Y %I:%M:%S %p")
        
        print(f"File successfully updated on {formatted_time}")

        with open(filename, "r") as file:
            content = file.read()

        # Match the exact word, not a substring.
        pattern = rf"\b{re.escape(word)}\b"

        if not re.search(pattern, content):
            print("Word not found in file.")
            return

        updated_content = re.sub(
            pattern,
            lambda _: word_replacement,
            content
        )

        with open(filename, "w") as new_file:
            new_file.write(updated_content)

        print(f"File successfully updated on {formatted_time}")

    except FileNotFoundError:
        print("File not found.")

    except PermissionError:
        print("You do not have permission to modify this file.")

    except OSError as error:
        print("A file operation error occurred:", error)




if __name__ == "__main__":
    main()