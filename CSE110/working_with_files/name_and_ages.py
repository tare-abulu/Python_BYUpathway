#Open file

with open("CSE110/working_with_files/names_and_ages.txt") as name_file:
    line_num = 0
    for name in name_file:
        #print(name)
        line_num += 1
        parts = name.split(",")

        if line_num == 1:
            header = parts[0].strip()
            ages = parts[1].strip()

            print(header.upper(), ages.upper())
        else:
            name = parts[0].strip()
            age = parts[1].strip()
            print(name, age)
print()
#Open file and read first line
with open("CSE110/working_with_files/names_and_ages.txt") as names_ages_file:
    header = names_ages_file.readline().strip().split(",")
    for name in header:
        print(name.strip())
    print(header, "Hello World")
    for name in names_ages_file:          
        #name = next(names_ages_file)
        print(name.strip())






        