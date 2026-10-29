import os
from create_ticket import create_ticket
#This module ensures that ticket details can be updated. An instance will be if the support specialist picks up a ticket, He or she can update and make changes
#to thet ticket and submit it and the updated information will be written to the ticket.txt file

def update_ticket():
    try:
        ticket_ID = int(input("Please enter the ticket ID of ticket you want to make changes to: "))
    except ValueError:
        print("Invalid ticket ID. Please enter a valid integer.")
        return
    if not os.path.exists("./ASSESSMENT/tickets.txt"):
        print("No tickets found.")
        return
    with open("./ASSESSMENT/tickets.txt", "r") as file:
        for line in file:
            ticket = eval(line.strip())
            if ticket['Ticket Number'] == ticket_ID:
                print(f"Ticket Details to be edited or updated are: {ticket}")
                status = input("Enter the status of the ticket: ")
                response = input("Enter an updated response: ")
#               user_ticket["Name"] = name
                ticket["Ticket_Status"= status
#               ticket["Ticket_Response"] = response
#               ticket.update({"Ticket_Status": status})
#               ticket.update({"Ticket_Response": response})
                with open("./ASSESSMENT/tickets.txt", "a") as file:
                    file.write(f"{ticket}")
                print(f"Ticket Updated Successfully")
                return
update_ticket()