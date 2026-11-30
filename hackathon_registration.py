#Name: Sophia Chang
#AM

#tuple holding fized workshop options
workshops = ("Game Design", "AI Chatbots", "Robotics")

#dictionary that uses student names as keys and assigned workshops as values.
registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

#set that holds the names of students who are currently checked in
checked_in = set()

#menu function
def main_menu():
    #menu
    print("========== HACKATHON CHECK-IN ==========")
    print()
    print("1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")
    print()
    #asks for the user's choice from the menu
    choice = int(input("Enter your choice: "))

    #asks user for choice from menu
    choice = (input("Enter your choice: ")).strip()
    valid_choices = ["1","2","3","4","5","6","7","8","9","10"]

    while choice not in valid_choices:
        print("Error")
        choice = (input("Enter your choice: ")).strip()

    return choice


#option 1
def workshop(workshops):
    #for loop to print the workshops
    for i in range(len(workshops)):
        print(f"{i+1}. {workshops[i]}")

#option 2
def reg(registrations):
    #Converts everything into lower case and gets rid of extra spacing
    name = input("Enter student name:").strip().lower()

    while name == "":
        print("Error")
        #Converts everything into lower case and gets rid of extra spacing
        name = input("Enter student name:").strip().lower()

    #determines if the name is actually found in the registration
    control = False

    #for loop that searches whether or not the name of the student is in the registration
    for n in registrations.items():
        #checks whether the name is in the registration
        if n[0] == name:
            #prints the workshop assigned to the name
            print("Workshop:", n[1])
            control = True

    #functions when the student isn't found
    if control == False:
        print("Student not found.")

#option 3
def check_in(registrations):
    #Converts everything into lower case and gets rid of extra spacing
    name = input("Enter student name:").strip().lower()

    while name == "":
        print("Error")
        #Converts everything into lower case and gets rid of extra spacing
        name = input("Enter student name:").strip().lower()

    #determines if the name is actually found in the registration
    control = False

    #for loop that searches whether or not the name of the student is in the registration
    for n in registrations.items():
        #checks whether or not the name is in the registrations
        if n[0] == name:
            control = True

    #functions when the student isn't found
    if control == False:
        print("Student not found.")

    elif name in checked_in:
        print("This student is already checked in.")
    else:
        checked_in.add(name)
        print("This student has now been checked in.")

#option 4
def report(registrations, checked_in):
    #gets only the keys and convert them into a set
    reg_set = set(registrations)

    #prints the report
    print("========== ATTENDANCE REPORT ==========")
    print()
    print("Registered students:", len(reg_set))
    print("Checked in:", len(checked_in))
    print("Still waiting for:", len(reg_set) - len(checked_in))
    print()

    #checks whether everyone was checked in
    if len(reg_set) == len(checked_in):
        print("Everyone is checked in!")
    else:
        #prints the differen
        for name in sorted(reg_set.difference(checked_in)):
            print(f"-{name.title()}")

#option 5
def remove(checked_in):
    #checks whether or not the set is empty
    if len(checked_in) != 0:
        #removes a random element in the set
        removed = checked_in.pop()
        return removed
    else:
        print("There are no check_ins to remove.")

#Option 6
def thanos_snap():
    #confirms deletion of attendance
    confirm = input("Are you sure you would like to clear the attendence?(yes/no):").strip().lower()
    while confirm != "yes" and confirm != "no":
        print("That's not a valid answer")
        #confirms deletion of attendance
        confirm = input("Are you sure you would like to clear the attendence?(yes/no):").strip().lower()
    if confirm == "yes":
        checked_in.clear()
        print("You have completely cleared the attendance.")
    elif confirm == "no":
        print("Reset canceled.")

#Option 7
def new_student(checked_in):
    status = False
    #checks whether the student was already checked in
    if name.strip().lower() in checked_in:
        status = True
    return status

#calls the main menu from the function
choice = main_menu()

#functions as long as the choice isn't 10
while choice != 10:
    #calls the main menu from the function
    choice = main_menu()

    if choice == 1:
        workshop(workshops)

    elif choice == 2:
        reg(registrations)

    elif choice == 3:
        check_in(registrations)

    elif choice == 4:
        report(registrations,checked_in)

    elif choice == 5:
        print(remove(checked_in))

    elif choice == 6:
        thanos_snap()

    elif choice == 7:
        #asks for the new student's name
        name = input("What's the name of the new student?:")

        while name == "":
            print("Error")
            #Converts everything into lower case and gets rid of extra spacing
            name = input("Enter student name:").strip().lower()

        stat = new_student(checked_in)
        if stat == True:
            print("This student is already registered.")
        else:
            #prints workshop
            workshop(workshops)
            #aks for workshop number
            num = input("What workshop would you like to participate in?:")

        
        

    