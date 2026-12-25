import socket
import sys

def checkPortsSocket(ip, portlist):
    try:
        for port in portlist:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)

            try:
                result = sock.connect_ex((ip, port))

                if result == 0:
                    print("Port {} is open".format(port))
                else:
                    print("Port {} is closed".format(port))
            finally:
                sock.close()

    except socket.error as error:
        print(str(error))
        print("Connection error")
        sys.exit()

checkPortsSocket("localhost", [20, 21, 23, 35, 110, 143])