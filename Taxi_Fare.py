Trip = [1.5,14,5.0,22,12.0,3,8.5,10,2.0,23]


for i in range(0,len(Trip),2):
    fare = 0 
    New_trip = 0

    if Trip[i] < 2.0:
        fare = Trip[i] * 150

    if Trip[i] >= 2.0:
        New_trip = Trip[i] - 2
        fare = 2 * 150
    
    if Trip[i] <= 10.0:
        if New_trip > 8.0:
            fare = fare + 8 * 35
            New_trip = New_trip - 8
        else:
            fare = fare + New_trip * 35
    
    if Trip[i] > 10:
        fare = fare + New_trip * 28
    
    if Trip[i+1] >= 22 or Trip[i+1] <= 5:
        fare = fare + 10/100 * fare
    
    print(f'For the distance {Trip[i]} the total fare is {fare}')
