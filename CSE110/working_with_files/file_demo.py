course_file = open("CSE110/working_with_files/course.txt")
for line in course_file:
    print(line)

with open("CSE110/working_with_files/course.txt") as courses_file:
    for line in courses_file:
        print(line.strip())

#Removing Whitespaces from strings

name = "\t Sister Hansen \n"
name_stripped = name.strip()
print(f"***{name}***")
print(f"***{name_stripped}***")

#Using the Python built-in method split() to split strings into individual items in a list 

colors = "red green blue orange yellow"
color_list = colors.split()
print(color_list)

color = "red, green, blue, orange yellow"
color_lists = color.split(",")
print(color_lists)