import threading

from firewall.server import start_firewall
from firewall.menu import menu

server_thread = threading.Thread(target=start_firewall)

server_thread.daemon = True

server_thread.start()

menu()