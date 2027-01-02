import requests

url = "https://api.github.com/rate_limit"

try:
    response = requests.get(url, timeout=10)
    result = response.json()

    print(f"Limit: {result['resources']['core']['limit']}")
    print(f"Remaining: {result['resources']['core']['remaining']}")

except requests.exceptions.RequestException:
    print("API could not be reached.")