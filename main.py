# Using while loop to loop back until a condition is met
while True:
    productName = str(input("Enter the product: ")).lower()

    # Try-except to catch valueError without the code crashing
    try:
        # Collecting information from the user
        quantity = int(input("Enter the quantity: "))
        price = float(input("Enter the price: "))

        '''Using if-else to check if the quantity is above 10 and price is above 500
            if so it will give discount'''
        if quantity >= 10 and price >= 5000:
            finalPrice = price * quantity
            finalQuantity = quantity + 2

            # Printing the data the user had previously entered
            print("\n ======= Discount App ========")
            print(f"Product Name: {productName}")
            print(f"Quantity: {quantity}")
            print(f"Price: {finalPrice}")
            print(f"You have a discount of 2 additional products, so the total product is {finalQuantity}")

        else:
            print("\n ======= Discount App ========")
            print(f"Product Name: {productName}")
            print(f"Quantity: {quantity}")
            print(f"Price: {price}")
            print(f"No discount is won")

    except ValueError:
        print("Please enter a valid integer")