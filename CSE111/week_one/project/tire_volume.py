#Asked user if they wanted to make purchase and 
#Added user phone number to the volume.txt file

"""
    Author: Abulu Tare Jennifer
    Purpose: Write a program that calculates the volume of a tire and append the information to a file.
"""

import math
from datetime import datetime

datetime_value = datetime.now()
print(f"{datetime_value:%Y-%m-%d}")


tire_width = int(input("Enter the width of the tire in mm (ex 205): "))
tire_aspect_ratio = int(input("Enter the aspect ratio of the tire (ex 60): "))
tire_diameter = int(input("Enter the diameter of the wheel in inches (ex 15): "))

tire_volume = math.pi * tire_width ** 2 * tire_aspect_ratio * ( tire_width * tire_aspect_ratio + (2540 * tire_diameter)) / 10000000000
print(f"The approximate volume is {tire_volume:.2f} litres")

print()

user_query = input("Do you want to buy tires with the dimensions you entered? ")
user_number = 99
if user_query.lower() == "yes":
    user_number = int(input("Enter your phone number: "))
    print("Infomation Saved.")
elif user_query.lower() == "no":
    print("Thank you for using our service.")
else:
    print("Invalid input.")

with open("volumes.txt", "at") as volume_file:
    print(f"{datetime_value:%Y-%m-%d}", tire_width, tire_aspect_ratio, tire_diameter, f"{tire_volume:.2f}", user_number, file=volume_file, sep=', ')
