# Ask the user for pizza size
pizza_size = input("Enter pizza size (small or large): ").lower()

# Ask the user if they want extra toppings
extra_toppings = input("Do you want extra toppings? (yes or no): ").lower()

# Determine number of toppings
if extra_toppings == "yes":
    number_of_toppings = int(input("How many toppings would you like? "))
else:
    number_of_toppings = 0

# Ask for delivery distance
delivery_distance = float(input("Enter delivery distance in miles: "))

# Determine pizza base cost
if pizza_size == "small":
    base_cost = 8
elif pizza_size == "large":
    base_cost = 12
else:
    print("Invalid pizza size.")
    base_cost = 0

# Calculate toppings cost
topping_cost = number_of_toppings * 1

# Calculate delivery fee
if delivery_distance <= 5:
    delivery_fee = 2
else:
    extra_miles = delivery_distance - 5
    delivery_fee = 2 + extra_miles

# Calculate total cost
total_cost = base_cost + topping_cost + delivery_fee

# Display order summary
print(f"\nPizza Size: {pizza_size}")
print(f"Toppings Cost: ${topping_cost:.2f}")
print(f"Delivery Fee: ${delivery_fee:.2f}")
print(f"Total Cost: ${total_cost:.2f}")

