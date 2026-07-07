
import requests
from bs4 import BeautifulSoup
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

SPREADSHEET_ID = "1yrrlB3eZZrqj2jXTyTLIrzkrMoRu_667dHeqedguluo"


def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message
        }
    )


def load_products():
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = ServiceAccountCredentials.from_json_keyfile_name(
        "credentials.json",
        scope
    )

    client = gspread.authorize(creds)

    sheet = client.open_by_key(
        SPREADSHEET_ID
    ).sheet1

    return sheet.get_all_records()


def main():

    products = load_products()

    for product in products:

        isbn = str(product["isbn"])
        name = str(product["name"])

        print(
            f"Prüfe: {name} ({isbn})"
        )

    send_telegram(
        f"{len(products)} Produkte aus Google Sheets erfolgreich geladen."
    )


if __name__ == "__main__":
    main()
