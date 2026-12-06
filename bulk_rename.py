import os
import csv
import json


def bulk_rename(folder, prefix, extension=None):
    files = sorted(
        f for f in os.listdir(folder)
        if os.path.isfile(os.path.join(folder, f))
        and (extension is None or f.lower().endswith(extension.lower()))
    )

    if not files:
        print("No matching files found.")
        return

    log = []
    for i, old_name in enumerate(files, start=1):
        ext = os.path.splitext(old_name)[1]
        new_name = f"{prefix}_{i:03d}{ext}"

        old_path = os.path.join(folder, old_name)
        new_path = os.path.join(folder, new_name)

        if os.path.exists(new_path):
            print(f"Skipped (already exists): {new_name}")
            continue

        os.rename(old_path, new_path)
        log.append({"old_name": old_name, "new_name": new_name})
        print(f"{old_name} -> {new_name}")

    with open("rename_log.json", "w", encoding="utf-8") as f:
        json.dump(log, f, indent=4)

    with open("rename_log.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["old_name", "new_name"])
        writer.writeheader()
        writer.writerows(log)

    print(f"Done! {len(log)} files renamed.")


if __name__ == "__main__":
    folder = input("Folder path: ").strip()
    if not os.path.isdir(folder):
        print("Invalid folder path.")
    else:
        prefix = input("New name prefix (e.g. photo): ").strip()
        ext = input("Only this extension? (e.g. .jpg, or press Enter for all): ").strip()
        bulk_rename(folder, prefix, ext or None)