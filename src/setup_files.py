import os
import pandas as pd

def create_folders():

    folders = [
        "data",
        "templates",
        "outputs",
        "logs",
        "images",
        "docs",
        "src"
    ]

    for folder in folders:
        os.makedirs(folder, exist_ok=True)

def create_contacts_csv():

    file_path = "data/contacts.csv"

    if not os.path.exists(file_path):

        contacts = pd.DataFrame([
            {
                "id": 1,
                "name": "John Doe",
                "email": "john@example.com"
            },
            {
                "id": 2,
                "name": "Alice Smith",
                "email": "alice@example.com"
            },
            {
                "id": 3,
                "name": "Rahul Kumar",
                "email": "rahul@example.com"
            }
        ])

        contacts.to_csv(file_path, index=False)

def create_reminders_csv():

    file_path = "data/reminders.csv"

    if not os.path.exists(file_path):

        reminders = pd.DataFrame([
            {
                "contact_id": 1,
                "reminder_text": "Project meeting tomorrow",
                "date": "2026-05-10"
            },
            {
                "contact_id": 2,
                "reminder_text": "Submit monthly report",
                "date": "2026-05-11"
            },
            {
                "contact_id": 3,
                "reminder_text": "Webinar starts at 5 PM",
                "date": "2026-05-12"
            }
        ])

        reminders.to_csv(file_path, index=False)

def create_template():

    file_path = "templates/reminder_template.txt"

    if not os.path.exists(file_path):

        template = """
Hello {name},

This is your reminder:

{reminder}

Scheduled Date: {date}

Thank you,
Automation Team
"""

        with open(file_path, "w") as file:
            file.write(template)

def setup_project_files():

    create_folders()
    create_contacts_csv()
    create_reminders_csv()
    create_template()