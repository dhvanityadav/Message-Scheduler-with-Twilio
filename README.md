# Twilio Message Scheduler (Python)

A simple and practical Python project that lets you **schedule SMS messages** using the Twilio API. Perfect for sending reminders, alerts, or notifications at specified times.

---

##  Features
- Schedule SMS messages at a future time using Twilio's Message Scheduling feature  
- Securely manage sensitive credentials with a `.env` file  
- Easy to customize for your own use cases

---

##  Project Structure


---

##  Setup Instructions

1. **Clone the repository**  
   ```bash
   git clone https://github.com/dhvanityadav/Message-Scheduler-with-Twilio.git
   cd Message-Scheduler-with-Twilio
   
2. Create and activate a virtual environment (optional but recommended)
```
   python -m venv env
   source env/bin/activate  # Mac/Linux
   env\Scripts\activate     # Windows
```

3. Install dependencies
```bash
   pip install -r requirements.txt

```
4. Create your .env file
   Copy from the sample and add your credentials:
```
   cp .env.example .env
```

5. Run the Scheduler
```
   python main_variable.py
```

| Variable Name         | Description                               |
| --------------------- | ----------------------------------------- |
| `TWILIO_ACCOUNT_SID`  | Your Twilio Account SID                   |
| `TWILIO_AUTH_TOKEN`   | Your Twilio Auth Token                    |
| `TWILIO_PHONE_NUMBER` | Twilio number from which SMS will be sent |
| `MY_PHONE_NUMBER`     | Your recipient phone number               |



License & Contact

Author: Dhvanit Yadav
📧 dhvanityadav123@gmail.com
