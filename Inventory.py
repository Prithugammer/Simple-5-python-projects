inventory = ['rice',5,10,'eggs',24,12,'milk',3,6,'bread',8,5,'chicken',0,4,'cooking oil',2,3 ]
count = 0

for i in range(len(inventory)):
    if inventory[i] == "rice":
        if inventory[i+2] > inventory[i+1]:
            print("Rice needs restocking!!! ")
            count = count + 1

    if inventory[i] == "eggs":
        if inventory[i+2] > inventory[i+1]:
            print("Eggs needs restocking!!! ")
            count = count + 1 
    
    if inventory[i] == "milk":
        if inventory[i+2] > inventory[i+1]:
            print("Milk needs restocking!!! ")
            count = count + 1 
    
    if inventory[i] == "bread":
        if inventory[i+2] > inventory[i+1]:
            print("Bread needs restocking!!! ")
            count = count + 1 
    
    if inventory[i] == 'chicken':
        if inventory[i+2] > inventory[i+1]:
            print("Chicken needs restocking!!! ")
            count = count + 1 
    
    if inventory[i] == 'cooking oil':
        if inventory[i+2] > inventory[i+1]:
            print('Cooking oil needs restocking!!! ')
            count = count + 1 

print(f"Total of {count} item needs restocking ")


