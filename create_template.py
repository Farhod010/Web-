import os
import shutil

# Create template directory
os.makedirs(r'd:\WEB1\full\templates\full', exist_ok=True)

# Copy from the existing template in d:\web project
src = r'd:\web\main\templates\main\index.html'
dst = r'd:\WEB1\full\templates\full\index.html'

if os.path.exists(src):
    shutil.copy2(src, dst)
    print(f"Copied: {src} -> {dst}")
else:
    print(f"Source not found: {src}")
    print("Please check the source path.")
