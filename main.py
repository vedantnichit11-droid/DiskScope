import os
from pathlib import Path
from datetime import datetime
from collections import defaultdict

# getting the folder ->
BASE_DIR = Path(__file__).resolve().parent

# counters
total_size = 0
num_files = 0
num_folders = 0
empty_files = 0
empty_folders = 0

biggest = 0
biggest_name = ""
smallest = 999999999999
smallest_name = ""

oldest = None
newest = None

all_files = []
by_extension = defaultdict(int)
ext_count = defaultdict(int)
folder_size_map = {}


# converts bytes to readable format
def readable_size(b):
    if b >= 1024 ** 3:
        return f"{b / 1024**3:.1f} GB"
    elif b >= 1024 ** 2:
        return f"{b / 1024**2:.1f} MB"
    elif b >= 1024:
        return f"{b / 1024:.1f} KB"
    return f"{b} B"


def scan_folder(path, indent=0):
    global total_size, num_files, num_folders
    global biggest, biggest_name, smallest, smallest_name
    global oldest, newest, empty_files, empty_folders

    num_folders += 1
    folder_total = 0
    has_stuff = False

    try:
        entries = list(path.iterdir())
    except PermissionError:
        print(" " * indent + "  [permission denied]")
        return 0

    for entry in entries:
        try:
            info = entry.stat()
        except:
            continue

        if entry.is_dir():
            has_stuff = True
            print(" " * indent + f"📁 {entry.name}")
            sub_size = scan_folder(entry, indent + 2)
            folder_total += sub_size

        elif entry.is_file():
            has_stuff = True
            size = info.st_size
            num_files += 1
            total_size += size
            folder_total += size

            print(" " * indent + f"📄 {entry.name}  {readable_size(size)}")

            # track extension stats
            ext = entry.suffix.lower() if entry.suffix else "[none]"
            by_extension[ext] += size
            ext_count[ext] += 1

            all_files.append((entry, size))

            if size == 0:
                empty_files += 1

            if size > biggest:
                biggest = size
                biggest_name = entry.name

            # smallest file
            if size < smallest:
                smallest = size
                smallest_name = entry.name

            mtime = info.st_mtime
            if oldest is None or mtime < oldest[1]:
                oldest = (entry.name, mtime)
            if newest is None or mtime > newest[1]:
                newest = (entry.name, mtime)

    if not has_stuff:
        empty_folders += 1

    folder_size_map[path] = folder_total
    return folder_total


# ---- main ----

print("Folder Scanner")
print("-" * 30)

user_input = input("Enter a folder path (or press Enter for current): ").strip()

if user_input:
    BASE_DIR = Path(user_input)

if not BASE_DIR.exists():
    print("That path doesn't exist")
    exit()

if not BASE_DIR.is_dir():
    print("That's not a folder")
    exit()

print("\nScanning...\n")
total = scan_folder(BASE_DIR)

all_files.sort(key=lambda x: x[1], reverse=True)

print("\n")
print("=" * 45)
print("SUMMARY")
print("=" * 45)
print(f"Path      : {BASE_DIR}")
print(f"Size      : {readable_size(total)}")
print(f"Files     : {num_files}")
print(f"Folders   : {num_folders}")

if num_files > 0:
    print(f"Biggest   : {biggest_name} ({readable_size(biggest)})")
    print(f"Smallest  : {smallest_name} ({readable_size(smallest)})")
    avg = total_size / num_files
    print(f"Average   : {readable_size(avg)}")

print("-" * 45)
print("BY FOLDER (top 10)")
print("-" * 45)

# build a list we can sort skip the root folder itself
folders_list = []
for folder, sz in folder_size_map.items():
    if folder == BASE_DIR:
        continue
    pct = (sz / total_size * 100) if total_size else 0
    folders_list.append((folder.name, sz, pct))

folders_list.sort(key=lambda x: x[1], reverse=True)

for name, sz, pct in folders_list[:10]:
    bar = "█" * int(pct / 5)
    print(f"  {name[:20]:<20} {readable_size(sz):<10} {pct:.1f}%  {bar}")

print("-" * 45)
print("BY FILE TYPE")
print("-" * 45)

sorted_exts = sorted(by_extension.items(), key=lambda x: x[1], reverse=True)
for ext, sz in sorted_exts:
    pct = (sz / total_size * 100) if total_size else 0
    print(f"  {ext:<12} {readable_size(sz):<10} {pct:.1f}%   ({ext_count[ext]} files)")

print("-" * 45)
print("LARGEST FILES")
print("-" * 45)

for i, (filepath, sz) in enumerate(all_files[:10], 1):
    print(f"  {i:>2}. {readable_size(sz):<10} {filepath}")

print("-" * 45)
print("EMPTY")
print("-" * 45)
print(f"  Empty files   : {empty_files}")
print(f"  Empty folders : {empty_folders}")

print("-" * 45)
print("OLDEST / NEWEST")
print("-" * 45)

if oldest:
    dt = datetime.fromtimestamp(oldest[1])
    print(f"  Oldest: {oldest[0]}  ({dt.strftime('%Y-%m-%d')})")
if newest:
    dt = datetime.fromtimestamp(newest[1])
    print(f"  Newest: {newest[0]}  ({dt.strftime('%Y-%m-%d')})")

print("-" * 45)

if folders_list:
    print(f"Biggest folder : {folders_list[0][0]} → {readable_size(folders_list[0][1])}")
    smallest_f = min(folders_list, key=lambda x: x[1])
    print(f"Smallest folder: {smallest_f[0]} → {readable_size(smallest_f[1])}")

print("\nDone!")