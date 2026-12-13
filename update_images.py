from pathlib import Path
import re

root = Path(".")
image_folder = root / "assets" / "images"

extensions = {".html", ".css", ".js"}

# Find original images that have matching WebP copies
replacements = {}

for image in image_folder.iterdir():
    if image.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
        continue

        webp = image.with_suffix(".webp")

        if webp.exists():
            replacements[image.name] = webp.name

# Update website files
for file in root.rglob("*"):
    if not file.is_file() or file.suffix.lower() not in extensions:
        continue

    if "images_backup" in file.parts or "node_modules" in file.parts:
        continue

    content = file.read_text(encoding="utf-8")
    updated = content

    for old, new in replacements.items():
        updated = re.sub(re.escape(old), new, updated)

    if updated != content:
       file.write_text(updated, encoding="utf-8")
       print("Updated:", file)

print("Finished checking image references.")
print("Matching WebP images:", len(replacements))
