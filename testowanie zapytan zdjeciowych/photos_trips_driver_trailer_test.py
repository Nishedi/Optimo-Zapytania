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

def add_trailer_photo_to_order(file_id, api_token, trip_id=23876, FIELD="rate_confirmation", is_printing=False):
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Accept": "application/json",
        "X-CSRFToken": csrf_token
    }
    add_photo_url = f"{URL}/api/orders/trips/{trip_id}/driver_confirmation/photos/add"
    payload = [int(file_id)]

    response = requests.post(add_photo_url, json=payload, headers=headers)
    print(f"Przypisywanie pliku do zamówienia: {response.status_code}")
    if is_printing:
        print(response.text)

def download_and_show_trailer_photo(api_token, trip_id=23876, FIELD="rate_confirmation", is_printing=False):

    API_URL = f"{URL}/api/orders/trips/{trip_id}/driver_confirmation/photos/"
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

def remove_trailer_photo(file_id, api_token, trip_id = 23876, FIELD ="rate_confirmation", is_printing=False):
    remove_photo_url = f"{URL}/api/orders/trips/{trip_id}/driver_confirmation/photos/remove"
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

api_token = os.getenv("API_TOKEN_DRIVER")
FIELD = "bill_lading"
TRIP_NUMBER = 287

is_printing=True

file_id = upload_file(api_token)
FIELD=None
add_trailer_photo_to_order(file_id, api_token, TRIP_NUMBER, FIELD, is_printing=is_printing)
time.sleep(2)
download_and_show_trailer_photo(api_token, TRIP_NUMBER, FIELD, is_printing=is_printing)
time.sleep(2)
remove_trailer_photo(file_id, api_token, TRIP_NUMBER, FIELD, is_printing=True)