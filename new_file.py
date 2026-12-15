name = input("Enter your username? ")
age = int(input("Enter your age? "))
sex = input("Enter your gender? ")

if sex.lower() ==  "female":
    print(f"Fellow {name}, your are a girl")
elif sex.lower() == "male":
    print(f"Fellow {name}, You are a man.")
else:
    print(f"Fellow {name} you've entered an invalid gender")
