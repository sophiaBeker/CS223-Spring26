# Name: Sophia Beker
# Purpose: defines the functions used in the module

def print_list(contacts):
    print(f'{"Index":8}{"First Name":22}{"Last Name":22}')
    print("-" * 52)
    for i in range(len(contacts)):
        print(f'{str(i):8}{contacts[i][0]:22}{contacts[i][1]:22}')

def add_contact(contacts):
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    contacts.append([first_name, last_name])
    return contacts

def modify_contact(contacts):
    index = int(input("Enter the index number to modify: "))
    if index < 0 or index >= len(contacts):
        print("Invalid index number.")
        return contacts

    first_name = input("Enter new first name: ")
    last_name = input("Enter new last name: ")
    contacts[index] = [first_name, last_name]
    return contacts

def delete_contact(contacts):
    index = int(input("Enter the index number to delete: "))
    if index < 0 or index >= len(contacts):
        print("Invalid index number.")
        return contacts

    del contacts[index]
    return contacts

def combine_contact(contacts, new_contacts):
    contacts.extend(new_contacts)
    return contacts