# 📧 Email Automation & Reminder System

## 📌 Project Overview
The Email Automation & Reminder System is a Python-based automation project that helps users send automated emails, manage contacts using CSV files, personalize messages, track delivery status, and generate reports. It simulates real-world email workflow systems used in companies for reminders, notifications, and communication automation.

## 🎯 Problem Statement
In organizations, sending repetitive emails manually is time-consuming, error-prone, and difficult to track. This project solves that by automating email communication using Python SMTP and structured data handling.

## 💡 Key Features
📬 Automated email sending using Gmail SMTP  
👥 Load contacts from CSV files  
✉️ Personalized email messages using templates ({name})  
📊 Track email status (SUCCESS / FAILED)  
📁 Generate CSV reports for sent emails  
🧾 Logging system for debugging and monitoring  
⚡ DRY_RUN mode for safe testing without sending emails  

## 🧰 Tech Stack
Python, Pandas, SMTP (smtplib), EmailMessage, dotenv, Jupyter Notebook, OS module, datetime

## 📁 Project Structure
Email-Automation-Reminder-System/  
├── data/ (contacts.csv, reminders.csv)  
├── outputs/ (email_report.csv)  
├── logs/ (automation.log)  
├── notebooks/ (Jupyter notebook file)  
├── src/ (email_sender.py, utils.py, config.py, logger_config.py, report_generator.py)  
├── templates/ (email templates)  
├── .env (email credentials)  
├── requirements.txt  
├── README.md  

## ⚙️ Setup Instructions
1. Clone repository  
git clone https://github.com/your-username/email-automation-system.git  
cd email-automation-system  

2. Create virtual environment  
python -m venv venv  
venv\Scripts\activate (Windows)  

3. Install dependencies  
pip install pandas python-dotenv notebook ipykernel  

4. Create .env file  
EMAIL_ADDRESS=your_email@gmail.com  
EMAIL_PASSWORD=your_app_password  
DRY_RUN=False  

5. Run Jupyter Notebook  
jupyter notebook  
Open Email_Automation_Reminder_System.ipynb  

## 📤 Workflow
Contacts CSV → Load Data → Compose Message → Personalize Email → SMTP Send → Track Status → Generate Report  

## 📊 Output Example
Test User → SUCCESS  
user2@gmail.com → FAILED  

Saved report: outputs/email_report.csv  

## 🔐 Security Note
Do not use real Gmail password. Always use Google App Passwords. Never upload .env file to GitHub.

## 📚 Learning Outcomes
SMTP email automation, CSV handling, Python scripting, environment variables, logging system, real-world automation workflow design.

## 🚀 Future Enhancements
Streamlit dashboard UI, scheduled email system, attachments support, analytics dashboard, multi-user system.

