import tempfile
import os
from langchain_community.document_loaders import PyPDFLoader

def get_resume_text(uploaded_file):
    if uploaded_file is None:
        return None

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    try:
        loader = PyPDFLoader(tmp_path)
        pages = loader.load()
        full_text = "\n\n".join(page.page_content for page in pages)
        return full_text
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)