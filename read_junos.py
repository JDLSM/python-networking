with open("router.conf") as file:
    for line in file:
        line = line.strip()
        if "family inet address" in line:
            parts = line.split()
            print(f"{parts[2]}.{parts[4]} -> {parts[8]}")

