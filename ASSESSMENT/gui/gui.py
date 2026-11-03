import tkinter as tk
from tkinter import ttk, messagebox


# --------------------------------------------------
# WINDOW FUNCTIONS
# --------------------------------------------------

def create_ticket_window():
    messagebox.showinfo("Create Ticket", "Create Ticket functionality will be implemented here.")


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
        command=create_ticket_window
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