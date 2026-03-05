# Restaurant Order Simulation
# Objective: Simulate a restaurant ordering system, The user selects a food item, Program shows the price, And calculates the total bill.

print("Welcome To The Restaurant")
print("Menu")
print("1: Sandwhich - $6")
print("2: Burger - $4")
print("3: Pizza - $10")

# User Choice

choice = int(input("Enter Your Chocie(1-3):"))

# Process Order

if choice == 1:
    price = 6
    print("You Ordered Sandwhich")
    print("Total Bill: $", price)

elif choice == 2:
    price = 4
    print("You Ordered Burger")
    print("Total Bill: $", price)

elif choice == 3:
    price = 10
    print("You Ordered Pizza")
    print("Total Bill: $", price)
