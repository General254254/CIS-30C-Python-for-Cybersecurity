
import socket

SERVER_HOST = "0.0.0.0"
SERVER_PORT = 8000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((SERVER_HOST, SERVER_PORT))
server_socket.listen(1)

print("Listening on port %s ..." % SERVER_PORT)

while True:
    client_connection, client_address = server_socket.accept()

    request = client_connection.recv(1024).decode()
    print("Client connected:", request)

    filename = request.split()[1]

    if filename == '/':
        filename = 'index.html'
    elif filename == '/about.html':
        filename = 'about.html'
    else:
        filename = 'index.html'

    fin = open(filename)
    content = fin.read()
    fin.close()
    
    response = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/html; charset=utf-8\r\n"
        "Content-Length: {}\r\n"
        "Connection: close\r\n"
        "\r\n"
        "{}"
    ).format(len(content.encode("utf-8")), content)

    client_connection.sendall(response.encode("utf-8"))
    client_connection.close()
