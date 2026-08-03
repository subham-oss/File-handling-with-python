# 📂 Python File Handling CRUD Project

A simple Python project that demonstrates **CRUD (Create, Read, Update, Delete)** operations on files using Python's built-in file handling capabilities and the `pathlib` module.

This project provides a menu-driven command-line interface that allows users to create, read, update, append, and delete files while performing basic validation and error handling.

---

## ✨ Features

- 📄 Create a new file
- 📖 Read the contents of an existing file
- ✏️ Update (overwrite) file contents
- ➕ Append new content to an existing file
- 🗑️ Delete a file
- 📋 Display all files in the current directory
- ✅ Validate file names with extensions
- ⚠️ Basic exception handling
- 🔒 Prevents deletion of the main project file (`file_handling.py`)

---

## 🛠️ Technologies Used

- Python 3.x
- pathlib
- File I/O

---

## 📂 Project Structure

```
.
├── file_handling.py
├── README.md
└── (Generated files)
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system

### Clone the Repository

```bash
git clone https://github.com/subham-oss/File-handling-with-python
```

### Navigate to the Project Folder

```bash
cd python-file-handling
```

### Run the Program

```bash
python file_handling.py
```

---

## 📖 Menu Options

```
Welcome to the file handling project!

1. Create a new file
2. Read an existing file
3. Update an existing file
4. Append to an existing file
5. Delete a file
6. Exit
```

---

## 📌 Functionality

### 📄 Create File

- Lists all files in the current directory.
- Creates a new file with the specified extension.
- Writes user-provided content into the file.
- Prevents duplicate file creation.

---

### 📖 Read File

- Displays all available files.
- Reads and prints the content of the selected file.

---

### ✏️ Update File

- Displays current file contents.
- Replaces the existing content with new content.

---

### ➕ Append to File

- Adds new content to the end of an existing file.
- Preserves previous file contents.

---

### 🗑️ Delete File

- Deletes the selected file.
- Prevents accidental deletion of `file_handling.py`.

---

## 📷 Example

```
Please select an option:

1. Create a new file
2. Read an existing file
3. Update an existing file
4. Append to an existing file
5. Delete a file
6. Exit

Enter your option: 1

Enter the name of the file to create:
notes.txt

Enter the content to write to the file:
Hello World

The file 'notes.txt' has been created successfully.
```

---

## 🎯 Learning Objectives

This project helps beginners understand:

- Python file handling
- Reading and writing files
- Appending file content
- Deleting files
- Exception handling
- Using the `pathlib` module
- Menu-driven Python programs
- CRUD operations

---

## 📚 Concepts Used

- Functions
- Loops
- Conditional Statements
- Exception Handling
- File Operations
- pathlib Module
- User Input

---

## 🔮 Future Improvements

- Search files by name
- Rename files
- Copy files
- Move files
- Multi-line text support
- File size display
- File extension filtering
- Colored terminal output
- GUI version using Tkinter

---

## 🤝 Contributing

Contributions are welcome!

Feel free to fork this repository and submit a pull request with improvements.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Subham Chakraborty**

GitHub: https://github.com/subham-oss

---

⭐ If you found this project useful, consider giving it a star!