import ipaddress

red = ipaddress.ip_network("10.0.5.77/23", strict=False)

print(red.network_address)
print(red.broadcast_address)
print(red.num_addresses)

