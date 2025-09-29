import mysql.connector as m
def display_welcome():
    print("=" * 50)
    print(" " * 10 + "Welcome to the Canteen Management System")
    print("=" * 50)
    print("\nManage your canteen efficiently and easily!")
    print("\nMenu Options:")
    print("1. Add Item - Add a new item to the canteen menu.")
    print("2. View Items - Display all available items.")
    print("3. Take Order - Place a new order.")
    print("4. View Orders - Display all orders made.")
    print("5. Delete items - Delete items in the table")
    print("6. Update Price - Updates the prices of the item")
    print("7. Exit - Exit the system.")
 
    print("=" * 50)

def del_itemS():
    con=m.connect(host="localhost",user='root',passwd='student',database='canteen')
    c=con.cursor()
    d=input("Enter item name to delete")
    c.execute("DELETE FROM ITEMS WHERE ITEM_NAME='{}'".format(d))
    print("ITEMS DELETED SUCCESFULLY")
    con.commit()
    con.close()


def update_price():
    con=m.connect(host="localhost",user='root',passwd='student',database='canteen')
    c=con.cursor()
    g=float(input("Enter new item priceto update"))
    n=input("enter item name to update")
    c.execute("UPDATE ITEMS SET ITEM_PRICE={} WHERE Item_name='{}'".format(g,n))
    print("ITEM UPDATED SUCCESFULLY")
    con.commit()
    con.close()
    
     

def take_order():
    con=m.connect(host="localhost",user='root',passwd='student',database='canteen')
    c=con.cursor()
    while True:
        try:
            
            s=int(input("enter order id: "))
            x=int(input("enter item id: "))
            k=int(input("enter the quatity:"))
            c.execute("INSERT INTO ORDERS(order_id, item_id, quantity) VALUES ({},{},{})", (s,x,k))
            con.commit()
            c.execute("SELECT ITEM_NAMES, item_price FROM ITEMS WHERE ITEM_ID = {}", (x,))
            item_data = c.fetchone()
            if item_data:
                item_name, item_price = item_data
                total_amount = item_price * quantity
                c.execute("INSERT INTO BILL(item_id, item_name, quantity, total_amount) VALUES ({},'{}',{},{])",(x, item_name, k, total_amount))
                con.commit()
            
        
                print("="*50)
                print("ITEM_ID\t\tITEM_NAME\t\tQUANTITY\t\tTOTAL_AMOUNT")
                print("{}\t\t{}\t\t{}\t\t{}".format(item_id, item_name, quantity, total_amount))
                print("=" * 50)
                print("Order entered successfully.")
                print("=" * 50)
            else:
                print("Item not found. Please enter a valid item ID.")

                another_order = input("Do you want to make another order? (Enter 'Y' or 'N'): ")
                if another_order.upper() == 'N':
                    break
                
            
        except:
            pass

        

      
def add_items():
    con=m.connect(host="localhost",user='root',passwd='student',database='canteen')
    c=con.cursor()

    x=int(input("enter item id: "))
    y=input("enter items name: ")
    z=float(input("enter price: "))
    c.execute("INSERT INTO ITEMS VALUES({},'{}',{})".format(x,y,z))
    print("ITEMS  ADDED SUCESSFULLY")
    con.commit()
    con.close()

def view_items():
    con=m.connect(host="localhost",user='root',passwd='student',database='canteen')
    c=con.cursor()
    c.execute('Select * from items')
    data=c.fetchall()
    print("=" * 50)
    for i in data:
        p=(list(i))
        print(p[0],'\t\t',p[1],'\t\t',p[2],'\t\t')

    
    


        
def view_orders():
    con=m.connect(host="localhost",user='root',passwd='student',database='canteen')
    c=con.cursor()
    c.execute("select * from orders")
    data=c.fetchall()
    print("=" * 50)
    print("order_id","\t\t","item_id","\t\t","quantity")
    for i in data:
        p=(list(i))
        print(p[0],'\t\t',p[1],'\t\t',p[2],'\t\t')

def main():
    display_welcome()
    while True:
        choice = input("\nEnter your choice: ")

        
        if choice == '1':
            add_items()
        elif choice == '2':
            view_items()
        elif choice == '3':
            take_order()
        elif choice == '4':
            view_orders()

        elif choice=="5":
            del_itemS()

        elif choice=="6":
            update_price()
            
        elif choice == '7':
            print("Exiting... Have a nice day!")
            break
        else:
            print("Invalid choice, please try again.")
main()



