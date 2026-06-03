#!/usr/bin/env python3
# wehang_webhook.py — Render webhook server
# Receives inbound SMS replies from Twilio
# When customer replies YES, sends second SMS with review link + discount

import os
from flask import Flask, request
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# These are set as environment variables on Render
ACCOUNT_SID = os.environ["TWILIO_ACCOUNT_SID"]
AUTH_TOKEN  = os.environ["TWILIO_AUTH_TOKEN"]
FROM_NUMBER = os.environ["TWILIO_FROM_NUMBER"]
REVIEW_LINK = os.environ["REVIEW_LINK"]

@app.route("/sms", methods=["POST"])
def sms_reply():
    incoming_msg = request.form.get("Body", "").strip().upper()
    from_number  = request.form.get("From", "")

    resp = MessagingResponse()

    if incoming_msg == "YES":
        client = Client(ACCOUNT_SID, AUTH_TOKEN)

        body = (
            f"Thanks so much! Here's the link to leave a review: {REVIEW_LINK}\n\n"
            f"Next time you're booking a job put the word Returning in the "
            f"coupon box and you'll get a $25 discount. Much appreciated, Peter."
        )

        client.messages.create(
            body=body,
            from_=FROM_NUMBER,
            to=from_number
        )
        # Blank TwiML response — we already sent the reply via API
        resp.message("")
    else:
        # Any other reply — friendly catch-all
        resp.message(
            "Hi, it's the We Hang team. If you meant to leave a Google review "
            "just reply YES and we'll send you the link!"
        )

    return str(resp)

@app.route("/health", methods=["GET"])
def health():
    return "OK", 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
