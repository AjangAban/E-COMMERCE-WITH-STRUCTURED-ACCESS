
# E-COMMERCE SYSTEM USING CONTROL STRUCTURES

print("===== LOGIN SYSTEM =====")

# Login credentials input

username = input("Enter Username: ")
password = input("Enter Password: ")

role = ""

# LOGIN VALIDATION

if username == "admin" and password == "admin123":
    role = "Admin"

elif username == "customer" and password == "cust123":
    role = "Customer"

elif username == "cashier" and password == "cash123":
    role = "Cashier"

else:
    print("Invalid Login Credentials!")
    exit()

# ACCESS LEVELS

print("\nLogin Successful!")
print("Logged in as:", role)

if role == "Admin":
    print("Access Level: Full System Access")

elif role == "Customer":
    print("Access Level: Purchase Products Only")

else:
    print("Access Level: Payment Processing")

# E-COMMERCE CHECKOUT

print("\n===== E-COMMERCE CHECKOUT =====")

subtotal = float(input("Enter Product Subtotal: "))

coupon = input("Enter Coupon Code: ")

location = input(
    "Enter Location (UGANDA/KENYA/TANZANIA): "
).upper()

discount = 0
tax_rate = 0

# DISCOUNT LEVELS BASED ON SUBTOTAL

if subtotal >= 500000:
    discount = 0.20  # 20%

elif subtotal >= 200000:
    discount = 0.10  # 10%

elif subtotal >= 100000:
    discount = 0.05  # 5%

else:
    discount = 0

# COUPON VALIDATION (NESTED CONDITIONS)

if coupon.upper() == "SAVE10":

    # Nested if statement
    if subtotal >= 100000:
        discount += 0.10
        print("Coupon Applied Successfully!")

    else:
        print("Coupon valid but subtotal too low.")

elif coupon.upper() == "WELCOME":
    discount += 0.05
    print("Welcome Coupon Applied!")

else:
    print("Invalid Coupon Code.")

# TAX RATE BASED ON LOCATION

if location == "UGANDA":
    tax_rate = 0.18

elif location == "KENYA":
    tax_rate = 0.16

elif location == "TANZANIA":
    tax_rate = 0.15

else:
    print("Invalid Location!")
    exit()

# FINAL PRICE CALCULATIONS

discount_amount = subtotal * discount

after_discount = subtotal - discount_amount

tax_amount = after_discount * tax_rate

final_price = after_discount + tax_amount

# DISPLAY RECEIPT

print("\n===== RECEIPT =====")

print("Subtotal:", subtotal)

print("Discount Applied:", discount * 100, "%")

print("Discount Amount:", discount_amount)

print("Tax Rate:", tax_rate * 100, "%")

print("Tax Amount:", tax_amount)

print("Final Price:", final_price)