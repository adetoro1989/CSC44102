import ast
from pathlib import Path

#Lets define the function that view all tickets in the ticket.txt file
#This function will be used as a command in the GUI to view all tickets in the ticket.txt file and display
# them in a frame in the view ticket window in the GUI

def view_all_gui():
    #Lets locate the ticket.txt file to be sure we have it.
    file_path = Path(__file__).resolve().parent / "tickets.txt"

    #Lets check if the file exists and if it doesnt, we return none
    if not file_path.exists():
        return None

    #Lets read the content of the file
    with open(file_path, "r") as file:
        tickets = file.readlines()

    if not tickets:
        return None
    
    all_tickets = []
    
    for ticket in tickets:
        ticket_details = ast.literal_eval(ticket.strip()) #Convert the text to a dictionary
        all_tickets.append(ticket_details)
    
    return all_tickets