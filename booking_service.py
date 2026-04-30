from database import save_booking, create_table, check_date_exists
from ai_service import extract_booking_info
from email_service import send_email
import json
import re


def create_booking(data):
    name = data.get("name")
    email = data.get("email")
    date = data.get("date")

    # ensure table exists
    create_table()

    # validation
    if not name or not email or not date:
        return {"error": "Missing required fields"}

    # check if date already booked
    if check_date_exists(date):
        return {"error": "Date already booked"}

    # save booking
    save_booking(name, email, date)

    # ✅ EMAIL MUST BE INSIDE FUNCTION
    try:
        send_email(
            to=email,
            subject="Booking Confirmed",
            message=f"Hi {name}, your booking for {date} is confirmed."
        )
    except Exception as e:
        print("Email failed:", e)

    return {"message": "Booking confirmed"}


def create_booking_from_message(message):
    ai_response = extract_booking_info(message)

    if "Error:" in ai_response:
        return {"error": ai_response}

    try:
        match = re.search(r"\{.*\}", ai_response, re.DOTALL)

        if not match:
            return {"error": "AI response not valid JSON"}

        json_string = match.group()
        data = json.loads(json_string)

    except Exception as e:
        return {"error": f"Parsing failed: {str(e)}"}

    return create_booking(data)