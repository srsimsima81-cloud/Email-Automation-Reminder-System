# app.py

import streamlit as st
import pandas as pd
import os
from datetime import datetime

from src.utils import load_contacts
from src.email_sender import send_email
from src.logger_config import setup_logger
from src.report_generator import generate_report

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="MailFusion",
    page_icon="⚡",
    layout="wide"
)

logger = setup_logger()

# =========================================================
# UI STYLING (UNCHANGED)
# =========================================================

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;900&display=swap');

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 15% 20%, rgba(0,255,255,0.18), transparent 40%),
        radial-gradient(circle at 85% 30%, rgba(255,0,255,0.15), transparent 40%),
        radial-gradient(circle at 50% 90%, rgba(0,255,120,0.10), transparent 45%),
        linear-gradient(180deg, #050814, #070b18, #000000);
    color: white;
}

html, body, [class*="css"] {
    color: white !important;
}

header, #MainMenu, footer {
    visibility: hidden;
}

section[data-testid="stSidebar"] {
    background: rgba(10, 12, 25, 0.85);
    border-right: 1px solid rgba(0,255,255,0.15);
    box-shadow: 0 0 25px rgba(0,255,255,0.1);
}

.main-title {
    font-size: 54px;
    font-weight: 900;
    text-align: center;
    color: white;
}

.subtitle {
    text-align: center;
    color: rgba(255,255,255,0.7);
    font-size: 15px;
    margin-bottom: 30px;
}

h1,h2,h3,h4,h5,p,label {
    color: white !important;
}

.stButton > button {
    width: 100%;
    height: 55px;
    border-radius: 14px;
    border: 1px solid rgba(0,255,255,0.4);
    background: linear-gradient(90deg, rgba(0,255,255,0.15), rgba(255,0,255,0.15));
    color: white;
    font-weight: 700;
}
</style>""", unsafe_allow_html=True)

# =========================================================
# TITLE
# =========================================================

st.markdown('<div class="main-title">MAILFUSION</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Premium Email Automation Workspace</div>', unsafe_allow_html=True)

# =========================================================
# LOAD CONTACTS
# =========================================================

contacts_df = load_contacts()

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("⚡ Control Panel")

menu = st.sidebar.radio(
    "Select",
    ["Dashboard", "Compose Mail", "Contacts", "Reports"]
)

# =========================================================
# DASHBOARD
# =========================================================

if menu == "Dashboard":

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Total Contacts</h3>
            <div class="metric-number">{len(contacts_df)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Reports</h3>
            <div class="metric-number">ACTIVE</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Current Time</h3>
            <div class="metric-number">{datetime.now().strftime("%H:%M")}</div>
        </div>
        """, unsafe_allow_html=True)

# =========================================================
# COMPOSE MAIL
# =========================================================

elif menu == "Compose Mail":

    st.markdown('<h2>Compose Email</h2>', unsafe_allow_html=True)

    selected_contacts = st.multiselect(
        "Select Contacts",
        contacts_df["name"].tolist()
    )

    subject = st.text_input("Subject")

    message = st.text_area("Message", height=250)

    send_btn = st.button("⚡ SEND EMAILS")

    if send_btn:

        if not selected_contacts:
            st.error("Please select contacts.")

        elif not subject or not message:
            st.error("Please fill all fields.")

        else:

            report_data = []
            progress_bar = st.progress(0)

            selected_rows = contacts_df[
                contacts_df["name"].isin(selected_contacts)
            ]

            success_count = 0

            for index, (_, contact) in enumerate(selected_rows.iterrows()):

                personalized_message = message.replace(
                    "{name}",
                    contact["name"]
                )

                status = send_email(
                    contact["email"],
                    subject,
                    personalized_message,
                    logger
                )

                st.write(contact["email"], status)

                if "success" in str(status).lower() or "sent" in str(status).lower() or "dry_run" in str(status).lower():
                    success_count += 1

                report_data.append({
                    "name": contact["name"],
                    "email": contact["email"],
                    "subject": subject,
                    "status": status,
                    "timestamp": datetime.now()
                })

                progress_bar.progress(
                    (index + 1) / len(selected_rows)
                )

            generate_report(report_data)
            

            st.success(f"{success_count} emails processed successfully.")

# =========================================================
# CONTACTS
# =========================================================

elif menu == "Contacts":
    st.dataframe(contacts_df, use_container_width=True)

# =========================================================
# REPORTS
# =========================================================

elif menu == "Reports":

    report_file = "outputs/email_report.csv"

    if os.path.exists(report_file):

        report_df = pd.read_csv(report_file)
        st.dataframe(report_df, use_container_width=True)

        csv = report_df.to_csv(index=False)

        st.download_button(
            "⬇ Download Report",
            csv,
            "email_report.csv",
            "text/csv"
        )

    else:
        st.warning("No reports generated yet.")