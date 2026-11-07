#This python file will hold the functionality to search the tickets by ID
#And return the search result to a frame in the search ticket window in the GUI
#this file will then imported into the gui.py file sow e can call the function to search and display
#the results in the search ticket window in the GUI
import ast
from pathlib import Path

def search_ticket_by_id(ticket_number):
    #Lets locate the ticket.txt file to be sure we have it.
    file_path = Path(__file__).resolve().parent / "tickets.txt"

    #Lets check if the file exists and if it doesnt, we return none
    if not file_path.exists():
        return None

    #Lets read the content of the file
    with open(file_path, "r") as file:
        for line in file:
            if line.strip():
                ticket = ast.literal_eval(line.strip()) #Convert the text to a dictionary
                if str(ticket["Ticket Number"]) == str(ticket_number): #Check if the ticket number matches the search query
                    return ticket #Return the ticket if found
    
    return None #Return None if ticket is not found
