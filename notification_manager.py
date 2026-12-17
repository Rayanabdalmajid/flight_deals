import os
from smtplib import SMTP

class NotificationManager:
    def __init__(self):
        self.sender_email = os.environ["MY_EMAIL"]
        self.sender_password = os.environ["MY_PASSWORD"]
        self.recipient = os.environ["RECIPIENT"]

    def send_email(self, msg):
        with SMTP("smtp.gmail.com", port=587) as connection:
            connection.starttls()
            connection.login(user=self.sender_email, password=self.sender_password)
            connection.sendmail(from_addr=self.sender_email,
                                to_addrs=self.recipient,
                                msg=f"Subject: low Price alert!\n\n{msg}")