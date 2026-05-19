import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from data_loader import load_data

flights, _, _ = load_data()

def search_flights(source, destination):
    results = []

    for flight in flights:
        if flight["from"] == source and flight["to"] == destination:
            results.append(flight)

    return results