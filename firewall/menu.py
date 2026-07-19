from firewall.rule_manager import block_ip
from firewall.rule_manager import unblock_ip

def menu():

    while True:

        print("\n===== Firewall Menu =====")

        print("1 Block IP")

        print("2 Unblock IP")

        print("3 Exit")

        choice = input("Choice: ")

        if choice == "1":

            ip = input("Enter IP: ")

            block_ip(ip)

        elif choice == "2":

            ip = input("Enter IP: ")

            unblock_ip(ip)

        elif choice == "3":

            break

        else:

            print("Invalid Choice")