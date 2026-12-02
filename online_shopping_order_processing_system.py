# ONLINE SHOPPING ORDER PROCESSING SYSTEM
# DSA: Queue, Circular Queue, Linked List

# ---------- QUEUE ----------
orders = []

def place_order():
    name = input("Customer Name: ")
    product = input("Product Name: ")
    orders.append([name, product])
    print("Order Placed Successfully!")

def process_order():
    if orders:
        print("Processed Order:", orders.pop(0))
    else:
        print("No Pending Orders!")

def show_orders():
    print("Pending Orders:", orders)


# ---------- CIRCULAR QUEUE ----------
size = 3
cq = [None] * size
front = rear = -1

def add_delivery():
    global front, rear

    if (rear + 1) % size == front:
        print("Delivery Queue Full!")
        return

    item = input("Enter Delivery Name: ")

    if front == -1:
        front = 0

    rear = (rear + 1) % size
    cq[rear] = item
    print("Delivery Added!")

def process_delivery():
    global front, rear

    if front == -1:
        print("No Deliveries!")
        return

    print("Delivered:", cq[front])
    cq[front] = None

    if front == rear:
        front = rear = -1
    else:
        front = (front + 1) % size


# ---------- LINKED LIST ----------
head = None

def add_history():
    global head

    name = input("Customer Name: ")
    product = input("Product Name: ")

    node = [name, product, None]

    if head is None:
        head = node
    else:
        temp = head
        while temp[2] is not None:
            temp = temp[2]
        temp[2] = node

    print("History Added!")

def show_history():
    temp = head

    if temp is None:
        print("No Order History!")
        return

    while temp:
        print("Customer:", temp[0], "| Product:", temp[1])
        temp = temp[2]


# ---------- MAIN MENU ----------
while True:
    print("\n--- ONLINE SHOPPING SYSTEM ---")
    print("1. Place Order")
    print("2. Process Order")
    print("3. Show Orders")
    print("4. Add Delivery")
    print("5. Process Delivery")
    print("6. Add Order History")
    print("7. Show Order History")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        place_order()
    elif choice == "2":
        process_order()
    elif choice == "3":
        show_orders()
    elif choice == "4":
        add_delivery()
    elif choice == "5":
        process_delivery()
    elif choice == "6":
        add_history()
    elif choice == "7":
        show_history()
    elif choice == "8":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")