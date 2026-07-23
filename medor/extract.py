"""
MEDOR - Report Extraction Module
--------------------------------
Handles:
1. Digital PDF text extraction
2. Image OCR text extraction
3. File type detection
"""

import os
import fitz
import pytesseract
import os
if os.name == "nt":
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
from PIL import Image


SUPPORTED_EXTENSIONS = [
    ".pdf",
    ".png",
    ".jpg",
    ".jpeg"
]


def get_file_extension(file_path):
    """
    Return the file extension in lowercase.
    """
    return os.path.splitext(file_path)[1].lower()


def is_supported_file(file_path):
    """
    Check whether the uploaded file type is supported.
    """
    return get_file_extension(file_path) in SUPPORTED_EXTENSIONS


def detect_report_type(file_path):
    """
    Returns:
        pdf
        image
        unsupported
    """

    extension = get_file_extension(file_path)

    if extension == ".pdf":
        return "pdf"

    if extension in [".png", ".jpg", ".jpeg"]:
        return "image"

    return "unsupported"


def extract_text_from_pdf(file_path):
    """
    Extract text from a digital PDF.
    """

    document = fitz.open(file_path)

    extracted_text = ""

    for page in document:
        extracted_text += page.get_text()

    document.close()

    return extracted_text.strip()


def extract_text_from_image(file_path):
    """
    Extract text from an image using OCR.
    """

    image = Image.open(file_path)

    extracted_text = pytesseract.image_to_string(image)

    return extracted_text.strip()


def extract_text(file_path):
    """
    Unified text extraction function.

    Automatically selects the correct extraction
    method based on the uploaded file type.
    """

    if not is_supported_file(file_path):
        raise ValueError("Unsupported file format.")

    report_type = detect_report_type(file_path)

    if report_type == "pdf":
        return extract_text_from_pdf(file_path)

    if report_type == "image":
        return extract_text_from_image(file_path)

    raise ValueError("Unable to determine report type.")
