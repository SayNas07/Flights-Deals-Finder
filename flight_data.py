class FlightData:
    #This class is responsible for structuring the flight data.
   def __init__(self,input:dict):
        self.input = input
        self.name = list(self.input["dictionaries"]["aircraft"].values())[0]
        self.locations = []
        for num in range(0,len(self.input["dictionaries"]["locations"])):
            x = list(self.input["dictionaries"]["locations"].values())[num]["cityCode"]
            self.locations.append(x)

        self.date_depart = self.input["data"]["locations"]["itineraries"][0]["segments"][0]["departure"]["at"]
        self.date_return = self.input["data"]["locations"]["itineraries"][0]["segments"][0]["departure"]["at"]
        self.price = self.input["data"]["locations"]["price"]["total"]
        self.duration_depart = self.input["data"]["locations"]["itineraries"][0]["duration"]
        self.duration_return = self.input["data"]["locations"]["itineraries"][1]["duration"]
        self.airline = list(self.input["dictionaries"]["carriers"].values())[0]
        self.iata_code_first_landing = self.input["data"]["locations"]["itineraries"][0]["segments"][0]["arrival"]["iataCode"]