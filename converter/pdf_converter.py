import pdfplumber
from .base import BaseConverter
from utils.text_utils import normalize_text
import pytesseract
from PIL import Image
import io

class PdfConverter(BaseConverter):
    def convert(self, file_path: str) -> list[dict]:
        records = []
        
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                page_num = i + 1
                
                # Extract text from page
                raw_text = page.extract_text() or ""
                clean_page_text = normalize_text(raw_text)
                if clean_page_text:
                    records.append({
                        "id": f"{file_path}#page{page_num}",
                        "text": clean_page_text,
                        "metadata": {
                            "source": file_path,
                            "type": "text"
                        }
                    })
                
                # Extract text from images via OCR
                try:
                    page_image = page.to_image(resolution=300)
                except Exception:
                    page_image = None

                for img_idx, img in enumerate(page.images or []):
                    try:
                        if page_image is None:
                            if "stream" in img and getattr(img["stream"], "get_data", None):
                                img_bytes = img["stream"].get_data()
                                pil_img = Image.open(io.BytesIO(img_bytes)).convert("RGB")
                            else:
                                continue
                        else:
                            x0 = img.get("x0", img.get("left", None))
                            top = img.get("top", img.get("y0", None))
                            x1 = img.get("x1", img.get("right", None))
                            bottom = img.get("bottom", img.get("y1", None))

                            if None in (x0, top, x1, bottom):
                                bbox = img.get("bbox")
                                if bbox and len(bbox) == 4:
                                    x0, top, x1, bottom = bbox
                                else:
                                    continue

                            pil_img = page_image.crop((x0, top, x1, bottom)).original

                        ocr_text = pytesseract.image_to_string(pil_img)
                        clean_ocr_text = normalize_text(ocr_text)
                        if clean_ocr_text:
                            records.append({
                                "id": f"{file_path}#page{page_num}#image{img_idx}",
                                "text": clean_ocr_text,
                                "metadata": {
                                    "source": file_path,
                                    "type": "image_text"
                                }
                            })
                    except Exception:
                        continue
        
        return records