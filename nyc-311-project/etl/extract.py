import requests
import pandas as pd
import os
import time

URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"
LIMIT = 150000
OFFSET = 0
OUTPUT_FILE = "raw_311_data.csv"

SOCRATA_API_KEY = os.getenv("5lspamuo5hjbe6paac4zvipx51ltd9vfkjp7jrwjk1q12x90as")

HEADERS = {}
if SOCRATA_API_KEY:
    HEADERS["X-App-Token"] = SOCRATA_API_KEY

# Remove old file if exists
if os.path.exists(OUTPUT_FILE):
    os.remove(OUTPUT_FILE)

first_batch = True

while True:
    params = {
        "$limit": LIMIT,
        "$offset": OFFSET
    }

    response = requests.get(URL, params=params, headers=HEADERS)

    if response.status_code != 200:
        print("Error:", response.text)
        break

    data = response.json()

    if not data:
        break

    df = pd.DataFrame(data)

    # Write incrementally to CSV
    df.to_csv(
        OUTPUT_FILE,
        mode="a",
        index=False,
        header=first_batch
    )

    first_batch = False
    OFFSET += LIMIT

    print(f"Fetched and saved {OFFSET} rows")

    # Explicitly free memory
    del df
    del data

    time.sleep(0.2)

print("✅ Extraction complete (memory safe)")
