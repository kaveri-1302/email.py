# email_sender.py

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(sender_email, app_password, receiver_email, subject, body):
    """Send an email using Gmail's SMTP server."""
    try:
        # Create the email
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject

        # Attach the message body
        msg.attach(MIMEText(body, "plain"))

        # Connect to Gmail’s SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()  # Secure the connection

        # Log in to your Gmail account
        server.login(sender_email, app_password)

        # Send the email
        server.send_message(msg)
        print("✅ Email sent successfully!")

        # Close connection
        server.quit()

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    print("===== 📧 PYTHON EMAIL SENDER =====")
    sender_email = input("Enter your Gmail address: ")
    app_password = input("Enter your App Password: ")
    receiver_email = input("Enter recipient email: ")
    subject = input("Enter subject: ")
    body = input("Enter message body: ")

    send_email(sender_email, app_password, receiver_email, subject, body)
