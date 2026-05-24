print("Hello , Welcome to the Billing system!!! ")
Loyalty = False

amount = int(input("Enter the Bill amount: "))
check = str(input("Do the customer have a loyalty account (Y/N): "))
Total_amount = 0

if check == "Y":
    Loyalty = True
elif check == "N":
    Loyalty = False
else :
    print("Invalid input for Loyalty , Loyalty won't be included ")

if amount < 1000:
    if Loyalty == False:
        Total_amount = amount
    else:
        Total_amount = (amount - 5/100 * amount)

elif amount < 5000:
    if Loyalty == False:
        Total_amount = (amount - 5/100 * amount)
    else:
        Total_amount = (amount - 10/100 * amount)

elif amount < 15000:
    if Loyalty == False:
        Total_amount = (amount - 10/100 * amount)
    else:
        Total_amount = (amount - 15/100 * amount)

else:
    if Loyalty == False:
        Total_amount = (amount - 20/100 * amount)
    else:
        Total_amount = (amount - 25/100 * amount)

print(f'The total bill is {Total_amount}')