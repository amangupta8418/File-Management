import os

print("===== Advanced File Management System =====")

while True:
    print("\n1. Create File")
    print("2. Write to File")
    print("3. Read File")
    print("4. Append to File")
    print("5. Delete File")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # 1. Create File
    if choice == "1":
        filename = input("Enter file name (with extension): ")
        try:
            with open(filename, 'x') as f:
                print("File created successfully!")
        except FileExistsError:
            print("File already exists!")

    # 2. Write to File
    elif choice == "2":
        filename = input("Enter file name: ")
        data = input("Enter data to write: ")
        try:
            with open(filename, 'w') as f:
                f.write(data)
                print("Data written successfully!")
        except:
            print("Error writing file!")

    # 3. Read File
    elif choice == "3":
        filename = input("Enter file name: ")
        try:
            with open(filename, 'r') as f:
                print("\n--- File Content ---")
                print(f.read())
        except:
            print("File not found!")

    # 4. Append to File
    elif choice == "4":
        filename = input("Enter file name: ")
        data = input("Enter data to append: ")
        try:
            with open(filename, 'a') as f:
                f.write("\n" + data)
                print("Data appended successfully!")
        except:
            print("Error appending file!")

    # 5. Delete File
    elif choice == "5":
        filename = input("Enter file name: ")
        if os.path.exists(filename):
            os.remove(filename)
            print("File deleted successfully!")
        else:
            print("File does not exist!")

    # 6. Exit
    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")