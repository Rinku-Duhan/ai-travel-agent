import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import requests

def get_weather(lat=15.2993, lon=74.1240):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max&timezone=auto"

    response = requests.get(url)
    data = response.json()

    return data["daily"]["temperature_2m_max"][:3]