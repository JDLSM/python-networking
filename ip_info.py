import requests
from ip_tools import is_valid_ip

ip_address = input("Please input your IP address: ")

if is_valid_ip(ip_address):
    url = "https://stat.ripe.net/data/network-info/data.json"
    params = {"resource": ip_address}
    try:
        response = requests.get(url, params=params, timeout=10)
        result = response.json()
        if result['data']['asns']:
            print(f"Prefix: {result['data']['prefix']}")
            print(f"ASN: {result['data']['asns'][0]}")
        else:
            print(f"No public route found for {ip_address}")
    except requests.exceptions.RequestException:
        print("Could not reach the API.")
else:
    print("IP address is not valid.")






