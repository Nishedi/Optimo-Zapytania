import time

import requests
from dotenv import load_dotenv
import os

load_dotenv()

URL = os.getenv("URL")
PHOTO_PATH = "test.png"
session = requests.Session()
csrf_url = f"{URL}/api/"
crsf_response = session.get(csrf_url)
csrf_token = crsf_response.cookies.get('csrftoken')


def upload_file(api_token, is_printing=False):
    upload_url = f"{URL}/api/files/upload/"

    headers = {
        "Authorization": f"Bearer {api_token}",
        "Accept": "application/json",
        "X-CSRFToken": csrf_token
    }

    files = {
        "file": open(PHOTO_PATH, "rb")
    }
    response = session.post(upload_url, files=files, headers=headers)
    print(f"Wstawianie pliku: {response.status_code}")
    if is_printing:
        print(response.text)
    return response.json().get("id")
def add_photo_to_order(file_id, api_token, ORDER_ID=23876, FIELD="rate_confirmation", is_printing=False):
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Accept": "application/json",
        "X-CSRFToken": csrf_token
    }
    add_photo_url = f"{URL}/api/orders/billing/create/"


    response = requests.post(add_photo_url, headers=headers)
    print(f"Przypisywanie pliku do zamówienia: {response.status_code}")
    if is_printing:
        print(response.text)


api_token = os.getenv("API_TOKEN_SU")
ORDER_ID = 23876
FIELD = "bill_lading"
file_id = upload_file(api_token)
is_printing=True

add_photo_to_order(file_id,api_token, ORDER_ID, FIELD, is_printing=is_printing)
