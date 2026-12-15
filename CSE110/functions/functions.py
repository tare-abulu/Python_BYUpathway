def welcome(name):
    """Purpose: display a welcome"""
    print(f"Hello {name}. Welcome to the function factory")

user = input("What is your name? ")
welcome(user)

#Second function

def add(first, second):
    """Adds two numbers together and returns the result"""

    result = first + second
    return result

x = 3
y = 4
total = add(x, y)
print(total)

#Third function

def get_positive_value(prompt_text):
    """
    Prompt the user for a value, and re-prompt them if the original value is negative
    """

    #Prompt for a value
    value = float(input(prompt_text))

    #check if the value is positive and re-prompt if needed
    while value < 0:
        print("Sorry th value cannot be negative.")
        value = float(input(prompt_text))

    return value

length = get_positive_value("What is the length of the rectangle? ")
width = get_positive_value("What is the width of the rectangle? ")

area = length * width
print(f"The area id {area}.")


