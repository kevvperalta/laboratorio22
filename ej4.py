import requests

def ejercicio_4():  
    try:

        params = {"limit": 10}
        
        respuesta = requests.get("https://pokeapi.co/api/v2/pokemon", params=params)
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            pokemones = datos.get("results", [])
            
            print("primeros 10 pokemon:")
            for i, pokemon in enumerate(pokemones, 1):
                nombre = pokemon.get("name", "Desconocido")
                print(f"{i}. {nombre.capitalize()}")
        else:
            print(f"error al acceder")
            
    except requests.exceptions.RequestException as e:
        print(f"error de conexión: {e}")
    except Exception as e:
        print(f"error inesperado: {e}")

if __name__ == "__main__":
    ejercicio_4()