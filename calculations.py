import math

def monthly_payments(amount, annual_rate, years):
    r = (annual_rate/100)/12
    n = years * 12
    if r == 0:
        payment = amount/n
    else:
        payment = (amount * r * (1 + r)**n)/((1 + r)**n - 1)

    return payment

def interest(amount, annual_rate, years):
    n = years * 12
    interest_payment = monthly_payments(amount, annual_rate, years) * n - amount
    return interest_payment

def rule_of_72(annual_return):
    if annual_return <= 0:
        raise ValueError("Please enter a positive interest rate.")

    return 72 / annual_return

def years_to_double(annual_return):
    if annual_return <= 0:
        raise ValueError("Please enter a positive interest rate.")

    r = annual_return/100
    time = math.log(2)/math.log(1 + r)
    return time

if __name__ == "__main__":
    print(monthly_payments(250000, 3.5, 25))
    print(interest(250000, 3.5, 25))
    print(rule_of_72(6))
    print(years_to_double(10))