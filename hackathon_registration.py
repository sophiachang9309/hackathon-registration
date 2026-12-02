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

#workshop_selections function
def workshop_selections(workshops, choice):
    #prints workshops available
    workshop(workshops)

    if choice == 8 or choice == 7:
        #aks for workshop number
        num = input("What workshop would this new student like to be in?:").strip()
    else:
        #asks for workshop number
        num = input("What workshop would you like to view?:").strip()

    valid_choices = ["1","2","3"]

    #functions if the choice is not a valid answer
    while num not in valid_choices:
        print("Error")
        num = input("Enter your choice: ").strip() 

    #converts into an integer
    num = int(num)
    return num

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

    #asks user for choice from menu
    choice = (input("Enter your choice: ")).strip()
    valid_choices = ["1","2","3","4","5","6","7","8","9","10"]

    #functions if the choice is not a valid answer
    while choice not in valid_choices:
        print("Error")
        choice = input("Enter your choice: ").strip()

    return int(choice)


#option 1
def workshop(workshops):
    #for loop to print the workshops
    for i in range(len(workshops)):
        print(f"{i+1}. {workshops[i]}")

#option 2
def reg(registrations):
    #Converts everything into lower case and gets rid of extra spacing
    name = input("Enter student name:").strip().lower()

    #processes until the user puts in a name instead of nothing 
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

    #processes until the user puts in a name instead of nothing
    while name == "":
        print("Error")
        #Converts everything into lower case and gets rid of extra spacing
        name = input("Enter student name:").strip().lower()

    #determines if the name is actually found in the registration
    control = False

    #for loop that searches whether or not the name of the student is in the registration
    for n in registrations.keys():
        #checks whether or not the name is in the registrations
        if n == name:
            control = True

    #functions when the student isn't found
    if control == False:
        print("Student not found.")

    #checks whether or not the student was already checked in
    elif name in checked_in:
        print(name.title() ,"is already checked in.")
    else:
        checked_in.add(name)
        print(name.title() ,"has now been checked in.")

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
    if reg_set == checked_in:
        print("Everyone is checked in!")
    else:
        #prints the different students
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
        print("That's not a valid answer!")
        #confirms deletion of attendance
        confirm = (input("Are you sure you would like to clear the attendence?(yes/no):")).strip().lower()
    return confirm


#Option 7
def new_student(registrations, name):
    status = False
    #checks whether the student was already checked in
    if name.strip().lower() in registrations:
        status = True
    return status

#Option 8
def change_workshop(registrations, choice):
    name = input("What's the name of the student that wants to change workshops?:").strip().lower()
    
    #checks whether the name of the person exists in the registrations
    if name in registrations:
        print("Current workshop:", registrations[name])

        num = workshop_selections(workshops, choice)

        #adds the new person to the registrations
        registrations[name] = workshops[num - 1]
        print(name.capitalize(), f"is now registered for {workshops[num - 1]}.")
    else:
        print("Student not found.")

#Option 9
def view(checked_in, registrations, workshops, choice):
    num = workshop_selections(workshops, choice)

    #set for the student's registered under the specified workshop
    worknames = set()

    #goes through the list of registered people and adds them to the list of names that are registered for a specific workshop
    for name, wshop in registrations.items():
        if wshop == workshops[num-1]:
            worknames.add(name)

    #set of all of those checked in and under the specific workshop
    checked = worknames & checked_in

    #functions when there is a name that's actually checked in and under the specific workshop
    if len(checked) > 0:
        print(f"========== {workshops[num - 1]} CHECK-INS ==========")
        print()
        #prints number of students who are both registered for that workshop
        print("Checked in:", len(checked))
        #prints all of the checked in people who are under the specific workshop
        for name in sorted(checked):
            print(f"-{name.title()}")
    else:
        print(f"There is no one to view under {workshops[num - 1]}.")
    


#calls the main menu from the function
choice = 0


#functions as long as the choice isn't 10
while choice != 10:
    #calls the main menu from the function
    choice = main_menu()

    #View Workshops - Option 1
    if choice == 1:
        workshop(workshops)

    #Look Up a Registration - Option 2
    elif choice == 2:
        reg(registrations)

    #Check In a Student - Option 3
    elif choice == 3:
        check_in(registrations)

    #View Attendance Report - Option 4
    elif choice == 4:
        report(registrations,checked_in)

    #Remove One Check-In - Option 5
    elif choice == 5:
        if len(checked_in) == 0:
            print("There is no one in check-in to remove.")
        else:
            #assigns a variable to the returned variable
            popped = remove(checked_in)
            print(f"{popped.title()} has been removed from check-in.")
        
    #Clear All Check-Ins - Option 6
    elif choice == 6:
        confirm = thanos_snap()
        #clears all checked-in 
        if confirm == "yes":
            checked_in.clear()
            print("You have completely cleared the attendance.")
        #processes when is no one checked-in 
        elif confirm == "no":
            print("Clearing canceled.")

    # Register a New Student - Option 7
    elif choice == 7:
        #asks for the new student's name
        name = input("What's the name of the new student?:").strip().lower()

        #processes until the user puts in a name instead of nothing
        while name == "":
            print("Error. That's not a valid name!")
            #Converts everything into lower case and gets rid of extra spacing
            name = input("Enter student name:").strip().lower()

        #gets the status of whether the name of the student is in the checked_in set
        stat = new_student(registrations, name)
        if stat == True:
            print("This student is already registered.")
        else:
            num = workshop_selections(workshops, choice)

            #adds the new person to the registrations
            registrations[name] = workshops[num - 1]
            print(name.capitalize(), f"is registered for {workshops[num - 1]}.")

    #Change a Student's Workshop - Option 8
    elif choice == 8:
        change_workshop(registrations, choice)

    #View Check-Ins for One Workshop - Option 9
    elif choice == 9:
        view(checked_in, registrations, workshops, choice)
print("Goodbye! Thank you for your time for using this program!")

#1. A tuple is a good choice for the workshop names because the names will never change. A list would be a better choice when you want to constantly alter the things inside of it, such as if you want to add, remove or pop something from it.
#2. When you register a new student into the dicitonary, there's an additional pair of keys and values, as in the name of the new student and the workshop they're in. When you move an existing student to a different workshop, the key will stay the same, but the value will change to a different one.
#3. Option 4 uses set difference to find the difference from comparing one set to another, as in finding registered students who haven't checked in yet. Option 9 uses set intersection to find students who are registered for the chosen workshop and are currently checked in.
#4. .pop() removes and returns a random element from the set. You check whether the set is empty before calling it to prevent an error from occurring.
#5.  After using .clear(), for checked_in, it empties the set, but registrations doesn't change or alter at all. 