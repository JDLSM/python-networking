import json

interfaces = []
invalid = False

try:
    with open("router.conf") as file:
        for line in file:
            line = line.strip()
            if "family inet address" in line:
                parts = line.split()
                print(f"{parts[2]}.{parts[4]} -> {parts[8]}")
                interface = {
                    "name": f"{parts[2]}.{parts[4]}",
                    "ip" : f"{parts[8]}"
                }
                interfaces.append(interface)
except FileNotFoundError:
    print("The file doesn't exist")
    invalid = True

if not invalid:
    with open("interfaces.json","w") as file:
        json.dump(interfaces, file, indent=4)