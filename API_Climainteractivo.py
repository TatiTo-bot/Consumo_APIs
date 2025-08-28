import requests

def conocer_clima():
    
    # API KEY DE OpenWeatherMap (Reemplaza con tu propia clave)
    API_KEY = input("Ingrese su API Key de OpenWeatherMap: ")

    # Ciudad para consultar el clima
    ciudad = input("Ingrese la ciudad para consultar el clima: ")
    # URL de la API con la ciudad y la API Key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

    # Realizar la petición GET a la API
    response = requests.get(url)

    # Verificar si la respuesta fue exitosa
    if response.status_code == 200:
        datos = response.json() # Convertir la respuesta a formato JSON
        
        # Extraer datos relevantes
        temperatura = datos["main"]["temp"]
        humedad = datos["main"]["humidity"]
        descripcion =datos["weather"][0]["description"]
        latitud = datos["coord"]["lat"]
        longitud = datos["coord"]["lon"]
        
        #Imprimir la información del clima
        print(f"🌍  Clima en {ciudad}:")
        print(f"🌡️  Temperatura: {temperatura}°C")
        print(f"💦  Humedad: {humedad}%")
        print(f"☁️  Descripción del clima: {descripcion.capitalize()}")
        print(f"📍  Latitud: {latitud}")
        print(f"📍  Longitud: {longitud}")
    else:
        print("❌ Error al obtener datos. Verifica la API Key y la ciudad ingresada.")

conocer_clima()