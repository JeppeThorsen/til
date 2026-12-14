import mailtrap as mt

import os # for env vars

from dotenv import load_dotenv

import smtplib

load_dotenv()

API_KEY = os.environ["MAILTRAP_API_KEY"]
HOST = os.environ["MAILTRAP_HOST"]
PORT = int(os.environ["MAILTRAP_PORT"])
AUTH = os.environ["MAILTRAP_AUTHORIZATION"]

SENDER = os.environ["SENDER"]
RECEIVER = os.environ["RECEIVER"]

msg_subject="This is sick."
msg_body="yeah buddy"
msg_category="lightweight"

mail = mt.Mail(
    sender=mt.Address(email=SENDER, name="Mailtrap Test"),
    to=[mt.Address(email=RECEIVER)],
    subject=msg_subject,
    text=msg_body,
    category=msg_category,
)

client = mt.MailtrapClient(
    token=API_KEY,
    api_host=HOST
)

response = client.send(mail)

print(response)
