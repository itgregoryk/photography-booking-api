from flask import Flask, request, jsonify
from booking_service import create_booking, create_booking_from_message

app = Flask(__name__)

@app.route("/")
def home():
    return "Booking API is running"


@app.route("/book", methods=["POST"])
def book():
    try:
        data = request.get_json()
        result = create_booking(data)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)})


@app.route("/book-ai", methods=["POST"])
def book_ai():
    try:
        data = request.get_json()
        message = data.get("message")

        result = create_booking_from_message(message)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(debug=True)