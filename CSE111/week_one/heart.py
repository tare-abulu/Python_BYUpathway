"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart’s maximum rate.
"""


age = int(input("Enter your age: "))

max_heart_rate = 220 - age

min_rate = int((65 / 100) * max_heart_rate )
max_rate = int((85 / 100) * max_heart_rate)

print(f"When exercise to strengthen your heart, you should keep your heart rate between {min_rate} and {max_rate} beats per minute.")
print(max_heart_rate, min_rate)


# Using the named argument in the print function

x = "sun"
y = "moon"
z = "stars"

print("I want to use the name argument.", x, y, z, sep="|", flush=True)

