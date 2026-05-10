from src.config import TEMPLATE_FILE

def load_template():

    with open(TEMPLATE_FILE, "r") as file:
        return file.read()

def generate_personalized_email(template, name, reminder, date):

    return template.format(
        name=name,
        reminder=reminder,
        date=date
    )