
import os
import json
import urllib.request
import urllib.parse

def main():
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": "🔔 DOOMSDAY ALERT SYSTEM\n\nTelegram connection successful!\nYour ticket monitoring project is ready for the next step."
    }).encode()

    request = urllib.request.Request(url, data=data)

    with urllib.request.urlopen(request, timeout=20) as response:
        result = json.loads(response.read())

    print("Telegram message sent:", result["ok"])

if __name__ == "__main__":
    main()
    
