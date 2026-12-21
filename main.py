import requests
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()

USERNAME = "cr8tivedav"
TOKEN = os.environ.get("TOKEN")
pixela_endpoint = "https://pixe.la/v1/users"
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}

# create_user = requests.post(url=pixela_endpoint, json=user_params)
# print(create_user.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
"id": "graph1",
   "name": "cycling",
    "unit": "km",
    "type": "float",
    "color": "shibafu",
}
headers = {
    "X-USER-TOKEN": TOKEN,
}

# graph_response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(graph_response.text)

create_pixel_endpoint = f"{graph_endpoint}/graph1"

today = datetime.now()

pixel_config = {
    "date": f"{today.strftime("%Y%m%d")}",
    "quantity": "25",
}

# pixel_response = requests.post(url=create_pixel_endpoint, json=pixel_config, headers=headers)
# print(pixel_response.text)

# Update a pixel
update_endpoint = f"{create_pixel_endpoint}/{today.strftime("%Y%m%d")}"
update_data = {
    "quantity": "50",
}
# update_response = requests.put(update_endpoint, json=update_data, headers=headers)
# print(update_response.text)

delete_response = requests.delete(update_endpoint, headers=headers)
print(delete_response.text)









