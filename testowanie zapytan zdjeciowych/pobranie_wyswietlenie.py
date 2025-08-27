import requests
from PIL import Image
from io import BytesIO
from dotenv import load_dotenv
import os

load_dotenv()
api_token = os.getenv("API_TOKEN")
url = os.getenv("URL")



def download_and_show():
    ORDER_ID = 23876
    FIELD = "rate_confirmation"
    API_URL = f"{url}/api/orders/{ORDER_ID}/photos/?field={FIELD}"
    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }
    response = requests.get(API_URL, headers=headers)

    if response.status_code == 200:
        data = response.json()
        for i, photo in enumerate(data):
            file_name = photo.get("name", f"photo_{i}.jpg")
            file_path = photo["file"]
            file_url = url + file_path

            file_response = requests.get(file_url, headers=headers)
            if file_response.status_code == 200:
                with open(file_name, "wb") as img_file:
                    img_file.write(file_response.content)
                print(f"Pobrano zdjęcie: {file_name}")

                img = Image.open(BytesIO(file_response.content))
                img.show()
            else:
                print(f"Błąd pobierania zdjęcia {file_name}: {file_response.status_code}")
    else:
        print(f"Błąd pobierania listy zdjęć: {response.status_code}")