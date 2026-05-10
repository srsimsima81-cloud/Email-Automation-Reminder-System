import os
from dotenv import load_dotenv

load_dotenv()

# =========================================================
# EMAIL CONFIG
# =========================================================

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

# =========================================================
# SAFE DRY RUN HANDLING
# =========================================================

DRY_RUN = str(os.getenv("DRY_RUN", "True")).lower() == "true"

# =========================================================
# SMTP SETTINGS
# =========================================================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

# =========================================================
# FILE PATHS
# =========================================================

CONTACTS_FILE = "data/contacts.csv"
REMINDERS_FILE = "data/reminders.csv"
TEMPLATE_FILE = "templates/reminder_template.txt"

REPORT_FILE = "outputs/email_report.csv"
LOG_FILE = "logs/automation.log"