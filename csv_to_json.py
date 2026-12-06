import os
import csv
import json


def csv_to_json(csv_path):
    with open(csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    json_path = os.path.splitext(csv_path)[0] + ".json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=4)

    print(f"Converted: {csv_path} -> {json_path} ({len(rows)} rows)")


def json_to_csv(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if not data:
        print("JSON is empty.")
        return

    csv_path = os.path.splitext(json_path)[0] + "_converted.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

    print(f"Converted: {json_path} -> {csv_path} ({len(data)} rows)")


if __name__ == "__main__":
    path = input("File path (.csv or .json): ").strip()

    if not os.path.isfile(path):
        print("File not found.")
    elif path.lower().endswith(".csv"):
        csv_to_json(path)
    elif path.lower().endswith(".json"):
        json_to_csv(path)
    else:
        print("Only .csv or .json supported.")