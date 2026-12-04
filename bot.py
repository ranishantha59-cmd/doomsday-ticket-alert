import os
import json
import urllib.request
import urllib.parse
from html.parser import HTMLParser

PAGES = {
    "BookMyShow English": "https://in.bookmyshow.com/movies/chennai/avengers-doomsday/buytickets/ET00526287/20261217",
    "BookMyShow Tamil": "https://in.bookmyshow.com/movies/chennai/avengers-doomsday/buytickets/ET00526312/20261217",
    "District": "https://www.district.in/movies/avengers-doomsday-movie-tickets-in-chennai-MV176735?frmtid=chjp5dfqh1&fromdate=2026-12-17"
}

class PageText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.in_script = False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.in_script = True

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.in_script = False

    def handle_data(self, data):
        if not self.in_script:
            text = data.strip()
            if text:
                self.parts.append(text)

def telegram(message):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message
    }).encode()
    req = urllib.request.Request(url, data=data)
    urllib.request.urlopen(req, timeout=20).read()

def main():
    report = ["🔎 DOOMSDAY PAGE ACCESS TEST", "Date: 17 December 2026", ""]

    for name, url in PAGES.items():
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(req, timeout=25) as response:
                html = response.read().decode("utf-8", errors="ignore")

            parser = PageText()
            parser.feed(html)
            visible_text = " ".join(parser.parts)

            report.append(
                f"{name}\n"
                f"HTTP: {response.status}\n"
                f"Page text length: {len(visible_text)}\n"
                f"Availability words found: "
                f"{any(word in visible_text.lower() for word in ['available', 'fast filling', 'no tickets'])}"
            )
        except Exception as error:
            report.append(f"{name}\nERROR: {str(error)[:250]}")

        report.append("")

    telegram("\n".join(report))
    print("Diagnostic report sent to Telegram.")

if __name__ == "__main__":
    main()
