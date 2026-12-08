# Python Essentials 1 SBA: Contact Book

This is a small terminal contact book. It keeps contacts in a dictionary while the program is running. Each name is a key and each phone number is its value.

## Run the program

From this folder, run:

```bash
python3 contact_book.py
```

## Features

- Add a contact and prevent duplicate names, including names with different capitalization.
- Check that a name is not empty and that a phone number has 7 to 15 digits.
- View all saved contacts, with a message when the list is empty.
- Search names with a case-insensitive partial match.
- Delete a contact by name, ignoring capitalization.
- Keep the menu running until Exit is selected.
- Handle menu input that is not a number or is outside the available choices.

## Example interaction

This run shows two contacts being added, a duplicate name being rejected, viewing the list, a successful and an unsuccessful search, deleting a contact, and exiting.

```text

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Name: Phone number: Added Maya Chen.

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Name: Phone number: Added Jordan Lee.

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Name: That contact already exists.

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Contacts:
Maya Chen: 555-010-2020
Jordan Lee: (555) 010-3030

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Name to search: Jordan Lee: (555) 010-3030

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Name to search: No matching contact was found.

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Name to delete: Deleted Maya Chen.

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): Goodbye!
```

## How it is organized

The `contacts` dictionary is created in `main()` and passed to the add, view, search, and delete functions. Each function handles one menu action, while the loop in `main()` returns to the menu after the action finishes. A `try/except` around the menu conversion keeps letters and other non-number input from stopping the program. I also used `casefold()` to make duplicate checks, searches, and deletions work regardless of capitalization.
