ip_address = input(f"Please input your IP Address:")
octetos = ip_address.split(".")
valid = True

if len(octetos) == 4:
    for octeto in octetos:
        try:
            if int(octeto) < 0 or int(octeto) > 255:
                print(f"Octet {octeto} is not valid (value should be between 0 and 255)")
                valid = False
            elif len(octeto)>1 and octeto.startswith("0"):
                print(f"Octet {octeto} is not valid two or three digits numbers cannot start with 0")
                valid = False
        except ValueError:
            print(f"Octet '{octeto}' is not valid")
            valid = False
    if valid:
        print(f"The IP address is: {ip_address}")
    else:
        print("The IP address is not correct.")
else:
    print("IP address provided doesn't have 4 octets or is incorrect")



