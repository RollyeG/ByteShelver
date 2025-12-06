# ByteShelver

ByteShelver is a simple and lightweight file organizer designed to keep your **Downloads** folder clean and structured.  
It automatically sorts files into categorized folders based on their extension, creating the folders if they do not already exist.

## 📂 Features

- Automatically scans the user's **Downloads** directory.
- Sorts files into the following folders:
  - **Documents**
  - **Images**
  - **Audio**
  - **Videos**
  - **Compressed**
  - **Installers**
  - **Others**
- Creates any missing folders before organizing.
- Allows the user to input filenames to be ignored during the sorting process.
- Runs entirely offline and requires no external configuration.

## 🛠 How It Works

1. The program lists all files in the Downloads directory.
2. It checks their extensions and assigns each file to the appropriate category.
3. Missing category folders are created automatically.
4. The program moves each file into its corresponding folder.
5. Files that the user specifies in the ignore list are skipped.

## ▶️ Usage

Run the script or executable:

```bash
ByteShelver.exe     # Windows