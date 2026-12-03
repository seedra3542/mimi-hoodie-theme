"""Draws every accent color on the editor background. Run: python swatches.py"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from build import contrast
from palette import ACCENTS, UI

ROW = 46
image = Image.new("RGB", (760, ROW * len(ACCENTS) + 24), UI["bg"])
draw = ImageDraw.Draw(image)
font = ImageFont.truetype("consola.ttf", 20)

for index, (name, color) in enumerate(ACCENTS.items()):
    y = 12 + index * ROW
    draw.rounded_rectangle((16, y + 4, 86, y + 38), radius=8, fill=color)
    draw.text((104, y + 11), name, font=font, fill=color)
    draw.text((260, y + 11), "def fetch(treat):", font=font, fill=color)
    draw.text((500, y + 11), color, font=font, fill=UI["fg_dim"])
    draw.text((610, y + 11), f"{contrast(color, UI['bg']):.1f}:1", font=font, fill=UI["fg_dim"])

target = Path(__file__).parent / "preview"
target.mkdir(exist_ok=True)
image.save(target / "swatches.png")
print(target / "swatches.png")
