from PIL import Image
from pathlib import Path

folder = Path("assets/images")

for file in folder.iterdir():
    if file.suffix.lower() not in (".jpg", ".jpeg", ".png"):
        continue

    try:
        with Image.open(file) as img:
            output = file.with_suffix(".webp")
            img.save(output, "WEBP", quality=82, method=6)
            print("Created:", output.name)

    except Exception as e:
        print("Skipped:", file.name, e)