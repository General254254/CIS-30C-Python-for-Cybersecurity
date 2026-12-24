import subprocess

command_ping = '/bin/ping'
domain = 'www.google.com'

p = subprocess.Popen(
    [command_ping, '-c', '1', domain],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

out, err = p.communicate()

print(out)

if p.returncode != 0:
    print("Ping failed:", err)