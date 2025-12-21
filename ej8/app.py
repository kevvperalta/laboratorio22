import json

libros = []
id_counter = 1

def app(environ, start_response):
    global id_counter
    path = environ['PATH_INFO']
    metodo = environ['REQUEST_METHOD']
    
    # Listar libros
    if metodo == 'GET' and path == '/libros':
        start_response('200 OK', [('Content-Type', 'application/json; charset=utf-8')])
        return [json.dumps(libros, ensure_ascii=False).encode('utf-8')]
    
    # Buscar libro por ID
    elif metodo == 'GET' and path.startswith('/libros/'):
        try:
            libro_id = int(path.split('/')[-1])
            for libro in libros:
                if libro['id'] == libro_id:
                    start_response('200 OK', [('Content-Type', 'application/json')])
                    return [json.dumps(libro).encode()]
            
            start_response('404 Not Found', [('Content-Type', 'application/json')])
            return [json.dumps({'error': 'No encontrado'}).encode()]
        except:
            start_response('400 Bad Request', [('Content-Type', 'application/json')])
            return [json.dumps({'error': 'ID invalido'}).encode()]
    
    # Crear libro
    elif metodo == 'POST' and path == '/libros':
        try:
            length = int(environ.get('CONTENT_LENGTH', 0))
            body = environ['wsgi.input'].read(length)
            datos = json.loads(body.decode())
            
            nuevo = {
                'id': id_counter,
                'titulo': datos['titulo'],
                'autor': datos['autor'],
                'anio': datos['anio']
            }
            libros.append(nuevo)
            id_counter += 1
            
            start_response('201 Created', [('Content-Type', 'application/json')])
            return [json.dumps(nuevo).encode()]
        except:
            start_response('400 Bad Request', [('Content-Type', 'application/json')])
            return [json.dumps({'error': 'Datos incorrectos'}).encode()]
    
    # Ruta no existe
    else:
        start_response('404 Not Found', [('Content-Type', 'text/plain')])
        return [b'404']