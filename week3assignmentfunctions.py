# 1. Defining the function
def calculate_discount(price, discount_percent):
    # Checking if discount is 20% or more
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price

# 2. Prompting the user for inputs
try:
    price = float(input("Enter the original price of the item (Ksh): "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculating the final price
    final_price = calculate_discount(price, discount_percent)

    # Printing the result
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: Ksh {final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: Ksh {final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values.")
