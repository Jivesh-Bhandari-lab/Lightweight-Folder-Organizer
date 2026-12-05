# 📂 Lightweight Folder Organizer

A simple, zero-dependency Python automation script that scans your `Downloads` folder and automatically sorts files into categorized subfolders (`Images`, `Documents`, `Installers`, etc.) based on their file extensions using built-in libraries.

## ✨ Features
* **Zero External Dependencies:** Uses only Python's built-in `pathlib` and `shutil` modules.
* **Cross-Platform:** Works seamlessly on Windows, macOS, and Linux.
* **Case-Insensitive Matching:** Handles both `.jpg` and `.JPG` without errors.
* **Safe Folder Creation:** Automatically creates destination folders if they don't already exist.

## 🛠️ Prerequisites
* Python 3.6 or higher

## 🚀 How to Use

1. **Clone the repository** (or download `organizer1.py`):
   ```bash
   git clone https://github.com/Jivesh-Bhandari-lab/Lightweight-Folder-Organizer
   cd Lightweight-Folder-Organizer
   ```

2. **Run the script:**
   * **Windows:**
     ```bash
     python organizer1.py
     ```
   * **macOS / Linux:**
     ```bash
     python3 organizer1.py
     ```

## ⚙️ Customization
You can easily add or modify file categories by editing the `file_types` dictionary in `organizer1.py`:


## ⏱️ Automate It (Optional)
* **Windows:** Schedule the script to run daily using **Task Scheduler**.
* **macOS / Linux:** Add a cron job via `crontab -e`:
  ```bash
  0 20 * * * /usr/bin/python3 /path/to/organizer1.py
  ```

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
