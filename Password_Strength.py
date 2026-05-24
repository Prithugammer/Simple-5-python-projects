passwords = ['hello','Hello123','h3ll0@World','12345678','MyP@ss!']
Digits = ['0','1','2','3','4','5','6','7','8','9']
Special = ['!','@','#','$','%','^','&','*']

for i in range(len(passwords)):

    Digits_Flag = False
    Special_Flag = False 
    Upper_Flag = False
    Lower_Flag = False
    Count_Flag = False

    new_pass = passwords[i]

    for i in range(len(new_pass)):
        if new_pass[i].isupper() == True:
            Upper_Flag = True
    
    for i in range(len(new_pass)):
        if new_pass[i].islower() == True:
            Lower_Flag = True 
    
    if len(new_pass) > 7 :
        Count_Flag = True
    
    for i in range(len(new_pass)):
        for j in range(len(Digits)):
            if new_pass[i] == Digits[j]:
                Digits_Flag = True
    
    for i in range(len(new_pass)):
        for j in range(len(Special)):
            if new_pass[i] == Special[j]:
                Special_Flag = True
    
    if Digits_Flag == True and Special_Flag == True and Count_Flag == True and Upper_Flag == True and Lower_Flag == True:
        print(f'Password {new_pass} is strong ')
    else:
        print(f"Password {new_pass} is weak ")
    
    if Digits_Flag == False:
        print("No digit in the password ")
    
    if Special_Flag == False:
        print('No special characters in the password ')
    
    if Count_Flag == False:
        print("Length of password less than 8 ")
    
    if Upper_Flag == False:
        print("No uppercase in the password ")
    
    if Lower_Flag == False:
        print("No lowercase in the password ")

    