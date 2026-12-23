import sys

# this function will be the first to run as soon as the main function executes
def initial_phonebook():
    rows, cols = int(input("Please enter initials number of contacts: ")), 5

    # We  are collecting the initial number of contacts the user wants to have in the
    # phonebook already. User may also enter 0 if he doesn't wish any.
    phone_book = []
    print(phone_book)
    for i in range (rows):
        print('\nEnter contact %d details in the following order (ONLY):'% (i+1))
        print('Note: *indicates mandatory fields')
        print('*****************************************************************')
        temp = []
        for j in range(cols):
            # we have taken the conditions for values of j only for the personized fields
            # such as name, number, e-mail id, dob, category etc
            if j == 0:
                temp.append(str(input("Enter name*:")))
                # we need to check if  the user has left the name empty
                #as its mentioned that name & number are mandatory fields.
                #so implement a condition to check as below.
                if temp[j] == '' or temp[j] == ' ':
                    sys.exit(
                        'name is a mandatory field. Process exiting due to blank field...'
                    )
                    # this will exit the process if a blank field is encountered.
            if j == 1:
                temp.append(int(input('Enter number*: ')))
                # We do not need to check if user has entered the number because int automaticallly
                # takes care of it. Int value cannot accept a blank as that counts as a string.
                # so process automatically exits without using the sys package.
            if j == 2:
                temp.append(str(input("Enter e-mail address:  ")))
                # even if this field is left as blank , None will take the blank's place
                if temp[j] == '' or temp[j] == ' ':
                    temp[j]= None

            if j == 3:
                temp.append(str(input('Enter date of birth(dd/n/yy):')))
                # whatever format the user enters dob in, it won't make a difference to the conpiler
                #Only while searching the user will have to enter query exactly the same way as 
                # he entered during the input  so ax to ensure accurater searches
                if temp[j] == '' or temp[j] == ' ':
                # even if this field is left blank, None will take the blank's place
                    temp[j] =None

            if j == 4:
                temp.append(
                    str(input('Enter date of birth(dd/m/yy): ')))
                    #whatever format the user anters dob in, it won't make a difference to the copiler
                    #Only while searching the user will have to enter query exactly the same way as 
                     # he entered during the input  so as to ensure accurate searches

                    if temp[j] == '' or temp[j] == ' ':
                    # even if this field is left blank, None will take the blank's place
                        temp[j] =None

        phone_book.append(temp)
        # By this step we are appending a list temp into a list phone book
        #that means phone book is a 2-d areay and temp is a i-D array and temp is a 1-D array
    print(phone_book)
    return phone_book

def menu():
    # We created this simple menu function for
    # code reusablity & also for an interactive console
    # Menu func will only execute when called
    print("*****************************************************************")
    print("\t\t\tSMARTPHONE DIRECTION", flush=False)
    print("***********************************************************************")
    print('\tYou can now perform the following operations on this phone book \n')
    print('1. Add a new contact')
    print('2. REmove an existing contact')
    print('3. Delete all contacts')  
    print('4. Search for a contact')
    print('5. Display all contacts')
    print('6. Exit phonebook') 

    # Out of provided 6 choises, user need to enter any 1 choise among the 6
    # We return the entered choice to calling function wiz main in our case
    choice = int(input("Please enter your choice: "))
    return choice
def add_contact(pb):
    # Adding a contact is the easiest because all you need do is:
    # append another list of details into the already existing list
    dip =[]
    for i in range(len(pb[0])):
        if i == 0:
            dip.append(str(input("Enter your name: ")))
            if i == 1:
                dip.append(str(input("Enter number : ")))
            if i == 2:
                dip.append(str(input("Enter your E-mail address: ")))
            if i == 3:
                dip.append(str(input("Enter date of birth(dd/mm/yy): ")))
            if i == 0:
                dip.append(str(input("Enter category(Family/Friends/Works/Others) ")))
        pb.append(dip)
        # And Once you modify the list, you return it to the calling function wiz main, here .
        return pb
def remove_existing(pb):
    # This function is to remove a contact's details from the phonebook
    query = str(
        input("Please enter the name of the contact you wish to remove: ")
    )
    # We'll collect name of the contact and search if it exists in our phonebook
    temp= 0
    # temp is checking variable here. We assigned a value 0 to temp.

    for i range(len(pb)):
        if query == pb[i][0]:
            temp+= 1
            # temp will be incremeted & it won't be 0 anymore in this function's scope
            print(pb.pop(i))
            # The pop function removes entry at index i
            print("This query has been removed")
            # printing a confirmation message after removal.
            # This ensures that removal was successful.
            # After removal we will return the modified phonebook to the calling function
            # which is main in our program
            return pb
    if temp == 0:
        # Now if at all any case matches temp shoul've incremented but if otherwise,
        # temp will remain 0 and that means the query does not exist in this phonebook
        print("Sorry, you have entered an invalid query.\nPlease recheck and try again later.")
        return pb
def delete_all (pb):
    # This function will simply delete all the entries in the phonebook pb
    # It will return an empty phonebook after clearing
    return pb.clear
def search_existing(pb):
    # This function searches for an existing contact and displays the result
    choice = int(input("Enter search criteria\n\n\n 1. Name\n2. Number\n3. Email-id\n4. DOB\n5.Category(Family/Friends/Work/Others)\nPlease enter:"))
    # We're doing so just to ensure that the user experience a customized search result