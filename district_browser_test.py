
import os
import re
import urllib.parse
import urllib.request
from playwright.sync_api import sync_playwright

URL = "https://www.district.in/movies/avengers-doomsday-movie-tickets-in-chennai-MV176735?frmtid=Mm5dpqTqJz"

def send_telegram(message):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]
    api = f"https://api.telegram.org/bot{token}/sendMessage"
    data = urllib.parse.urlencode({
        "chat_id": chat_id,
        "text": message[:3900]
    }).encode()
    req = urllib.request.Request(api, data=data)
    urllib.request.urlopen(req, timeout=20).read()

def main():
    report = ["DISTRICT BROWSER TEST", "Avengers: Doomsday Chennai"]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            viewport={"width": 390, "height": 844}
        )

        try:
            response = page.goto(
                URL,
                wait_until="domcontentloaded",
                timeout=60000
            )
            page.wait_for_timeout(10000)

            report.append(
                f"HTTP: {response.status if response else 'No response'}"
            )
            report.append(f"Title: {page.title()}")

            body = page.locator("body").inner_text()
            report.append("PAGE TEXT:")
            report.append(re.sub(r"\s+", " ", body)[:2500])

            colors = page.locator(
                "button, [role='button'], a"
            ).evaluate_all("""els => els
                .filter(e => e.getBoundingClientRect().width > 0)
                .map(e => ({
                    text: (e.innerText || '').trim().replace(/\\s+/g, ' ').slice(0,70),
                    color: getComputedStyle(e).backgroundColor
                }))
                .filter(x => x.text)
                .slice(0,50)
            """)

            report.append("VISIBLE BUTTON COLORS:")
            for item in colors:
                report.append(
                    f"{item['text']} | {item['color']}"
                )

        except Exception as error:
            report.append(
                f"ERROR: {type(error).__name__}: {error}"
            )

        finally:
            browser.close()

    message = "\n".join(report)
    send_telegram(message)
    print(message)

if __name__ == "__main__":
    main()
    
