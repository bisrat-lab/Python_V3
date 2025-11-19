# 2. Simple Grocery Cart Checkout
# Write a program that:
# Has a predefined dictionary of groceries with prices.
# Lets the user “add” items by typing their names.
# For each valid item, asks for the quantity.
# Keeps adding to the cart until the user types "checkout".
# Displays a final bill: each item, quantity, subtotal, and total.
# Skills practiced: dictionaries, loops, input(), math operations, formatting, error handling
# Predefined grocery items with prices
# -----------------------------
# Predefined grocery dictionary
# Key = item name, Value = price per unit
groceries = {
    "apple": 0.5,
    "banana": 0.3,
    "milk": 1.2,
    "bread": 2.0,
    "eggs": 0.2
}

print("Welcome to the Grocery Store!")
print("Available items and prices:")
for item, price in groceries.items():
    print(item, "- $", round(price, 2))

# Cart will store items and quantities
# Format: cart[item_name] = quantity
cart = {}

while True:
    # Ask user to add an item
    item = input("\nEnter item to add (or 'checkout' to finish): ")

    # Stop adding items
    if item.lower() == "checkout":
        break

    # Check if item exists in groceries
    if item in groceries:
        # Ask for quantity
        qty_input = input("Enter quantity for " + item + ": ")
        try:
            quantity = int(qty_input)
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid number.")
            continue

        # Add quantity to cart (if item already in cart, add to existing)
        if item in cart:
            cart[item] += quantity
        else:
            cart[item] = quantity

        print(f"Added {quantity} x {item} to your cart.")
    else:
        print("Item not found. Please choose from the available items.")

# Print final bill
print(cart)
print("\n===== FINAL BILL =====")
total = 0
print("Item\tQuantity\tPrice\tSubtotal")
for item, quantity in cart.items():
    price = groceries[item]
    subtotal = price * quantity
    total += subtotal
    print(f"{item}\t{quantity}\t\t${round(price,2)}\t${round(subtotal,2)}")

print("------------------------------")
print("TOTAL: $", round(total, 2))
print("Thank you for shopping with us!")
