import os
import csv
import json
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx"],
    "Data": [".csv", ".json", ".xlsx"],
    "Code": [".py", ".js", ".html", ".css"],
    "Archives": [".zip", ".rar"],
}


def get_category(ext):
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return "Others"


def unique_path(path):
    """If file already exists, add _1, _2... instead of overwriting."""
    base, ext = os.path.splitext(path)
    counter = 1
    while os.path.exists(path):
        path = f"{base}_{counter}{ext}"
        counter += 1
    return path


def organize(folder):
    log = []
    counts = {}

    for name in os.listdir(folder):
        src = os.path.join(folder, name)
        if not os.path.isfile(src):
            continue

        ext = os.path.splitext(name)[1].lower()
        category = get_category(ext)

        dest_dir = os.path.join(folder, category)
        os.makedirs(dest_dir, exist_ok=True)

        dest = unique_path(os.path.join(dest_dir, name))
        shutil.move(src, dest)

        log.append({"file": name, "category": category})
        counts[category] = counts.get(category, 0) + 1

    # JSON log
    with open("organizer_log.json", "w", encoding="utf-8") as f:
        json.dump(log, f, indent=4)

    # CSV summary
    with open("organizer_summary.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Category", "File Count"])
        for category, count in counts.items():
            writer.writerow([category, count])

    print(f"Done! {len(log)} files organized.")


if __name__ == "__main__":
    folder = input("Folder path: ").strip()
    if os.path.isdir(folder):
        organize(folder)
    else:
        print("Invalid folder path.")