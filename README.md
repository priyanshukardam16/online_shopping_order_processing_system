# Online Shopping Order Processing System
A simple console-based Online Shopping Order Processing System developed using Python. This project demonstrates three fundamental Data Structures: Queue, Circular Queue, and Linked List.
1. Project Overview
The Online Shopping Order Processing System manages customer orders and deliveries using different data structures.
The project allows users to:

Place new shopping orders.
Process pending orders.
View all pending orders.
Add deliveries to a circular queue.
Process deliveries.
Maintain order history using a linked list.
View complete order history.

2. Technologies Used

Programming Language: Python
Interface: Command Line / Console
Data Structures: Queue, Circular Queue, Linked List
Programming Approach: Procedural Programming (Without OOP)

3. Data Structures Implemented
A. Queue
Queue follows the FIFO (First In, First Out) principle.
Operations:

append() – Adds a new order at the end.
pop(0) – Removes the oldest order from the beginning.

Purpose: Managing customer shopping orders.
B. Circular Queue
Circular Queue is implemented using a fixed-size Python list.
Operations:

Adds delivery details.
Checks whether the queue is full.
Processes deliveries from the front.
Reuses empty positions through circular indexing.

Purpose: Managing delivery processing.
C. Linked List
Linked List is implemented manually using Python lists as nodes.
Each node contains:

Customer Name
Product Name
Next Node Reference

Operations:

Creates new nodes.
Connects nodes.
Traverses the linked list to display order history.

Purpose: Maintaining customer order history.
4. Project Features

Place Order
Process Order
Show Pending Orders
Add Delivery
Process Delivery
Add Order History
Show Order History
Exit

5. How to Run the Project
Step 1: Install Python on your computer.
Step 2: Save the project code in a file named:
shopping_system.py
Step 3: Open the terminal or command prompt in the project folder.
Step 4: Execute the following command:
python shopping_system.py

Step 5: Select the desired option from the main menu.
6. Project Structure
Online-Shopping-System/
│
├── shopping_system.py
└── README.md

7. Sample Output
--- ONLINE SHOPPING SYSTEM ---

1. Place Order
2. Process Order
3. Show Orders
4. Add Delivery
5. Process Delivery
6. Add Order History
7. Show Order History
8. Exit

Enter Choice: 1

Customer Name: Rahul
Product Name: Laptop

Order Placed Successfully!

8. Learning Outcomes
Through this project, we learn:

Implementation of Queue using Python lists.
FIFO operations in order processing.
Circular Queue implementation using front and rear pointers.
Memory-space reuse through circular indexing.
Creation and traversal of Linked Lists.
Development of a menu-driven console application.
Practical application of fundamental DSA concepts.

9. Future Enhancements

Add order ID and customer details.
Implement order cancellation.
Add product quantity and price management.
Implement order searching.
Save order records permanently using file handling.
Add delivery status tracking.

10. Conclusion
The Online Shopping Order Processing System demonstrates the practical implementation of Queue, Circular Queue, and Linked List using Python without Object-Oriented Programming concepts.
It provides a basic understanding of how data structures can be used in real-world applications such as online shopping and delivery management.

Project Type: Academic DSA Mini Project
Language: Python
Interface: Console-Based
OOP Concepts: Not Used
