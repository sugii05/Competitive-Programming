import os
import time
import hashlib
import secrets
import base64
import re
from pathlib import Path

import requests

HANDLE = os.environ["CF_HANDLE"]
KEY = os.environ["CF_API_KEY"]
SECRET = os.environ["CF_API_SECRET"]

ROOT = Path(__file__).resolve().parents[1]


def api_request(method, params):
    params = {
        **params,
        "apiKey": KEY,
        "time": str(int(time.time()))
    }

    prefix = secrets.token_hex(3)

    query = "&".join(
        f"{k}={v}" for k, v in sorted(params.items())
    )

    signature = f"{prefix}/{method}?{query}#{SECRET}"

    params["apiSig"] = prefix + hashlib.sha512(
        signature.encode()
    ).hexdigest()

    response = requests.get(
        f"https://codeforces.com/api/{method}",
        params=params,
        timeout=60
    )

    data = response.json()

    if data["status"] != "OK":
        raise RuntimeError(data.get("comment", "API error"))

    return data["result"]


def extension(language):
    if "C++" in language:
        return ".cpp"
    if "Python" in language or "PyPy" in language:
        return ".py"
    if "Java" in language and "Script" not in language:
        return ".java"
    if language.startswith(("GNU C", "C11", "C17")):
        return ".c"
    return ".txt"


contests = api_request("contest.list", {"gym": "false"})

finished = {
    c["id"] for c in contests
    if c["phase"] == "FINISHED"
}

time.sleep(2)

offset = 1

while True:
    submissions = api_request("user.status", {
        "handle": HANDLE,
        "from": offset,
        "count": 100,
        "includeSources": "true"
    })

    for s in submissions:
        print(f"Retrieved {len(submissions)} submissions")
        if s.get("verdict") != "OK":
            continue

        problem = s["problem"]
        contest = problem.get("contestId")

        if contest not in finished:
            continue

        if s.get("sourceBase64"):
            source = base64.b64decode(s["sourceBase64"])
        elif s.get("sourceCode"):
            source = s["sourceCode"].encode("utf-8")
        else:
            print(f"No source for {s['id']}. Fields: {list(s.keys())}")
            continue

        rating = problem.get("rating", "Unrated")

        name = re.sub(
            r"[^a-zA-Z0-9]+", "_", problem["name"]
        ).strip("_")

        ext = extension(s["programmingLanguage"])

        filename = (
            f"{contest}{problem['index']}_"
            f"{name}_{s['id']}{ext}"
        )

        folder = ROOT / "Codeforces" / str(rating)
        folder.mkdir(parents=True, exist_ok=True)

        path = folder / filename

        if not path.exists():
            path.write_bytes(source)
            print(f"Saved {filename}")

    if len(submissions) < 100:
        break

    offset += 100
    time.sleep(2)

print("Synchronization complete.")