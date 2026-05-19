import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from data_loader import load_data

_, _, places = load_data()

def search_places(city):
    results = [p for p in places if p["city"] == city]

    # sort by rating
    results = sorted(results, key=lambda x: x["rating"], reverse=True)

    return results[:5]