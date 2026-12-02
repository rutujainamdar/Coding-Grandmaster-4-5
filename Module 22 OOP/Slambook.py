import sys

def initial_slambook():
    rows, cols = int(input("Please enter initial number of friends: ")), 5
    slam_book = []

    for i in range(rows):
        print("\nEnter friend %d details in the following order (ONLY): " % (i + 1))
        print("NOTE: * indicates mandatory fields")
        print("....................................................................")

        temp = []
        for j in range(cols):
            if j == 0:
                temp.append(str(input("Enter name*: ")))
                if temp[j] == '' or temp[j] == ' ':
                    sys.exit("Name is a mandatory field. Process exiting due to blank field...")

            elif j == 1:
                temp.append(int(input("Enter number*: ")))

            elif j == 2:
                temp.append(str(input("Enter something about your friend: ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None

            elif j == 3:
                temp.append(str(input("Enter date of birth (dd/mm/yy): ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None

            elif j == 4:
                temp.append(str(input("Enter category (Family/Friends/Work/Others): ")))
                if temp[j] == '' or temp[j] == ' ':
                    temp[j] = None

        slam_book.append(temp)

    print("\nCurrent Slam Book:", slam_book)
    return slam_book


def menu():
    print("\n**********************************************************************")
    print("\t\t\tSLAM BOOK DIRECTORY")
    print("**********************************************************************")
    print("\tYou can now perform the following operations on this slambook:\n")
    print("1. Add a new friend")
    print("2. Display all friends")
    print("3. Exit slam book")
    choice = int(input("\nPlease enter your choice (1-3): "))
    return choice


def add_contact(pb):
    dip = []
    for i in range(5):
        if i == 0:
            name = str(input("Enter name*: "))
            if name == '' or name == ' ':
                sys.exit("Name is a mandatory field. Process exiting due to blank field...")
            dip.append(name)
        elif i == 1:
            dip.append(int(input("Enter number*: ")))
        elif i == 2:
            about = str(input("Enter something about your friend: "))
            dip.append(None if about in ('', ' ') else about)
        elif i == 3:
            dob = str(input("Enter date of birth (dd/mm/yy): "))
            dip.append(None if dob in ('', ' ') else dob)
        elif i == 4:
            cat = str(input("Enter category (Family/Friends/Work/Others): "))
            dip.append(None if cat in ('', ' ') else cat)

    pb.append(dip)
    print("\nFriend added successfully!")
    return pb


def display_all(pb):
    if not pb:
        print("\nSlam book is currently empty!")
    else:
        print("\n--- All Friends in Slam Book ---")
        for entry in pb:
            print(entry)


def thanks():
    print("\n******************************************************")
    print("Thank you for using our Slam Book.")
    print("Please visit again!")
    print("******************************************************")
    sys.exit("Goodbye, have a nice day ahead!")


# Main function code
print("........................................................")
print("Hello dear Friends, welcome to our Slam Book!")
print("You may now proceed to explore this Slam Book and fill in details about your friends.")

pb = initial_slambook()
ch = 1

while ch in (1, 2):
    ch = menu()
    if ch == 1:
        pb = add_contact(pb)
    elif ch == 2:
        display_all(pb)
    else:
        thanks()
