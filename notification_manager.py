import os
import smtplib as sm
from email.mime.text import MIMEText

class NotificationManager:
    #This class is responsible for sending notifications with the deal flight details.
    def __init__(self):
        self.my_email = # Your Email to send to the recipient
        self.password = os.getenv("PASS")
        self.to_email = # Recipient email
        self.mssg = ""

    def message(self,destination,date_depart,date_return,
                price,duration_depart,duration_return,airline,
                city_code_layover = "None"):
        self.mssg= f"""Flight Destination: From Manchester to {destination},
        Price: {price}
        Date: {date_depart} to {date_return}
        Flight Length: {duration_depart} to and {duration_return} from {destination}
        Airline: {airline}
        Layover: {city_code_layover}
        """
        msg = MIMEText(self.mssg, "plain", "utf-8")
        msg["Subject"] = "Python Project: FLIGHT DEALSSSS!!"
        msg["From"] = self.my_email
        msg["To"] = self.to_email
        with sm.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=self.my_email, password=self.password)
            connection.send_message(msg)
