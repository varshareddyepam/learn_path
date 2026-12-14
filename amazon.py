
# Global variable
total_orders = 100


def amazon_order(customer_name):

    # Local variables
    order_id = 501
    product = "Laptop"
    price = 55000

    # Access and modify global variable
    global total_orders
    total_orders += 1

    # Enclosing function variable
    order_status = "Order Placed"

    print("\n--- Amazon Order Details ---")
    print("Customer:", customer_name)
    print("Order ID:", order_id)
    print("Product:", product)
    print("Price:", price)
    print("Total Orders:", total_orders)

    # Inner function
    def update_order():

        # Modify enclosing function variable
        nonlocal order_status

        order_status = "Shipped"

        print("Updated Order Status:", order_status)

    update_order()

    print("Final Order Status:", order_status)


# Function calls
amazon_order("Varsha")
amazon_order("Rahul")

print("\nTotal Amazon Orders:", total_orders)
