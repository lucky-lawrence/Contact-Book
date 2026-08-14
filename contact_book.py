import json


def load_contacts():
    try:
        with open ("contacts.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

def save_contacts():
    with open("contacts.json", "w" ) as file:
        json.dump(contacts , file, indent =4)

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts()

    print("Contact added successfully!")

def view_contacts():
    if len(contacts) == 0:
        print("No contacts found. ")
        return
    print("\n======== CONTACTS =========")
    for index, contact in enumerate(contacts, start = 1):
        print(f"{index}.  {contact["name"]}")
        print(f"   Phone : {contact["phone"]}")
        print(f"   Email : {contact["email"]}")
        print()

def search_contact():
    search_term = input("Enter name to search: ").lower()
    if len(contacts) == 0:
        print("No contact found")
        return
        found = False
    for contact in contacts:    
        if search_term == contact['name'].lower():
           print(f"Name: {contact["name"]}")
           print(f"Phone: {contact["phone"]}")
           print(f"Email: {contact["email"]}")
           print()
           found = True

    if not found:  
        print("no matching contact found.")    

def update_contact():
    if len(contacts) == 0:
        print("No contact found")
        return
    view_contacts()
    try:
        choice = int(input("Enter contact number to update: "))
    except ValueError :
        print("Please enter a valid. number. ")
        return    

    index = choice -1
    if index<0 or index>=len(contacts):
        print("Invalid contact number. ")
        return
    contact = contacts[index]

    name = input("Enter new name: ")
    phone = input("Enter new phone number: ")
    email = input("Enter new Email: ")

    contact["name"] = name
    contact["phone"] = phone
    contact["email"] = email

    save_contacts()

    print("contact updated successfully!")

def delete_contact():
    if len(contacts) == 0:
        print("No contact to delete. ")
        return
    view_contacts()
    try:
        choice = int(input("Enter contact number to delete: "))
    except ValueError:
        print("Please enter a valid number. ")
        return

    index = choice -1
    if index < 0 or index >= len(contacts):
        print("Invalid contact number.")
        return
    deleted_contact = contacts.pop(index)
    save_contacts()
    print(f"{deleted_contact["name"]} was deleted successfully!")

def main():
    while True:
        print("\n====== CONTACT BOOK ======")
        print("1. Add Contact")
        print("2. View Contact")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")



contacts = load_contacts()

if __name__ == "__main__":
    main()