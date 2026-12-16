#LoanPayment.py


"""This program prompts the user for a loan amount, annual interest rate, 
and number of loan years, and will return the monthly loan amount, the interest
payment, the principal payment, and the remaining balance each month using a 
loan amortization table."""

def loan_payment(loan_principal, interest_rate, num_of_years):
    monthly_payment = (loan_principal * (interest_rate / 12)) / (1 - (1 + interest_rate / 12) ** (-12 * num_of_years))
    return monthly_payment




#main program

loan_amount = float(input("Enter the loan amount:"))
annual_rate = float(input("Enter the annual rate as a decimal:"))
years1 = int(input("Enter the number of years of the loan:"))

loan_month = loan_payment(loan_amount, annual_rate, years1)
total_pay = loan_month * 12 * years1

remaining_balance = loan_amount




print(f"\nThe monthly payment will be ${loan_month:.2f}.")
print(f"The total payments over {years1} years will be ${total_pay:.2f}.")
print(f"The total interest paid over {years1} years will be ${total_pay - loan_amount:.2f}. \n \n")

total_months = years1 * 12 + 1


print("Loan Amortization Table: \n Month \t Interest Payment \t Principal Payment \t Remaining Balance")
month_num = 1

while month_num < total_months:
    interest_payment = (annual_rate * remaining_balance) / 12
    principal_payment = loan_month - interest_payment
    remaining_balance -= principal_payment
    print(f"{month_num:} \t {interest_payment:.2f} \t {principal_payment:.2f} \t {remaining_balance:.2f}")
    month_num += 1



