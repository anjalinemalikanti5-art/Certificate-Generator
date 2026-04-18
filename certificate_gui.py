import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import os

# Load certificate template
template = Image.open("certificate_template.png").convert("RGBA")

width, height = template.size

# Read Excel file
data = pd.read_excel("studentdb.xlsx")

# Create certificates folder
if not os.path.exists("certificates"):
    os.makedirs("certificates")

for index, row in data.iterrows():

    name = str(row["Name"].strip().title())

    img = template.copy()

    layer = Image.new("RGBA", img.size, (255,255,255,0))
    draw = ImageDraw.Draw(layer)

    # Start with big font
    font_size = 70
    font = ImageFont.truetype("GreatVibes-Regular.ttf", font_size)

    # Maximum width allowed for name
    max_width = width * 0.6

    # Reduce font size if name too long
    while True:
        bbox = draw.textbbox((0,0), name, font=font)
        text_width = bbox[2] - bbox[0]

        if text_width <= max_width:
            break

        font_size -= 2
        font = ImageFont.truetype("GreatVibes-Regular.ttf", font_size)

    text_height = bbox[3] - bbox[1]

    # Center horizontally
    x = (width - text_width) / 2

    # Align with certificate line
    line_y = 700
    y = line_y - text_height / 2

    # Ink shadow
    draw.text((x+2, y+2), name, fill=(140,140,140), font=font)

    # Main text
    draw.text((x, y), name, fill=(40,40,40), font=font)

    img = Image.alpha_composite(img, layer)

    img.convert("RGB").save(f"certificates/{name}.png")

print("Certificates generated successfully!")