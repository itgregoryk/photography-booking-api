from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def extract_booking_info(message):
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Extract booking details from the message.\n"
                        "Return ONLY JSON with this structure:\n"
                        "{\n"
                        '  "name": "string",\n'
                        '  "email": "string",\n'
                        '  "date": "YYYY-MM-DD"\n'
                        "}\n"
                        "Do NOT include explanations or extra text."
                    )
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            temperature=0  # 🔥 VERY IMPORTANT (makes output predictable)
        )

        content = response.choices[0].message.content.strip()

        print("AI RAW RESPONSE:", content)  # 👈 DEBUG LINE

        return content

    except Exception as e:
        return f"Error: {str(e)}"