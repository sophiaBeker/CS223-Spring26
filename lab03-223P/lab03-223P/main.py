from data_structure import *

def display_menu():
    print("\n===== MENU =====")
    print("1. List Operations")
    print("2. Stack Operations")
    print("3. Queue Operations")
    print("4. Exit")

def list_menu():
    print("\n--- List Operations ---")
    print("1. Add")
    print("2. Insert")
    print("3. Remove")
    print("4. Pop")
    print("5. Clear")
    print("6. Sort")
    print("7. Reverse")
    print("8. Index")
    print("9. Count")
    print("10. Slice")

def stack_menu():
    print("\n--- Stack Operations ---")
    print("1. Push")
    print("2. Pop")

def queue_menu():
    print("\n--- Queue Operations ---")
    print("1. Enqueue")
    print("2. Dequeue")

def main():
    my_list = []
    stack = []
    queue = []

    while True:
        display_menu()
        choice = input("Choose an option: ")

        # ---------------- LIST ----------------
        if choice == "1":
            list_menu()
            list_choice = input("Choose a list operation: ")

            if list_choice == "1":
                item = input("Enter item to add: ")
                print(append_item(my_list, item))

            elif list_choice == "2":
                index = int(input("Enter index: "))
                item = input("Enter item: ")
                print(insert_item(my_list, index, item))

            elif list_choice == "3":
                item = input("Enter item to remove: ")
                print(remove_item(my_list, item))

            elif list_choice == "4":
                print(pop_item(my_list))

            elif list_choice == "5":
                print(clear_list(my_list))

            elif list_choice == "6":
                print(sort_list(my_list))

            elif list_choice == "7":
                print(reverse_list(my_list))

            elif list_choice == "8":
                item = input("Enter item to find index: ")
                print(index_of_item(my_list, item))

            elif list_choice == "9":
                item = input("Enter item to count: ")
                print(count_item(my_list, item))

            elif list_choice == "10":
                start = int(input("Enter start index: "))
                end = int(input("Enter end index: "))
                print(slice_list(my_list, start, end))

        elif choice == "2":
            stack_menu()
            stack_choice = input("Choose a stack operation: ")

            if stack_choice == "1":
                item = input("Enter item to push: ")
                print(push_stack(stack, item))

            elif stack_choice == "2":
                print(pop_stack(stack))

        elif choice == "3":
            queue_menu()
            queue_choice = input("Choose a queue operation: ")

            if queue_choice == "1":
                item = input("Enter item to enqueue: ")
                print(enqueue(queue, item))

            elif queue_choice == "2":
                print(dequeue(queue))

        elif choice == "4":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()