from ip_tools import is_valid_ip
import csv

def filter_devices(devices, key, value):
    result = []
    for device in devices:
        if device[key].lower() == value.lower():
            result.append(device)
    return result

with open("devices.csv") as file:
    devices = list(csv.DictReader(file))

for device in devices:
    if is_valid_ip(device['ip']):
        print(f"Name: {device['name']}. IP: {device['ip']}. Model: {device['model']}. Site: {device['site']}")
    else:
        print(f"{device['name']}: invalid IP {device['ip']}")


print("Montevideo devices:")
montevideo_devices = filter_devices(devices, "site", "Montevideo")

for device in montevideo_devices:
    print(device['name'])

print("SRX300 devices:")
srx300_devices = filter_devices(devices, "model", "srx300")

for device in srx300_devices:
    print(device['name'])