Age = int(input("Enter your Age : "))

if((Age >= 0) and (Age <= 10)):
    print("Ticket price : free")
elif((Age >= 11) and (Age <= 40)):
    print("Ticket Price : 1000Rs")
elif((Age >= 41) and (Age <= 65)):
    print("Ticket Price : 700Rs")
else:
    print("Ticekt Price : 500Rs")
