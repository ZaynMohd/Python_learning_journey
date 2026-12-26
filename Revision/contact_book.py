print("==== CONTACT BOOK ====")
Contacts = {}

while True:
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")
    
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
       name = input("Enter name: ")
       number = input("Enter number: ")
       if name in Contacts:
          print("Already Exists")
       else:
           Contacts[name] = number
           print("Contact added successfully!!")

    elif choice == 2:
        if not Contacts:
           print("No contacts found!")
        else:
            for name, number in Contacts.items():
               print(name, ":",number)

    elif choice == 3:
        name = input("Search here: ")
        if name in Contacts:
           print("Contact Found")
           print(Contacts[name])
        else:
            print("Not Found")

    elif choice == 4:
        name = input("Enter the name to update: ")
        if name in Contacts:
            new_number = input("Enter new number: ")
            Contacts[name] = new_number
            print("Contact Updated")
        else:
            print("Contact not found")

    elif choice == 5:
        name = input("Enter name to delete: ")
        if name in Contacts:
            Contacts.pop(name)
            print("Contact Deleted")
        else:
            print("Contact not found")

    elif choice == 6:
        print("Thank you for using Contact book")
        break
    else:
        print("Invalid! Choose the correct option")
