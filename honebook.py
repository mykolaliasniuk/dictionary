phonebook=[]


while True:
    command=input("command: ")
    if command == "exit":
        break
    elif command == "add":
        name=input("name: ")
        phone=input("phone number: ")
        phonebook.append({"name":name,"phone":phone})