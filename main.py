from db.db_connection import DBConnection
from lib.ProducttManagementLib import ProductManagementLib

# def main ():
#     db1 = DBConnection()  #same object
#     db2 = DBConnection()  #same object
#     print(db1)
#     print(db2)
#     #Get connection from Singleton
#     conn = DBConnection().get_connection()


# if __name__ =="__main__":
#     main()
def main():

    while True:
        print("\n=====PRODUCT MANAGEMNET MENU======")
        print("1. ADD PRODUCT")
        print("2. DISPLAY ALL PRODUCT")
        print("3. UPDATE PRODUCT")
        print("4. SEARCH PRODUCT BY ID")
        print("5. DISABLE PRODUCT")
        print("6. APPLY GST")
        print("7. EXIT")
        choice = input("Enter your choice:")
        if choice == "1":
            ProductManagementLib.add_product()
        elif choice =="2":
            ProductManagementLib.display_all()
        elif choice =="3":
            ProductManagementLib.update_product()
        elif choice =="4":
            ProductManagementLib.search_product()
        elif choice =="5":
            ProductManagementLib.disable_product()
        elif choice =="6":
            ProductManagementLib.apply_gst_to_product()
        elif choice =="7":
            break
        else:
            print("Invalid choice, try again!!!")

            
if __name__ =="__main__":
    main()