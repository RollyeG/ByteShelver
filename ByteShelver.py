import os
from pathlib import Path
import shutil
DOWNLOADS_DIR = Path.home() / 'Downloads'

EXTENSIONS_MAP = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".odt", ".ods", ".odp", ".rtf", ".csv", ".epub", ".md", ".tex", ".html", ".htm", ".xml", ".json",],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".heic", ".bmp", ".tiff", ".svg", ".raw", ".ico", ".psd", ".ai", ".eps"],
    "Audio": [".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac", ".wma", ".alac", ".aiff", ".opus", ".mid", ".midi", ".aif", ".aifc", ".amr"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm", ".mpeg", ".mpg", ".3gp", ".3g2", ".vob", ".ogv", ".ts", ".m4v", ".f4v", ".rmvb", ".rm", ".asf"],
    "Compressed": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".tgz", ".z", ".iso", ".cab", ".arj", ".lzh", ".sit", ".sitx", ".tar.gz", ".tar.bz2", ".tar.xz", ".zipx"],
    "Installers": [".dmg", ".pkg", ".exe", ".msi", ".deb", ".rpm", ".apk", ".bat", ".sh", ".app", ".jar", ".bin", ".run", ".cmd", ".cpl", ".xpi", ".crx", ".msix", ".msixbundle", ".appx", ".appxbundle", ".whl"],
}

IGNORE_FILES = {"desktop.ini", "thumbs.db", "ehthumbs.db", ".ds_store", "ByteShelver.exe", "byteshelver.exe"}

def file_check():
    files = []
    for i in DOWNLOADS_DIR.iterdir():
        if not i.is_file():
            continue

        name_lower = i.name.lower()
        # Skip files that start with a dot or are in the ignore list
        if name_lower.startswith(".") or name_lower in IGNORE_FILES or name_lower == "byteshelver.exe":
            continue

        files.append(i)

    return files

def get_extension(path_list: list):
    NEW_EXTENSIONS_MAP = {
        "Documents": [],
        "Images": [],
        "Audio": [],
        "Videos": [],
        "Compressed": [],
        "Installers": [],
        "Others": [],
    }

    for i in path_list:
        for folder, ext_list in EXTENSIONS_MAP.items():
            if i.suffix.lower() in ext_list:
                NEW_EXTENSIONS_MAP[folder].append(i)
                break 
        else:
            NEW_EXTENSIONS_MAP["Others"].append(i)
            
    return NEW_EXTENSIONS_MAP

    
def create_extension_folders(downloads_dir: str | Path = None, extensions_map: dict = None):

    if extensions_map is None:
        extensions_map = EXTENSIONS_MAP

    if downloads_dir is None:
        downloads_path = DOWNLOADS_DIR
    else:
        downloads_path = Path(downloads_dir)


    downloads_path.mkdir(parents=True, exist_ok=True)

    created = []
    skipped = []

    for folder_name in extensions_map.keys():
        folder_path = downloads_path / folder_name
        if folder_path.exists():
            skipped.append(str(folder_path))
        else:
            folder_path.mkdir(parents=True, exist_ok=True)
            created.append(str(folder_path))


    others_path = downloads_path / "Others"
    if others_path.exists():
        skipped.append(str(others_path))
    else:
        others_path.mkdir(parents=True, exist_ok=True)
        created.append(str(others_path))

    return {"downloads_path": str(downloads_path), "created": created, "skipped": skipped}

def move_files(extensions_map: dict, downloads_dir: str | Path = None):

    if downloads_dir is None:
        downloads_path = DOWNLOADS_DIR
    else:
        downloads_path = Path(downloads_dir)

    for folder, files in extensions_map.items():
        folder_path = downloads_path / folder

        folder_path.mkdir(parents=True, exist_ok=True)
        for file in files:
            try:
                dest_path = folder_path / file.name

                if dest_path.exists():
                    base = dest_path.stem
                    ext = dest_path.suffix
                    counter = 1
                    while dest_path.exists():
                        dest_path = folder_path / f"{base}_{counter}{ext}"
                        counter += 1
                
                shutil.move(str(file), str(dest_path))
            except Exception as e:
                print(f"Could not move '{file}': {e}")
    
def custom_ignore():
    while True:
        ignore = input("Name the files to ignore (type \"x\" to finish): ")

        if ignore == "x":
            break
        IGNORE_FILES.add(ignore.lower())
        print(f"File '{ignore}' added to ignore list.")

    print(f"Ignored files: {sorted(IGNORE_FILES)}")
    

def main(downloads_dir: str | Path = None):

    global IGNORE_FILES

    print("Welcome to ByteShelver v1.1.0 - your simple Downloads folder organizer.")
    print("------------------------------------------------------")
    print("ByteShelver will help you keep your Downloads folder tidy by sorting files into categorized folders. Fast and easy!")
    print("------------------------------------------------------")
    print("Before we begin, you can choose to ignore certain files from being moved. Just type their names, input \"x\" when you're done.")

    custom_ignore()

    created_info = create_extension_folders(downloads_dir=downloads_dir)

    files = file_check()
    categorized = get_extension(files)
    move_files(categorized, downloads_dir=downloads_dir)

    print("Downloads directory organized successfully.")

if __name__ == "__main__":
    main(DOWNLOADS_DIR)

