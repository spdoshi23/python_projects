# ==================== CONTACT BOOK ====================

def display_menu():
    """Display the main menu with all available Contact Book operations."""
    str0 = "CONTACT BOOK"
    print(str0.center(50, "="))
    print("1. Add Contact\n2. View All Contacts\n3. Search Contact\n4. Update Contact\n5. Delete Contact\n6. Exit")


def add_contact():
    """Add a new contact after validating the name and phone number."""
    str1 = "Add Contact"
    print(str1.center(50, "="))

    # strip() removes leading and trailing whitespace from the name.
    name_contact = input("Enter name of contact you want to add: ").strip()

    if not name_contact:
        print("Enter valid name")

    # any() checks whether a contact with the same name already exists.
    # lower() makes the comparison case-insensitive.
    elif any(name_contact.lower() == name.lower() for name in contacts):
        print("Contact already exists!")

    else:
        num_contact = input(f"Enter number of {name_contact} you want to add: ")

        # Validate that the phone number contains exactly 10 digits.
        if num_contact.isdigit() and len(num_contact) == 10:
            contacts[name_contact] = num_contact
            print("Contact added successfully!")
        else:
            print("Invalid phone number!\nPlease enter a valid 10-digit number.")


def view_contact():
    """Display all saved contacts and their phone numbers."""
    str2 = "View All Contacts"
    print(str2.center(50, "="))

    # Check whether the contacts dictionary is empty.
    if len(contacts) == 0:
        print("No contacts available.")
    else:
        # items() returns both the contact name (key) and phone number (value).
        for names, numbers in contacts.items():
            print(f"{names}: {numbers}")


def search_contact():
    """Search for an existing contact using a case-insensitive name match."""
    str3 = "Search Contact"
    print(str3.center(50, "="))

    search_name = input("Enter name of contact you want to search for: ").strip()

    for name in contacts:
        # Compare names without considering uppercase or lowercase letters.
        if name.lower() == search_name.lower():
            print(f"{name}: {contacts[name]}")
            break

    # The for-else block executes only if the loop finishes without a break.
    else:
        print("Contact not found")


def update_contact():
    """Update the phone number of an existing contact."""
    str4 = "Update Contact"
    print(str4.center(50, "="))

    update_name = input("Enter name of contact you want to update: ").strip()

    # found tracks whether the requested contact exists.
    found = False

    for name in contacts:
        if name.lower() == update_name.lower():

            update_num = input("Enter the updated contact: ")

            # Validate the new phone number before updating the dictionary.
            if update_num.isdigit() and len(update_num) == 10:
                # Use the original dictionary key to preserve its capitalization.
                contacts[name] = update_num
                print("Contact updated successfully")
            else:
                print("Invalid phone number!\nPlease enter a valid 10-digit number.")

            found = True
            break

    if not found:
        print("Contact not found")


def delete_contact():
    """Delete an existing contact from the dictionary."""
    str5 = "Delete Contact"
    print(str5.center(50, "="))

    delete_name = input("Enter name of contact you want to delete: ").strip()

    # found tracks whether the requested contact exists.
    found = False

    for name in contacts:
        if name.lower() == delete_name.lower():

            # pop() removes the contact using its original dictionary key.
            contacts.pop(name)
            print("Contact deleted successfully")

            found = True
            break

    if not found:
        print("Contact not found")


# ==================== CONTACT DATA ====================

# Dictionary storing contact names as keys and phone numbers as values.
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


# ==================== MAIN PROGRAM ====================

# Keep displaying the menu until the user chooses to exit.
while True:
    display_menu()
    choice = input("Enter your choice: ")

    # Call the corresponding function based on the user's selection.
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

    # Handle invalid menu selections.
    else:
        print("Invalid choice! Please select between 1 and 6.")
