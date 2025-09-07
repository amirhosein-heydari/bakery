
names = ["Sangak Bread", "Barbari Bread", "Taftoon Bread", "Lavash Bread", "Barley Bread"]

prices = [15000, 12000, 8000, 5000, 20000]

total = 0

while True:
    
    print("Menu:")
    print("1.", names[0], "-", prices[0])
    print("2.", names[1], "-", prices[1])
    print("3.", names[2], "-", prices[2])
    print("4.", names[3], "-", prices[3])
    print("5.", names[4], "-", prices[4])

    choice = int(input("Enter bread number: "))

    if choice == 1:
        print("You chose", names[0], "Price:", prices[0])
        total = total + prices[0]
    elif choice == 2:
        print("You chose", names[1], "Price:", prices[1])
        total = total + prices[1]
    elif choice == 3:
        print("You chose", names[2], "Price:", prices[2])
        total = total + prices[2]
    elif choice == 4:
        print("You chose", names[3], "Price:", prices[3])
        total = total + prices[3]
    elif choice == 5:
        print("You chose", names[4], "Price:", prices[4])
        total = total + prices[4]
    else:
        print("Wrong number!")

    more = input("Do you want more bread? (yes/no): ")
    if more == "no":
        break

print("Your total is:", total, "Tomans")
