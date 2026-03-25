import os

photos_dir = "Photos"

image_extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

count = 0
for file in os.listdir(photos_dir):
    if os.path.splitext(file)[1].lower() in image_extensions:
        count += 1

print(f"Total images: {count}")