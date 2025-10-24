from datetime import datetime,timedelta
import requests
import os

class FlightSearch:
    #This class is responsible for talking to the Flight Search API.
    def __init__(self, code:list, prices:list):
        self.request_token = "https://test.api.amadeus.com/v1/security/oauth2/token"
        self.access_token = None
        self.API_KEY = os.getenv("API_KEY")
        self.API_SECRET = os.getenv("API_SECRET")
        self.params = {
            "grant_type": "client_credentials",
            "client_id": self.API_KEY,
            "client_secret": self.API_SECRET
        }
        self.head = {"content-type": "application/x-www-form-urlencoded"}
        self.get_token()

        self.Flight_Offers_Search = "https://test.api.amadeus.com/v2/shopping/flight-offers"
        self.originLocationCode = "MAN"
        self.date_0 = datetime.now()
        self.date_departure = None
        self.date_return = None

        self.destinationLocationCodes = code
        self.maxPrice = prices

        self.parameters = {
            "originLocationCode": self.originLocationCode,
            "adults": 1,
            "travelClass": "ECONOMY",
            "currencyCode": "GBP",
            "max": 1
        }

        self.data = []

    def get_token(self):
        resp = requests.post(url=self.request_token,data=self.params,headers=self.head)
        resp.raise_for_status()
        self.access_token = resp.json()['access_token']

    def searching(self):
        header={"Authorization": f"Bearer {self.access_token}"}
        for index in range(0, len(self.destinationLocationCodes)):
            coder = self.destinationLocationCodes[index]
            price = self.maxPrice[index]
            self.parameters.update({
                "destinationLocationCode": coder,
                "maxPrice": price
            })
            for day in range(150,160):
                self.date_departure = str((self.date_0 + timedelta(day)).date())
                if coder != "KUL":
                    self.date_return = str((self.date_0 + timedelta(day + 10)).date())
                else:
                    self.date_return = str((self.date_0 + timedelta(day + 82)).date())

                self.parameters.update({
                    "departureDate": self.date_departure,
                    "returnDate": self.date_return
                })

                respond = requests.get(url=self.Flight_Offers_Search, params=self.parameters, headers=header)
                respond.raise_for_status()
                data = respond.json()
                if data["meta"]["count"] > 0:
                    self.data.append(data)

        return self.data

