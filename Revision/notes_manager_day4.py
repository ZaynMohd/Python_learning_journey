print("========Personal Notes Manager========")

while True:
    print("1. Add Notes")
    print("2. View Notes")
    print("3. Delete Notes")
    print("4. Count Notes")
    print("5. Exit")
    
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number")
        continue
    if choice == 1:
        print("Add note selected")
        note = input("Enter the content: ")

        if not note.strip():
            print("Note cannot be empty!")
            continue
        with open("Revision/personal_notes.txt","a") as file:
            file.write("\n"+ note)
            print("Content added successfully")
    elif choice == 2:
        print("View note selected")
        try:
            with open("Revision/personal_notes.txt","r") as file:
                content = file.read()
                if not content:
                   print("No notes found")
                else:
                  print(content)
                
        except FileNotFoundError:
                print("File does not exist")

    elif choice == 3:
        print("Delete note selected")
        confirm = input("Do you want to delete note (yes/no): ")
        confirm = confirm.lower()
        if confirm == "no":
            print("Notes are not deleted")
        elif confirm == "yes":
            try:
                with open("Revision/personal_notes.txt","w") as file:
                    pass
                print("Notes are deleted successfully")
            except OSError as error:
                print("File error: ", error)
        else:
            print("Invalid input")         

    elif choice == 4:
        try:
            with open("Revision/personal_notes.txt","r") as file:
                lines = file.readlines()
                notes = [line for line in lines if line.strip()]
                print("Total Notes: ", len(notes))
        except FileNotFoundError:
            print("No notes found! Total notes: 0")
        except OSError as error:
            print("File Error: ", error)
        
    elif choice == 5:
        print("Exiting program.....")
        break
    else:
        print("Invalid choice")
