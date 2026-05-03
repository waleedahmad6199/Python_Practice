import os
from pathlib import Path

class FileCRUD:

    MAX_OPTIONS = 5 # Maximum options available from which the user can choose from

    def __init__(self):
        pass

    # Gets the choice of user from the initial options given
    def get_choice(self, max_option):
        while True:
            try:
                choice = int(input("Enter your choice: "))
                if choice in range(1, max_option + 1):
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 1 and 5.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    # Reads the content of the file and prints it to the console. It also lists all the .txt files in the current directory and allows the user to choose which file to read.
    def file_read(self):

        path = Path('')
        file_list = list(path.glob('*.txt'))
        for i in range(len(file_list)):
            print(f"{i + 1}. {file_list[i].name}")

        try:
            file_choice = int(input("Enter file number you want to open: "))
            if file_choice in range(1, len(file_list) + 1):
                with open(file_list[file_choice - 1], "r") as file:
                    print(file.read())
            else:
                print("Invalid file number.")

        except Exception as err:
            print(f"{err}")
            return

    # Creates a new file with the name provided by the user and writes the text entered by the user into the file.
    def file_create(self):

        file_name = input("Enter file name: ") + ".txt"
        with open(file_name, "w") as file:
            file.write(input("Enter your text: "))


    def file_update(self):

        path = Path('')
        file_list = list(path.glob('*.txt'))
        for i in range(len(file_list)):
            print(f"{i + 1}. {file_list[i].name}")

        try:
            file_choice = int(input("Enter file number you want to update: "))
            if file_choice in range(1, len(file_list) + 1):
                with open(file_list[file_choice - 1], "a") as file:
                    file.write(input("Enter your text: "))
            else:
                print("Invalid file number.")

        except Exception as err:
            print(f"{err}")
            return

    # Deletes the content of the file by opening it in write mode and writing an empty string to it.
    def file_delete(self):

        path = Path('')
        file_list = list(path.glob('*.txt'))
        for i in range(len(file_list)):
            print(f"{i + 1}. {file_list[i].name}")

        try:
            file_choice = int(input("Enter file number you want to delete: "))
            if file_choice in range(1, len(file_list) + 1):
                    while True:
                        confirm_del = str(input("Are you sure you want to delete this file? (y/n): "))
                        if confirm_del not in ['y', 'n']:
                            print("Invalid input. Please enter 'y' or 'n'.")
                        else:
                            break

                    if confirm_del.lower() == 'y':
                        os.remove(file_list[file_choice - 1])
                        print(f"File '{file_list[file_choice - 1].name}' deleted successfully.")
                    else:
                        print("File deletion cancelled.")
            else:
                print("Invalid file number.")

        except Exception as err:
            print(f"{err}")
            return



if __name__ == "__main__":

    obj = FileCRUD()

    while True:

        print("\n1. Read\n2. Create\n3. Update\n4. Delete\n5. Exit")

        choice = obj.get_choice(obj.MAX_OPTIONS)

        match choice:
            case 1:
                obj.file_read()
            case 2:
                obj.file_create()
            case 3:
                obj.file_update()
            case 4:
                obj.file_delete()
            case 5:
                break