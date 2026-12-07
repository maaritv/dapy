import pandas as pd
import json

with open("volcanos.json", encoding="utf-8") as file:
    data = json.load(file)

volcanos = pd.json_normalize(data)

print(f"Number of volcanos {len(volcanos)}")

unique_volcanos = volcanos.drop_duplicates()
unique_volcanos.sort_values()

print(unique_volcanos)
print(f"Number of unique volcanos {len(unique_volcanos)}")
print(f"Number of volcanos {len(volcanos)}")



