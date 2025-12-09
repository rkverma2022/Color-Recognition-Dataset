from bs4 import BeautifulSoup
import re
import os
import csv
from PIL import Image

# === Step 1: Define folder paths ===
html_folder = "colors_from_html"
output_folder = "color_dataset"
csv_path = "color_labels.csv"

# === Step 2: Create output folder ===
os.makedirs(output_folder, exist_ok=True)

# === Step 3: Prepare CSV file ===
with open(csv_path, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["filename", "color_code", "rgb", "hex", "source_html"])

    # Loop through every HTML file
    for filename in os.listdir(html_folder):
        if not filename.endswith(".html"):
            continue

        html_path = os.path.join(html_folder, filename)

        # === Step 4: Read HTML ===
        with open(html_path, "r", encoding="utf-8") as f:
            html = f.read()

        soup = BeautifulSoup(html, "html.parser")
        color_cards = soup.select("div.ColorStyle_colorBox__ibNJr")

        # === Step 5: Process each color card ===
        for card in color_cards:
            style = card.get("style", "")
            rgb_match = re.search(r"rgb\((\d+),\s*(\d+),\s*(\d+)\)", style)
            if not rgb_match:
                continue

            r, g, b = map(int, rgb_match.groups())
            hex_code = '#%02x%02x%02x' % (r, g, b)

            parent = card.parent
            spans = parent.find_all("span")
            code = spans[-1].text.strip() if spans else "unknown"

            # Create 200x150 color image
            img = Image.new("RGB", (200, 150), (r, g, b))
            img.save(f"{output_folder}/{code}.png")

            # Write info to CSV
            writer.writerow([f"{code}.png", code, f"{r},{g},{b}", hex_code, filename])

print("✅ All HTML files processed successfully!")
print(f"📁 Dataset folder: {output_folder}")
print(f"🧾 Labels file: {csv_path}")
