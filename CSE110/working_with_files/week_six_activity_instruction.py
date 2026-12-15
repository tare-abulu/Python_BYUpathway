#Open file

with open("CSE110/working_with_files/books.txt") as books:
    for book in books:
        print(book.strip())

print()

people = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

age = 100

for person in people:
    person_list = person.split(" ")
    
    if int(person_list[1]) < age:
        name = person_list[0]
        age = int(person_list[1])
        

    print(person_list, person)
print(f"This person called {name} is the youngest, at {age} years old")
