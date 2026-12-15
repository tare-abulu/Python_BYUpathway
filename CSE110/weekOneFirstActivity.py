#Age
age = int(input("How old are you?: "))
number_to_add = 1
print(f"On your next birthday, you will be {age + number_to_add}")

#Added age to the number 1directly
age_increase = age + 1
print("On your next birthday, you will be ", age_increase)
print()

#Eggs
carton_of_eggs = int(input("How many egg carton(s) do you have?: "))
eggs_in_a_carton = 12
total_eggs = carton_of_eggs * eggs_in_a_carton
print(f"You have {total_eggs} eggs.")
print()


#Cookies
number_of_cookies = int(input("How many cookies do you have?: "))
number_of_people = int(input("How many people are there?: "))

#Used a double division sign to get the whole number
per_share = number_of_cookies // number_of_people
print(f"Each person may have {per_share} cookies.")

#Used a single divide operator to get the decimal share
print(f"Each person may have {number_of_cookies / number_of_people} cookies.")




