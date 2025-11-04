import http.server
import ssl
import os

# Change directory to your calculator folder
os.chdir(os.path.dirname(os.path.abspath(__file__)))

server_address = ('localhost', 8082)
httpd = http.server.HTTPServer(server_address, http.server.SimpleHTTPRequestHandler)

# Create SSL context (modern way)
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="localhost.pem", keyfile="localhost-key.pem")

# Wrap the server socket
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print("✅ Serving HTTPS on https://localhost:8082")
print("📂 Serving files from:", os.getcwd())

httpd.serve_forever()


