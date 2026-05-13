from contacts import * # Importing all functions from contacts module
# Name: Sophia Beker
# Purpose: the main driver for contacts

def main():
    contact_list = []

    while True:
        print("\nMenu")
        print("1. Print list")
        print("2. Add contact")
        print("3. Modify contact")
        print("4. Delete contact")
        print("5. Exit the program")

        choice = input("Enter your choice: ")

        if choice == "1":
            print_list(contact_list)
        elif choice == "2":
            contact_list = add_contact(contact_list)
        elif choice == "3":
            contact_list = modify_contact(contact_list)
        elif choice == "4":
            contact_list = delete_contact(contact_list)
        elif choice == "5":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()