contacts = {}

while True:
    print("\n contacts app")
    print("1.create contacts ")
    print("2.view contacts ")
    print("3.update contacts ")
    print("4.delete contacts ")
    print("5.search contacts ")
    print("6.count contacts ")
    print("7.exit contacts ")

    choice = int(input("enter your choice = "))
    if choice == 1:
        name = input("enter your name ")
        if name in contacts:
            print(f"contacts name {name}, already exists!")
        else:
            age = int(input("enter your age = "))
            email = input("enter your email = ")
            mobile= int(input("enter your mobile no. = "))
            contacts[name] = { 'age':int(age) , 'email':email , 'mobile' : int(mobile)}
            print(f"contact name {name} has be created successuflly")

    elif choice == 2:
        name = input("enter contect name in view = ")
        if name in contacts:
            contact = contacts[name]
            print(f"Name: {name},Age :{age}, Mobile: {mobile}")
        else:
            print("contact not found")

    elif choice == 3:
        name = input("enter updated contact")
        if name in contacts:
            age = int(input("enter your updated age = "))
            email = int("enter your update email = ")
            mobile= int(input("enter your update mobile no. = "))
            contacts[name] = { 'age':int(age) , 'email':email , 'mobile' : int(mobile)}
        else:
            print("contact not found")

    elif choice == 4:
        name = input("Enter your is delete in contact")
        if name in contacts:
            del contacts [name]
            print(f"contect name {name} has been deleted")
        else:
            print("contact not found")  

    elif choice == 5:
        search_name = input("enter contact no. to search ") 
        found = False  
        for name,contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found -Name:{name} Age:{age} , Mobile number :{mobile}, email:{email}")
                found = True
            else:
                print("if not found")

    elif choice == 6:
        print("total contacts in your book :{len(contacts)}")

    elif choice == 7:
        print("Goob bye .....closing the program")
        break
    else:
        print("Invalid")



        
            
        

