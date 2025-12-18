import requests

def ejercicio_3():
    try:
        respuesta = requests.get("https://httpbin.org/get")
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            
            print(f"IP de origen: {datos.get('origin', 'No disponible')}")
            
            print("\n2. Headers recibidos:")
            headers = datos.get('headers', {})
            for clave, valor in headers.items():
                print(f"   {clave}: {valor}")
            
            print("\n3. parametros:")
            args = datos.get('args', {})
            if args:
                for clave, valor in args.items():
                    print(f"   {clave}: {valor}")
            else:
                print("   No hay parametros ")
        else:
            print(f"error en la petición")
            
    except requests.exceptions.RequestException as e:
        print(f"error de conexión: {e}")
    except Exception as e:
        print(f"error inesperado: {e}")

if __name__ == "__main__":
    ejercicio_3()