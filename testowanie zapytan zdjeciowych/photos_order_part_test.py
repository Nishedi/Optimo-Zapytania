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
    # print(file_id)

    add_photo_url = f"{URL}/api/orders/orderpart/{ORDER_ID}/photos/add?field={FIELD}"
    payload = [int(file_id)]


    response = requests.post(add_photo_url, json=payload, headers=headers)
    print(f"Przypisywanie pliku do zamówienia: {response.status_code}")
    if is_printing:
        print(response.text)

def download_and_show(api_token, ORDER_ID=23876, FIELD="rate_confirmation", is_printing=False):

    API_URL = f"{URL}/api/orders/orderpart/{ORDER_ID}/photos/?field={FIELD}"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    response = requests.get(API_URL, headers=headers)
    if is_printing:
        print(response.text)
    if response.status_code == 200:
        print(f"Pobranie zdjęć zamówienia: {response.status_code}")
        data = response.json()
        for i, photo in enumerate(data):
            file_name = photo.get("name", f"photo_{i}.jpg")
            file_path = photo["file"]
            file_url = URL + file_path

            file_response = requests.get(file_url, headers=headers)
            if file_response.status_code == 200:
                with open("output/"+file_name, "wb") as img_file:
                    img_file.write(file_response.content)

                # img = Image.open(BytesIO(file_response.content))
                # img.show()
            else:
                print(f"Błąd pobierania zdjęcia {file_name}: {file_response.status_code}")
    else:
        print(f"Błąd pobierania listy zdjęć: {response.status_code}")

def remove_photo(file_id, api_token,ORDER_ID = 23876, FIELD = "rate_confirmation", is_printing=False):
    remove_photo_url = f"{URL}/api/orders/{ORDER_ID}/photos/remove?field={FIELD}"
    payload = [file_id]

    headers = {
        "Authorization": f"Bearer {api_token}",
        "Accept": "application/json",
        "X-CSRFToken": csrf_token
    }
    response = requests.post(remove_photo_url, json=payload, headers=headers)
    print(f"Odpinanie zdjęcia od zamówienia: {response.status_code}")
    if is_printing:
        print(response.text)

api_token = os.getenv("API_TOKEN_SU")
# ORDER_ID = 23876
ORDER_ID = 19075
FIELD = "bill_lading"

is_printing=False
order_part_fields = ["freight_pickup", "freight_accepted", "freight_sent", "freight_delivered", "delivery_proof"]
for order_part_field in order_part_fields:
    FIELD = order_part_field
    file_id = upload_file(api_token)
    add_photo_to_order(file_id,api_token, ORDER_ID, FIELD, is_printing=is_printing)
    time.sleep(2)
    download_and_show(api_token, ORDER_ID, FIELD, is_printing=is_printing)
    time.sleep(2)
    remove_photo(file_id,api_token, ORDER_ID, FIELD, is_printing=True)