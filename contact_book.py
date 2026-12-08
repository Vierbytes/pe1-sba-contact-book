"""A small contact book that runs in the terminal."""


def add_contact(contacts):
    """Ask for a name and phone number, then add a new contact."""
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    for saved_name in contacts:
        if saved_name.casefold() == name.casefold():
            print("That contact already exists.")
            return

    phone = input("Phone number: ").strip()
    digits = "".join(character for character in phone if character.isdigit())
    allowed_characters = set("0123456789+-(). ")

    if not digits or len(digits) < 7 or len(digits) > 15:
        print("Enter a phone number with 7 to 15 digits.")
        return
    if any(character not in allowed_characters for character in phone):
        print("Use digits and common phone number symbols only.")
        return

    contacts[name] = phone
    print(f"Added {name}.")


def view_contacts(contacts):
    """Print every saved contact, or an empty-list message."""
    if not contacts:
        print("The contact list is empty.")
        return

    print("Contacts:")
    for name, phone in contacts.items():
        print(f"{name}: {phone}")


def search_contact(contacts):
    """Find contacts whose names contain the entered search text."""
    search_text = input("Name to search: ").strip().casefold()
    matches = [
        (name, phone)
        for name, phone in contacts.items()
        if search_text and search_text in name.casefold()
    ]

    if matches:
        for name, phone in matches:
            print(f"{name}: {phone}")
    else:
        print("No matching contact was found.")


def delete_contact(contacts):
    """Delete a contact by name, ignoring capitalization."""
    name_to_delete = input("Name to delete: ").strip().casefold()
    for saved_name in contacts:
        if saved_name.casefold() == name_to_delete and name_to_delete:
            del contacts[saved_name]
            print(f"Deleted {saved_name}.")
            return

    print("That contact was not found.")


def show_menu():
    """Display the available contact book actions."""
    print("\nContact Book Menu:")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")


def main():
    """Keep showing the menu until the user chooses to exit."""
    contacts = {}

    while True:
        show_menu()
        try:
            choice = int(input("Enter your choice (1-5): "))
        except ValueError:
            print("Please enter a number from 1 to 5.")
            continue

        if choice == 1:
            add_contact(contacts)
        elif choice == 2:
            view_contacts(contacts)
        elif choice == 3:
            search_contact(contacts)
        elif choice == 4:
            delete_contact(contacts)
        elif choice == 5:
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
