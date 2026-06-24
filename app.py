import streamlit as st
from ocr.text_extractor import extract_text
from verification.verifier import verify_document

st.title("📄 DocuTrust")

uploaded_file = st.file_uploader(
    "Upload a document",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    st.success("File uploaded successfully!")

    st.image(
        uploaded_file,
        caption="Uploaded Document",
        use_container_width=True
    )

    # OCR
    text = extract_text(uploaded_file)

    st.subheader("Extracted Text")

    st.text_area(
        "OCR Result",
        text,
        height=250
    )

    # Verification
    score, results = verify_document(text)

    st.subheader("Verification Results")

    for item in results:
        st.write("✅", item)

    st.metric(
        "Trust Score",
        f"{score}%"
    )