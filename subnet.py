from ip_tools import is_valid_ip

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

if not is_valid_ip(ip_address):
    print("IP address is not correct.")
    valid = False

if valid:
    network_size = 2**(32 - int(netmask))
    network_blocks = int(octets[3]) // network_size 
    network = network_size * network_blocks
    print(f"The network address is: {octets[0]}.{octets[1]}.{octets[2]}.{network}")
    network_broadcast = network + network_size -1
    print(f"Broadcast address is: {octets[0]}.{octets[1]}.{octets[2]}.{network_broadcast}")





