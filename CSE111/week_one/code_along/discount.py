from datetime import datetime

quantity = 1

while quantity != 0:

    price = float(input("What is the price: "))
    quantity = int(input("How many quantity do you need? "))

    if quantity == 0:
        subtotal = price * 1
    else:
        subtotal = price * quantity
    #print(subtotal)

    payment = 0
    sales_tax = 6

    total_payment = 0


    datetime_value = datetime.now()
    datetime_formatted = datetime_value.strftime("%A")

    if datetime_formatted.lower() == "tuesday" or datetime_formatted == "wednesday":
        if subtotal < 50:
            purchase = float(50 - subtotal)
            print(f"Your purchase is less than the $50, you need to buy more items worth ${purchase:.2f} to be eligible discount")

            payment = subtotal
            sales_tax_cal  = (6 / 100) * payment
            total_payment = float(payment + sales_tax_cal)
        else:
            payment = float(subtotal - ((10 / 100) * subtotal))
            sales_tax_cal  = (6 / 100) * payment
            total_payment = float(payment + sales_tax_cal)
            print("You are eligible for a 10 percent(%) discount")
    else:
        payment = subtotal
        sales_tax_cal  = (6 / 100) * payment
        total_payment = float(payment + sales_tax_cal)

    #print(datetime_value, datetime_formatted)
    print(f"Sales Tax: {sales_tax}%")
    print(f"Your total payment is: ${total_payment:.2f}")

