import pandas as pd

from src.config import (
    CONTACTS_FILE,
    REMINDERS_FILE
)

def load_contacts():

    return pd.read_csv(CONTACTS_FILE)

def load_reminders():

    return pd.read_csv(REMINDERS_FILE)