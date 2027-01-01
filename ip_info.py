import requests

url = "https://stat.ripe.net/data/network-info/data.json"
params = {"resource": "1.1.1.1"}

response = requests.get(url, params=params, timeout=10)

#print(response.status_code)
result = response.json()

print(f"Prefix: {result['data']['prefix']}")
print(f"ASN: {result['data']['asns'][0]}")

