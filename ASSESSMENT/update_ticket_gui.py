#This function updates the status and response of a ticket in the tickets.txt file based 
# on the provided ticket_ID. It reads all existing tickets, finds the specified ticket, updates its status and response, and then saves all tickets back to the file. If the ticket is not found 
# or if there are no tickets, it returns an appropriate message.


import ast
from pathlib import Path


def update_ticket(ticket_ID, status, response):
    # Lets locate the tickets.txt file to be sure we have it.
    
    filename = Path(__file__).resolve().parent / "tickets.txt"

    if not filename.exists():
        return False, "No tickets found."

    all_tickets = []

    # Read all existing tickets
    with open(filename, "r") as file:
        for line in file:
            if line.strip():
                ticket = ast.literal_eval(line.strip())
                all_tickets.append(ticket)

    # Find and update the requested ticket
    ticket_found = False

    for ticket in all_tickets:
        if str(ticket.get("Ticket Number")) == str(ticket_ID):
            ticket["Ticket_Status"] = status
            ticket["Ticket_Response"] = response
            ticket_found = True
            break

    if not ticket_found:
        return False, f"Ticket ID {ticket_ID} was not found."

    # Save all tickets back to the file
    with open(filename, "w") as file:
        for ticket in all_tickets:
            file.write(str(ticket) + "\n")

    return True, "Ticket updated successfully."