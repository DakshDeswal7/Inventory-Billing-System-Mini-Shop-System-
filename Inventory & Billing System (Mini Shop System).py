products = []
total_revenue = 0

def add_product():
    product_id = input("Enter Product ID:")
    name = input("Enter Product Name:")
    price = float(input("Enter Product Price:"))
    stock = int(input("Enter Product Stock:"))

    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "stock": stock
    }

    products.append(product)
    print("Product Added Successfully")

def view_products():
    if not products:
        print("No Products Available")
        return
    
    for product in products:
        print("-" * 30)
        print("ID:", product["id"])
        print("Name:", product["name"])
        print("Price:", product["price"])
        print("Stock:", product["stock"])

def create_bill():
    global total_revenue

    bill_total = 0

    while True:
        product_id = input("Enter Product Id to buy (or 'done' to finish): ")

        if product_id.lower() == "done":
            break

        for product in products:
            if product["id"] == product_id:
                quantity = int(input("Enter Quantity: "))

                if quantity <= product["stock"]:
                    cost = quantity * product["price"]
                    product["stock"] -= quantity
                    bill_total += cost
                    print("Add to bill. cost", cost)
                else:
                    print("Not enough Stock")
                break
            else:
                print("Product Not Found")

        total_revenue += bill_total
        print("Total Bill: ", bill_total)

def view_revenue():
    print("Total Revenue Earned: ", total_revenue)

def delete_product():
    product_id = input("Enter Product ID to Delete: ")

    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            print("Product Deleted")
            break

    print("Product Not Found")

def menu():
    while True:
        print("\n--- Inventory and Billing System ---")
        print("1. Add Product")
        print("2. View Products")
        print("3. Create Bill")
        print("4. View Revenue")
        print("5. Delete Product")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_product()
        if choice == "2":
            view_products()
        if choice == "3":
            create_bill()
        if choice == "4":
            view_revenue()
        if choice == "5":
            delete_product()
        if choice == "6":
            print("Exiting Program")
        break
    
    else:
        print("Invalit Option")

