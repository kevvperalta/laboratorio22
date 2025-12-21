from wsgiref.simple_server import make_server
from app import app

server = make_server('localhost', 8000, app)
print('API libros en puerto 8000')
server.serve_forever()