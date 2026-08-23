Contacts = []

def AddContacts():

    name = str(input("Name : "))
    number = str(input("Number :"))
    Email = str(input("E-mail :"))

    item = {
        'name' : name,
        'number' : number,
        'email' : Email
    }

    if item in Contacts:
        print("Already in Contacts!")
        return

    Contacts.append(item)
    print("Contact Added Successfully!")


def ViewContacts():
    for index, item in enumerate(Contacts , start=1):
        print(f"{index}, {item}")

def SearchContact():

     Search = input("Enter the contact Name/Number/E-mail : ")

     for item in Contacts:
         
         if ( item['name'] == Search or
             
            item['number'] ==  Search or

            item['email'] ==  Search ) :

             print(item)

             return

print("contact not Found!!")

def UpdateContact():

    Update = input("Enter contact Name: ")

    for item in Contacts:

        if item['name'] == Update:

            Param = input("What do you want to update (name/number/email): ")
            new = input("Enter new value: ")

            if Param == 'name':
                item['name'] = new

            elif Param == 'number':
                item['number'] = new

            elif Param == 'email':
                item['email'] = new

            else:
                print("Invalid option!")
                return

            print("Updated Successfully!")
            print(item)
            return

    print("Contact not found!")

def DeleteContact():

    name = input("Enter the contact name to delete: ")

    for item in Contacts:

        if item['name'] == name:

            Contacts.remove(item)
            print("Item Removed Successfully!")
            return

    print("Contact not found!")

while True:

    print("\n============================")
    print("       📒 CONTACT BOOK")
    print("============================")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit Contact")
    print("============================")

    choiceInput = int(input("enter your choice : "))

    if choiceInput == 1:
        AddContacts()

    elif choiceInput == 2:
        ViewContacts()

    elif choiceInput == 3:
        SearchContact()

    elif choiceInput == 4:
        UpdateContact()

    elif choiceInput == 5:
        DeleteContact()

    elif choiceInput == 6:
        print("Goodbye!")
        break
