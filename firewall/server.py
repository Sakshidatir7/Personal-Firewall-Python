import socket

from firewall.rule_manager import load_rules
from firewall.logger import log

HOST = "0.0.0.0"
PORT = 9090

def start_firewall():

    rules = load_rules()

    blocked = rules["blocked_ips"]

    server = socket.socket()

    server.bind((HOST, PORT))

    server.listen(5)

    print(f"Firewall running on port {PORT}")

    while True:

        client, address = server.accept()

        ip = address[0]

        if ip in blocked:

            print(f"Blocked {ip}")

            log(ip, "BLOCKED")

            client.close()

        else:

            print(f"Allowed {ip}")

            log(ip, "ALLOWED")

            client.send("Connection Accepted".encode())

            client.close()