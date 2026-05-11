print("====================================")
print(" SMALL BUSINESS SALES CALCULATOR ")
print("====================================")

# Loop to allow the program run multiple times
again = "yes"

while again.lower() == "yes":

    # Getting product details from the user
    product_name = input("Enter product name: ")

    price = float(input("Enter price of product: "))

    quantity = int(input("Enter quantity sold: "))

    # Calculating total sales
    total_sales = price * quantity

    # Checking if customer qualifies for discount
    if total_sales >= 500:
        discount = total_sales * 0.10
        print("10% discount has been applied.")
    else:
        discount = 0
        print("No discount applied.")

    # Calculating final amount after discount
    final_amount = total_sales - discount

    # Displaying results
    print("\n========== SALES RECEIPT ==========")
    print("Product Name :", product_name)
    print("Price        :", price)
    print("Quantity     :", quantity)
    print("Total Sales  :", total_sales)
    print("Discount     :", discount)
    print("Final Amount :", final_amount)
    print("===================================\n")

    # Asking user if they want to continue
    again = input("Do you want to calculate another sale? (yes/no): ")

print("\nThank you for using the Sales Calculator.")