from pathlib import Path


#create a read all file names function which will read all the file names in the current directory
def readAllFilesName():
    path=Path('.')
    for entry in path.iterdir():
        if entry.is_file():
            print(entry)
        

# create a new file function
def create_file():
    readAllFilesName()
    try:
        file_name = input("Enter the name of the file to create: ")
        if Path(file_name).suffix:  
            file_path = Path(file_name)
            if file_path.exists():
                print(f"The file '{file_name}' already exists.")
            else:
                content = input("Enter the content to write to the file: ")
                with open(file_name, 'w') as file:
                    file.write(content)
                print(f"The file '{file_name}' has been created successfully.")
        else:
            raise ValueError("File name must include an extension (e.g., 'example.txt').")
    except Exception as e:
        print(f"An error occurred while creating the file: {e}")


# create a read file function
def read_file():
    readAllFilesName()
    try:
        file_name = input("Enter the name of the file to read: ")
        if Path(file_name).exists():
            with open(file_name, 'r') as file:
                content = file.read()
                print(f"Content of '{file_name}':\n{content}")
        else:
            print(f"The file '{file_name}' does not exist.")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")


# create an update file function
def update_file():
    readAllFilesName()
    try:
        file_name = input("Enter the name of the file to update: ")
        if Path(file_name).exists():
            with open(file_name, 'r') as file:
                content = file.read()
            print(f"Content of '{file_name}':\n{content}")
            new_content = input("Enter the new content for the file: ")
            with open(file_name, 'w') as file:
                file.write(new_content)
            print(f"The file '{file_name}' has been updated successfully.")
        else:
            print(f"The file '{file_name}' does not exist.")
    except Exception as e:
        print(f"An error occurred while updating the file: {e}")


# create an append to file function
def append_to_file():
    readAllFilesName()
    try:
        file_name = input("Enter the name of the file to append to: ")
        if Path(file_name).exists():
            with open(file_name, 'a') as file:
                new_content = input("Enter the content to append to the file: ")
                file.write(new_content)
            print(f"The content has been appended to the file '{file_name}'.")
        else:
            print(f"The file '{file_name}' does not exist.")
    except Exception as e:
        print(f"An error occurred while appending to the file: {e}")


# create a delete file function
def delete_file():
    readAllFilesName()
    try:
        file_name = input("Enter the name of the file to delete: ")
        if file_name == "file_handling.py":
            print("You cannot delete the main file of the project.")
            return
        if Path(file_name).exists():
            Path(file_name).unlink()
            print(f"The file '{file_name}' has been deleted successfully.")
        else:
            print(f"The file '{file_name}' does not exist.")
    except Exception as e:
        print(f"An error occurred while deleting the file: {e}")


# main function to run the file handling project
print("Welcome to the file handling project!")

while True:
    print("Please select an option:")
    print("1. Create a new file")
    print("2. Read an existing file")
    print("3. Update an existing file")
    print("4. Append to an existing file")
    print("5. Delete a file")
    print("6. Exit for the program")

    option = int(input("Enter your option: "))

    if option == 1:
        create_file()
    elif option == 2:
        read_file()
    elif option == 3:
        update_file()
    elif option == 4:
        append_to_file()
    elif option == 5:
        delete_file()
    elif option == 6:
        print("Thank you for using the file handling project!")
        break
    else:
        print("Invalid option. Please try again.")