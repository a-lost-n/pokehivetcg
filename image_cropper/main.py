import fitz
import os
from pathlib import Path

# origin = 'uncropped_report'
# destiny = 'report'

# origin = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uncropped_report')
destiny = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'report')


dpi = 300
margin_pt =  72 / dpi

pdf_path = Path("/mnt/c/Users/Andres/Downloads/dashboard.pdf")

with fitz.open(pdf_path) as pdf:
    for page_number, page in enumerate(pdf, start=1):

        rect = page.rect

        # Define cropped area
        crop = fitz.Rect(
            rect.x0 + 76 * margin_pt,
            rect.y0 + 75 * margin_pt,
            rect.x1 - 76 * margin_pt,
            rect.y1 - 78 * margin_pt
        )

        page.set_cropbox(crop)

        pix = page.get_pixmap(dpi=dpi, alpha=False)

        image_path = f"{destiny}/page_{page_number:02}.png"
        pix.save(image_path)

        print(f"Saved: {image_path}")
