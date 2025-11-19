# 1. Vending Machine Program
# Build a program that:
# Displays a list of snacks and drinks with item numbers and prices.
# Asks the user to choose items by number in a loop.
# Keeps track of selected items and their prices.
# Ends when the user types “done”.
# Finally prints a receipt showing:
# List of selected items with prices
# Total cost
# Skills practiced: loops, input(), conditionals, lists/dictionaries, sum(), print formatting


# ========== Answer  ==========
# Snack and drink menu
# Dictionary storing menu items:
# Key = item number, Value = (item name, price)
menu = {
    1: ("Chips", 1.50),
    2: ("Soda", 1.00),
    3: ("Candy", 0.75),
    4: ("Water", 1.25),
    5: ("Cookies", 1.75)
}

# Print welcome message
print("Welcome to the Vending Machine!")

# Print menu header
print("Menu:")

# Loop through menu dictionary and print each item
for item_num, (item_name, price) in menu.items():
    print(item_num, ".", item_name, "- $", round(price, 2))

# List to store selected items
selected_items = []

# Start input loop
while True:
    # Ask user for choice
    choice = input("Enter item number to select (or 'done' to finish): ")

    # If user is finished, break out of loop
    if choice.lower() == 'done':
        break

    try:
        # Convert user input to integer
        item_num = int(choice)

        # Check if the number exists in the menu
        if item_num in menu:
            # Add the chosen item (tuple) to the selected_items list
            selected_items.append(menu[item_num])
            print(f"Added {menu[item_num][0]} - ${menu[item_num][1]:.2f}")
        else:
            # If item number doesn't exist
            print("Invalid item number. Please try again.")

    except ValueError:
        # Runs if the user enters something that cannot convert to int()
        print("Please enter a valid number or 'done'.")

# Print receipt header
print("\nReceipt:")

# Variable to store total price
total_cost = 0
print(selected_items)
# Loop through selected items and print each item
for item_name, price in selected_items:
    print(item_name, "- $", round(price, 2))
    total_cost += price  # Add price to total

# Print the final total
print("Total Cost: $", round(total_cost, 2))





