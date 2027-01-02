import csv

with open("devices.csv") as file:
    devices = list(csv.DictReader(file))

print(devices)