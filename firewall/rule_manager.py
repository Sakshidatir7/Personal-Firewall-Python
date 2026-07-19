import json

RULE_FILE = "config/rules.json"

def load_rules():
    with open(RULE_FILE, "r") as file:
        return json.load(file)

def save_rules(data):
    with open(RULE_FILE, "w") as file:
        json.dump(data, file, indent=4)

def block_ip(ip):
    rules = load_rules()

    if ip not in rules["blocked_ips"]:
        rules["blocked_ips"].append(ip)

    save_rules(rules)

def unblock_ip(ip):
    rules = load_rules()

    if ip in rules["blocked_ips"]:
        rules["blocked_ips"].remove(ip)

    save_rules(rules)