
import smtplib
import csv
import os
import ssl
import time
import logging

from email.message import EmailMessage

# Logging configuration
logging.basicConfig(
    filename="email_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Gmail configuration
SENDER_EMAIL = os.environ.get("GMAIL_ADDRESS")
APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD")

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465

# Attachment
ATTACHMENT = "certificate.pdf"


def send_email(receiver_email, receiver_name):

    # Create email
    message = EmailMessage()

    message["Subject"] = "Internship Completion Certificate"
    message["From"] = SENDER_EMAIL
    message["To"] = receiver_email

    message.set_content(
        f"""
        Hello {receiver_name},

        Congratulations!

        Please find your internship certificate attached.

        Best Regards,
        Internship Team
        """
    )

    # Attach PDF file
    with open(ATTACHMENT, "rb") as file:

        file_data = file.read()

        message.add_attachment(
            file_data,
            maintype="application",
            subtype="pdf",
            filename=os.path.basename(ATTACHMENT)
        )

    # Send email with retry logic
    for attempt in range(3):

        try:

            context = ssl.create_default_context()

            with smtplib.SMTP_SSL(
                SMTP_SERVER,
                SMTP_PORT,
                context=context
            ) as server:

                server.login(SENDER_EMAIL, APP_PASSWORD)

                server.send_message(message)

            print("Email sent to:", receiver_email)

            logging.info(
                "Email sent to %s", receiver_email
            )

            return True

        except Exception as e:

            print("Attempt failed:", attempt + 1)

            logging.error(
                "Failed for %s: %s",
                receiver_email,
                str(e)
            )

            if attempt < 2:
                time.sleep(5)

    return False


# Main program
if __name__ == "__main__":

    if not SENDER_EMAIL or not APP_PASSWORD:
        raise ValueError("Set Gmail credentials first")

    if not os.path.exists(ATTACHMENT):
        raise FileNotFoundError("Certificate file not found")

    with open("recipients.csv", "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            send_email(
                row["email"],
                row["name"]
            )

    print("Email sending process completed!")
