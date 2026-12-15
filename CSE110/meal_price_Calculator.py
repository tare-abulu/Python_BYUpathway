"""
    Added a rating prompt.
    
    Author: Abulu Tare Jennifer
    Purpose: Build a meal price calculator
"""

child_meal = float(input("What is the price of a child's meal? "))
adult_meal = float(input("What is the price of an adult's meal? "))
number_of_children = int(input("How many children are there? "))
number_of_adults = int(input("How many adults are there? "))
print()

child_meal_total = child_meal * number_of_children
adult_meal_total = adult_meal * number_of_adults 
subtotal = child_meal_total + adult_meal_total

print(f"Subtotal: ${subtotal:.2f}")
print()

#Ask Sales Tax  rate
sales_tax_rate = float(input("What is the sales tax rate? "))
#Display Sales Tax
sales_tax = (sales_tax_rate  / 100) * subtotal
print(f"Sales Tax: ${sales_tax:.2f}")
#Display Total
total = round(subtotal + sales_tax, 2)
print(f"Total: ${total:.2f}")
print()

#Ask Payment Amount
payment_amount = float(input("What is the payment amount?: "))
change = payment_amount - total
print(f"Change: ${change:.2f}")
print()

#Payment Report
service = input("Did you enjoy the service (Yes/No)?: ")
print("Your rating was successful. Thank you")

