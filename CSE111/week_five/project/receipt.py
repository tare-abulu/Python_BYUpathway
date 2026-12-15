#Exceeded Requirements
#Write code to print a "return by" date that is 9:00 PM 30 days in the future at the bottom of the receipt.

"""
    Author: Tare Jennifer Abulu
    Purpose: Write a program that reads data from a file and generate a receipt.
"""

import csv
from datetime import datetime, timedelta

def main():

    KEY_COLUMN_INDEX = 0
    now = datetime.now()

    formatted = now.strftime("%a %b  %d %I:%M:%S %Y")

    return_date = now + timedelta(days=30)
    return_date = return_date.replace(hour=21, minute=0, second=0)

    return_formatted = return_date.strftime("%a %b %d %I:%M:%S %Y")

    try:
        products_dict = read_dictionary("CSE111/week_five/project/products.csv", KEY_COLUMN_INDEX)
        print("House of Sophia Supermarket")
        #print(products_dict)
        print()

        with open("CSE111/week_five/project/request.csv", "rt") as request_file:
            
            reader = csv.reader(request_file) 
            next(reader)

            number_of_items = 0
            subtotal = 0

            for request in reader:
                    try:
                        product_name = products_dict[request[0]][1]
                        requested_quantity = int(request[1])
                        number_of_items += requested_quantity
                        product_price = float(products_dict[request[0]][2])
                        subtotal += product_price * requested_quantity

                        print(f"{product_name}: {requested_quantity} @ {product_price:.2f}")

                    except KeyError as key_err:
                        print(f"Error: unknown product ID in the request.csv file.")
                        print(key_err)
                        return
                                

            sales_tax = subtotal * 0.06  # for a 6% tax rate
            total = float(subtotal + sales_tax)

            print(f"Number of Items: {number_of_items}")
            print(f"Subtotal: {subtotal:.2f}")
            print(f"Sales Tax: {sales_tax:.2f}")
            print(f"Total: {total:.2f}")

            print("Thank you for shopping at House of Sophia Supermarket.")
            print(formatted)
            print()
            print(f"Return by: {return_formatted}")
            

    except FileNotFoundError as file_err:
        print("Error: missing file")
        print(file_err)
    except PermissionError as perm_err:
        print("Error: No p")
    
    

def read_dictionary(filename, key_column_index):

    """
        Read a file and write data into a dictionary
        Parameter: 
            filename: file to read
            key_column_index: key index to create dictionary
        Return:
            return a dictionary
    """

    dictionary = {}
    with open(filename, "rt") as product_file:
        reader = csv.reader(product_file)
        next(reader)

        for row_list in reader:
            product_number = row_list[key_column_index]
            dictionary[product_number] = row_list


    return dictionary

if __name__ == "__main__":
    main()