# =========================================
#           FOOD ORDER SYSTEM
# =========================================

# Collect customer information
customer_name = input("Enter your name: ")
phone_number = input("Enter your phone number: ")
delivery_location = input("Enter delivery location: ")

# Collect order information
food_ordered = input("Enter food ordered: ")
drink_ordered = input("Enter drink ordered: ")
portion_size = input("Enter portion size (Small/Medium/Large): ")
number_of_portions = input("Enter number of portions: ")

# Bonus: Collect additional information
special_instructions = input("Enter any special instructions (or type 'None'): ")
delivery_method = input("Enter delivery method (Pickup/Delivery): ")

# =========================================
# Display Order Summary
# =========================================

print()
print("========================================")
print("========== FOOD ORDER SUMMARY  =========")
print("========================================")
print()

print("Customer Name:     " + customer_name)
print("Food:              " + food_ordered)
print("Drink:             " + drink_ordered)
print("Portion Size:      " + portion_size)
print("Quantity:          " + number_of_portions)
print("Location:          " + delivery_location)
print("Phone Number:      " + phone_number)

# Bonus fields in summary
print("Special Instructions: " + special_instructions)
print("Delivery Method:      " + delivery_method)

print()
print("========================================")

# String concatenation for confirmation message
confirmation = "Hello " + customer_name + ", your order for " + number_of_portions + " " + portion_size + " portions of " + food_ordered + " has been received."

print(confirmation)
print()
print("Thank you, " + customer_name + "!")
print("Your order has been received.")
print("========================================")