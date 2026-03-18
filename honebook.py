phonebook=[]


while True:
    command=input("command: ")
    if command == "exit":
        break
    elif command == "add":
        name=input("name: ")
        phone=input("phone number: ")
        phonebook.append({"name":name,"phone":phone})
    elif command == "delete":
        id=int(input("user id: "))
        phonebook.pop(id)
    elif command == "search":
        name=input("name of search user: ")
        for person in phonebook:
            if person["name"] == name:
                print(f"User {person["name"]} - {person['phone']}")
                break

        else:
            print(f"User not found")
    elif command == "show":
        for person in phonebook:
            print(f"User {person['name']} - {person['phone']}")
