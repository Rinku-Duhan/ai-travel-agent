import json

def load_data():
    with open("data/flights.json") as f:
        flights = json.load(f)

    with open("data/hotels.json") as f:
        hotels = json.load(f)

    with open("data/places.json") as f:
        places = json.load(f)

    return flights, hotels, places