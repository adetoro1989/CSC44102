import random as rn
import ast
from pathlib import path

# We nned to create a function that will grab the details entered 
# into the create ticket window in the GUI

def gui_ticket_details(name, email, dept, issue, priority):
    
    # Lets locate the ticket.txt file to be sure its where we want it
    file_path = path(__file__).resolve().parent / "ASSESSMENT" / "tickets.txt"

    #Lets be sure the path exist
    file_path.parent.mkdir(parents=True, exist_ok=True)

    existing_ticket_numbers = [] #We need to read an empty dictionary so we can write our 
    #new details to it

    if file_path.exists():
        with open(file_path, "r") as file:
            for line in file:
                if line.strip():
                    ticket = ast.literal_eval(line.strip())
                    existing_ticket_numbers.append(ticket["Ticket Number"])

    while True: #While the above is true, then generate a random ticket number and then 
        # break out of the while loop as inidicated below
        ticket_number = rn.randint(1000, 9999)
        
        if ticket_number not in existing_ticket_numbers:
            break

    # Lets create the dictionary from the values entered in the GUI

    user_ticket = {
        "Name": name,
        "Email": email,
        "Department": dept,
        "Issue": issue,
        "Priority": priority,
        "Ticket Number": ticket_number,
        "Ticket_Status": "Open",
        "Ticket_Response": ""
    }

    #Lets save generated dictionary details in the file

    with open(file_path, "a") as file:
        file.write(f"{user_ticket}\n")

    #Lets return the newly created ticket

    return user_ticket