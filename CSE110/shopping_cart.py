#Added  a minimum and maximum purchasing limits  to compute total

"""
    Author: Abulu Tare Jennifer
    Purpose: Write a shopping cart program
"""

print("Welcome to the Shopping Cart Program.")
print()


min_purchase = float(input("What is your minumum purchase amount? "))
max_purchase = float(input("What is your maximum purchase amount? "))

print()
action = 0
shopping_cart = []
prices = []


while action != 5 :
    print("Please select one of the following: ")
    choices = ["Add item", "View cart", "Remove item", "Compute total", "Quit"]

    for i in range(len(choices)):
        choice = choices[i]
        print(f"{i +1}. {choice}")
    choice = int(input("Please enter an action: "))
    if choice == 1:
        new_item = input("What item would you like to add? ")
        new_item = new_item.capitalize()
        shopping_cart.append(new_item)
        price = float(input(f"What is the price of  '{new_item}'? "))
        prices.append(price)
        print(f"'{new_item}' has been added to the cart.")
        print()
    elif choice == 2:
            print("The contents of the shopping cart are: ")
            for i in range(len(shopping_cart)):
                item = shopping_cart[i]
                item_price = prices[i]
                print(f"{i + 1}. {item} - ${item_price:.2f}")
            print()
    elif choice == 3:
        print("The contents of the shopping carts are: ")
        for i in range(len(shopping_cart)):
            item = shopping_cart[i]
            item_price = prices[i]
            print(f"{i + 1}. {item} - ${item_price:.2f}")
        print()
        remove_item = int(input("Which item do you want to remove? "))
        if remove_item > len(shopping_cart) or remove_item <= 0:
                print("Sorry, that is not a valid item number.")
        else:
                actual_index = remove_item -1
                shopping_cart.pop(actual_index)
                prices.pop(actual_index)
                print("Item removed")
                print()
    elif choice == 4:
        total_price = 0
        for price in prices:
            total_price += price 
        print(f"The total price of the items in the shopping cart is ${total_price:.2f}")
        print()
        if total_price < min_purchase:
            print(f"Your total is less than your minimum purchase amount, you can add items worth ${min_purchase - total_price:.2f}")
            print()        
        elif total_price > max_purchase:
            print(f"Your total is higher than your maximum purchase limit by ${total_price - max_purchase:.2f}") 
            print()
        else:
            print("Your total amount is within your minimum and maximum purchase limits.")
            print()
                    
    elif choice == 5:
        action = choice
        print("Thank you. Goodbye.")        
    else:
        print("Hint: Select a valid input from the list.")
        print()
        
    
    