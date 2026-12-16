#PayCheck.py


"""This program will create a paycheck for employees at a company by 
taking how many hours they worked times the hourly rate."""


hours = float(input("How many hours did you work this week?"))
rate = float(input("What is your hourly rate?"))


if hours < 0:
    print("Error: You cannot enter a negative number.")


if rate < 0:
        print("Error: You cannot enter a negative number.")
    



paycheck = rate * hours

otpaycheck = ((hours - 40) * 1.5 * rate) + (rate * 40)


if hours >= 0:
    if rate >= 0:
        
        if hours <= 40:
            print("Your paycheck before deductions will be:", paycheck)
            
        if hours > 40:
            print("Your paycheck before deductions will be:", otpaycheck)