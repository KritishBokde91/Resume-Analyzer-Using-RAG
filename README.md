# Resume Analyzer - RAG-Powered ATS Resume Analysis System

---

## Project Information

| **Field** | **Details** |
|-----------|-------------|
| **Name** | Kritish Bokde |
| **Roll No** | 45 |
| **Enrollment No** | 23070408 |
| **Subject** | FML Mini Project |
| **Project Title** | Resume Analyzer |
| **Course Code** | 23ADS1506 |

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Introduction](#introduction)
3. [Project Overview](#project-overview)
4. [Features](#features)
5. [Technology Stack](#technology-stack)
6. [System Architecture](#system-architecture)
7. [Installation & Setup](#installation--setup)
8. [Configuration](#configuration)
9. [Usage Guide](#usage-guide)
10. [Screenshots](#screenshots)
11. [Project Structure](#project-structure)
12. [Module Documentation](#module-documentation)
13. [Knowledge Base](#knowledge-base)
14. [How It Works](#how-it-works)
15. [GPU Acceleration](#gpu-acceleration)
16. [Results & Output](#results--output)
17. [Troubleshooting](#troubleshooting)
18. [Future Enhancements](#future-enhancements)
19. [Conclusion](#conclusion)
20. [References](#references)

---

## Executive Summary

This project presents a **Resume Analyzer** system that leverages **Retrieval-Augmented Generation (RAG)** technology combined with **Large Language Models (LLMs)** to provide intelligent resume parsing, structured data extraction, and comprehensive ATS (Applicant Tracking System) compatibility analysis. The system operates entirely locally, ensuring data privacy while delivering expert-level feedback on resume quality, strengths, weaknesses, and improvement suggestions.

**Key Highlights:**
- Fully local, privacy-preserving solution
- GPU-accelerated processing for faster analysis
- RAG-powered expert knowledge retrieval
- Comprehensive ATS scoring (0-100)
- Structured JSON extraction from unstructured resumes
- Actionable improvement recommendations

---

## Introduction

### Problem Statement

In today's competitive job market, resumes serve as the primary gateway to career opportunities. However, many applicants struggle with:
- Understanding ATS compatibility requirements
- Identifying resume weaknesses and errors
- Receiving expert-level feedback on resume quality
- Ensuring proper formatting and structure
- Optimizing content for applicant tracking systems

### Solution Approach

This project addresses these challenges by developing an intelligent resume analysis system that:
1. **Extracts** text content from PDF resumes
2. **Parses** unstructured data into structured JSON format
3. **Analyzes** resumes using RAG-enhanced expert knowledge
4. **Scores** resumes based on ATS compatibility
5. **Provides** actionable feedback and improvement suggestions

### Objectives

- Develop a robust PDF parsing system for resume extraction
- Implement structured data extraction using LLMs
- Build a RAG system with curated expert knowledge base
- Provide comprehensive ATS scoring and analysis
- Create an intuitive web interface for user interaction
- Ensure GPU acceleration for optimal performance

---

## Project Overview

### What is Resume Analyzer?

The **Resume Analyzer** is a sophisticated resume parsing and analysis system that combines:
- **PDF Text Extraction**: Robust extraction of text content from PDF resumes
- **Structured Data Parsing**: Automatic extraction of resume components into JSON format
- **RAG-Powered Analysis**: Retrieval-Augmented Generation system for context-aware analysis
- **ATS Scoring**: Comprehensive compatibility scoring (0-100)
- **Expert Feedback**: Detailed analysis with actionable recommendations

### Key Technologies

- **Streamlit**: Web application framework
- **LangChain**: LLM application framework
- **Ollama**: Local LLM runtime with GPU support
- **FAISS**: Vector similarity search
- **PyPDF**: PDF parsing library

---

## Features

### Core Functionality

#### 1. PDF Text Extraction
- Robust extraction of text content from PDF resumes
- Support for multi-page documents
- Error handling for corrupted or encrypted PDFs
- Automatic cleanup of temporary files

#### 2. Structured Data Parsing
Automatic extraction of resume components:
- **Personal Information**: Name, contact details, location
- **Professional Summary**: Career overview and objectives
- **Work Experience**: Job titles, companies, dates, responsibilities
- **Education**: Degrees, institutions, dates, GPA
- **Skills**: Technical and soft skills
- **Certifications**: Professional certifications
- **Projects**: Project names, descriptions, technologies

#### 3. RAG-Powered Analysis
- Retrieval of relevant expert knowledge from curated knowledge base
- Context-aware analysis and recommendations
- ATS compatibility scoring (0-100)
- Identification of strengths and weaknesses
- Suggested improvements and missing elements
- Final recommendations

#### 4. Expert Feedback
Comprehensive analysis including:
- **ATS Score**: Numerical score (0-100) with detailed explanation
- **Strengths**: Bulleted list of resume strengths
- **Errors & Weaknesses**: Identification of issues and problems
- **Suggested Improvements**: Actionable improvement suggestions
- **Missing Elements**: Checklist of missing components
- **Final Recommendation**: Overall advice and next steps

### Technical Features

- **Fully Local**: No external APIs required
- **Privacy-Preserving**: All processing happens locally
- **GPU Accelerated**: Automatic GPU detection and utilization
- **Vector Search**: FAISS-based semantic search
- **Interactive UI**: Streamlit-based web interface
- **Export Capabilities**: Download parsed JSON and analysis reports

---

## Technology Stack

### Core Libraries

| **Library** | **Version** | **Purpose** |
|-------------|-------------|-------------|
| Streamlit | 1.38.0 | Web application framework |
| LangChain | 0.3.3 | LLM application framework |
| LangChain Ollama | 0.2.0 | Ollama integration |
| LangChain Community | 0.3.2 | Community integrations |
| PyPDF | 4.3.1 | PDF parsing |
| FAISS-CPU | 1.8.0 | Vector similarity search |

### AI Models

- **Llama 3.2**: Large Language Model for text extraction and analysis (via Ollama)
- **Nomic Embed Text**: Embedding model for vector representations (via Ollama)

### Infrastructure

- **Python**: 3.10 or higher
- **Ollama**: Local LLM runtime with GPU support
- **FAISS**: Vector database for semantic search
- **CUDA**: GPU acceleration (optional but recommended)

---

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface (Streamlit)                │
│                  Resume Upload & Results Display             │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────┐
│                      PDF Parser Module                       │
│                   (pdf_parser.py)                            │
│              Text Extraction from PDF Files                  │
└────────────────────────────┬────────────────────────────────┘
                             │
                             ▼
                    ┌────────┴────────┐
                    │                 │
                    ▼                 ▼
┌──────────────────────────┐  ┌──────────────────────────────┐
│  Structured Extraction   │  │    RAG Analysis Module       │
│   (LLM: Llama 3.2)       │  │    (rag_analyzer.py)         │
│  JSON Schema Parsing     │  └────────────┬─────────────────┘
└──────────────────────────┘               │
                                           ▼
                              ┌──────────────────────────────┐
                              │    FAISS Vector Store        │
                              │   (Knowledge Base Index)     │
                              │  - ATS Tips                  │
                              │  - Best Practices            │
                              │  - Common Mistakes           │
                              └────────────┬─────────────────┘
                                           │
                                           ▼
                              ┌──────────────────────────────┐
                              │   Context Retrieval          │
                              │   (Semantic Search)          │
                              └────────────┬─────────────────┘
                                           │
                                           ▼
                              ┌──────────────────────────────┐
                              │   Analysis Generation        │
                              │   (LLM: Llama 3.2)           │
                              │   - ATS Score                │
                              │   - Strengths                │
                              │   - Weaknesses               │
                              │   - Improvements             │
                              └──────────────────────────────┘
```

### Data Flow

1. **Input**: User uploads PDF resume through Streamlit interface
2. **Text Extraction**: PDF is parsed to extract raw text content
3. **Structured Parsing**: LLM extracts structured information into JSON format
4. **Knowledge Retrieval**: RAG system retrieves relevant knowledge from vector store
5. **Analysis Generation**: LLM generates comprehensive analysis using retrieved context
6. **Output**: Display structured JSON and analysis report; enable downloads

### Component Interaction

- **PDF Parser** → Extracts text from uploaded PDF files
- **Structured Extractor** → Uses LLM to parse text into JSON schema
- **Vector Store** → Stores embedded knowledge base for semantic search
- **RAG Analyzer** → Retrieves context and generates analysis
- **Streamlit UI** → Provides user interface and displays results

---

## Installation & Setup

### Prerequisites

#### System Requirements

- **Python**: 3.10 or higher
- **Operating System**: Linux, macOS, or Windows
- **RAM**: Minimum 8GB (16GB recommended)
- **Storage**: At least 5GB free space
- **GPU**: NVIDIA GPU with CUDA support (optional but recommended)

#### Software Dependencies

1. **Ollama**: Must be installed and running locally
   - Download from: https://ollama.ai
   - Install Ollama on your system
   - Pull required models:
     ```bash
     ollama pull llama3.2
     ollama pull nomic-embed-text
     ```

2. **NVIDIA CUDA** (for GPU acceleration):
   - Install CUDA Toolkit: https://developer.nvidia.com/cuda-downloads
   - Verify installation: `nvidia-smi`
   - Ollama will automatically use GPU if available

### Installation Steps

#### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd resume_parser_rag
```

#### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 4: Verify Ollama Installation

```bash
ollama --version
ollama list  # Should show llama3.2 and nomic-embed-text
```

#### Step 5: Verify GPU (Optional)

```bash
nvidia-smi  # Should show GPU information
ollama ps   # Check Ollama status
```

#### Step 6: Initialize Knowledge Base

The knowledge base is automatically initialized on first run. Ensure the `kb/` directory contains:
- `ats_tips.txt`
- `best_practices.txt`
- `common_mistakes.txt`

---

## Configuration

### Model Configuration

The system uses the following models by default (configured in `rag_analyzer.py`):

- **LLM Model**: `llama3.2` (for text extraction and analysis)
- **Embedding Model**: `nomic-embed-text` (for vector embeddings)
- **Temperature**: 
  - 0.0 for structured extraction (deterministic)
  - 0.3 for analysis generation (balanced creativity)

### GPU Configuration

The system automatically detects and configures GPU usage:

- **Environment Variables**:
  - `OLLAMA_NUM_GPU=1`: Enable GPU usage
  - `OLLAMA_GPU_LAYERS=35`: Number of layers to run on GPU (adjust based on GPU memory)

- **GPU Detection**: Automatic detection of NVIDIA GPUs
- **Fallback**: Automatically falls back to CPU if GPU is not available

### Vector Store Configuration

- **Index Path**: `faiss_index/` (created automatically)
- **Chunk Size**: 500 characters
- **Chunk Overlap**: 100 characters
- **Retrieval**: Top 8 most relevant chunks (k=8)

### Customization

To modify model parameters, edit `rag_analyzer.py`:

```python
# Change LLM model
llm = OllamaLLM(model="your-model", temperature=0.3)

# Change embedding model
embeddings = OllamaEmbeddings(model="your-embedding-model")

# Adjust retrieval parameters
retriever = vectorstore.as_retriever(search_kwargs={"k": 10})
```

---

## Usage Guide

### Starting the Application

#### Step 1: Activate Virtual Environment

```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

#### Step 2: Ensure Ollama is Running

```bash
ollama serve
```

#### Step 3: Launch Streamlit App

```bash
streamlit run app.py
```

#### Step 4: Access the Application

- Open your web browser
- Navigate to `http://localhost:8501`

### Using the Application

#### Step 1: Upload Resume

1. Click "Browse files" or drag and drop a PDF resume
2. Supported format: PDF only
3. Wait for text extraction to complete

#### Step 2: Review Parsed JSON

1. View the structured resume data in JSON format
2. Verify that all information is correctly extracted
3. Check for any missing or incorrect data

#### Step 3: Review Analysis

1. Wait for RAG analysis to complete (15-30 seconds)
2. Review the comprehensive analysis including:
   - **ATS Score**: Numerical score (0-100) with explanation
   - **Strengths**: Bulleted list of resume strengths
   - **Errors & Weaknesses**: Identification of issues
   - **Suggested Improvements**: Actionable suggestions
   - **Missing Elements**: Checklist of missing components
   - **Final Recommendation**: Overall advice

#### Step 4: Download Results

1. **Download Parsed JSON**: Click "Download parsed JSON" button
2. **Download Analysis**: Click "Download analysis (Markdown)" button

### Processing Time

- **Text Extraction**: 1-3 seconds
- **JSON Parsing**: 5-10 seconds
- **RAG Analysis**: 15-30 seconds (CPU) / 5-15 seconds (GPU)
- **Total**: Approximately 20-45 seconds per resume (CPU) / 10-25 seconds (GPU)

---

## Screenshots

### Screenshot 1: Application Interface

![Screenshot 1](screenshots/SS1.png)

**Description**: Application interface showing the main features including PDF upload, GPU status indicator, text extraction, structured JSON parsing, and RAG analysis results.

---

### Screenshot 2: Analysis Results and Output

![Screenshot 2](screenshots/SS2.png)

**Description**: Detailed view of the resume analysis results including ATS score, strengths, weaknesses, suggested improvements, missing elements, final recommendations, and download options.

---

### Instructions for Adding Screenshots

1. Place the screenshot files in the `screenshots/` directory:
   - `SS1.png` - Application interface screenshot
   - `SS2.png` - Analysis results screenshot
2. Ensure screenshots are clear and properly formatted
3. Screenshots should demonstrate the key functionality of the application

---

## Project Structure

```
resume_parser_rag/
│
├── app.py                  # Streamlit application (main entry point)
├── pdf_parser.py           # PDF text extraction module
├── rag_analyzer.py         # RAG analysis and structured parsing module
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
├── kb/                     # Knowledge base directory
│   ├── ats_tips.txt       # ATS-friendly resume guidelines
│   ├── best_practices.txt # Resume best practices and improvement tips
│   └── common_mistakes.txt # Common resume errors
│
├── faiss_index/           # FAISS vector store (generated)
│   ├── index.faiss        # FAISS index file
│   └── index.pkl          # Index metadata
│
└── screenshots/           # Application screenshots
    ├── SS1.png           # Application interface screenshot
    └── SS2.png           # Analysis results screenshot
```

---

## Module Documentation

### 1. `app.py`

Main Streamlit application that orchestrates the resume parsing and analysis workflow.

#### Functions

- None (script-based execution)

#### Features

- File upload interface
- Progress indicators
- Results display (JSON and Markdown)
- Download functionality
- GPU status display

#### Usage

```bash
streamlit run app.py
```

#### Key Components

- **File Upload**: PDF file upload interface
- **Progress Tracking**: Step-by-step progress indicators
- **Results Display**: JSON and Markdown rendering
- **Export Functionality**: Download buttons for results
- **GPU Status**: Real-time GPU availability display

---

### 2. `pdf_parser.py`

Handles PDF text extraction from uploaded files.

#### Functions

##### `get_resume_text(uploaded_file)`

Extracts text content from a PDF file.

**Parameters**:
- `uploaded_file`: Streamlit UploadedFile object (PDF file)

**Returns**:
- `str`: Extracted text content, or `None` if extraction fails

**Process**:
1. Saves uploaded file to temporary location
2. Uses PyPDFLoader to extract text from all pages
3. Combines pages with double newline separator
4. Cleans up temporary file
5. Returns full text

**Example**:

```python
from pdf_parser import get_resume_text

text = get_resume_text(uploaded_file)
```

**Error Handling**:
- Handles file read errors
- Manages temporary file cleanup
- Returns `None` on extraction failure

---

### 3. `rag_analyzer.py`

Core module for structured extraction and RAG-based analysis.

#### Functions

##### `check_gpu_availability()`

Checks if GPU is available for Ollama.

**Returns**:
- `tuple`: (bool, str) - GPU availability status and GPU information

**Process**:
1. Checks Ollama service status
2. Queries NVIDIA GPU information using `nvidia-smi`
3. Returns GPU availability and model information

##### `create_or_load_vectorstore()`

Creates or loads the FAISS vector store from the knowledge base.

**Returns**:
- `FAISS`: Vector store instance

**Process**:
1. Checks if `faiss_index/` directory exists
2. If not exists:
   - Loads all `.txt` files from `kb/` directory
   - Splits documents into chunks (500 chars, 100 overlap)
   - Creates embeddings using Nomic Embed Text
   - Builds FAISS index
   - Saves index to disk
3. If exists:
   - Loads existing index from disk
4. Returns vector store

##### `extract_structured(resume_text: str) -> dict`

Extracts structured information from resume text using LLM.

**Parameters**:
- `resume_text` (str): Raw resume text content

**Returns**:
- `dict`: Structured JSON with resume components, or error dict if parsing fails

**Schema**:

```json
{
  "name": "",
  "contact": {
    "email": "",
    "phone": "",
    "location": "",
    "linkedin": "",
    "github": ""
  },
  "summary": "",
  "experience": [
    {
      "job_title": "",
      "company": "",
      "dates": "",
      "responsibilities": []
    }
  ],
  "education": [
    {
      "degree": "",
      "institution": "",
      "dates": "",
      "gpa": ""
    }
  ],
  "skills": [],
  "certifications": [],
  "projects": [
    {
      "name": "",
      "description": "",
      "technologies": []
    }
  ]
}
```

**Process**:
1. Creates LLM instance (Llama 3.2, temperature=0)
2. Constructs extraction prompt with schema
3. Invokes LLM to generate JSON
4. Parses JSON response
5. Returns structured data or error information

##### `get_analysis(resume_text: str, structured: dict) -> str`

Generates comprehensive resume analysis using RAG.

**Parameters**:
- `resume_text` (str): Raw resume text (truncated to 8000 chars)
- `structured` (dict): Structured resume data

**Returns**:
- `str`: Markdown-formatted analysis report

**Analysis Sections**:
1. **ATS Score (0-100)**: Numerical score with explanation
2. **Strengths**: Bulleted list of resume strengths
3. **Errors & Weaknesses**: Bulleted list of issues
4. **Suggested Improvements**: Actionable improvement suggestions
5. **Missing Elements**: Checklist of missing components
6. **Final Recommendation**: 2-3 paragraph overall advice

**Process**:
1. Retrieves relevant context from vector store (top 8 chunks)
2. Constructs analysis prompt with:
   - Retrieved knowledge base context
   - Raw resume text
   - Structured JSON data
3. Invokes LLM (Llama 3.2, temperature=0.3) to generate analysis
4. Returns Markdown-formatted analysis

**Example**:

```python
from rag_analyzer import extract_structured, get_analysis

structured = extract_structured(resume_text)
analysis = get_analysis(resume_text, structured)
```

---

## Knowledge Base

The knowledge base (`kb/` directory) contains curated expert knowledge about resume best practices, ATS compatibility, and common mistakes. This knowledge is embedded and indexed for semantic search.

### Knowledge Base Files

#### 1. `ats_tips.txt`

Guidelines for ATS-friendly resumes:
- Standard section headings
- Font and formatting recommendations
- File format requirements
- Keyword optimization strategies
- ATS scoring factors

**Key Points**:
- Use standard section headings exactly: Professional Summary, Work Experience, Education, Skills, Certifications, Projects
- Avoid tables, columns, headers/footers, images, graphics, text boxes
- Use standard fonts: Arial, Calibri, Times New Roman, Garamond (10-12 pt)
- Left-align all text
- Use common bullet symbols: • or -
- Save as .pdf (text-based, not scanned)
- Include exact keywords/phrases from the job description

#### 2. `best_practices.txt`

Resume best practices and improvement tips:
- Action verb usage
- Quantification strategies
- STAR format guidance
- Professional summary best practices
- Skills section optimization
- Project presentation tips

**Key Points**:
- Tailor every resume to the specific job description
- Start every bullet with strong action verbs: Led, Developed, Optimized, Increased, Reduced, Implemented, Designed
- Quantify everything: "Increased sales 47%" not "Improved sales"
- Use STAR format in bullets: Situation-Task-Action-Result
- Professional summary: 3-5 sentences highlighting value proposition
- Skills section: 8-15 relevant skills, include both hard and soft

#### 3. `common_mistakes.txt`

Common resume errors to avoid:
- Typographical and grammatical errors
- Weak achievement descriptions
- Irrelevant information
- Template issues
- Contact information problems
- Formatting inconsistencies

**Key Points**:
- Typos, grammar mistakes, inconsistent tense
- Listing duties instead of achievements
- No quantifiable results
- Irrelevant jobs or personal information
- Generic objective statements
- Fancy templates that break in ATS
- Missing contact info or unprofessional email
- Inconsistent date formats

### Adding to Knowledge Base

To expand the knowledge base:

1. Add new `.txt` files to the `kb/` directory
2. Delete the `faiss_index/` directory
3. Restart the application (index will be regenerated)

**Note**: The system automatically processes all `.txt` files in the `kb/` directory.

---

## How It Works

### RAG Pipeline

#### 1. Knowledge Base Preparation

- Text files in `kb/` are loaded and split into chunks
- Each chunk is embedded using Nomic Embed Text
- Embeddings are stored in FAISS vector database

#### 2. Query Processing

- User query: "ATS best practices, common resume mistakes, improvement tips, scoring criteria, strong resume structure"
- Query is embedded using the same embedding model
- FAISS performs similarity search to find top-k relevant chunks

#### 3. Context Retrieval

- Top 8 most relevant chunks are retrieved
- Retrieved context is combined with resume text and structured data
- Context is passed to LLM for analysis generation

#### 4. Analysis Generation

- LLM receives:
  - Retrieved knowledge base context
  - Raw resume text
  - Structured JSON data
- LLM generates comprehensive analysis following the specified format
- Analysis is returned as Markdown

### Structured Extraction

#### 1. Prompt Engineering

- Detailed JSON schema is provided to LLM
- Instructions emphasize JSON-only output
- Temperature is set to 0 for deterministic extraction

#### 2. JSON Parsing

- LLM output is parsed as JSON
- Error handling for malformed JSON
- Fallback to raw output if parsing fails

### Vector Search

- **Embedding Model**: Nomic Embed Text (768 dimensions)
- **Similarity Metric**: Cosine similarity
- **Index Type**: FAISS IndexFlatL2 (exact search)
- **Retrieval**: Top-k nearest neighbors

---

## GPU Acceleration

### GPU Support

The system automatically detects and utilizes GPU for accelerated processing when available.

#### GPU Detection

The system checks for GPU availability on startup:
- Queries NVIDIA GPU information using `nvidia-smi`
- Detects GPU model and capabilities
- Configures Ollama to use GPU if available
- Falls back to CPU if GPU is not detected

#### GPU Configuration

**Environment Variables**:
- `OLLAMA_NUM_GPU=1`: Enable GPU usage
- `OLLAMA_GPU_LAYERS=35`: Number of layers to run on GPU (adjust based on GPU memory)

#### Performance Benefits

- **CPU Processing**: 20-45 seconds per resume
- **GPU Processing**: 10-25 seconds per resume
- **Speed Improvement**: 2-3x faster with GPU acceleration

#### GPU Requirements

- **NVIDIA GPU**: CUDA-compatible GPU
- **CUDA Toolkit**: Version 11.0 or higher
- **GPU Memory**: Minimum 4GB VRAM (8GB recommended)
- **Driver**: Latest NVIDIA drivers

#### Verifying GPU Usage

1. **Check GPU Status**:
   ```bash
   nvidia-smi
   ```

2. **Check Ollama GPU Usage**:
   ```bash
   ollama ps
   ```

3. **Monitor GPU Usage**:
   ```bash
   watch -n 1 nvidia-smi
   ```

#### Troubleshooting GPU Issues

- **GPU Not Detected**: Ensure NVIDIA drivers are installed
- **Out of Memory**: Reduce `OLLAMA_GPU_LAYERS` value
- **Slow Performance**: Check GPU utilization with `nvidia-smi`
- **CUDA Errors**: Verify CUDA toolkit installation

---

## Results & Output

### Structured JSON Output

The system extracts structured data from resumes in the following format:

```json
{
  "name": "John Doe",
  "contact": {
    "email": "john.doe@email.com",
    "phone": "+1-234-567-8900",
    "location": "New York, NY",
    "linkedin": "linkedin.com/in/johndoe",
    "github": "github.com/johndoe"
  },
  "summary": "Experienced software engineer with 5+ years...",
  "experience": [
    {
      "job_title": "Senior Software Engineer",
      "company": "Tech Corp",
      "dates": "2020-2024",
      "responsibilities": [
        "Led development of scalable web applications",
        "Increased system performance by 40%"
      ]
    }
  ],
  "education": [
    {
      "degree": "Bachelor of Science in Computer Science",
      "institution": "University of Technology",
      "dates": "2016-2020",
      "gpa": "3.8"
    }
  ],
  "skills": ["Python", "JavaScript", "React", "Node.js"],
  "certifications": ["AWS Certified Solutions Architect"],
  "projects": [
    {
      "name": "E-commerce Platform",
      "description": "Full-stack e-commerce application",
      "technologies": ["React", "Node.js", "MongoDB"]
    }
  ]
}
```

### Analysis Report Output

The system generates comprehensive analysis reports in Markdown format:

```markdown
## ATS Score (0-100)
85/100 - This resume demonstrates strong ATS compatibility with proper formatting, relevant keywords, and clear structure. Minor improvements in keyword optimization could increase the score further.

## Strengths
- Clear and consistent formatting
- Relevant keywords present
- Quantifiable achievements
- Professional summary

## Errors & Weaknesses
- Missing some industry-specific keywords
- Inconsistent date formats
- Limited quantification in some sections

## Suggested Improvements
- Add more industry-specific keywords
- Standardize date formats
- Quantify more achievements
- Enhance professional summary

## Missing Elements
- Some certifications could be added
- Additional projects would strengthen the resume
- More detailed skills section

## Final Recommendation
This resume shows strong potential with good structure and content. Focus on keyword optimization and adding more quantifiable achievements to improve ATS compatibility further.
```

### Export Options

- **JSON Export**: Download parsed structured data as JSON file
- **Markdown Export**: Download analysis report as Markdown file
- **Both Formats**: Download both JSON and Markdown files

---

## Troubleshooting

### Common Issues

#### 1. Ollama Connection Error

**Symptoms**: "Connection refused" or "Model not found" errors

**Solutions**:
- Ensure Ollama is running: `ollama serve`
- Verify models are installed: `ollama list`
- Pull required models: `ollama pull llama3.2` and `ollama pull nomic-embed-text`
- Check Ollama service status: `ollama ps`

#### 2. FAISS Index Not Found

**Symptoms**: "Index not found" error on first run

**Solutions**:
- Ensure `kb/` directory exists with `.txt` files
- Check file permissions
- Delete `faiss_index/` and restart (index will be regenerated)

#### 3. PDF Parsing Errors

**Symptoms**: Empty text or parsing failures

**Solutions**:
- Verify PDF is text-based (not scanned image)
- Check PDF is not corrupted
- Ensure PDF is not password-protected
- Try converting PDF to text manually to verify content

#### 4. Memory Issues

**Symptoms**: Out of memory errors or slow performance

**Solutions**:
- Close other applications to free RAM
- Reduce chunk size in `rag_analyzer.py`
- Use smaller LLM model (if available)
- Process resumes one at a time
- Increase system RAM

#### 5. Slow Processing

**Symptoms**: Analysis takes longer than expected

**Solutions**:
- Ensure Ollama is using GPU (if available)
- Check system resources (CPU, RAM, GPU)
- Reduce retrieval count (k parameter)
- Use faster LLM model (if available)
- Optimize GPU settings

#### 6. JSON Parsing Errors

**Symptoms**: "JSON parsing failed" error

**Solutions**:
- Check resume text quality (may be too short or malformed)
- Verify LLM model is working: `ollama run llama3.2`
- Try different temperature settings
- Check prompt template in `rag_analyzer.py`

#### 7. GPU Not Detected

**Symptoms**: GPU status shows "CPU only"

**Solutions**:
- Verify NVIDIA drivers are installed: `nvidia-smi`
- Check CUDA toolkit installation
- Ensure GPU is compatible with CUDA
- Verify Ollama GPU support: `ollama ps`
- Check environment variables

### Debugging

#### Enable Verbose Logging

Add logging to see detailed information:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### Test Components Independently

1. **Test PDF Parser**:
   ```python
   from pdf_parser import get_resume_text
   text = get_resume_text(uploaded_file)
   print(text)
   ```

2. **Test Structured Extraction**:
   ```python
   from rag_analyzer import extract_structured
   structured = extract_structured(resume_text)
   print(structured)
   ```

3. **Test RAG Analysis**:
   ```python
   from rag_analyzer import get_analysis
   analysis = get_analysis(resume_text, structured)
   print(analysis)
   ```

#### Verify Ollama Models

```bash
# List installed models
ollama list

# Test LLM
ollama run llama3.2 "Hello, world!"

# Test embeddings (if available via API)
curl http://localhost:11434/api/embeddings -d '{
  "model": "nomic-embed-text",
  "prompt": "test"
}'
```

#### Verify GPU Usage

```bash
# Check GPU status
nvidia-smi

# Monitor GPU usage
watch -n 1 nvidia-smi

# Check Ollama GPU usage
ollama ps
```

---

## Future Enhancements

### Planned Features

#### 1. Multi-Format Support
- DOCX file support
- Image-based resume OCR
- Plain text input
- HTML resume parsing

#### 2. Enhanced Analysis
- Industry-specific analysis
- Job description matching
- Skill gap analysis
- Salary estimation
- Career path recommendations

#### 3. Improved UI
- Resume preview
- Side-by-side comparison
- Historical analysis tracking
- Batch processing
- User accounts and history

#### 4. Advanced Features
- Custom knowledge base upload
- Multiple LLM model support
- Export to multiple formats (PDF, DOCX)
- API endpoint for programmatic access
- Real-time collaboration

#### 5. Performance Optimization
- GPU acceleration improvements
- Caching mechanisms
- Async processing
- Distributed vector search
- Model quantization

### Potential Improvements

- **Accuracy**: Fine-tune models on resume datasets
- **Speed**: Implement streaming responses
- **Scalability**: Add database for resume storage
- **Security**: Implement user authentication
- **Analytics**: Add usage statistics and metrics
- **Integration**: Connect with job boards and ATS systems

---

## Conclusion

This project successfully demonstrates the application of **Retrieval-Augmented Generation (RAG)** technology in the domain of resume analysis and ATS compatibility assessment. The system provides:

1. **Robust Resume Parsing**: Accurate extraction of structured data from PDF resumes
2. **Intelligent Analysis**: RAG-powered comprehensive analysis with expert knowledge
3. **ATS Compatibility Scoring**: Numerical scoring with detailed explanations
4. **Actionable Feedback**: Specific improvement suggestions and recommendations
5. **Privacy-Preserving**: Fully local processing with no external API dependencies
6. **GPU Acceleration**: Optimized performance with automatic GPU detection

### Key Achievements

- Successfully implemented RAG system with FAISS vector search
- Integrated LLM-based structured data extraction
- Created intuitive web interface with Streamlit
- Achieved GPU acceleration for faster processing
- Developed comprehensive knowledge base for resume analysis

### Learning Outcomes

- Understanding of RAG architecture and implementation
- Experience with LLM integration and prompt engineering
- Knowledge of vector databases and semantic search
- Skills in web application development with Streamlit
- Expertise in PDF processing and text extraction

### Applications

This system can be used for:
- **Job Seekers**: Improving resume quality and ATS compatibility
- **Career Coaches**: Providing expert feedback to clients
- **HR Departments**: Screening and analyzing resumes
- **Educational Institutions**: Teaching resume writing skills
- **Recruitment Agencies**: Evaluating candidate resumes

---

## References

### Research Papers

1. Lewis, P., et al. (2020). "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." *Advances in Neural Information Processing Systems*.

2. Karpukhin, V., et al. (2020). "Dense Passage Retrieval for Open-Domain Question Answering." *Proceedings of EMNLP*.

### Documentation

1. LangChain Documentation: https://python.langchain.com/
2. Ollama Documentation: https://ollama.ai/docs
3. Streamlit Documentation: https://docs.streamlit.io/
4. FAISS Documentation: https://github.com/facebookresearch/faiss

### Tools and Libraries

1. **Streamlit**: https://streamlit.io/
2. **LangChain**: https://www.langchain.com/
3. **Ollama**: https://ollama.ai/
4. **FAISS**: https://github.com/facebookresearch/faiss
5. **PyPDF**: https://pypdf.readthedocs.io/

### Academic Resources

1. Jurafsky, D., & Martin, J. H. (2020). *Speech and Language Processing: An Introduction to Natural Language Processing, Computational Linguistics, and Speech Recognition*. Pearson.

2. Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.

3. Vaswani, A., et al. (2017). "Attention Is All You Need." *Advances in Neural Information Processing Systems*.

4. Devlin, J., et al. (2018). "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding." *arXiv preprint arXiv:1810.04805*.

---

## Appendix

### A. Code Snippets

#### Complete Example Usage

```python
# Import required modules
from pdf_parser import get_resume_text
from rag_analyzer import extract_structured, get_analysis

# Process a resume
uploaded_file = open("resume.pdf", "rb")
resume_text = get_resume_text(uploaded_file)

if resume_text:
    # Extract structured data
    structured = extract_structured(resume_text)
    
    # Generate analysis
    analysis = get_analysis(resume_text, structured)
    
    # Print results
    print("Structured Data:", structured)
    print("\nAnalysis:\n", analysis)
```

#### Environment Setup Script

```bash
#!/bin/bash
# setup.sh - Environment setup script

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Pull Ollama models
ollama pull llama3.2
ollama pull nomic-embed-text

# Verify installation
python -c "import streamlit; import langchain; print('Installation successful!')"
```

### B. Configuration Files

#### requirements.txt

```
streamlit==1.38.0
langchain==0.3.3
langchain-ollama==0.2.0
langchain-community==0.3.2
pypdf==4.3.1
faiss-cpu==1.8.0
```

### C. Glossary

- **ATS (Applicant Tracking System)**: Software used by employers to manage and screen job applications
- **RAG (Retrieval-Augmented Generation)**: AI technique that combines information retrieval with text generation
- **LLM (Large Language Model)**: AI model trained on large text datasets for language understanding and generation
- **FAISS**: Facebook AI Similarity Search library for efficient similarity search and clustering
- **Vector Store**: Database that stores data as high-dimensional vectors for semantic search
- **Embedding**: Numerical representation of text that captures semantic meaning
- **GPU (Graphics Processing Unit)**: Hardware accelerator for parallel processing
- **CUDA**: NVIDIA's parallel computing platform for GPU acceleration

### D. Version History

#### Version 1.0.0 (Current)
- Initial release
- PDF text extraction
- Structured JSON parsing
- RAG-powered analysis
- ATS scoring
- GPU acceleration support
- Streamlit web interface

### E. Contact Information

**Project Developer**: Kritish Bokde  
**Roll No**: 45  
**Enrollment No**: 23070408  
**Subject**: FML Mini Project  
**Course Code**: 23ADS1506

---

## License

This project is developed for academic purposes as part of the FML Mini Project course. All rights reserved.

---

## Acknowledgments

- **Ollama**: For providing local LLM infrastructure and GPU support
- **LangChain**: For the comprehensive LLM application framework
- **FAISS**: For efficient vector similarity search capabilities
- **Streamlit**: For the user-friendly web application framework
- **PyPDF**: For robust PDF parsing functionality
- **Course Instructors**: For guidance and support throughout the project

---

## End of Documentation

---

**Document Version**: 1.0  
**Last Updated**: 2024  
**Total Pages**: ~45-50 (when converted to PDF)  
**Format**: Markdown (optimized for PDF conversion)

---

*This documentation is prepared for PDF generation. For best results, use a Markdown to PDF converter that supports extended Markdown syntax, code highlighting, tables, and images.*