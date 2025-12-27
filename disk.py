import requests
import os

BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"
TOKEN = os.getenv("YA_TOKEN")


def get_headers():
    return {
        "Authorization": f"OAuth {TOKEN}"
    }


def create_folder(folder_name: str):
    params = {"path": folder_name}
    response = requests.put(BASE_URL, headers=get_headers(), params=params)
    return response


def get_folder_info(folder_name: str):
    params = {"path": folder_name}
    response = requests.get(BASE_URL, headers=get_headers(), params=params)
    return response

