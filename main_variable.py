# step 1: install required libraries # pip install twilio python-dotenv

from twilio.rest import Client
from datetime import datetime, timedelta
import time

# step 2: twilio credentials

account_sid = "YOUR_TWILIO_ACCOUNT_SID_HERE"
auth_token = "YOUR_TWILIO_AUTH_TOKEN_HERE"

client = Client(account_sid, auth_token)

# step 3: send message function

def send_whatsapp_message(recipient_number, message_body):
    try: 
        message = client.messages.create(
        from_ = "whatsapp:YOUR_TWILIO_NUMBER",  # Twilio WhatsApp number
        body = message_body,
        to = f"whatsapp:{recipient_number}"
        )

        print(f"Message sent successfully: {message.sid}")

    except Exception as e:
        print(f"An error occured: {e}")

# step 4: user input for recipient number and message body

name = input("Enter the recipient's name: ")
recipient_number = int(input("Enter the recipient's WhatsApp number (with country code): "))
message_body = input(f"Enter the message body you want send to {name}: ")

# step 5: parse date/time and calculate delay

date_str = input("Enter the date to send the message (YYYY-MM-DD): ")
time_str = input("Enter the time to send the message (HH:MM in 24 hour format): ")

# datetime
schedule_datetime = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M") # strptime(string parse time) = converts string to datetime object
current_datetime = datetime.now()

# calculate delay
time_difference = schedule_datetime - current_datetime
delay_seconds = time_difference.total_seconds()

if delay_seconds <= 0:
    print("The scheduled time is in the past. Please enter a future date and time.")
else:
    print(f"Message will be sent to {name} in {delay_seconds} seconds at {schedule_datetime}.")

    # step 6: wait until the scheduled time
    time.sleep(delay_seconds) #1000

    # step 7: send the message
    send_whatsapp_message(recipient_number, message_body)

    