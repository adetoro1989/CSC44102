import os
#This module ensures that ticket details can be updated. An instance will be if the support specialist picks up a ticket, He or she can update and make changes
#to thet ticket and submit it and the updated information will be written to the ticket.txt file

def update_ticket():
    try:
        ticket_ID = int(input("Please enter the ticket ID you will like to view: "))
    except ValueError:
        print("Invalid ticket ID. Please enter a valid integer.")
        return
    if not os.path.exists("./ASSESSMENT/tickets.txt"):
        print("No tickets found.")
        return
    with open("./ASSESSMENT/tickets.txt", "r") as file:
        for line in file:
            ticket = eval(line.strip())
            if int(ticket(['Ticket Number'])) == ticket_ID:
                print(f"Ticket Details to be edited or updated are:
            
            