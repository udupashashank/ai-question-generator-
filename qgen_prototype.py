# -*- coding: utf-8 -*-
"""
AI Question Generator Prototype
Converted from Jupyter notebook for standalone use
"""

# Installation commands (run these in terminal if needed):
# pip install pdfplumber pytesseract langchain openai chromadb reportlab
# pip install -U groq
# pip install langchain-groq langchain-community langchain-core chromadb sentence-transformers

import os
import requests
import pdfplumber
from groq import Groq
import pandas as pd
import re
from dotenv import load_dotenv

# Load API key from environment
load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    print("❌ ERROR: GROQ_API_KEY not found in .env file")
    print("Please add your API key to the .env file")
    exit(1)

os.environ["GROQ_API_KEY"] = groq_api_key
print("✅ Groq API key loaded from environment!")

# Test API connection
def test_groq_connection():
    try:
        url = "https://api.groq.com/openai/v1/models"
        headers = {"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}"}
        response = requests.get(url, headers=headers)
        print(f"API Status: {response.status_code}")
        return response.status_code == 200
    except Exception as e:
        print(f"API connection error: {e}")
        return False

# Initialize Groq client
client = Groq(api_key=os.environ["GROQ_API_KEY"])

def extract_text_from_pdf(file_path):
    """Extract text from PDF file"""
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                page_text = page.extract_text()
                if page_text:
                    text += f"\n\n--- Page {i+1} ---\n\n{page_text}"
        return text.strip()
    except Exception as e:
        print(f"Error extracting PDF: {e}")
        return ""

def chunk_text(text, chunk_size=1500, overlap=200):
    """Split text into overlapping chunks"""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def generate_questions(client, syllabus_text, model_paper_text=""):
    """Generate questions using Groq API"""
    
    prompt = f"""You are a professional question paper setter.

Based on the following **syllabus content**, generate 15 questions.
If model paper text is provided, use it as a style guide.

- Questions must test **create, evaluate, analyze, apply, understand and remember**, not just memory.
- Blooms taxonomy should be given by the relevant level numbers.
- Generate questions covering all the levels.
- Avoid repetition and ensure coverage of different subtopics.
- Each question should be **clear, grammatically correct, and numbered**.
- Vary the types: a mix of short answer and descriptive questions.
- Output should be in the format **Question No | Question | Module No | Bloom Level | Marks**.
- Ensure the format is consistent and tabular — each field separated by a pipe (|).

Now, generate 15 questions based on this content:
{syllabus_text[:8000]}"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating questions: {e}"

def parse_question_output(output_text):
    """Parse the generated questions into a structured format"""
    rows = []
    lines = [ln.strip() for ln in output_text.split("\n") if "|" in ln]

    for line in lines:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) == 5:
            q_no, question, module, bloom, marks = parts
            q_no = re.sub(r"\D", "", q_no) or "0"
            rows.append({
                "Question No": q_no,
                "Question": question,
                "Module No": module,
                "Bloom Level": bloom,
                "Marks": marks
            })
    return pd.DataFrame(rows)

def main():
    """Main function to run the question generator"""
    print("🚀 AI Question Generator Prototype")
    print("=" * 50)
    
    # Test connection
    if not test_groq_connection():
        print("❌ Failed to connect to Groq API")
        return
    
    # For demonstration, using sample text
    # In actual use, you would load from PDF files
    sample_syllabus = """
    Computer Networks: Introduction to computer networks, network topologies, 
    OSI model, TCP/IP protocol suite, routing algorithms, network security, 
    wireless networks, network management.
    """
    
    print("📝 Generating questions...")
    questions = generate_questions(client, sample_syllabus)
    
    print("\n📋 Generated Questions:")
    print("=" * 50)
    print(questions)
    
    # Parse and display structured output
    try:
        df = parse_question_output(questions)
        if not df.empty:
            print("\n📊 Structured Output:")
            print(df.to_string(index=False))
        else:
            print("⚠️ No structured questions found in output")
    except Exception as e:
        print(f"Error parsing questions: {e}")

if __name__ == "__main__":
    main()