from pathlib import Path
import shutil

f=input("Enter the name of folder to organize:-")
folder=str(f)

target_folder=Path.home()/folder

file_types={
    "Images": [".jpg",".png",".webp",".jpeg",".gif"],
    "Documents": [".pdf",".csv",".docx",".xlsv",".txt",".pptx",".html","odt"],
    "Installers": [".exe",".msi",".dmg",".zip"],
    "Media":[".mp4","mp3"]
}

for file in target_folder.iterdir():
    if file.is_file():
        for folder_name,extension in file_types.items():
            if file.suffix.lower() in extension:
                dest_folder=target_folder/folder_name
                dest_folder.mkdir(exist_ok=True)
                shutil.move(str(file),str(dest_folder))
                print(f"Moved {file.name} -> {folder_name}")
