# DocuTrust

DocuTrust is a simple document verification project developed using Python and Streamlit.

The project allows users to upload document images, extract text using OCR (Optical Character Recognition), and check whether Aadhaar or PAN card patterns are present in the document.

## Features

- Upload document images
- Extract text using Tesseract OCR
- Detect Aadhaar numbers
- Detect PAN card numbers
- Generate a basic trust score
- Simple and user-friendly interface

## Technologies Used

- Python
- Streamlit
- Tesseract OCR
- Pillow
- Regex

## Project Structure

```text
DocuTrust/
│
├── app.py
├── requirements.txt
│
├── ocr/
│   ├── __init__.py
│   └── text_extractor.py
│
└── verification/
    ├── __init__.py
    └── verifier.py
```

## How to Run

1. Install required libraries

```bash
pip install -r requirements.txt
```

2. Run the application

```bash
python -m streamlit run app.py
```

## Future Improvements

- PDF document support
- QR code verification
- Signature verification
- Fake document detection using AI

## Author

Magadala Sahith Bharadwaj

B.Tech CSE

Malla Reddy College of Engineering and Technology
