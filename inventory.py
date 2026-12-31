from ip_tools import is_valid_ip

devices = [
    {"name": "fw-01", "ip" : "192.168.1.12", "model": "SRX300", "site" : "Montevideo"},
    {"name": "fw-02", "ip" : "192.168.1.50", "model": "EX4100", "site" : "Montevideo"},
    {"name": "sw-01", "ip" : "192.168.2.12.", "model": "SRX300", "site" : "Maldonado"},
    {"name": "sw-02", "ip" : "192.168.2.50", "model": "EX4100", "site" : "Maldonado"}
]

for device in devices:
    if is_valid_ip(device['ip']):
        print(f"Name: {device['name']}. IP: {device['ip']}. Model: {device['model']}. Site: {device['site']}")
    else:
        print(f"{device['name']}: invalid IP {device['ip']}")


