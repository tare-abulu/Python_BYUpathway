"""
    Author: Sister Abulu Tare Jennifer
    Purpose: Convert degrees in Fahrenheit to Celsius
"""

fahrenheit_temp = float(input("What is the temperature in Fahrenheit?: "))

convert = (fahrenheit_temp - 32 ) / 1.8

print(f"The temperature in Celsius is: {convert:.1f} degrees.")