print("Welcome to the Bank of Prithak!!! ")

Bal = int(input("Enter the current amount in your bank account: "))
Condition = True
Total_withdraw = 0


while Condition == True:

    Withdraw = int(input('Enter the amount you want to withdraw: '))

    if Withdraw < Bal and Withdraw % 500 == 0 and Total_withdraw < 50000:
        print(f'{Withdraw} amount successfully withdrawn from the account')
        Bal = Bal - Withdraw
        print(f'{Bal} remaining in the account')
        Total_withdraw = Total_withdraw + Withdraw
    
    elif Withdraw > Bal and Withdraw % 500 != 0 and Total_withdraw > 50000:
        print('Cannot Withdraw the money ' \
        'withdraw amount greater than balance, its not in multiple of 500 ' \
        'and withdraw limit reached')
        break
    
    elif Withdraw > Bal:
        print("Cannot Withdraw the money , withdraw money greater than balance ")
        break

    elif Withdraw % 500 != 0:
        print("Cannot Withdraw the money, its not in the multiple of 500")
        break
    else:
        print("Daily Withdraw limit reached")
        break

    check = str(input("Do you want to withdraw more money ? Type T to continue or F to discontinue: "))

    if check == 'F':
        Condition = False
    elif check == 'T':
        Condition = True
print("Thank you for using Prithak Bank!! ")
    