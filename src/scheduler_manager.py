import schedule
import time

from datetime import datetime

from src.utils import (
    load_contacts,
    load_reminders
)

from src.template_manager import (
    load_template,
    generate_personalized_email
)

from src.email_sender import send_email

from src.report_generator import generate_report

report_data = []

def process_reminders(logger):

    print("\nChecking reminders...\n")

    contacts_df = load_contacts()
    reminders_df = load_reminders()

    template = load_template()

    for _, reminder in reminders_df.iterrows():

        contact = contacts_df[
            contacts_df["id"] == reminder["contact_id"]
        ].iloc[0]

        email_body = generate_personalized_email(
            template,
            contact["name"],
            reminder["reminder_text"],
            reminder["date"]
        )

        status = send_email(
            contact["email"],
            "Reminder Notification",
            email_body,
            logger
        )

        report_data.append({
            "name": contact["name"],
            "email": contact["email"],
            "status": status,
            "timestamp": datetime.now()
        })

    generate_report(report_data)

def run_scheduler(logger):

    schedule.every(1).minutes.do(
        process_reminders,
        logger=logger
    )

    print("Scheduler started...")
    print("Waiting for reminders...\n")

    process_reminders(logger)

    while True:

        schedule.run_pending()
        time.sleep(1)