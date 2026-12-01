from create_ticket import create_ticket
from view_ticket import view_all_tickets
from Search_ticket import search_ticket
from Update_ticket import update_ticket

#Generative Artificial Intelligence (GenAI), specifically OpenAI's ChatGPT, was used during the development of this project to support learning, review Python code, explain programming concepts and assist with helping to identify errors.
#ChatGPT was also used to provide suggestions relating to the structure of the Tkinter graphical interface, file handling, modular programming, and the spell checks on the technical report.
# This is the landing page for the text-based application and the logic below (if-else) statement
#Calls the function based on the choices made
def main():
    while True:
        print("\n===== HELP DESK TICKET SYSTEM =====")
        print("1. Create a new ticket")
        print("2. View all tickets")
        print("3. Search for a ticket by ID")
        print("4. Update Existing Ticket")
        print("5. Exit")
        #The while True block of code keeps it running after the execution of previously selected choice
        #For every of the choices made below, the functions from the modukes written will be called and any white spaces will be removed
        #using the strip() function
        choice = input("Please select an option (1-5): ").strip()      
        if choice == '1':
            create_ticket()
        elif choice == '2':
            view_all_tickets()
        elif choice == '3':
            search_ticket()
        elif choice == '4':
            update_ticket()
        elif choice == '5':
            print("Thank You for your time. Goodbye!!")
            break
        else:
            print("Invalid option. Please try again.")
if __name__ == "__main__":
    main()