
contacts = []

while True:

    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # ADD CONTACT
    if choice == "1":

        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        contacts.append(contact)

        print("Contact added successfully!")

    # VIEW CONTACTS
    elif choice == "2":

        if len(contacts) == 0:
            print("Contact book is empty!")

        else:
            print("\n===== CONTACT LIST =====")

            for i, contact in enumerate(contacts, start=1):

                print("\nContact:", i)
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])
                print("Address:", contact["address"])

    # SEARCH CONTACT
    elif choice == "3":

        search = input("Enter name or phone number: ")

        found = False

        for contact in contacts:

            if (search.lower() == contact["name"].lower()
                    or search == contact["phone"]):

                print("\nContact Found!")
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("Email:", contact["email"])
                print("Address:", contact["address"])

                found = True

        if not found:
            print("Contact not found!")

    # UPDATE CONTACT
    elif choice == "4":

        phone = input("Enter phone number of contact to update: ")

        found = False

        for contact in contacts:

            if contact["phone"] == phone:

                print("1. Update Name")
                print("2. Update Phone")
                print("3. Update Email")
                print("4. Update Address")

                choice = input("Enter your choice: ")

                if choice == "1":
                    contact["name"] = input("Enter new name: ")

                elif choice == "2":
                    contact["phone"] = input("Enter new phone: ")

                elif choice == "3":
                    contact["email"] = input("Enter new email: ")

                elif choice == "4":
                    contact["address"] = input("Enter new address: ")

                else:
                    print("Invalid choice!")
                    break

                print("Contact updated successfully!")

                found = True
                break

        if not found:
            print("Contact not found!")

    # DELETE CONTACT
    elif choice == "5":

        phone = input("Enter phone number to delete: ")

        found = False

        for contact in contacts:

            if contact["phone"] == phone:

                contacts.remove(contact)

                print("Contact deleted successfully!")

                found = True
                break

        if not found:
            print("Contact not found!")

    # EXIT
    elif choice == "6":

        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Try again.")
