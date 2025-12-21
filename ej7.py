from wsgiref.simple_server import make_server

def app(environ, start_response):
    path = environ["PATH_INFO"]
    
    if path == "/":
        respuesta = b"inicio"
    elif path == "/saludo":
        respuesta = b"Hola mundo desde WSGI"
    else:
        start_response("404 Not Found", [("Content-Type", "text/plain")])
        return [b"404 Ruta no encontrada"]
    
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [respuesta]

if __name__ == "__main__":
    server = make_server("localhost", 8000, app)
    print("WSGI en http://localhost:8000")
    server.serve_forever()