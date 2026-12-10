def display_menu(): 
    str0 = "CONTACT BOOK"
    print(str0.center(50, "="))
    print("1. Add Contact\n2. View All Contacts\n3. Search Contact\n4. Update Contact\n5. Delete Contact\n6. Exit")

def add_contact():
    str1 = "Add Contact"
    print(str1.center(50, "="))
    name_contact = input("Enter name of contact you want to add: ").strip()
    if not name_contact:
        print("Enter valid name")
    elif any(name_contact.lower() == name.lower() for name in contacts):
        print("Contact already exists!")
    else:
        num_contact = input(f"Enter number of {name_contact} you want to add: ")
        if num_contact.isdigit() and len(num_contact) == 10:
            contacts[name_contact] = num_contact
            print("Contact added successfully!")
        else:
            print("Invalid phone number!\nPlease enter a valid 10-digit number.")

def view_contact():
    str2 = "View All Contacts"
    print(str2.center(50, "="))
    if len(contacts) == 0:
        print("No contacts available.")
    else:
        for names, numbers in contacts.items():
            print(f"{names}: {numbers}")    

def search_contact():
    str3 = "Search Contact"
    print(str3.center(50, "="))
    search_name = input("Enter name of contact you want to search for: ").strip()
    for name in contacts:
        if name.lower() == search_name.lower():
            print(f"{name}: {contacts[name]}")
            break
    else:
        print("Contact not found")       

def update_contact():
    str4 = "Update Contact"
    print(str4.center(50, "="))
    update_name = input("Enter name of contact you want to update: ").strip()
    found = False
    for name in contacts:
        if name.lower() == update_name.lower():
            update_num = input("Enter the updated contact: ")
            if update_num.isdigit() and len(update_num) == 10:
                contacts[name] = update_num
                print("Contact updated successfully")
            else:
                print("Invalid phone number!\nPlease enter a valid 10-digit number.")
            found = True
            break
    if not found:
        print("Contact not found")

def delete_contact():
    str5 = "Delete Contact"
    print(str5.center(50, "="))
    delete_name = input("Enter name of contact you want to delete: ").strip()
    found = False
    for name in contacts:
        if name.lower() == delete_name.lower():
            contacts.pop(name)
            print("Contact deleted successfully")
            found = True
            break
    if not found:
        print("Contact not found")

contacts = {
    "Rahul": "9876543210",
    "Priya": "9123456780",
    "Aman": "9988776655",
    "Sneha": "9876123450",
    "Arjun": "9012345678",
    "Neha": "9988123456",
    "Rohan": "9098765432",
    "Kavya": "9876501234",
    "Aditya": "9123409876",
    "Ishita": "9988771234"
}

while True:
    display_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()
        
    elif choice == "2":
        view_contact()
        
    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()
        
    elif choice == "6":
        print("Exiting the Contact Book")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")