import re

def verify_document(text):

    score = 0
    results = []

    aadhaar_pattern = r"\b\d{4}\s\d{4}\s\d{4}\b"
    pan_pattern = r"\b[A-Z]{5}[0-9]{4}[A-Z]\b"

    if re.search(aadhaar_pattern, text):
        score += 50
        results.append("Valid Aadhaar Number Found")

    if re.search(pan_pattern, text):
        score += 50
        results.append("Valid PAN Number Found")

    if score == 0:
        results.append("No valid Aadhaar or PAN detected")

    return score, results