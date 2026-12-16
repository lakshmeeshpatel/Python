principal = 0 
interest_rate = 0
time = 0





while principal <= 0:
    print("Please enter a valid principal amount.")
    principal = float(input("What is the principal amount? "))
    if principal <= 0:
        print("Principal amount must be greater than zero.")


print(f"The principal amount is {principal}.")        

while interest_rate <= 0:
    print("Please enter a valid interest rate.")
    interest_rate = float(input("What is the interest rate? "))
    if interest_rate <= 0:
        print("Interest rate must be greater than zero.")


print(f"The interest rate is {interest_rate}.")

while time <= 0:
    print("Please enter a valid time period.")
    time = float(input("What is the time period? "))
    if time <= 0:
        print("Time period must be greater than zero.")

print(f"The time period is {time}.")




c = principal * (1 + interest_rate) ** time
print(f"The compound interest is {c:.2f}.")