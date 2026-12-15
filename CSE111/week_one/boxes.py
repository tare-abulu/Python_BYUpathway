import math

num_of_items = int(input("Enter the number of items: "))
num_of_items_in_box = int(input("Enter the number of items per box: "))

num_of_box = math.ceil(num_of_items / num_of_items_in_box)
print(f"For {num_of_items} items, packing {num_of_items_in_box} items in each box, you will need {num_of_box} boxes")


