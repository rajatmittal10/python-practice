import os
from dotenv import load_dotenv

load_dotenv()  # reads the .env file in the project root

import requests
from  datetime import datetime

TOKEN = os.getenv("PIXELA_TOKEN")
USERNAME = os.getenv("PIXELA_USERNAME")
GRAPH_ID="graph1"

pixela_endpoint = "https://pixe.la/v1/users"

# Create user (only once)
user_parameters = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

# response = requests.post(url=pixela_endpoint, json=user_parameters)
# print("Create user:", response.text)

# Create graph
graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
graph_config = {
    "id": GRAPH_ID,
    "name": "Cycling Graph",
    "unit": "km",
    "type": "float",
    "color": "ajisai"
}
headers = {
    "X-USER-TOKEN": TOKEN
}
#
# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print("Create graph:", response.text)
#

pixela_creation_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"
pixel_data = {
    "date":"20200724",
    "quantity":"9.74",

}
# response = requests.post(url=pixela_creation_endpoint,json=pixel_data,headers=headers)
# print(response.text)