import requests

def get_ip_info(ip):
    url = "https://stat.ripe.net/data/network-info/data.json"
    params = {"resource": ip}
    try:
        response = requests.get(url, params=params, timeout=10)
        result = response.json()

        return result['data']
    except requests.exceptions.RequestException:
        return None

ips = ["9.9.9.9", "1.1.1.1", "192.168.1.1"]

for ip in ips: 
    info = get_ip_info(ip)
    if info is None:
        print(f"{ip}: could not reach the API.")
    elif not info['asns']:
        print(f"{ip}: no public route.")
    else:
        print(f"{ip}: {info['prefix']}, AS{info['asns'][0]}")
