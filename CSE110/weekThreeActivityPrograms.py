first_num = float(input("What is the first number? "))
second_num = float(input("What is the second number? "))

if first_num > second_num:
    print("The first number is greater ")
else: 
    print("The first number is not greater.")
 
if first_num == second_num:
    print("The numbers are equal.")
else:
    print("The numbers are not equal.")
    
if second_num > first_num:
    print("The second number is greater.")
else:
    print("The second number is not greater.")
    
print()


favorite_animal = input("What is your favorite animal? ")
favorite_animal = favorite_animal.lower()

if favorite_animal == "dog":
    print("That's my favorite animal too!")
else:
    print("That one is not my favorite.")
    
print()
print()
    
    
reward = 0
choice = "drink"
total = 6

if (choice == "drink" or choice == "cookies") and total > 5:
    reward += 5
    print(f"You have {reward} points.")
