#!/usr/bin/env python3
"""
File Organizer - Sort files by extension into folders.
Usage: python file_organizer.py
"""
import os
import shutil
from pathlib import Path

def organize_files(directory="."):
    extensions = {
        'images': ['.jpg', '.jpeg', '.png', '.gif', '.svg'],
        'docs': ['.pdf', '.docx', '.txt', '.md'],
        'code': ['.py', '.js', '.html', '.css', '.json'],
        'videos': ['.mp4', '.avi', '.mkv'],
        'archives': ['.zip', '.rar', '.tar.gz']
    }
    
    for filename in os.listdir(directory):
        if os.path.isfile(filename):
            file_ext = Path(filename).suffix.lower()
            dest_folder = None
            
            for folder, exts in extensions.items():
                if file_ext in exts:
                    dest_folder = folder
                    break
            
            if dest_folder:
                os.makedirs(dest_folder, exist_ok=True)
                shutil.move(filename, f"{dest_folder}/{filename}")
                print(f"📁 Moved {filename} → {dest_folder}/")

if __name__ == "__main__":
    organize_files()
    print("✅ Organization complete!")

