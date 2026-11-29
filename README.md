# 📧 Email Automation Bot using Python

## 📌 Project Overview

The Email Automation Bot is a Python-based project designed to automate the process of sending emails to multiple recipients.

It reads recipient details from a CSV file, sends personalized emails, and attaches PDF certificates automatically. It also includes retry handling to improve the reliability of email delivery.

## ✨ Features

- **Automated Email Sending:** Sends emails automatically using Python.
- **Personalized Emails:** Uses recipient names and email addresses from a CSV file.
- **PDF Attachments:** Automatically attaches PDF certificates to emails.
- **Retry Mechanism:** Retries sending emails up to 3 times if an attempt fails.
- **Email Logging:** Maintains an email log to track sending activities.
- **CSV Integration:** Reads recipient information from a CSV file.

## 🛠️ Technologies Used

- Python 3
- CSV
- SMTP (Gmail)
- Email Library
- OS Module

## 📂 Project Structure

```text
email_sender/
│
├── email_bot.py
├── recipients.csv
├── certificate.pdf
├── email_log.txt
└── README.md
```

## ⚙️ Requirements

- Python 3.x
- Gmail account
- Gmail App Password

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd email_sender
```

### Step 3: Configure Gmail App Password

Generate a Gmail App Password from your Google Account.

Set it as an environment variable in PowerShell:

```powershell
$env:GMAIL_APP_PASSWORD="your_app_password"
```

Never hardcode or upload your email password or App Password to GitHub.

### Step 4: Run the Python File

```bash
python email_bot.py
```

## 📋 Input Files

| File | Description |
|---|---|
| recipients.csv | Contains recipient names and email addresses |
| certificate.pdf | PDF file attached to emails |
| email_bot.py | Main Python program |
| email_log.txt | Stores email sending logs |

## 🎯 Learning Outcomes

- Understanding Python email automation.
- Working with CSV files.
- Sending emails using SMTP.
- Handling PDF attachments.
- Implementing exception handling and retry mechanisms.
- Managing environment variables securely.

## 🔮 Future Improvements

- Add an HTML email template.
- Generate personalized PDF certificates for each recipient.
- Add email delivery status reports.
- Create a simple graphical user interface.

## 👩‍💻 Author

Developed as a Python automation project to improve practical programming skills and understand real-world email automation.
