import math

square = float(input("What is the length of a side of the square?: "))
area_square = math.pow(square, 2)
print(f"The area of the square is: {area_square}")

rectangle_length = float(input("What is the length of the rectangle?: ")) 
rectangle_width = float(input("What is the width of the rectangle?: "))
area_rectangle = rectangle_length * rectangle_width
print(f"The area of the rectangle is: {area_rectangle}")

circle_radius = float(input("What is the radius of the circle?: "))
area_circle = round(math.pi, 2) * circle_radius ** 2
print(f"The area of the circle is: {area_circle}")
print(area_circle)


#Enhancement in centimeter

square2 = float(input("What is the length of a side of the square (in cm)?: "))
area_square2 = math.pow(square, 2)
print(f"The area of the square is: {area_square2} cm^2")
print(f"The area of the square is: {area_square2 / 10000} m^2")

rectangle_length2 = float(input("What is the length of the rectangle (in cm)?: ")) 
rectangle_width2 = float(input("What is the width of the rectangle (in cm) ?: "))
area_rectangle2 = rectangle_length * rectangle_width
print(f"The area of the rectangle is: {area_rectangle2} cm^2")
print(f"The area of the rectangle is: {area_rectangle2 / 10000} m^2")

circle_radius2 = float(input("What is the radius of the circle?: "))
area_circle2 = round(math.pi, 2) * circle_radius ** 2
print(f"The area of the circle is: {area_circle2} cm^2")
print(f"The area of the circle is: {area_circle2 / 10000} m^2")
print(area_circle2)
