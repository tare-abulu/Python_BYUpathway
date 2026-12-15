bad_guys = {
    "daredevil": "kingpin",
    "x-men": 'apocalpse',
    "batman": "bane"
}

print(bad_guys)

# Retrieve values from a dictionary
print(bad_guys["daredevil"])

# Add new value to a dictionary
bad_guys["deadpool"] = "evil deadpool"
print(bad_guys)

# Change the value of a key
bad_guys["x-men"] = "juggernaut"
print(bad_guys)

# del an entry by specifying the key
del bad_guys["x-men"]
print(bad_guys)

print()
# Example 1
def main():
    # Create a dictionary with student IDs as
    # the keys and student names as the values.
    students_dict = {
        "42-039-4736": "Clint Huish",
        "61-315-0160": "Amelia Davis",
        "10-450-1203": "Ana Soares",
        "75-421-2310": "Abdul Ali",
        "07-103-5621": "Amelia Davis"
    }
    # Add an item to the dictionary.
    students_dict["81-298-9238"] = "Sama Patel"
    # Remove an item from the dictionary.
    students_dict.pop("61-315-0160")
    # Get the number of items in the dictionary.
    length = len(students_dict)
    print(f"length: {length}")
    # Print the entire dictionary.
    print(students_dict)
    print()
    # Get a student ID from the user.
    id = input("Enter a student ID: ")
    # Check if the student ID is in the dictionary.
    if id in students_dict:
        # Find the student ID in the dictionary and
        # retrieve the 
        # }corresponding student name.
        name = students_dict[id]
        # Print the student's name.
        print(name)
    else:
        print("No such student")

    print()
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students_dict1 = {
        # student_ID: [given_name, surname, email_address, credits]
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis", "dav19008@byui.edu", 0]
        }

    # Get a student ID from the user.
    id2 = input("Enter a student ID: ")
    # This is a difficult and slow way to find an item in a
    # dictionary. Don't write code like this to find an item
    # in a dictionary!
    # For each item in the dictionary, check if
    # its key is the same as the variable id.
    student = None
    for key, value in students_dict.items(): # Bad example!
        if key == id2:                        # Don't use a loop
            student = value   
            print(f"{student}")               # like this to find an
            break                            # item in a dictionary.

    print()

    # These are the indexes of the elements in the value lists.
    GIVEN_NAME_INDEX = 0
    SURNAME_INDEX = 1
    EMAIL_INDEX = 2
    CREDITS_INDEX = 3
    # Get a student ID from the user.
    id3 = input("Enter a student ID: ")
    # Check if the student ID is in the dictionary.
    if id3 in students_dict1:
        # Find the student ID in the dictionary and
        # retrieve the corresponding value, which is a list.
        value = students_dict1[id3]
        # Retrieve the student's given name (first name) and
        # surname (last name or family name) from the list.
        given_name = value[GIVEN_NAME_INDEX]
        surname = value[SURNAME_INDEX]
        # Print the student's name.
        print(f"{given_name} {surname}")
    else:
        print("No such student")

    print()

    total = 0
    # For each item in the list add the number
    # of credits that the student has earned.
    for item in students_dict1.items():
        key = item[0]
        value = item[1]
        # Retrieve the number of credits from the value list.
        credits = value[CREDITS_INDEX]
        # Add the number of credits to the total.
        total += credits
    print(f"Total credits earned by all students: {total}")

    print()

    # Or do this instead
    """for key, value in students_dict.items():
        # Retrieve the number of credits from the value list.
        credits = value[CREDITS_INDEX]
        # Add the number of credits to the total.
        total += credits
    print(f"Total credits earned by all students: {total}")"""
# Call main to start this program.
if __name__ == "__main__":
    main()
