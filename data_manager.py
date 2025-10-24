import os
import requests

class DataManager:
    #This class is responsible for talking to the Google Sheet.
    def __init__(self):
        self.API_END = "https://api.sheety.co/" + str(os.getenv("API_END"))
        self.head = {
            "Content-Type": "application/json",
            "Authorization": os.getenv("AUTH_KEY")
        }
        self.cities = []
        self.costs = []
        self.codes = []

    def run(self):
        response = requests.get(url=self.API_END,headers=self.head)
        response.raise_for_status()
        jres = response.json()
        for index in range(0,len(jres["sheet1"])):
            self.cities.append(jres["sheet1"][index]["city"])
            self.codes.append(jres["sheet1"][index]["iataCode"])
            self.costs.append(int(jres["sheet1"][index]["lowestPrice"]))

