def compute_area_square(num):
    area_of_square = num * 4
    return area_of_square

def compute_area_rectangle(length, width):
    area_of_rectangle = length * width
    return area_of_rectangle

def compute_area_circle(radius):
    pi_value = 3.142
    area_of_circle = pi_value * (radius**2)
    return area_of_circle

"""shapes = ["Square", "Rectangle", "Circle"] """
play = ""
 

while (play.lower() != "quit"):
    shape = input("Which shape do you want to find the area of (Square, rectangle, circle or enter 'quit' to stop ): ")


    #if shape.capitalize() in shapes:
        #print("Checking")
    if shape.lower() == "square":
        square = float(input("How long is one side of the square(Enter numeric values)? "))
        area_of_square = compute_area_square(square)
        print(area_of_square, "cm")
    elif shape.lower() == "rectangle":
        rec_length = float(input("What is the length of the rectangle(Enter numeric values): "))
        rec_width = float(input("What is the width of the rectangle(Enter numeric values): "))
        area_of_rectangle = compute_area_rectangle(rec_length, rec_width)
        print(area_of_rectangle, "Square Centimeters")
    elif shape.lower() == "circle":
        radius_value = float(input("Enter numeric value of the circle's radius: "))
        area_of_a_circle = compute_area_circle(radius_value)
        area_of_a_circle = round(area_of_a_circle)
        print(area_of_a_circle, "Square Centimeters.")
    elif shape.lower() == "quit":
        play = "quit"
    else:
        print("Invalid")
    #else:
        #print("Invalid")

"""
square = float(input("How long is one side of the square(Enter numeric values)? "))
area_of_square = compute_area_square(square)
print(area_of_square, "cm")

rec_length = float(input("What is the length of the rectangle(Enter numeric values): "))
rec_width = float(input("What is the width of the rectangle(Enter numeric values): "))
area_of_rectangle = compute_area_rectangle(rec_length, rec_width)
print(area_of_rectangle, "Square Centimeters")

radius_value = float(input("Enter numeric value of the circle's radius: "))
area_of_a_circle = compute_area_circle(radius_value)
area_of_a_circle = round(area_of_a_circle)
print(area_of_a_circle, "Square Centimeters.")

"""