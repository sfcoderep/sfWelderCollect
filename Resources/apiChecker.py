import json
import requests

# Load the HAR export
with open("checkpoint.har", "r", encoding="utf-8") as f:
    har = json.load(f)

urls = []
for entry in har["log"]["entries"]:
    url = entry["request"]["url"]
    if "asset_id" in url:  # filter only the interesting API calls
        urls.append(url)

print("Found", len(urls), "API calls")
urls = list(set(urls))  # deduplicate
