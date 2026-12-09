import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the project root



import requests
api_key = os.getenv("OWM_API_KEY")

OWM_ENDPOINT = "https://api.openweathermap.org/data/2.5/weather"


weather_params ={
    "lat": 51.507351,  # your latitude
    "lon": -0.127758,  # your longitude
    "appid": api_key,
    "cnt":4
}
responses = requests.get(OWM_ENDPOINT,params = weather_params)
responses.raise_for_status()
weather_report = responses.json()
# print(weather_report)
for hour_data in weather_report["list"]:
    print(hour_data["weather"])