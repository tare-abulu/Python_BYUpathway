payment = float(input("Enter a value? "))
while payment < 0:
    print("Sorry the payment amount cannot be negative.")
    payment = float(input("Enter a value? "))
    print("..")
    print("..")
print(f"The amount is ${payment:.2f}")


num = int(input("Enter a value: "))
print(num)

# Activity Instruction 1
number = int(input("Please type a positive number: "))
while number < 0:
    print("Sorry that's a negative number. Please try again.")
    number = int(input("Please type a positive number: "))
    
    
print(f"The number is: {number}")

#Activity Instruction 2

question = input("May I have a piece candy? ")

while question != "yes":
    question = input("May I have a piece of candy? ")
print("Thank you")



#Activity Instruction 3

colors = ["red", "blue", "green", "yellow"]


for color in colors:
    print(color)
    
for num in range(1, 9):
    print(num)    

for nums in range(2, 21, 2):
    print(nums)


#Activity Instruction 4


word = "Commitment"
fav_letter = input("Enter your favorite letter: ")
fav_letter = fav_letter.lower()

for letter in word:
    if fav_letter == letter:
        letter = "_"
        print(letter, end ="")
    else:
        print(letter.lower(), end = "")


 
animal = "dog"
while animal == "dog":
    print("a")
    animal = "cat"
    print("b")
print("c")   
    