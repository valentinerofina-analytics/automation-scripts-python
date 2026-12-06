# Automation Scripts (Python)

Small Python scripts to automate repetitive tasks using `os`, `csv`, `json` and `shutil`.

## Scripts

| Script | What it does |
|---|---|
| `file_organizer.py` | Sorts files in a folder into Images, Documents, Data, Code, Archives, Others |
| `csv_to_json.py` | Converts CSV to JSON and JSON back to CSV |
| `bulk_rename.py` | Renames many files with a prefix and a number (e.g. `photo_001.jpg`) |

## Features
- Handles duplicate file names safely (no overwriting)
- Saves a JSON log and a CSV summary for every run
- Input validation for invalid paths and empty files

## How to Run
```bash
python file_organizer.py
python csv_to_json.py
python bulk_rename.py
```

## Example
```
IMG_001.jpg -> photo_001.jpg
IMG_002.jpg -> photo_002.jpg
Done! 2 files renamed.
```

## Tech Used
Python 3.13, os, shutil, csv, json