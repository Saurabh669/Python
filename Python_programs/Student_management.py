class studennt_management:

    print("======Student Management System======")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice==1:
        print("add selected student")
    elif choice == 2:
        print("View Students Selected")

    elif choice == 3:
        print("Search Student Selected")

    elif choice == 4:
        print("Exiting Program...")
        break
    else:
        print("Invalid choice")