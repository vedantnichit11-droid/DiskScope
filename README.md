# DiskScope

A simple python filesystem analyzer that recursively scans a folder and
shows where its storage is being used.

## Features

-   Recursively scans folders using `pathlib`
-   Shows files and folders in a tree like structure
-   Calculates total folder size
-   Counts files and folders
-   Finds the biggest file
-   Finds the smallest file
-   Calculates average file size
-   Shows storage usage by folder
-   Shows storage usage by file extension
-   Shows the largest files
-   Finds empty files and folders
-   Shows the oldest file
-   Shows the newest file
-   Handles folders that Windows denies access to

## Requirements

-   Python 3.14 or newer
-   No external packages are required

## Run

Open a terminal in the project folder and run:

``` bash
python main.py
```

You can either press `ENTER` to scan the folder containing `main.py`, or
enter another folder path. (FOR FUN WRITE: `C:\Users` VERY FUN :D)

Example:

``` text
Enter folder path (press Enter for current folder): C:\Users\nichi
```

## Example

``` text
Filesystem Analyzer
--------------------

Scanning...

📁 Projects
  📁 Python
    📄 main.py 8.2 KB
    📄 test.py 2.1 KB
  📁 Games
    📄 game.exe 245.6 MB

==================================================
              FILESYSTEM SUMMARY
==================================================

Location       : C:\Users\nichi\Desktop\Projects
Total size     : 245.6 MB
Files          : 3
Folders        : 3

Biggest file   : game.exe (245.6 MB)
Smallest file  : test.py (2.1 KB)
Average file   : 81.9 MB
```

## How It Works

The main part of DiskScope is a recursive function called
`thisfolder()`.

When it finds a file it adds the file size to the current folder. (very simple ngl)

When it finds another folder, it calls itself to calculate that
subfolder's size. The returned size is then added to the parent folder.

THANK YOU :D