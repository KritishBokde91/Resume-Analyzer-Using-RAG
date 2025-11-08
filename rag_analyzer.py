import os
import json
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate

# Build or load FAISS index
def create_or_load_vectorstore():
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    index_path = "faiss_index"

    if not os.path.exists(index_path):
        loader = DirectoryLoader("kb", glob="**/*.txt", loader_cls=TextLoader)
        docs = loader.load()

        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
        chunks = splitter.split_documents(docs)

        vectorstore = FAISS.from_documents(chunks, embeddings)
        vectorstore.save_local(index_path)
        print("FAISS index created from kb/")
    else:
        vectorstore = FAISS.load_local(
            index_path,
            embeddings,
            allow_dangerous_deserialization=True
        )
    return vectorstore

vectorstore = create_or_load_vectorstore()

# Structured JSON extraction
def extract_structured(resume_text: str) -> dict:
    llm = OllamaLLM(model="llama3.2", temperature=0)

    extraction_template = """You are an expert resume parser. Return **only** valid JSON with this exact schema.
If a field is missing, use null / empty string / empty list.

{{
  "name": "",
  "contact": {{
    "email": "",
    "phone": "",
    "location": "",
    "linkedin": "",
    "github": ""
  }},
  "summary": "",
  "experience": [
    {{
      "job_title": "",
      "company": "",
      "dates": "",
      "responsibilities": []
    }}
  ],
  "education": [
    {{
      "degree": "",
      "institution": "",
      "dates": "",
      "gpa": ""
    }}
  ],
  "skills": [],
  "certifications": [],
  "projects": [
    {{
      "name": "",
      "description": "",
      "technologies": []
    }}
  ]
}}

Resume text:
{resume_text}

**OUTPUT ONLY VALID JSON. NO EXTRA TEXT. NO MARKDOWN. NO EXPLANATION.**"""

    prompt = PromptTemplate.from_template(extraction_template)
    chain = prompt | llm

    raw = chain.invoke({"resume_text": resume_text})

    try:
        return json.loads(raw)
    except Exception as e:
        return {"error": "JSON parsing failed", "raw": raw, "exception": str(e)}

# RAG-based analysis
def get_analysis(resume_text: str, structured: dict) -> str:
    retriever = vectorstore.as_retriever(search_kwargs={"k": 8})
    query = "ATS best practices, common resume mistakes, improvement tips, scoring criteria, strong resume structure"
    docs = retriever.invoke(query)
    context = "\n\n".join(doc.page_content for doc in docs)

    llm = OllamaLLM(model="llama3.2", temperature=0.3)
    structured_str = json.dumps(structured, indent=2)

    analysis_template = """You are a senior career coach and ATS expert.

### Knowledge Base
{context}

### Raw Resume Text
{resume_text}

### Structured JSON
{structured_str}

Return **exactly** the following Markdown sections (no extra headings):

## ATS Score (0-100)
Score + 2-3 sentence explanation.

## Strengths
- Bullet points

## Errors & Weaknesses
- Bullet points

## Suggested Improvements
- Bullet points

## Missing Elements
- Bullet points

## Final Recommendation
2-3 paragraph overall advice.

Be specific, constructive, and honest."""

    prompt = PromptTemplate.from_template(analysis_template)
    filled = prompt.format(
        context=context,
        resume_text=resume_text[:8000],
        structured_str=structured_str,
    )
    return llm.invoke(filled)