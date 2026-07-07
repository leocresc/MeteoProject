import requests 
def extract():
    link="https://api.open-meteo.com/v1/forecast?latitude=41.8919&longitude=12.5113&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    data = requests.get(link)
    print(data)
    dati_meteo=data.json()
    return dati_meteo