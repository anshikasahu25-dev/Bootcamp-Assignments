#  13 assigmnet/   Homework - Manage store order and inventory


# Prices dictionary
Prices = {
    "Apple": 50,
    "Banana": 20,
    "Milk": 60,
    "Bread": 40,
    "Eggs": 70
}

# Out of stock items
out_of_stock = {"Milk", "Eggs"}

# Customer orders
Order = [
    ["Apple", "Banana"],
    ["Milk", "Bread"],
    ["Apple", "Eggs"],
    ["Banana", "Bread"]
]

# Calculate total order value
total = 0

for order in Order:
    print("\nProcessing order:", order)

    for item in order:
        if item in out_of_stock:
            print(item, "is unavailable")
        else:
            price = Prices[item]
            total += price
            print(item, "Price:", price)

print("\nFinal order value:", total)
