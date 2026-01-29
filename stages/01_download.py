import requests
import os

url = "https://unmtid-dbs.net/download/DrugCentral/2023/structures.molV2.sdf.gz"
output_path = "download/structures.molV2.sdf.gz"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

print(f"Downloading {url}...")
response = requests.get(url, stream=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print("Download complete.")
