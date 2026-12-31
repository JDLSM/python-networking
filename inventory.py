from ip_tools import is_valid_ip
import csv
import json


def filter_devices(devices, key, value):
    result = []
    for device in devices:
        if device[key].lower() == value.lower():
            result.append(device)
    return result

with open("devices.csv") as file:
    devices = list(csv.DictReader(file))

valid_devices = []
invalid_devices = []

for device in devices:
    if is_valid_ip(device['ip']):
        print(f"Name: {device['name']}. IP: {device['ip']}. Model: {device['model']}. Site: {device['site']}")
        valid_devices.append(device)
    else:
        print(f"{device['name']}: invalid IP {device['ip']}")
        invalid_devices.append(device)


print("Montevideo devices:")
montevideo_devices = filter_devices(valid_devices, "site", "Montevideo")

for device in montevideo_devices:
    print(device['name'])

print("SRX300 devices:")
srx300_devices = filter_devices(valid_devices, "model", "srx300")

for device in srx300_devices:
    print(device['name'])

with open("valid_devices.json","w") as file:
    json.dump(valid_devices, file, indent=4)

with open("invalid_devices.json","w") as file:
    json.dump(invalid_devices, file, indent=4)