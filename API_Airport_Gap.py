import requests

def calcular_distancia(aeropuerto_origen, aeropuerto_destino):
    url = "https://airportgap.com/api/airports/distance"

    datos = {
        "from": aeropuerto_origen,
        "to": aeropuerto_destino
    }
    
    
    try:

        respuesta = requests.post(url, json=datos)
        
        if respuesta.status_code == 200:
            resultado = respuesta.json()
            
            distancia_km = resultado['data']['attributes']['kilometers']
            aeropuerto_from = resultado['data']['attributes']['from_airport']
            aeropuerto_to = resultado['data']['attributes']['to_airport']
            
            print(f"\n CÁLCULO DE DISTANCIA ")
            print(f"Aeropuerto Origen:")
            print(f"  Código IATA: {aeropuerto_from['iata']}")
            print(f"  Nombre: {aeropuerto_from['name']}")
            print(f"  Ciudad: {aeropuerto_from['city']}")
            print(f"  País: {aeropuerto_from['country']}")
            
            print(f"\nAeropuerto Destino:")
            print(f"  Código IATA: {aeropuerto_to['iata']}")
            print(f"  Nombre: {aeropuerto_to['name']}")
            print(f"  Ciudad: {aeropuerto_to['city']}")
            print(f"  País: {aeropuerto_to['country']}")
            
            print(f"\nDISTANCIA: {distancia_km} kilómetros")
            
        elif respuesta.status_code == 422:
            print("Error: Código de aeropuerto inválido")
        else:
            print(f"Error en la consulta: {respuesta.status_code}")
            
    except requests.exceptions.RequestException:
        print("Error de conexión a internet")
    except KeyError as e:
        print(f"Error al procesar los datos: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")

def main():
    """Función principal"""
    print("CALCULADORA DE DISTANCIA ENTRE AEROPUERTOS")
    print("Usa códigos IATA de 3 letras (ej: MAD, JFK, LHR)")
    
    while True:
        
        origen = input("Código IATA del aeropuerto de origen: ").strip().upper()
        destino = input("Código IATA del aeropuerto de destino: ").strip().upper()
        
        if len(origen) != 3 or len(destino) != 3:
            print("Error: Los códigos IATA deben tener exactamente 3 letras")
            continue
        
        print(f"\nCalculando distancia entre {origen} y {destino}...")
        
        calcular_distancia(origen, destino)
        
        continuar = input("\n¿Calcular otra distancia? (s/n): ")
        if continuar.lower() not in ['s', 'si']:
            print("¡Hasta luego!")
            break

if __name__ == "__main__":
    main()