##################### Extra Hard Starting Project ######################
import smtplib
from datetime import *
from random import randint
import pandas as p
import smtplib

My_Email = "raj.badgujar591@gmail.com"
Password = "buecyfoaqbuwncde"

# 1. Update the birthdays.csv
today_tup = (datetime.now().month, datetime.now().day)

# 2. Check if today matches a birthday in the birthdays.csv
data = p.read_csv("birthdays.csv")
new_dict = {data_row.month:data_row.day for (index, data_row) in data.iterrows()}

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
if today_tup in new_dict:
    birthday_person = new_dict[today_tup]
    file_path = f"letter_{randint(1,3)}.txt"
    with open(file_path) as f:
        content = f.read()
        content = content.replace("[NAME]", birthday_person["name"])

    with smtplib.SMTP("smtp.gmail.com") as s:
        s.starttls()
        s.login(My_Email, Password)
        s.sendmail(My_Email,birthday_person["email"],msg=f"Subject: Happy Birthday!\n\n{content}")

# 4. Send the letter generated in step 3 to that person's email address.




