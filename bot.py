
import os
import json
import urllib.request
import urllib.parse

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

def telegram(method, data=None):
    url = f"https://api.telegram.org/bot{TOKEN}/{method}"
    payload = urllib.parse.urlencode(data or {}).encode()
    req = urllib.request.Request(url, data=payload)
    with urllib.request.urlopen(req, timeout=20) as response:
        return json.loads(response.read())

def main():
    if not TOKEN:
        raise RuntimeError("Telegram token is not configured")

    updates = telegram("getUpdates")
    for update in updates.get("result", []):
        message = update.get("message", {})
        if message.get("text") == "/start":
            chat_id = message["chat"]["id"]
            telegram("sendMessage", {
                "chat_id": chat_id,
                "text": "Doomsday Ticket Alert Bot connected! 🔔"
            })

    print("Telegram connection check completed.")

if __name__ == "__main__":
    main()
  
