import requests
from rest_framework import status

from config import settings


def convert_currencies(rub_price):
    response = requests.get(f'{settings.CUR_API_URL}?app_id={settings.CUR_API_KEY}&symbols=RUB')
    if response.status_code == status.HTTP_200_OK:
        print(response.json())
    data = response.json()
    rub_rate = data['rates']['RUB']
    usd_price = rub_price / rub_rate
    return usd_price
