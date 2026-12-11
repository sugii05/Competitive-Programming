import requests

handle = "abc00"

url = "https://codeforces.com/api/user.status"

params = {
    "handle": handle,
    "from": 1,
    "count": 5
}

response = requests.get(url, params=params)

data = response.json()

submissions = data["result"]

for submission in submissions:
    if submission["verdict"] == "OK":
        problem = submission["problem"]

        print(problem["name"])
        print(problem.get("rating"))
        print(submission["programmingLanguage"])
        print()