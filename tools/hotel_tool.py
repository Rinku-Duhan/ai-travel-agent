import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from data_loader import load_data

_, hotels, _ = load_data()

def search_hotels(city):
    results = [h for h in hotels if h["city"] == city]

    # sort by stars (NOT rating)
    results = sorted(results, key=lambda x: x["stars"], reverse=True)

    return results[:3]