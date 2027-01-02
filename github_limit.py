import requests
import os

url = "https://api.github.com/rate_limit"
token = os.environ.get("GITHUB_TOKEN")


if not token:
    print("GITHUB_TOKEN is missing.")

else:
    headers = {"Authorization": f"Bearer {token}"}

    try:
        response = requests.get(url, headers = headers, timeout=10)
        if response.status_code == 200:
            result = response.json()
            
            print(f"Limit: {result['resources']['core']['limit']}")
            print(f"Remaining: {result['resources']['core']['remaining']}")
        else:
            print(f"GitHub API returned an error: {response.status_code}")

    except requests.exceptions.RequestException:
        print("API could not be reached.")

