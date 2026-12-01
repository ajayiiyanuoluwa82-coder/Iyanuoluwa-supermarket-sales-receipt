# IYANU'S FLORAL & EVENT COLLECTION 
# CUSTOMER PURCHASE MANAGEMENT SYSTEM

print("======================================")
print("       WELCOME TO IYANU'S FLORAL & EVENT COLLECTION")
print("======================================")

# Customer Information

customer_name = input("Enter customer's full name: ")

account_balance = float(input("Enter account balance: "))

membership_status = input(
    "Do you have a membership card? (True/False): "
).lower() == "true"

# Variables for keeping records

total_amount = 0
total_quantity = 0
purchase_details = ""
number_of_purchases = 0

# WHILE LOOP: Allow customer to make purchases

another_purchase = "yes"

while another_purchase == "yes":

    print("\nEnter purchase details")

    number_of_products = int(
        input("How many different products do you want to buy? ")
    )

    # FOR LOOP: Collect multiple products

    for product in range(number_of_products):

        print("\nProduct", product + 1)

        product_name = input("Enter product name: ")

        unit_price = float(input("Enter unit price: "))

        quantity = int(input("Enter quantity: "))

        # Calculate subtotal

        subtotal = unit_price * quantity

        # Calculate running total

        total_amount = total_amount + subtotal

        total_quantity = total_quantity + quantity

        # Save product details for receipt

        purchase_details = purchase_details + (
            f"\nProduct Name: {product_name}\n"
            f"Unit Price: ₦{unit_price:,.2f}\n"
            f"Quantity: {quantity}\n"
            f"Subtotal: ₦{subtotal:,.2f}\n"
            "--------------------------------------\n"
        )

    number_of_purchases = number_of_purchases + 1

    another_purchase = input(
        "\nDo you want to make another purchase? (yes/no): "
    ).lower()

# ARITHMETIC OPERATIONS

# Discount calculation

if total_quantity >= 5:
    discount = total_amount * 0.10
else:
    discount = 0

final_amount = total_amount - discount

# Purchase category

if total_amount >= 100000:
    purchase_category = "Premium Purchase"
else:
    purchase_category = "Regular Purchase"

# Payment verification

if account_balance > final_amount:
    payment_status = "Payment Successful"
    remaining_balance = account_balance - final_amount

elif account_balance == final_amount:
    payment_status = "Payment Successful"
    remaining_balance = 0

else:
    payment_status = "Insufficient Balance"
    remaining_balance = account_balance

# Delivery eligibility

if (final_amount >= 50000 and total_quantity >= 3) or membership_status:
    delivery_status = "Eligible for Free Delivery"
else:
    delivery_status = "Not Eligible for Free Delivery"

# Even or odd quantity

if total_quantity % 2 == 0:
    quantity_type = "Even"
else:
    quantity_type = "Odd"

# Exponentiation

if number_of_purchases > 0:
    price_square = unit_price ** 2
else:
    price_square = 0

# Floor division

groups_of_two = total_quantity // 2

# GENERATE SALES RECEIPT

print("\n\n")
print("======================================")
print("          IYANU'S FLORAL & EVENT COLLECTION")
print("            SALES RECEIPT")
print("======================================")

print(f"Customer Name: {customer_name}")
print(f"Membership Status: {membership_status}")

print("--------------------------------------")
print("PRODUCT DETAILS")
print("--------------------------------------")

print(purchase_details)

print(f"Number of Shopping Sessions: {number_of_purchases}")
print(f"Total Number of Items: {total_quantity}")

print("--------------------------------------")
print("PAYMENT SUMMARY")
print("--------------------------------------")

print(f"Total Purchase Amount: ₦{total_amount:,.2f}")
print(f"Discount Received: ₦{discount:,.2f}")
print(f"Final Amount Payable: ₦{final_amount:,.2f}")

print("--------------------------------------")
print("PAYMENT INFORMATION")
print("--------------------------------------")

print(f"Payment Status: {payment_status}")
print(f"Original Account Balance: ₦{account_balance:,.2f}")
print(f"Remaining Account Balance: ₦{remaining_balance:,.2f}")

print("--------------------------------------")
print("ADDITIONAL INFORMATION")
print("--------------------------------------")

print(f"Purchase Category: {purchase_category}")
print(f"Delivery Status: {delivery_status}")
print(f"Quantity Classification: {quantity_type}")
print(f"Complete Groups of Two: {groups_of_two}")
print(f"Square of Last Product Price: ₦{price_square:,.2f}")

print("======================================")
print("       THANK YOU FOR SHOPPING!")
print("======================================")