#This file will need to use the DataManager,FlightSearch, FlightData, NotificationManager classes to achieve the program requirements.
from flight_search import FlightSearch
from data_manager import DataManager
from flight_data import FlightData
from notification_manager import NotificationManager
from random import randint

data_excel = DataManager()
data_excel.run()
cities = data_excel.cities
prices = data_excel.costs
city_codes = data_excel.codes

Flight_search_engine = FlightSearch(code=city_codes,prices=prices)
flights_available = Flight_search_engine.searching()

available_flights_dict = {}

if flights_available:
    for flight_dict in flights_available:
        x = FlightData(input=flight_dict)
        available_flights_dict.update({
            f"{x.name} {randint(1,100)}":{
                "locations": x.locations,
                "date_depart": x.date_depart,
                "date_return": x.duration_return,
                "price": x.price,
                "duration_depart": x.duration_depart,
                "duration_return": x.duration_return,
                "airline": x.airline,
                "iata_code_first_landing": x.iata_code_first_landing
            }
        })

if available_flights_dict != {}:
    for flight in available_flights_dict:
        x = NotificationManager()
        x.message(
            destination= available_flights_dict[flight]["locations"],
            date_depart= available_flights_dict[flight]["date_depart"],
            date_return=available_flights_dict[flight]["date_return"],
            price=available_flights_dict[flight]["price"],
            duration_depart=available_flights_dict[flight]["duration_depart"],
            duration_return=available_flights_dict[flight]["duration_return"],
            airline=available_flights_dict[flight]["airline"],
            city_code_layover=available_flights_dict[flight]["iata_code_first_landing"]
        )
else:
    print("No News")