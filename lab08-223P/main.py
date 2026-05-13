from contacts import Contacts

def print_menu():
    print("\n===== Tuffy Titan Contact List =====")
    print("1. Add contact")
    print("2. Modify contact")
    print("3. Delete contact")
    print("4. Print contact list")
    print("5. Send message")
    print("6. Set contact filename")
    print("7. Exit")

def main():
    contacts = Contacts()

    while True:
        print_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            phone = input("Phone: ")
            first = input("First name: ")
            last = input("Last name: ")
            result = contacts.add_contact(phone, first, last)
            print(result if result != "error" else "Error: Contact already exists")

        elif choice == "2":
            phone = input("Phone: ")
            first = input("First name: ")
            last = input("Last name: ")
            result = contacts.modify_contact(phone, first, last)
            print(result if result != "error" else "Error: Contact not found")

        elif choice == "3":
            phone = input("Phone: ")
            result = contacts.delete_contact(phone)
            print(result if result != "error" else "Error: Contact not found")

        elif choice == "4":
            if not contacts.dict:
                print("No contacts available.")
            else:
                for phone, name in contacts.dict.items():
                    print(f"{phone}: {name[0]} {name[1]}")

        elif choice == "5":
            phone = input("Phone: ")
            msg = input("Message: ")
            result = contacts.send_message(phone, msg)
            print(result if result != "error" else "Error: Contact not found")

        elif choice == "6":
            filename = input("Enter new filename: ")
            contacts = Contacts(filename)
            print(f"Switched to file: {filename}")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()