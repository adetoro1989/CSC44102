import tkinter as tk
from tkinter import ttk, messagebox
import sys
from pathlib import Path
#from save_ticket import gui_ticket_details

# Locate the parent ASSESSMENT directory
assessment_dir = Path(__file__).resolve().parent.parent

# Add it to Python's module search path
sys.path.insert(0, str(assessment_dir))

# Import the ticket-saving function
from save_ticket import gui_ticket_details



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



def view_tickets_window():
    messagebox.showinfo("View Tickets", "View All Tickets functionality will be implemented here.")


def update_ticket_window():
    messagebox.showinfo("Update Ticket", "Update Ticket functionality will be implemented here.")


def search_ticket_window():
    messagebox.showinfo("Search Ticket", "Search Ticket functionality will be implemented here.")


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
        command=view_tickets_window
    ).pack(pady=8, padx=15, fill="x")

    ttk.Button(
        sidebar,
        text="Update Ticket",
        style="Sidebar.TButton",
        command=update_ticket_window
    ).pack(pady=8, padx=15, fill="x")

    ttk.Button(
        sidebar,
        text="Search Ticket",
        style="Sidebar.TButton",
        command=search_ticket_window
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