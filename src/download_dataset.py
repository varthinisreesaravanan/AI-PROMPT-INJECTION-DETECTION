import requests
import pandas as pd
import time
from pathlib import Path

Path("data").mkdir(exist_ok=True)

for split in ["train", "validation", "test"]:

    file_path = f"data/{split}.csv"

    if Path(file_path).exists():
        print(split, "already downloaded. Skipping...")
        continue

    print("Downloading", split, "dataset...")

    url = "https://datasets-server.huggingface.co/rows"

    params = {
        "dataset": "neuralchemy/Prompt-injection-dataset",
        "config": "core",
        "split": split,
        "offset": 0,
        "length": 100
    }

    all_rows = []

    while True:
        for attempt in range(1, 6):
            response = requests.get(url, params=params)

            if response.status_code == 429:
                wait = 20 * attempt
                print("Server busy. Waiting", wait, "seconds...")
                time.sleep(wait)
                continue

            response.raise_for_status()
            break
        else:
            raise Exception("Download failed. Please try again later.")

        result = response.json()
        rows = result["rows"]

        if not rows:
            break

        all_rows.extend([item["row"] for item in rows])
        params["offset"] += len(rows)

        if params["offset"] >= result["num_rows_total"]:
            break

        time.sleep(2)

    pd.DataFrame(all_rows).to_csv(file_path, index=False)
    print(split, "download completed!")

print("All datasets downloaded successfully!")