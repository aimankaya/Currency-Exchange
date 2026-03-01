import os
import sys
from dotenv import load_dotenv
import requests # type: ignore
import datetime

load_dotenv("secAPI.env")

API_KEY = os.getenv("API_KEY")

def CallingAPI(code=None):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{code}"
    response = requests.get(url)
    data = response.json()
    return data


def ConvExchange(exchange,amount,data):
    rates2 = float(data["conversion_rates"][exchange])
    converted = amount * rates2
    
    return converted

def ConvExchangeRate(base,exchange,data):
    rates = data["conversion_rates"][base]
    rates2 = data["conversion_rates"][exchange]
    converted = rates * rates2
    
    return converted
    
    
def TimeUpdated(data):
    updated_as_of = data["time_last_update_unix"]
    update_incoming = data["time_next_update_unix"]
    updateLast = datetime.datetime.fromtimestamp(updated_as_of)
    updateUpcoming = datetime.datetime.fromtimestamp(update_incoming)
    
    latest = updateLast.strftime("%Y-%m-%d %H:%M")
    upcoming = updateUpcoming.strftime("%Y-%m-%d %H:%M")
    
    return latest,upcoming
   
    
def Close():
    sys.exit(0)    
    