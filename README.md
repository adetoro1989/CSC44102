# Help Desk Ticket Management System

A Python-based help desk application for recording, finding, viewing, and updating IT support requests. The project includes **two versions of the same ticket-management system**:

- **Command-line interface (CLI)** — a text-based menu for working with tickets in a terminal.
- **Graphical user interface (GUI)** — a desktop application built with **Tkinter**, featuring forms, buttons, and a ticket table.

The project was developed as part of a Python programming assessment. Its focus is on applying core programming concepts to a practical IT-support scenario, with reusable functions shared across the CLI and GUI where appropriate.

## Features

| Feature | Description |#Generative Artificial Intelligence (GenAI), specifically OpenAI's ChatGPT, was used during the development of this project to support learning, review Python code, explain programming concepts and assist with helping to identify errors.
#ChatGPT was also used to provide suggestions relating to the structure of the Tkinter graphical interface, file handling, modular programming, and the spell checks on the technical report.
| --- | --- |
| Create ticket | Record a support request with the user's name, department, issue, and priority; the GUI also collects an email address. |
| Unique ticket ID | Generate a four-digit ticket number and check it against existing records before saving. |
| Search ticket | Find a ticket by its ID and display the saved details. |
| View all tickets | List saved requests in the terminal or a Tkinter `Treeview` table. |
| Update ticket | Change a ticket's status and support response while preserving its other information. |
| Local storage | Save records in `tickets.txt` so they remain available between application runs. |
| Validation and feedback | Show prompts or GUI messages for missing inputs, unknown ticket IDs, and other handled conditions. |

The GUI provides a dashboard with **Create Ticket**, **View All Tickets**, **Search Ticket**, **Update Ticket**, and **Exit** actions. Ticket status options include **Open**, **In Progress**, **Resolved**, and **Closed**.

## Built With

- **Python 3** — application logic, dictionaries, lists, loops, functions, file handling, and exception handling.
- **Tkinter / `ttk`** — desktop windows, forms, buttons, dropdowns, and tables.
- **`pathlib`** — file paths relative to the program modules.
- **`ast.literal_eval`** — parsing previously saved dictionary records.
- **Text-file storage** — a straightforward alternative to a database for this learning project.

No third-party Python packages are required by the core implementation.

## Project Structure

The following reflects the structure used during development. Check the names and locations against the final files in your repository before publishing.

```text
helpdesk_system/
├── README.md
└── ASSESSMENT/
    ├── main.py                 # CLI entry point and menu
    ├── create_ticket.py        # CLI ticket creation
    ├── save_ticket.py          # Ticket saving logic used by the GUI
    ├── Search_ticket.py        # Search for a ticket by ID
    ├── view_ticket.py          # Read all saved tickets
    ├── update_ticket.py        # Update ticket status and response
    ├── update_ticket_gui.py    # Update Ticket window
    ├── tickets.txt             # Local ticket records
    └── gui/
        └── gui.py              # Main Tkinter dashboard and GUI windows
```

> **Note:** Python filenames are case-sensitive on Linux. Keep `Search_ticket.py` and its import statements consistent.

## Getting Started

### Prerequisites

- Python 3 installed (`python3 --version`)
- Tkinter available for the GUI
- A terminal or command prompt

On Ubuntu/Debian, Tkinter can typically be installed with:

```bash
sudo apt update
sudo apt install python3-tk
```

### Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/adetoro1989/helpdesk_system.git
cd helpdesk_system
```

Alternatively, download the repository ZIP and extract it.

### Run the CLI Version

From the **repository root**, run:

```bash
python3 ASSESSMENT/main.py
```

Use the on-screen menu to create, search, view, or update tickets. The CLI displays its results in the terminal.

### Run the GUI Version

From the **repository root**, run:

```bash
python3 ASSESSMENT/gui/gui.py
```

The Tkinter dashboard will open. Select the action you want to perform:

1. **Create Ticket:** Enter the requested details and submit the form. The system saves the ticket and displays its ID.
2. **Search Ticket:** Enter a ticket number and choose **Search Ticket** to display the matching record.
3. **View All Tickets:** Open the table of saved tickets.
4. **Update Ticket:** Enter a ticket number, select **Search Ticket**, edit its status or response, and choose **Save Changes**.
5. **Exit:** Close the application.

If your repository places the Python files directly at the root rather than inside `ASSESSMENT/`, adjust the paths in these commands accordingly.

## How It Works

```text
                  Start application
                         |
                  CLI menu / GUI
                         |
                  Select an action
          _______________|_______________
         |               |               |
    Create ticket    Search ticket   View all tickets
         |               |               |
    Validate form    Enter ticket ID  Read saved records
         |               |               |
    Generate ID      Find matching ID  Display ticket list
         |               |
    Save record      Display result
         |
     Confirmation

    Update ticket (another menu/dashboard action)
         |
    Find existing ticket by ID
         |
    Edit status and response
         |
    Write updated records to tickets.txt
         |
    Display success/failure feedback
```

The program stores ticket records locally in **`ASSESSMENT/tickets.txt`**. Ticket-management functions read from and write to this file; the user interfaces are responsible for collecting input and presenting output.

### Ticket Data Format

Each non-empty line of `tickets.txt` represents a Python dictionary. A typical record has the following structure (illustrative values):

```python
{
    'Name': 'Example User',
    'Email': 'example@example.com',
    'Department': 'IT',
    'Issue': 'Unable to access a shared printer',
    'Priority': 'Medium',
    'Ticket Number': 2588,
    'Ticket_Status': 'Open',
    'Ticket_Response': ''
}
```

In the actual file, each dictionary is written on **one line**. Older records may omit fields such as `Email`; the GUI uses dictionary `.get()` in relevant places to handle missing optional keys.

## Testing

The project has been developed and checked incrementally, including:

- Creating a ticket and verifying that it is saved to the intended file.
- Finding saved tickets by their IDs.
- Reading and displaying multiple records in the GUI ticket table.
- Handling older records without an `Email` field.
- Debugging Tkinter window callbacks, widget options, colour values, and layouts.

Before treating the project as fully tested, run the final versions of **both** applications and verify update persistence, invalid inputs, missing-file handling, and other edge cases. The technical report contains the fuller test plan and results.

## Known Limitations

- Data is stored in a local text file rather than a database.
- It is intended for a single local installation, not simultaneous multi-user access.
- There is no login system, role-based access control, or automatic email notification.
- There is no built-in ticket assignment, audit history, or management reporting.
- The current storage format is intended for learning, not for confidential or production support data.

## Future Improvements

- Replace text-file storage with SQLite or PostgreSQL.
- Introduce authentication and role-based permissions.
- Add ticket creation/update timestamps and an audit trail.
- Support assignment of tickets to support staff.
- Add dashboard statistics, filters, and reporting.
- Introduce automated tests and more robust record validation.
- Explore a web-based version for access across devices.

## Learning Outcomes

This project provided practical experience with modular Python programming, function design, lists and dictionaries, persistent file handling, exception handling, Tkinter widgets, event-driven callbacks, and debugging integration issues between separate modules.

## GenAI Acknowledgement

ChatGPT was used during development to explain Python and Tkinter concepts, review code, help troubleshoot errors, and provide suggestions for documentation structure.
## Author

Developed as a Python programming and help desk ticket-management project.

---

**Repository:** [adetoro1989/helpdesk_system](https://github.com/adetoro1989/helpdesk_system)