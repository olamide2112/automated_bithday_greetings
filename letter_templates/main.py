##################### Extra Hard Starting Project ######################
from datetime import datetime 
import pandas 
import smtplib 
import random 

# FIXED: Replaced standard credentials with necessary server variables
EMAIL = "oladokunolamide009@gmail.com" 
MY_PASSWORDS = "vtrbrgktgfidmxcg" 

# 1. Get today's month and day tuple
today = datetime.now()
today_tuple = (today.month, today.day)

# 2. Parse the CSV file into a dictionary keyed by (month, day)
data = pandas.read_csv("birthdays.csv")
birthday_dict = {(data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()}

# Check if today's date exists as a key in our birthday tracker
if today_tuple in birthday_dict:
    birthday_person = birthday_dict[today_tuple]
    
    # Select a random letter template (1, 2, or 3)
    file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
    
    with open(file_path) as letter_file:
        contents = letter_file.read()
        # Cleaned up reference to use birthday_person object directly
        contents = contents.replace("[NAME]", birthday_person["name"])
        
    # 3. Securely connect and send the generated letter
    # FIXED: Added port 587 here to prevent network timeouts
    with smtplib.SMTP("smtp.gmail.com", 587) as connection: 
        connection.starttls()
        connection.login(EMAIL, MY_PASSWORDS)
        
        connection.sendmail(
            from_addr=EMAIL,
            to_addrs=birthday_person["email"],
            msg=f"Subject: Happy Birthday!\n\n{contents}"
        )
