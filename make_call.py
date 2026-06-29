import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

client = Client(
    os.getenv("TWILIO_ACCOUNT_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)

call = client.calls.create(
    to="+18054398008",  # Pretty Good AI Test Line
    from_=os.getenv("TWILIO_PHONE_NUMBER"),
    url="https://garden-compactor-triumph.ngrok-free.dev/voice",
    method="POST",
    record=True
)

print("Calling...")
print("Call SID:", call.sid)