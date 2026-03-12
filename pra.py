'''4. Simple Billing System 
Question:
Write a menu driven Python program for a Simple Billing System.
===== SIMPLE BILLING SYSTEM =====
1. Add Product
2. View Products
3. Generate Bill
4. Search Product
5. Exit
Description
•	Add Product – Enter product name and price.
•	View Products – Display all available products.
•	Generate Bill – Ask quantity and calculate total price.
•	Search Product – Search product by name.
'''

class Bill_system:
    def __init__(self,add_product, view_product, generate_bill, search_product):
        self.a_pro = add_product
        self.v_pro = view_product
        self.G_bill = generate_bill
        self.s_pro = search_product

class add_product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        print(f"you have added {self.name} and price is {self.price}")
obj_pro = add_product()


        

choice = input("Enter your choice: ")
if choice == "1":
    
elif choice == "2":
    print("\nview product")
elif choice == "3":
    print("\nGenerate bill")
elif choice == "4":
    print("\nSearch Product")
else:
    exit
    