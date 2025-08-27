

import random
from datetime import date, timedelta
import requests
import json
url = "https://dev-vrp.optimologic.com//api/orders/order/delete/{order_id}/"
token = "4d6c0a04-9402-44b2-a6ee-1621387d9d1d"



headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}


for id in range(11309,11374):
    url = f"https://dev-vrp.optimologic.com//api/orders/{id}/archive/"
    response = requests.post(url, headers=headers)
    print(f"{id}: Status code:", response.status_code)
    print(response.text)