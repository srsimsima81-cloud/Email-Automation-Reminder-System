import pandas as pd

from src.config import REPORT_FILE

def generate_report(report_data):

    report_df = pd.DataFrame(report_data)

    report_df.to_csv(REPORT_FILE, index=False)

    print(f"\nReport generated: {REPORT_FILE}\n")