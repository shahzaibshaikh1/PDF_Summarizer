import streamlit as st
from utils import summarizer

def main():
    st.set_page_config(page_title="PDF Summarizer", layout="centered")

    st.title("📄 PDF Summarizer App")
    st.write("Upload a PDF file to get a concise summary of its content.")
    st.divider()

    pdf = st.file_uploader("Upload a PDF file", type="pdf")
    submit = st.button("Summarize")

    if submit and pdf is not None:
        with st.spinner("Summarizing... Please wait."):
            response = summarizer(pdf)

        st.subheader("Summary of File:")
        st.write(response)

if __name__ == "__main__":
    main()
