import requests

url = "https://dev-vrp.optimologic.com/api/customers/customer/create_multiple"
token = "4d6c0a04-9402-44b2-a6ee-1621387d9d1d"

payload = [
    {"name": f"company{i+1}", "comments": ""}
    for i in range(10)
]

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print("Status code:", response.status_code)
print("Response:", response.text)