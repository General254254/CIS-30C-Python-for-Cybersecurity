import platform
operatting_system = platform.system()
print(f" your operating system is {operatting_system}")

if operatting_system == "Windows":
    ping_command = "ping -n 1 127.0.0.1"
elif operatting_system == "Linux":
    ping_command = "ping -c 1 127.0.0.1"
else:
    ping_command = "ping -c 1 www.baidu.com"

print(ping_command)
