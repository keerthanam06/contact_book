contacts={}
def add_contact():
    name=input("Enter contact name:").capitalize()
    if name in contacts:
        print(f"{name} already exist.")
    else:
        email=input("Enter contact person email id:")
        phone=int(input("Enter contact number:"))
        print(f"contact {name} added successfully.")
    contacts[name]={"email":email,"phone_no":phone}
        

def view_contact():
    if contacts:
        for name,details in contacts.items():
            print(f"{name} --> email: {details['email']}, Phone: {details['phone_no']}")

    else:
        print("still now no contacts were added.")

def update_contact():
    name=input("Enter the name to update: ").capitalize()
    if name not in contacts:
        print("Contact not found.")
        return
    while True:
        update=int(input("press number for which one is updated? \n 1) update this name\n2) update this email id\n3)update this phone number\n:-"))

        if update==1:
            update_name=input("Enter updated name:").capitalize()
            contacts[update_name]=contacts.pop(name)
            name=update_name

        elif update==2:
            update_email=input("Enter updated email_id:")
            contacts[name]["email"]=update_email
        elif update==3:
            update_phone_no=input("Enter updated phone number:")
            contacts[name]["phone_no"]=update_phone_no
        else:
            print("Invalid input.")
        
        choice=input("If you want to change any other details(Y/N)?:").lower()
        if choice!='y':
            break
    else:
        print("contact not found.")
        
def del_contact():
    name=input("Enter the name to delete:").capitalize()
    if name in contacts:
        del contacts[name]
        print(f"{name} deleted sucessfully.")
    else:
        print("contact not found.")
def search_contact():
    name=input("Enter name to search:").capitalize()
    if name in contacts:
        print(f"{name} --> {contacts[name]}")
    else:
        print("contact not found.")

while True:
    
    
    print(" Welcome to contact book")
    print("1) Create contact")
    print("2) View contact")
    print("3) Update contact")
    print("4) Delete contact")
    print("5) Search contact")
    print("6) Exit")
    user_choice=int(input("Enter your choice:"))
    if user_choice<7:
        if user_choice==1:
            add_contact()
        elif user_choice==2:
            view_contact()
        elif user_choice==3:
            update_contact()
        elif user_choice==4:
            del_contact()
        elif user_choice==5:
            search_contact()
        choice=input("If you want to change any other details(Y/N)?:").lower()
        if choice!='y':
            break
        
    else:
        print("Invalid choice.")
        break
    
    
    
    




