from wsgiref.simple_server import make_server
import json, os

equipos = [
    {"id": 1, "nombre": "Alianza Lima", "ciudad": "Lima", "nivelAtaque": 8, "nivelDefensa": 7},
    {"id": 2, "nombre": "Universitario", "ciudad": "Lima", "nivelAtaque": 7, "nivelDefensa": 8},
    {"id": 3, "nombre": "Melgar", "ciudad": "Arequipa", "nivelAtaque": 5, "nivelDefensa": 4}
]
cont = 4

def app(environ, start_response):
    global cont
    r = environ.get('PATH_INFO', '')
    m = environ.get('REQUEST_METHOD', '')
    
    print(f"{m} {r}")
    
    # Archivos
    if r.startswith('/static/') or r == '/':
        if r == '/':
            a = 'static/index.html'
        else:
            a = r[1:]
        
        try:
            with open(a, 'rb') as f:
                d = f.read()
            
            if a.endswith('.html'):
                t = 'text/html'
            elif a.endswith('.css'):
                t = 'text/css'
            elif a.endswith('.js'):
                t = 'application/javascript'
            else:
                t = 'text/plain'
            
            start_response('200 OK', [('Content-Type', t)])
            return [d]
        except:
            start_response('404 Not Found', [('Content-Type', 'text/plain')])
            return [b'No encontrado']
    
    # GET /equipos
    elif m == 'GET' and r == '/equipos':
        start_response('200 OK', [('Content-Type', 'application/json')])
        return [json.dumps(equipos).encode()]
    
    # GET /equipos/{id}
    elif m == 'GET' and r.startswith('/equipos/'):
        try:
            id_b = int(r.split('/')[-1])
            for e in equipos:
                if e['id'] == id_b:
                    start_response('200 OK', [('Content-Type', 'application/json')])
                    return [json.dumps(e).encode()]
            start_response('404 Not Found', [('Content-Type', 'application/json')])
            return [json.dumps({'error':'No esta'}).encode()]
        except:
            start_response('400 Bad Request', [('Content-Type', 'application/json')])
            return [json.dumps({'error':'ID mal'}).encode()]
    
    # POST /equipos
    elif m == 'POST' and r == '/equipos':
        try:
            l = int(environ.get('CONTENT_LENGTH', 0))
            b = environ['wsgi.input'].read(l)
            d = json.loads(b.decode())
            
            n = {
                'id': cont,
                'nombre': d['nombre'],
                'ciudad': d['ciudad'],
                'nivelAtaque': d['nivelAtaque'],
                'nivelDefensa': d['nivelDefensa']
            }
            equipos.append(n)
            cont += 1
            
            start_response('201 Created', [('Content-Type', 'application/json')])
            return [json.dumps(n).encode()]
        except:
            start_response('400 Bad Request', [('Content-Type', 'application/json')])
            return [json.dumps({'error':'Datos mal'}).encode()]
    
    else:
        start_response('404 Not Found', [('Content-Type', 'text/plain')])
        return [b'404']

if __name__ == '__main__':
    print('http://localhost:8000/')
    make_server('localhost', 8000, app).serve_forever()