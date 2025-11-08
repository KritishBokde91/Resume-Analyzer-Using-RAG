import streamlit as st
import json
from pdf_parser import get_resume_text
from rag_analyzer import extract_structured, get_analysis, GPU_AVAILABLE, GPU_INFO

st.set_page_config(page_title="RAG Resume Parser", layout="wide", page_icon="📄")
st.title("Resume Parser – RAG + Ollama Llama 3.2")

# Display GPU status
if GPU_AVAILABLE:
    st.success(f"🚀 GPU Accelerated: {GPU_INFO}")
else:
    st.warning(f"⚠️  Running on CPU: {GPU_INFO} (GPU not detected)")

st.info(
    """
    **Upload PDF → Parse → RAG → ATS Score + Expert Feedback**  
    All local. No API. Powered by Llama 3.2 + FAISS.
    """
)

uploaded_file = st.file_uploader("Upload **PDF** resume", type=["pdf"])

if uploaded_file:
    with st.spinner("1/3 Extracting text…"):
        resume_text = get_resume_text(uploaded_file)

    if not resume_text:
        st.error("Failed to read PDF text.")
    else:
        st.success("Text extracted!")

        with st.spinner("2/3 Parsing into JSON…"):
            structured = extract_structured(resume_text)

        if "error" in structured:
            st.error("JSON extraction failed")
            st.code(structured.get("raw", ""))
        else:
            st.subheader("Parsed JSON")
            st.json(structured, expanded=False)

        with st.spinner("3/3 Running RAG analysis (15-30 s)…"):
            analysis_md = get_analysis(resume_text, structured)

        st.subheader("Expert Analysis")
        st.markdown(analysis_md)

        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                "Download parsed JSON",
                data=json.dumps(structured, indent=2),
                file_name="resume_parsed.json",
                mime="application/json",
            )
        with col2:
            st.download_button(
                "Download analysis (Markdown)",
                data=analysis_md,
                file_name="resume_analysis.md",
                mime="text/markdown",
            )