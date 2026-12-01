import tkinter as tk
from tkinter import ttk, messagebox
import sys
from pathlib import Path

#Generative Artificial Intelligence (GenAI), specifically OpenAI's ChatGPT, was used during the development of this project to support learning, review Python code, explain programming concepts and assist with helping to identify errors.
#ChatGPT was also used to provide suggestions relating to the structure of the Tkinter graphical interface, file handling, modular programming, and the spell checks on the technical report.

# Locate the parent ASSESSMENT directory
assessment_dir = Path(__file__).resolve().parent.parent

# Add it to Python's module search path
sys.path.insert(0, str(assessment_dir))

# Import the ticket-saving function
from save_ticket import gui_ticket_details
from search_gui import search_ticket_by_id #We will be using this function to search
#for ticket by ID and return the result to the search ticket window in the GUI
from view_all_gui import view_all_gui #We will be using this function to view all tickets
from update_ticket_gui import update_ticket #We will be using this function to update ticket in terms of status, response and other details. 
#This function will be called when the user clicks on the update ticket button in the GUI

# --------------------------------------------------
# WINDOW FUNCTIONS
# --------------------------------------------------
#This is the gui window for creating ticket after clicking on create ticket button on the landing page or dashboard
def create_ticket_window(root):
    ticket_window = tk.Toplevel(root)
    ticket_window.title("Create New Ticket")
    ticket_window.geometry("700x700")
    ticket_window.configure(bg="#F4F6F9")
    ticket_window.resizable(False, False) #This prevents the new window from resizing

    heading = tk.Label(
        ticket_window,
        text = "CREATE A NEW SUPPORT TICKET HERE",
        font=("Arial", 19, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    form_frame = tk.Frame(
        ticket_window,
        bg="#F4F6F9"
    )
    form_frame.pack(padx=30, pady=10, fill="both")

    #Define the label for the name of requester
    name_label = tk.Label(
    form_frame,
    text="Requester's Name:",
    font=("Arial", 11),
    bg="#F4F6F9"
)

    name_label.pack(anchor="w", pady=(10, 5))

    #Define the form field where users will enter thier name
    name_entry = ttk.Entry(
    form_frame,
    width=50
)
    name_entry.pack(fill="x")

    #Define Form label for Email
    email_label = tk.Label(
        form_frame,
        text="Email of Requester:",
        font=("Arial", 11),
        bg="#F4F6F9"
    )
    email_label.pack(anchor="w", pady=(10, 5))
    
    #Define the form field where users will enter thier name
    email_entry = ttk.Entry(
    form_frame,
    width=50
    )
    email_entry.pack(fill="x")

    #Define the form field for department
    dept_label = tk.Label(
        form_frame,
        text = "Department of Requester",
        font = ("Arial", 11),
        bg = "#F4F6F9"
    )
    dept_label.pack(anchor="w", pady=(10, 5))

    dept_entry = ttk.Entry(
        form_frame,
        width = 50
    )
    dept_entry.pack(fill="x")

    #Define the form for Issue experienced. which will be a text area
    issue_label = tk.Label(
        form_frame,
        text = "Describe the Issue You are Experiencing",
        font = ("Arial", 11),
        bg = "#F4F6F9"
    )
    issue_label.pack(anchor="w", pady=(10, 5))

    issue_entry = tk.Text(
        form_frame,
        width=50,
        height = 15,
        font=("Arial", 11),
        wrap="word"
    )
    issue_entry.pack(fill="x", padx=10, pady=5)
    #issue_entry.pack(fill="y")
    priority_label = tk.Label(
        form_frame,
        text = "Choose the Priority of your ticket",
        font=("Arial", 11),
        bg="#F4F6F9"
    )
    priority_label.pack(anchor="w", pady=(10, 5))

    priority_options = ["Low", "Medium", "high"]
    priority_entry = ttk.Combobox(
        form_frame,
        values=priority_options,
        state="readonly",
        width = 47 
    )
    priority_entry.pack(pady=5, padx=10, fill="x")
    priority_entry.set("Select Priority of ticket")

    # Adding another frame or container for submit button, Close button and Clear Button

    button_frame = tk.Frame(
        form_frame,
        bg="#F4F6F9"
    )
    button_frame.pack(pady=25)

    # Grab or retrieve the information entered into the form fields and assign a variable to them so they can be
    #written and saved to the text file.
    name = name_entry.get()
    email = email_entry.get()
    dept = dept_entry.get()
    issue = issue_entry.get("1.0", "end-1c")
    priority = priority_entry.get()

    #Create functions that defines the actions of the buttons within the Create ticket window
    def clear_form():
        name_entry.delete(0, tk.END)
        dept_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        issue_entry.delete("1.0", tk.END)
        priority_entry.set("")

    def submit_ticket():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        dept = dept_entry.get().strip()
        issue = issue_entry.get("1.0", "end-1c").strip()
        priority = priority_entry.get().strip()

        #We need to validate the form so people dont submit empty fields
        if not name or not email or not dept or not issue or not priority:
            messagebox.showwarning(
                "Missing Information",
                "Please complete all field as required",
                parent=ticket_window
            )
            return
        #ticket_number = generate_ticket_number()

        try:
            user_ticket = gui_ticket_details(
                name,
                email,
                dept,
                issue,
                priority
            )

            messagebox.showinfo(
                "Ticket Created Successfully",
                f"Your ticket has been created sucessfully!\n"
                f"Ticket number: {user_ticket["Ticket Number"]}",
                parent=ticket_window
            )

            clear_form()

        except (OSError, ValueError, KeyError, SyntaxError) as error:

            messagebox.showerror(
                "ticket Creation Failed",
                f"Unable to Create ticket: {error}",
                parent=ticket_window
            )
    

        # Lets write the generated ticket details to be saved

    # Submit Ticket button
    ttk.Button(
    button_frame,
    text="Submit Ticket",
    command=submit_ticket
    ).pack(side="left", padx=5)

    # Clear Form button
    ttk.Button(
    button_frame,
    text="Clear Form",
    command=clear_form
    ).pack(side="left", padx=5)

    # Close button
    ttk.Button(
    button_frame,
    text="Close",
    command=ticket_window.destroy
    ).pack(side="left", padx=5)



def view_tickets_window(root):
    view_ticket_window = tk.Toplevel(root)
    view_ticket_window.title("View All Helpdesk Tickets")
    view_ticket_window.geometry("950x650")
    view_ticket_window.configure(bg="#F4F6F9")
    view_ticket_window.resizable(True, True)

    heading = tk.Label(
        view_ticket_window,
        text = "ALL HELP DESK TICKETS",
        font = ("Arial", 19, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    heading.pack(pady=30)

    all_tickets = view_all_gui()

    #Lets display total number of tickets already created in the ticket.txt file

    total_label = tk.Label(
        view_ticket_window,
        text = f"Total Tickets Created: {len(all_tickets) if all_tickets else 0}",
        font = ("Arial", 12, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    total_label.pack(anchor="w", padx=30, pady=10)

    #lets create a frame to hold the tabular view of the tickets in the ticket.txt file. 
    # We will use a treeview widget to display the tickets in a tabular format

    #Lets display all tickets in a frame
    ticket_frame = ttk.Frame(
        view_ticket_window,)
    ticket_frame.pack(padx=30, pady=10, fill="both", expand=True)

    #Create and define table columns for the treeview widget to display the tickets in a tabular format
    columns = ("Ticket Number", "Name", "Email", "Department", "Issue", "Priority", "Status", "Response")

    ticket_table = ttk.Treeview(
        ticket_frame,
        columns=columns,
        show="headings"
    )

    # Set column headings
    for col in columns:
        ticket_table.heading(col, text=col)

    ticket_table.column("Ticket Number", width=100, anchor="center")
    ticket_table.column("Name", width=150, anchor="w")
    ticket_table.column("Email", width=200, anchor="w")
    ticket_table.column("Department", width=150, anchor="w")
    ticket_table.column("Issue", width=250, anchor="w")
    ticket_table.column("Priority", width=100, anchor="center")
    ticket_table.column("Status", width=100, anchor="center")
    ticket_table.column("Response", width=250, anchor="w")

    #lets create a vertical scrollbar for the treeview widget to display the tickets in a tabular format
    scrollbar = ttk.Scrollbar(
        ticket_frame,
        orient="vertical",
        command=ticket_table.yview
    )
    ticket_table.configure(yscrollcommand=scrollbar.set)

    scrollbar_x = ttk.Scrollbar(
        ticket_frame,
        orient="horizontal",
        command=ticket_table.xview
    )
    ticket_table.configure(xscrollcommand=scrollbar_x.set)

    #Dispplay the table and scrollbar in the frame
    ticket_table.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    #scrollbar_x.pack(side="bottom", fill="x")

    #Lets check whether ticket record exists and if it does, 
    # we will display the tickets in the treeview widget in a tabular format
    if not all_tickets:
        messagebox.showinfo(
            "No Tickets Found",
            "No tickets have been created yet.",
            parent=view_ticket_window
        )
    else:
        for ticket in all_tickets:
            ticket_table.insert(
                "",
                "end",
                values=(
                    ticket.get("Ticket Number", "N/A"),
                    ticket.get("Name", "N/A"),
                    ticket.get("Email", "Not provided"),
                    ticket.get("Department", "N/A"),
                    ticket.get("Issue", "N/A"),
                    ticket.get("Priority", "N/A"),
                    ticket.get("Ticket_Status", "Open"),
                    ticket.get("Ticket_Response", "No response yet")
                )
            )

    #Lets create a close button to close the view all tickets window
    close_button = ttk.Button(
        view_ticket_window,
        text = "Close",
        command = view_ticket_window.destroy
    )
    close_button.pack(pady=15)


def update_ticket_window(root):
    # Lets create the update ticket window to allow users to update the status and response of a ticket
    update_window = tk.Toplevel(root)
    update_window.title("Update Helpdesk Ticket")
    update_window.geometry("750x750")
    update_window.configure(bg="#F4F6F9")
    update_window.resizable(False, False) #This prevents the new window from resizing

    #Lets bring the window to the front and set focus on it
    update_window.grab_set() #This prevents the user from interacting with the main window while the update window is open
    update_window.transient(root) #This makes the update window always on top of the main window
    update_window.focus_set() #This sets the focus on the update window when it is opened


    #Creating a windows heading for the update ticket window
    window_heading = tk.Label(
        update_window,
        text = "UPDATE A HELP DESK TICKET",
        font = ("Arial", 19, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    window_heading.pack(pady=(30, 10))

    form_frame = tk.Frame(
        update_window,
        bg = "#F4F6F9"
    )
    form_frame.pack(padx=30, fill="both")

    #Ticket ID label and entry field
    ticket_label = tk.Label(
        form_frame,
        text = "Enter the Ticket ID you want to update",
        font = ("Arial", 11),
        bg = "#F4F6F9"
    )
    ticket_label.pack(anchor="w", pady=(10, 5))

    #Ticket ID entry field
    ticketID_entry = ttk.Entry(
        form_frame,
        font=("Arial", 11),
        width=50
    )
    ticketID_entry.pack(anchor="w", pady=(0, 10))

    #Frame for Displaying existing ticket details
    details_frame = tk.LabelFrame(
        form_frame,
        text = "Existing Ticket Details",
        font = ("Arial", 12, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9",
        padx = 15,
        pady = 15
    )
    details_frame.pack(pady=5, fill="x", expand=True)

    #Ticket information label to display the existing ticket details after the user clicks on the search button
    ticket_info_label = tk.Label(
        details_frame,
        text = "Existing Ticket Details will be displayed here",
        font = ("Arial", 12),
        fg = "#172B4D",
        bg = "#F4F6F9",
        justify = "left",
        anchor = "nw",
        wraplength=620
    )
    ticket_info_label.pack(fill="x")

    #Lets create a variable to store the currently selected ticket

    current_ticket = {"ticket": None}

    #Lets create a frame for the editable ticket information

    update_frame = tk.LabelFrame(
        form_frame,
        text = "Update Ticket Information",
        font = ("Arial", 12, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9",
        padx = 15,
        pady = 15
    )
    update_frame.pack(pady=10, fill="x")

    #Ticket status label
    status_label = tk.Label(
        update_frame,
        text = "Ticket Status:",
        font = ("Arial", 12),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    status_label.pack(anchor="w", pady=(5, 5))

    # Ticket status dropdown menu
    status_options = ["Open", "In Progress", "Resolved", "Closed"]
    
    #Ticket status entry field
    status_entry = ttk.Combobox(
        update_frame,
        font=("Arial", 12),
        width=50,
        state="readonly",
        values=status_options
    )
    status_entry.pack(anchor="w", pady=(0, 15))

    #Ticket response label
    response_label = tk.Label(
        update_frame,
        text = "Ticket Response:",
        font = ("Arial", 12),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    response_label.pack(anchor="w", pady=(5, 5))

    #Ticket response entry field
    response_entry = tk.Text(
        update_frame,
        font=("Arial", 12),
        width=50,
        height=5,
        wrap="word"
    )
    response_entry.pack(fill="x", pady=(0, 10))

    #lets define a function to find an existing ticket

    def find_ticket():
        ticket_number = ticketID_entry.get().strip()
        if not ticket_number:
            messagebox.showwarning(
                "Missing Information",
                "Please enter a Ticket ID to search.",
                parent=update_window
            )
            return

        ticket = search_ticket_by_id(ticket_number)
        if ticket is None:
            current_ticket["ticket"] = None

            ticket_info_label.config(text="No Ticket with this Ticket ID exists.", fg="#DC2626")
            status_entry.set("")
            status_entry.config(state="normal")
            status_entry.config(state="disabled")

            response_entry.config(state="normal")
            response_entry.delete("1.0", tk.END)
            response_entry.config(state="disabled")

            return

        #Store the retrieved ticket in the current_ticket dictionary
        current_ticket["ticket"] = ticket

        #Display the existing ticket details in the ticket_info_label
        ticket_info_text = (
            f"Ticket Number: {ticket.get('Ticket Number', 'N/A')}\n"
            f"Name: {ticket.get('Name', 'N/A')}\n"
            f"Email: {ticket.get('Email', 'Not provided')}\n"
            f"Department: {ticket.get('Department', 'N/A')}\n"
            f"Issue: {ticket.get('Issue', 'N/A')}\n"
            f"Priority: {ticket.get('Priority', 'N/A')}\n"
            f"Status: {ticket.get('Ticket_Status', 'Open')}\n"
        )
        ticket_info_label.config(text=ticket_info_text, fg="#172B4D")

        #Lets populate the editable fields with the existing ticket details
        status_entry.set(ticket.get("Ticket_Status", "Open"))
        status_entry.config(state="normal")

        response_entry.config(state="normal")
        response_entry.delete("1.0", tk.END)
        response_entry.insert(tk.END, ticket.get("Ticket_Response", ""))

    #Lets create a function to update the ticket information
    def save_changes():
        ticket = current_ticket.get("ticket")
        if ticket is None:
            messagebox.showwarning(
                "No Ticket Selected",
                "Please search for a ticket before attempting to update.",
                parent=update_window
            )
            return

        ticket_number = ticket.get("Ticket Number")
        status = status_entry.get().strip()
        response = response_entry.get("1.0", "end-1c").strip()

        if not status:
            messagebox.showwarning(
                "Missing Information",
                "Please select a status for the ticket.",
                parent=update_window
            )
            return

        try:
            success, message = update_ticket(ticket_number, status, response)
            if success:
                messagebox.showinfo(
                    "Ticket Updated Successfully",
                    f"Ticket ID {ticket_number} has been updated successfully.",
                    parent=update_window
                )
                # Optionally, you can clear the fields or reset the form after a successful update
                ticketID_entry.delete(0, tk.END)
                ticket_info_label.config(text="Existing Ticket Details will be displayed here", fg="#172B4D")
                status_entry.set("")
                response_entry.delete("1.0", tk.END)
                current_ticket["ticket"] = None
            else:
                messagebox.showerror(
                    "Update Failed",
                    message,
                    parent=update_window
                )
        except (OSError, ValueError, KeyError, SyntaxError) as error:
            messagebox.showerror(
                "Update Failed",
                f"Unable to update ticket: {error}",
                parent=update_window
            )

    #Lets define a function to clear the search result and the editable fields
    def clear_fields():
        ticketID_entry.delete(0, tk.END)
        ticket_info_label.config(text="Existing Ticket Details will be displayed here", fg="#172B4D")
        status_entry.set("")
        response_entry.delete("1.0", tk.END)
        current_ticket["ticket"] = None

        status_entry.config(state="normal")
        status_entry.config(state="disabled")
        status_entry.set("")

        response_entry.config(state="normal")
        response_entry.delete("1.0", tk.END)
        response_entry.config(state="disabled")

    # Button frame
    button_frame = tk.Frame(
    form_frame,
    bg="#F4F6F9"
)
    button_frame.pack(pady=15, side="bottom")

    ttk.Button(
        button_frame,
        text = "Search Ticket",
        command = find_ticket
    ).pack(side="left", padx=5)

    # Save Changes button
    ttk.Button(
    button_frame,
    text="Save Changes",
    command=save_changes
    ).pack(side="left", padx=5)

    # Clear button
    ttk.Button(
    button_frame,
    text="Clear Form",
    command=clear_fields
    ).pack(side="left", padx=5)

    # Close button
    ttk.Button(
    button_frame,
    text="Close",
    command=update_window.destroy
    ).pack(side="left", padx=5)




    #messagebox.showinfo("Update Ticket", "Update Ticket functionality will be implemented here.")


def search_ticket_window(root):
    #Lets create separate window for the search ticket window
    search_window = tk.Toplevel(root)
    search_window.title("Search for Helpdesk Ticket")
    search_window.geometry("650x600")
    search_window.configure(bg="#F4F6F9")
    search_window.resizable(False, False) #This prevents the new window from resizing
    #search_window.grab_set() #This prevents the user from interacting 
    #with the main window while the search window is open
    #search_window.transient(root) #This makes the search window always on top of the main window
    #search_window.focus_set() #This sets the focus on the search window when it is opened

    window_heading = tk.Label(
        search_window,
        text = "SEARCH FOR A HELP DESK TICKET",
        font = ("Arial", 19, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9"
    )
    window_heading.pack(pady=(30, 10))

    #Lets build a search frame to hold the search form and the search results
    search_frame = tk.Frame(
        search_window,
        bg = "#F4F6F9"
    )
    search_frame.pack(padx=30, pady=10, fill="both")

    #Lets create a label and entry to recieve ticket ID input from user

    ticket_label = tk.Label(
        search_frame,
        text = "Enter the Ticket ID you want to search for",
        font = ("Arial", 11),
        bg = "#F4F6F9"
    )
    ticket_label.pack(anchor="w", pady=(10, 5))

    ticketID_entry = ttk.Entry(
        search_frame,
        font=("Arial", 11)
    )
    ticketID_entry.pack(anchor="w", pady=(0, 10))

    #lets bring up the result frame where the search result will be displayed after
    #the user clicks on the search button
    
    result_frame = tk.LabelFrame(
        search_window,
        text = "Search Result",
        font = ("Arial", 12, "bold"),
        fg = "#172B4D",
        bg = "#F4F6F9",
        padx = 15,
        pady = 15
    )
    result_frame.pack(pady=10, fill="both", expand=True)

    result_label = tk.Label(
        result_frame,
        text = "Search Result will be displayed here",
        font = ("Arial", 12),
        fg = "#172B4D",
        bg = "#F4F6F9",
        justify = "left",
        anchor = "nw"
    )
    result_label.pack(fill="both", expand=True)

    #lets define a seacrh function that will be called when the user clicks on the search button
    def search_ticket():
        ticket_number = ticketID_entry.get().strip()
        if not ticket_number:
            messagebox.showwarning(
                "Missing Information",
                "Please enter a Ticket ID to search.",
                parent=search_window
            )
            return

        ticket = search_ticket_by_id(ticket_number)
        if ticket:
            result_text = (
                f"Ticket Number: {ticket.get('Ticket Number', 'N/A')}\n"
                f"Name: {ticket.get('Name', 'N/A')}\n"
                f"Email: {ticket.get('Email', 'Not provided')}\n"
                f"Department: {ticket.get('Department', 'N/A')}\n"
                f"Issue: {ticket.get('Issue', 'N/A')}\n"
                f"Priority: {ticket.get('Priority', 'N/A')}\n"
                f"Status: {ticket.get('Ticket_Status', 'Open')}\n"
                f"Response: {ticket.get('Ticket_Response', 'No response yet')}"
            )
        else:
            result_text = "No Ticket with this Ticket ID exists."

        result_label.config(text=result_text, fg="#172B4D")

    #Lets create button frame which will house the search button and exit
    #button for the search ticket window
    button_frame = tk.Frame(
        search_frame,
        bg = "#F4F6F9"
    )
    button_frame.pack(pady=15)

    #Creating a Search button
    ttk.Button(
        button_frame,
        text = "Search Ticket",
        command = search_ticket
    ).pack(side="left", padx=5)

    

    #Creating a Clear button to clear the search result and the ticket ID entry field
    def clear_search():
        ticketID_entry.delete(0, tk.END)
        result_label.config(text="Search Result will be displayed here", fg="#172B4D")
    ttk.Button(
        button_frame,
        text = "Clear Search",
        command = clear_search
    ).pack(side="left", padx=5)

    #Creating a Close button to close the search ticket window
    ttk.Button(
        button_frame,
        text = "Close",
        command = search_window.destroy
    ).pack(side="left", padx=5)
    


# --------------------------------------------------
# MAIN APPLICATION WINDOW
# --------------------------------------------------

def main_window():

    # Create the main application window
    root = tk.Tk()

    root.title("Help Desk Ticketing System")
    root.geometry("900x600")
    root.minsize(750, 500)
    root.configure(bg="#F4F6F9")

    # --------------------------------------------------
    # BUTTON STYLING
    # --------------------------------------------------

    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Sidebar.TButton",
        font=("Arial", 11, "bold"),
        foreground="white",
        background="#2563EB",
        padding=(10, 12),
        borderwidth=0
    )

    style.map(
        "Sidebar.TButton",
        background=[
            ("active", "#3B82F6"),
            
        ],
        foreground=[
            ("active", "white")
        ]
    )

    style.configure(
        "Exit.TButton",
        font=("Arial", 11, "bold"),
        foreground="white",
        background="#DC2626",
        padding=(10, 12),
        borderwidth=0
    )

    style.map(
        "Exit.TButton",
        background=[
            ("active", "#B91C1C"),
            ("pressed", "#991B1B")
        ]
    )

    # --------------------------------------------------
    # LEFT NAVIGATION PANEL
    # --------------------------------------------------

    sidebar = tk.Frame(
        root,
        bg="#172B4D",
        width=220
    )

    sidebar.pack(
        side="left",
        fill="y"
    )

    # Prevent sidebar from changing its specified width
    sidebar.pack_propagate(False)

    # Sidebar heading
    sidebar_heading = tk.Label(
        sidebar,
        text="HELP DESK",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#172B4D"
    )

    sidebar_heading.pack(pady=(35, 10))

    # Sidebar description
    sidebar_description = tk.Label(
        sidebar,
        text="Ticket Management System",
        font=("Arial", 9),
        fg="#CBD5E1",
        bg="#172B4D"
    )

    sidebar_description.pack(pady=(0, 35))

    # --------------------------------------------------
    # NAVIGATION BUTTONS
    # --------------------------------------------------

    ttk.Button(
        sidebar,
        text="Create Ticket",
        style="Sidebar.TButton",
        command=lambda: create_ticket_window(root)
    ).pack(pady=8, padx=15, fill="x")

    ttk.Button(
        sidebar,
        text="View All Tickets",
        style="Sidebar.TButton",
        command=lambda: view_tickets_window(root)
    ).pack(pady=8, padx=15, fill="x")

    ttk.Button(
        sidebar,
        text="Update Ticket",
        style="Sidebar.TButton",
        command=lambda: update_ticket_window(root)
    ).pack(pady=8, padx=15, fill="x")

    ttk.Button(
        sidebar,
        text="Search Ticket",
        style="Sidebar.TButton",
        command=lambda: search_ticket_window(root)
    ).pack(pady=8, padx=15, fill="x")

    # Exit button
    ttk.Button(
        sidebar,
        text="Exit",
        style="Exit.TButton",
        command=root.destroy
    ).pack(
        side="bottom",
        pady=25,
        padx=15,
        fill="x"
    )

    # --------------------------------------------------
    # RIGHT MAIN CONTENT PANEL
    # --------------------------------------------------

    main_content = tk.Frame(
        root,
        bg="#F4F6F9"
    )

    main_content.pack(
        side="right",
        fill="both",
        expand=True
    )

    # Welcome heading
    welcome = tk.Label(
        main_content,
        text="WELCOME TO THE HELP DESK",
        font=("Arial", 24, "bold"),
        fg="#172B4D",
        bg="#F4F6F9"
    )

    welcome.pack(pady=(70, 15))

    # Welcome description
    description = tk.Label(
        main_content,
        text="Manage and track your support requests from one place.",
        font=("Arial", 12),
        fg="#64748B",
        bg="#F4F6F9"
    )

    description.pack(pady=10)

    # Information section
    information = tk.Label(
        main_content,
        text=(
            "Welcome to the Help Desk Ticketing System.\n\n"
            "Use the navigation menu on the left hand side to manage support tickets.\n\n"
            "You can create, view, search and update tickets."
        ),
        font=("Arial", 12),
        fg="#334155",
        bg="#F4F6F9",
        justify="center"
    )

    information.pack(pady=50)

    root.mainloop()


if __name__ == "__main__":
    main_window()