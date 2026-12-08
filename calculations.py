def monthly_payments(amount, annual_rate, years):
    r = (annual_rate/100)/12
    n = years * 12
    if r == 0:
        payment = amount/n
    else:
        payment = (amount * r * (1 + r)**n)/((1 + r)**n - 1)

    return round(payment,2)

if __name__ == "__main__":
    print(monthly_payments(250000, 3.5, 25))