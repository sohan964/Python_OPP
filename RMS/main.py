from food_item import FoodItem
from menus import Menu
from orders import Order
from restaurant import Restaurant
from users import Customer, Admin, Employee

mamar_tong = Restaurant("Mamar Tong")

def customer_menu():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone: ")
    address = input("Enter your address: ")
    
    customer = Customer(name=name, phone=phone, email=email, address=address)
    while True:
        print(f"Welcome {name}")
        print("1. View Menu")
        print("2. Add item to cart")
        print("3. View Cart")
        print("4. PayBill")
        print("5. Exit")
        
        choice = int(input("Enter your Choice: "))
        if choice ==1:
            customer.view_item(mamar_tong)
        elif choice == 2:
            item_name = input("Enter Item name: ")
            item_quantity = int(input("Enter Quantity: "))
            customer.add_to_cart(mamar_tong, item_name=item_name, item_quantity=item_quantity)
        elif choice == 3:
            customer.view_cart()
        elif choice == 4:
            customer.pay_bill()
        elif choice == 5:
            break
        else:
            print("Invalid Input")

def admin_menu():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    phone = input("Enter your phone: ")
    address = input("Enter your address: ")
    
    admin = Admin(name=name, phone=phone, email=email, address=address)
    while True:
        print(f"Welcome {name}")
        print("1. Add New Item")
        print("2. Add New Employee")
        print("3. View Employee")
        print("4. View items")
        print("5. Delete Item")
        print("6. Exit")
        
        choice = int(input("Enter your Choice: "))
        if choice ==1:
            item_name = input("Enter Item name: ")
            item_price = input("Enter Item Price: ")
            item_quantity = input("Enter Item Quantity: ")
            item = FoodItem(item_name, item_price, item_quantity)
            admin.add_new_item(mamar_tong,item)
        elif choice == 2:
            name = input("Enter name: ")
            phone = input("Enter phone:")
            email = input("Enter email:")
            designation = input("Enter designation:")
            age = input("Enter age:")
            salary = input("Enter salary:")
            address = input("Enter address:")
            
            employee = Employee( name, phone, email, address,age, designation, salary)
            admin.add_employee(mamar_tong, employee)
        elif choice == 3:
            admin.view_employee(mamar_tong)
        elif choice == 4:
            admin.view_menu(mamar_tong)
        elif choice == 5:
            item_name = print("enter item name:")
            admin.remove_item(mamar_tong, item_name)
        elif choice == 6:
            break
        else:
            print("Invalid Input")

while True:
    print("WelCome!")
    print("1. Customer")
    print("2. Admin")
    print("3. Exit")
    
    choice = int(input("enter your choice: "))
    if choice == 1:
        customer_menu()
    elif choice == 2:
        admin_menu()
    elif choice ==3:
        break
    else:
        print("invalid input")