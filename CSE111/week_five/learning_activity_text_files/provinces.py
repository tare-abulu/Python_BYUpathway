#My code
#Honestly this is amateur like. Arghhh
"""
    Author: Tare Jennifer Abulu
    Purpose: Write a Python program named provinces.py that reads the contents of provinces.txt into a list and then modifies the list
"""

def main():
    #code that calls the function that modifies and provinces.txt
    read_file("CSE111/week_five/provinces.txt")
    

def read_file(filename):

    province_list = []
    num_alberta = 0

    with open(filename, "rt") as province_file:
        for province in province_file:
            clean_line = province.strip()
            province_list.append(clean_line)
        
    print(province_list)
    province_list.pop(0)
    province_list.pop(len(province_list) - 1)

    for province in range(len(province_list) -1):
            index_val = province_list[province]
            if index_val.lower() == "ab" or index_val.lower() == "alberta":
                province_list[province] = "Alberta"

                num_alberta += 1

                print(index_val)
    print(province_list)
    print(f"Alberta occurs {num_alberta} times in the modified list.")

if __name__ == "__main__":
    main()