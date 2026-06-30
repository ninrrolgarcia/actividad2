import requests

def obtener_clima(latitud, longitud):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitud}&longitude={longitud}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    
    try:
        respuesta = requests.get(url)
        datos = respuesta.json()
        
        return datos["current"]
    except Exception as e:
        return None