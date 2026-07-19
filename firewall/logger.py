from datetime import datetime

LOG_FILE = "logs/firewall.log"

def log(ip, status):

    with open(LOG_FILE, "a") as file:

        file.write(
            f"{datetime.now()} | {ip} | {status}\n"
        )