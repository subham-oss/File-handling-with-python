

print("Welcome to the file handling project!")

while True:
    print("Please select an option:")
    print("1. Create a new file")
    print("2. Read an existing file")
    print("3. Append to an existing file")
    print("4. Delete a file")
    print("5. Exit for the program")

    option = int(input("Enter your option: "))

    if option == 1:
        create_file()
    elif option == 2:
        read_file()
    elif option == 3:
        append_file()
    elif option == 4:
        delete_file()
    elif option == 5:
        print("Thank you for using the file handling project!")
        break
    else:
        print("Invalid option. Please try again.")