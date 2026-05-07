"""
OCR utility using Tesseract.
Reads an uploaded image and returns raw extracted text.
The raw text is then sent to the LLM for structured extraction.

Requires:
    pip install pytesseract Pillow
    + Tesseract binary:
        Windows : https://github.com/UB-Mannheim/tesseract/wiki
        Mac     : brew install tesseract
        Ubuntu  : sudo apt install tesseract-ocr
"""

import os
import pytesseract
from PIL import Image
import tempfile

# On Windows, set this path if Tesseract is not on PATH
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_image(image_file) -> dict:
    """
    Extract raw text from an uploaded image file.

    Args:
        image_file: file-like object (from st.file_uploader)
                    OR a file path string

    Returns:
        {
            "success": True,
            "raw_text": "ZOMATO ORDER\\nTotal: Rs. 450\\nDate: 12-01-2025",
            "word_count": 12,
            "error": None
        }
    """
    try:
        # Open image — handles both file objects and paths
        if isinstance(image_file, str):
            img = Image.open(image_file)
        else:
            img = Image.open(image_file)

        # Pre-process: convert to grayscale for better OCR accuracy
        img = img.convert("L")

        # Run Tesseract
        raw_text = pytesseract.image_to_string(img, config="--psm 6")
        raw_text = raw_text.strip()

        if not raw_text:
            return {
                "success":    False,
                "raw_text":   "",
                "word_count": 0,
                "error":      "No text detected in image. Try a clearer photo."
            }

        return {
            "success":    True,
            "raw_text":   raw_text,
            "word_count": len(raw_text.split()),
            "error":      None
        }

    except pytesseract.TesseractNotFoundError:
        return {
            "success":  False,
            "raw_text": "",
            "word_count": 0,
            "error":    (
                "Tesseract is not installed or not found on PATH. "
                "Install it from: https://github.com/UB-Mannheim/tesseract/wiki (Windows) "
                "or run: brew install tesseract (Mac) / sudo apt install tesseract-ocr (Linux)"
            )
        }

    except Exception as e:
        return {
            "success":    False,
            "raw_text":   "",
            "word_count": 0,
            "error":      f"OCR failed: {str(e)}"
        }


def save_upload_temporarily(uploaded_file) -> str:
    """
    Save a Streamlit UploadedFile to a temp path and return the path.
    Caller is responsible for deleting the file after use.
    """
    suffix = os.path.splitext(uploaded_file.name)[-1] or ".png"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix, dir="uploads") as tmp:
        tmp.write(uploaded_file.getbuffer())
        return tmp.name


def cleanup_temp_file(path: str):
    """Delete a temporary file after OCR is done."""
    try:
        if path and os.path.exists(path):
            os.remove(path)
    except Exception:
        pass  # Non-critical — temp files are cleaned on restart anyway
