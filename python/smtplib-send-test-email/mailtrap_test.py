import mailtrap as mt

mail = mt.Mail(
    sender=mt.Address(email="hello@demo-mailtrap.eu", name="Mailtrap Test"),
    to=[mt.Address(email="zpeikeehacker@gmail.com")],
    subject="You are awesome!",
    text="Congrats for sending test email with Mailtrap!",
    category="Integration Test",
)

client = mt.MailtrapClient(token="<YOUR_API_TOKEN>")
response = client.send(mail)

print(response)
