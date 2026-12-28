import os
import shutil
from datetime import datetime
from collections import Counter

def human_size(size):
    if size >= 1024**3:
        return f"{size / 1024**3:.2f} GB"

    elif size >= 1024**2:
        return f"{size / 1024**2:.2f} MB"

    elif size >= 1024:
        return f"{size / 1024:.2f} KB"

    return f"{size} B"

def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    return total, used, free

def scan_folder(path):
    total_size = 0
    files = []
    extensions = Counter()

    for root, dirs, names in os.walk(path):
        for name in names:
            try:
                filepath = os.path.join(root, name)
                size = os.path.getsize(filepath)

                total_size += size

                files.append((size, filepath))

                ext = os.path.splitext(name)[1].lower()

                if not ext:
                    ext = "No Extension"

                extensions[ext] += 1

            except OSError:
                continue

    return total_size, files, extensions

def largest_files(files, n):
    files.sort(reverse=True)

    return files[:n]

def progress_bar(percent):
    filled = int(percent / 5)

    bar = "#" * filled + "-" * (20 - filled)

    return f"[{bar}] {percent:.1f}%"

def health_score(used_percent):
    if used_percent < 50:
        return 100, "Excellent"

    elif used_percent < 70:
        return 85, "Healthy"

    elif used_percent < 80:
        return 70, "Moderate"

    elif used_percent < 90:
        return 50, "Warning"

    else:
        return 25, "Critical"

def recommendations(used_percent, folder_bytes):
    suggestions = []

    if used_percent >= 90:
        suggestions.append(
            "Critical: Free up disk space immediately."
        )

    elif used_percent >= 80:
        suggestions.append(
            "Review large and unnecessary files."
        )

    elif used_percent >= 70:
        suggestions.append(
            "Monitor your storage regularly."
        )

    else:
        suggestions.append(
            "Your storage usage is healthy."
        )

    if folder_bytes >= 1024**3:
        suggestions.append(
            "This folder exceeds 1 GB. Review large files."
        )

    return suggestions

import os
import shutil
from datetime import datetime
from collections import Counter

def human_size(size):
    if size >= 1024**3:
        return f"{size / 1024**3:.2f} GB"
    elif size >= 1024**2:
        return f"{size / 1024**2:.2f} MB"
    elif size >= 1024:
        return f"{size / 1024:.2f} KB"
    return f"{size} B"

def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    return total, used, free

def scan_folder(path):
    total_size = 0
    files = []
    extensions = Counter()

    for root, dirs, names in os.walk(path):
        for name in names:
            try:
                filepath = os.path.join(root, name)
                size = os.path.getsize(filepath)

                total_size += size
                files.append((size, filepath))

                ext = os.path.splitext(name)[1].lower()

                if not ext:
                    ext = "No Extension"

                extensions[ext] += 1

            except OSError:
                continue

    return total_size, files, extensions

def largest_files(files, n):
    files.sort(reverse=True)
    return files[:n]

def progress_bar(percent):
    filled = int(percent / 5)
    bar = "#" * filled + "-" * (20 - filled)

    return f"[{bar}] {percent:.1f}%"

def health_score(used_percent):
    if used_percent < 50:
        return 100, "Excellent"
    elif used_percent < 70:
        return 85, "Healthy"
    elif used_percent < 80:
        return 70, "Moderate"
    elif used_percent < 90:
        return 50, "Warning"
    else:
        return 25, "Critical"

def recommendations(used_percent, folder_bytes):
    suggestions = []

    if used_percent >= 90:
        suggestions.append(
            "Critical: Free up disk space immediately."
        )
    elif used_percent >= 80:
        suggestions.append(
            "Review large and unnecessary files."
        )
    elif used_percent >= 70:
        suggestions.append(
            "Monitor your storage regularly."
        )
    else:
        suggestions.append(
            "Your storage usage is healthy."
        )

    if folder_bytes >= 1024**3:
        suggestions.append(
            "This folder exceeds 1 GB. Review large files."
        )

    return suggestions

def save_log(time, free_percent, folder_bytes, score):
    try:
        with open("health_log.txt", "a", encoding="utf-8") as log:
            log.write(
                f"{time} | "
                f"Free: {free_percent:.2f}% | "
                f"Folder: {human_size(folder_bytes)} | "
                f"Score: {score}/100\n"
            )

        print("\nHealth report saved successfully.")

    except OSError:
        print("\nUnable to save health log.")

def main():
    print("=" * 55)
    print("          SMARTDISK SENTINEL v1.0")
    print("       Intelligent Storage Health Monitor")
    print("=" * 55)

    path = input(
        "\nEnter folder path (Enter for current folder): "
    ).strip().strip('"')

    if not path:
        path = os.getcwd()

    if not os.path.isdir(path):
        print("Error: Folder does not exist.")
        return

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        total, used, free = disk_usage(path)
    except OSError:
        print("Unable to access disk information.")
        return

    used_percent = (used / total) * 100
    free_percent = (free / total) * 100

    folder_bytes, files, extensions = scan_folder(path)

    top_files = largest_files(files, 5)

    score, status = health_score(used_percent)

    print("\n" + "=" * 55)
    print("                  HEALTH REPORT")
    print("=" * 55)

    print("Date and Time :", time)
    print("Scanned Folder:", os.path.abspath(path))

    print("\n--- DISK STORAGE ---")

    print("Total Space   :", human_size(total))
    print("Used Space    :", human_size(used))
    print("Free Space    :", human_size(free))
    print("Disk Usage    :", progress_bar(used_percent))

    print("\n--- HEALTH SCORE ---")

    print("Score         :", f"{score}/100")
    print("Status        :", status)

    print("\n--- FOLDER ANALYSIS ---")

    print("Folder Size   :", human_size(folder_bytes))
    print("Total Files   :", len(files))
    print("File Types    :", len(extensions))

    print("\n--- TOP 5 LARGEST FILES ---")

    if not top_files:
        print("No files found.")

    for i, (size, filepath) in enumerate(top_files, 1):
        print(f"{i}. {os.path.basename(filepath)}")
        print(f"   Size: {human_size(size)}")
        print(f"   Path: {filepath}")

    print("\n--- FILE TYPE DISTRIBUTION ---")

    for ext, count in extensions.most_common(5):
        print(f"{ext:<15} : {count} files")

    print("\n--- SMART RECOMMENDATIONS ---")

    for suggestion in recommendations(used_percent, folder_bytes):
        print("-", suggestion)

    print("\n" + "=" * 55)

    save_log(time, free_percent, folder_bytes, score)

if __name__ == "__main__":
    main()