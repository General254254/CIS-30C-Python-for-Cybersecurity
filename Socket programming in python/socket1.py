import socket

ip = '127.0.0.1'
portlist = [21, 22, 23, 80]
for port in portlist:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex((ip, port))
    print(port, ":", result)
    sock.close()

print("Creating a socket... ")
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket created")
print("connection with remote host")

target_host = "www.google.com"
s.connect((target_host, 80))
print("Socket connected")

request = "GET / HTTP/1.1\r\nHost: %s\r\n\r\n"% target_host
s.send(request.encode())

data = s.recv(4096)
print("Data",str(bytes(data)))
print("Length", len(data))

print('closing socket... ')
s.close()
print("Socket closed")