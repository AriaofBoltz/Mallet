import os
from PIL import Image

input_folder = "screenshots"
output_folder = "output"
extensions = [".jpg", ".jpeg", ".png"]
quality = 95  


os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    base, ext = os.path.splitext(filename)
    if ext.lower() in extensions:
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, base + ".webp")

        try:
            img = Image.open(input_path).convert("RGB")
            img.save(output_path, "WEBP", quality=quality)
            print(f"[✓] Converted: {filename} → {output_path}")
        except Exception as e:
            print(f"[!] Failed: {filename} — {e}")
