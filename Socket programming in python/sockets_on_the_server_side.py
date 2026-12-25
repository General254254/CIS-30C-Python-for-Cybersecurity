import socket

mysocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
mysocket.bind(("localhost", 8080))

mysocket.listen(5)

while True:
    print("Waiting for connection")
    (recvsock, recvaddr) = mysocket.accept()
    print("Connection from", recvaddr)
    print(recvsock.recv(1024))
    recvsock.send(bytes("HTTP/1.1 200 OK\n", "utf-8"))
    recvsock.close()