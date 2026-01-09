from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("CURSES_AI_KEY"))

# רשימת הודעות פשוטה, לא צריך import נוסף
messages = [
    {"role": "system", "content": "אתה עוזר לימודים בתחום פייתון בלבד."}
]


while True:
    user_input = input("את: ")

    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages
    )

    answer = response.choices[0].message.content
    print("GPT:", answer)

    messages.append({"role": "assistant", "content": answer})
