from http.server import HTTPServer, BaseHTTPRequestHandler

class ServidorSuma(BaseHTTPRequestHandler):
    
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html = """
        <html>
        <body>
            <h1>Suma de dos numeros</h1>
            <form method="POST" action="/">
                a: <input type="number" name="a" value="5"><br><br>
                b: <input type="number" name="b" value="3"><br><br>
                <button type="submit">Calcular</button>
            </form>
        </body>
        </html>
        """
        self.wfile.write(html.encode())
    
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length).decode()
        
        datos = {}
        partes = post_data.split('&')
        for parte in partes:
            if '=' in parte:
                key, value = parte.split('=')
                datos[key] = int(value) if value.isdigit() else 0
        
        a = datos.get('a', 0)
        b = datos.get('b', 0)
        suma = a + b
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        resultado = f"""
        <html>
        <body>
            <h1>Resultado</h1>
            <p>{a} + {b} = {suma}</p>
            <a href="/">Volver</a>
        </body>
        </html>
        """
        self.wfile.write(resultado.encode())

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), ServidorSuma)
    print("Servidor en http://localhost:8000")
    server.serve_forever()