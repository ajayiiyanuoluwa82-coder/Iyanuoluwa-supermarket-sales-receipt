print("WELCOME TO IY'S GADGET STORE")

# TASK 1: COLLECT CUSTOMER INFORMATION

customer_name = input("Enter customer's full name: ")
product_name = input("Enter product name: ")
unit_price = float(input("Enter product unit price: "))
quantity = int(input("Enter quantity: "))


# TASK 2: PERFORM ARITHMETIC OPERATIONS

subtotal = unit_price * quantity

if quantity >= 5:
    discount = subtotal * 0.10
else:
    discount = 0

final_amount = subtotal - discount

quantity_remainder = quantity % 2

double_quantity_price = unit_price ** 2

items_per_group = quantity // 2


# TASK 3: APPLY CONDITIONAL STATEMENTS

if quantity_remainder == 0:
    quantity_type = "Even"
else:
    quantity_type = "Odd"


if final_amount >= 100000:
    purchase_category = "Premium Purchase"
else:
    purchase_category = "Regular Purchase"


# TASK 4: APPLY LOGICAL OPERATORS

membership_status = input("Do you have a special membership card? (yes/no): ")

membership_status = membership_status.lower()

has_membership = membership_status == "yes"

no_membership = not has_membership

if (final_amount >= 50000 and quantity >= 3) or has_membership:
    free_delivery = "Eligible for free delivery"
else:
    free_delivery = "Not eligible for free delivery"


# TASK 5: GENERATE SALES RECEIPT

print("\n========== SALES RECEIPT ==========")

print(f"Store Name: IY'S GADGET STORE")
print(f"Customer Name: {customer_name}")
print(f"Product Purchased: {product_name}")
print(f"Unit Price: ₦{unit_price:,.2f}")
print(f"Quantity Purchased: {quantity}")

print("-----------------------------------")

print(f"Subtotal: ₦{subtotal:,.2f}")
print(f"Discount Received: ₦{discount:,.2f}")
print(f"Final Amount Payable: ₦{final_amount:,.2f}")

print("-----------------------------------")

print(f"Quantity Classification: {quantity_type}")
print(f"Double Quantity Price: ₦{double_quantity_price:,.2f}")
print(f"Items Per Group of 2: {items_per_group}")
print(f"Purchase Category: {purchase_category}")
print(f"Membership Status: {has_membership}")
print(f"Free Delivery: {free_delivery}")

print("===================================")
print("THANK YOU FOR SHOPPING WITH US!")