ip_address = input("Please input your IP address:")
octets = ip_address.split(".")
valid = True
try:
    netmask = input("Please input the netmask between 24 and 32:")
    if int(netmask) < 24 or int(netmask) > 32:
        print("Netmask is not correct, it should be a number between 24 and 32.")
        valid = False
except ValueError:
    print("Netmask is not correct.")
    valid = False




if len(octets) == 4:
    for octeto in octets:
        try:
            if int(octeto) < 0 or int(octeto) > 255:
                print(f"Octet '{octeto}' is not valid (value should be between 0 and 255)")
                valid = False
            elif len(octeto)>1 and octeto.startswith("0"):
                print(f"Octet {octeto} is not valid , leading zeros is not allowed")
                valid = False
        except ValueError:
            print(f"Octet '{octeto}' is not valid")
            valid = False
    if valid:
        network_size = 2**(32 - int(netmask))
        network_blocks = int(octets[3]) // network_size 
        network = network_size * network_blocks

        print(f"The network address is: {octets[0]}.{octets[1]}.{octets[2]}.{network}")
        network_broadcast = network + network_size -1
        print(f"Broadcast address is: {octets[0]}.{octets[1]}.{octets[2]}.{network_broadcast}")
    else:
        print("Either the IP address or netmask are not correct")
else:
    print("IP address provided doesn't have 4 octets or is incorrect")



