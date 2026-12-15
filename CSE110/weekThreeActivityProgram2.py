loan_size = int(input("How large is the loan (rating 1-10)? "))
credit_history = int(input("How good is your credit history (rating 1-10)? "))
income = int(input("How high is your income (rating 1-10)? "))
down_payment = int(input("How large is your down payment (rating 1-10)? "))

decision = ""

if loan_size >= 5:
    if credit_history >= 7 and income >= 7:
        decision = "yes"
    elif credit_history >= 7 or income >= 7:
            if down_payment >= 5:
                decision = "yes"
            else:
                decision = "no"
elif loan_size <= 4:
    if credit_history < 4:
        decision = "no"
    elif  income >= 7 or down_payment >= 7:
        decision = "yes"
    elif income >=4 and down_payment >= 4:
        decision = "yes"
    else:
        decision = "no"
        
        
print(f"Loan Size: {loan_size}, Credit: {credit_history}, Income: {income}, Down Payment: {down_payment}, Decision: {decision}")           