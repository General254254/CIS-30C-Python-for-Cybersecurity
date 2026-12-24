class Devices:
    devCount = 0

    def __init__(self, name, IPaddress):
        self.name = name
        self.IPaddress = IPaddress
        Devices.devCount += 1

    def displayCount(self):
        print(f"The total devices are {Devices.devCount}")

    def displayDev(self):
        print(f"Name: {self.name}, IPaddress: {self.IPaddress}")

dev1 = Devices('Cisco Router', '172.16.31.10')
dev2 = Devices('Netgear Switch', '192.168.31.20')
dev1.displayDev()
dev2.displayDev()