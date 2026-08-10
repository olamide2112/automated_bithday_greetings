##################### Extra Hard Starting Project ######################
from datetime import datetime 
import pandas 
import smtplib 
import random 

EMAIL = "oladokunolamide009@gmail.com" 
MY_PASSWORDS = "vtrbrgktgfidmxcg" 

# 1. Get today's month and day
today = datetime.now()
current_month = today.month
current_day = today.day

# 2. Read the CSV file
data = pandas.read_csv("birthdays.csv")

# 3. Filter pandas DataFrame for rows matching today's date
# This returns a sub-table containing ONLY the people born today
matching_birthdays = data[(data["month"] == current_month) & (data["day"] == current_day)]

# Check if the filtered sub-table is not empty
if not matching_birthdays.empty:
    
    # 4. Open the secure connection ONCE before starting the loop
    # This prevents logging in and out repeatedly for each person
    with smtplib.SMTP("smtp.gmail.com", 587) as connection: 
        connection.starttls()
        connection.login(EMAIL, MY_PASSWORDS)
        
        # 5. Loop through every individual person found in the match
        for index, birthday_person in matching_birthdays.iterrows():
            
            # Select a random template for this specific person
            file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
            
            with open(file_path) as letter_file:
                contents = letter_file.read()
                contents = contents.replace("[NAME]", birthday_person["name"])
                
            # Send the custom letter to this specific person's email address
            connection.sendmail(
                from_addr=EMAIL,
                to_addrs=birthday_person["email"],
                msg=f"Subject: Happy Birthday!\n\n{contents}"
            )
