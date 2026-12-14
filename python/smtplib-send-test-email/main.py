import smtplib # connect to smpt client
import os # for env vars

from dotenv import load_dotenv

# necessary for emails?
from email.message import EmailMessage

# Load environment variables from the .env file
load_dotenv()

# set up for mailing
smtp_server = os.environ["SMTP_SERVER"]
smtp_port = int(os.environ["SMTP_PORT"])
sender_email = os.environ["EMAIL"]
receiver_email = os.environ["EMAIL"]
password = os.environ["PASSWORD"]

# set up message
with open(textfile) as fp:
    msg = EmailMessage()
    msg.set_content(fp.read())

me = "jeppe.t@hotmail.dk"
you = ""
msg["Subject"] = f'The contents of {textfile}'
msg["From"] = me

print("Email has been prepared, sending now...")


# Create SMTP session
with smtplib.SMTP(smtp_server, smtp_port) as server:
    server.starttls()  # Secure the connection
    server.login(sender_email, password)  # Log in to SMTP server
    server.sendmail(sender_email, receiver_email, message)  # Send email

print("Email has been sent")
