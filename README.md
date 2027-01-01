# Python Networking

Small Python scripts I wrote to learn network automation, working with IP addresses, inventories and Junos configs.

## Scripts

- `subnet.py`: Given an IP address and netmask, the network and broadcast address are shown. For now, only from /24 to /32 masks are allowed.
- `inventory.py`: Given an inventory list of devices in csv format: lists only the valid ones (checks if the IP address is correctly written), indicates which devices belong to X site and which devices are X model.
- `read_junos.py`: Given a Junos configuration file, returns in a JSON file information about interfaces and their IP address.
- `ip_tools.py`: Functions is_valid_octet(octet) and is_valid_ip(ip), the first returns if an octet is valid and the second one returns if an IP address is valid.

## How to run

```bash
python3 read_junos.py
```

Output:

```
e.g:
ge-0/0/0.0 -> 192.0.2.1/30
ge-0/0/1.0 -> 198.51.100.1/24
lo0.0 -> 203.0.113.1/32
```

## Note

Devices, IP addresses and configurations are just examples, not real information.