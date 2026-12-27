# To run and test the code you need to update 4 places:
# 1. Change MY_EMAIL/MY_PASSWORD to your own details.
# 2. Go to your email provider and make it allow less secure apps.
# 3. Update the SMTP ADDRESS to match your email provider.
# 4. Update birthdays.csv to contain today's month and day.
# See the solution video in the 100 Days of Python Course for explainations.


from datetime import dt
import pandas as ps
import random
import smtplib
import os

my_email = os.environ.get("MY_EMAIL")
password = os.environ.get("MY_PASSWORD")

letters = ["letter_1.txt", "letter_2.txt", "letter_3.txt"]
today = dt.datetime.now()
data=ps.read_csv("birthdays.csv")
x = data.to_dict(orient = "records")
for record in x:
    if today.month == record["month"] and today.day == record["day"]:

        with open(f"letter_templates/{letter}", "r") as letter:
            l = letter.read().replace("[NAME]", record["name"])

        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_email,password=password)
            letter = random.randint(1, 3)
            connection.sendmail(from_addr=my_email,to_addrs=record["email"],
                                msg="Subject:Happy Birthday!\n\n"
                                    f"{l}")
