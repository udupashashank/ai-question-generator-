#!/usr/bin/env python3
"""
Robust Question Generator with Network Error Handling
"""

import os
import pdfplumber
from groq import Groq
import time

def get_user_preferences():
    """Get user preferences for question generation"""
    print("\n" + "=" * 50)
    print("📋 Question Generation Settings")
    print("=" * 50)
    
    # Get number of questions
    while True:
        try:
            num_questions = int(input("➡️ How many questions do you want to generate? (1-20): "))
            if 1 <= num_questions <= 20:
                break
            else:
                print("❌ Please enter a number between 1 and 20")
        except ValueError:
            print("❌ Please enter a valid number")
    
    # Get difficulty level
    print("\n🎯 Select difficulty level:")
    print("1. Easy (Remember, Understand)")
    print("2. Medium (Apply, Analyze)")  
    print("3. Hard (Evaluate, Create)")
    print("4. Mixed (All levels)")
    
    while True:
        try:
            difficulty_choice = int(input("➡️ Enter difficulty level (1-4): "))
            if 1 <= difficulty_choice <= 4:
                break
            else:
                print("❌ Please enter a number between 1 and 4")
        except ValueError:
            print("❌ Please enter a valid number")
    
    difficulty_levels = {
        1: "Easy level (Remember and Understand concepts)",
        2: "Medium level (Apply and Analyze concepts)", 
        3: "Hard level (Evaluate and Create solutions)",
        4: "Mixed difficulty (all Bloom's taxonomy levels)"
    }
    
    # Get question types
    print("\n📝 Select question types:")
    print("1. Multiple Choice Questions only")
    print("2. Short Answer Questions only")
    print("3. Long Answer Questions only")
    print("4. Mixed (MCQ + Short Answer)")
    print("5. Mixed (MCQ + Long Answer)")
    print("6. Mixed (Short + Long Answer)")
    print("7. All types (MCQ + Short + Long)")
    
    while True:
        try:
            type_choice = int(input("➡️ Enter question type (1-7): "))
            if 1 <= type_choice <= 7:
                break
            else:
                print("❌ Please enter a number between 1 and 7")
        except ValueError:
            print("❌ Please enter a valid number")
    
    question_types = {
        1: "Multiple Choice Questions only",
        2: "Short Answer Questions (5-7 marks each)",
        3: "Long Answer Questions (10-15 marks each)",
        4: "Mix of Multiple Choice and Short Answer Questions",
        5: "Mix of Multiple Choice and Long Answer Questions", 
        6: "Mix of Short Answer and Long Answer Questions",
        7: "Mix of Multiple Choice, Short Answer, and Long Answer Questions"
    }
    
    return num_questions, difficulty_levels[difficulty_choice], question_types[type_choice]

def generate_questions_robust(context_text, num_questions, difficulty_level, question_types, api_key, max_retries=3):
    """Generate questions with retry logic for network issues"""
    
    for attempt in range(max_retries):
        try:
            print(f"🔄 Attempt {attempt + 1}/{max_retries}")
            
            client = Groq(api_key=api_key)
            
            # Shorter context to reduce request size
            limited_context = context_text[:4000]  # Increased slightly for better context
            
            prompt = f"""You are an expert examiner for university-level courses. Generate exactly {num_questions} exam questions based on the provided syllabus content.

REQUIREMENTS:
- Difficulty Level: {difficulty_level}
- Question Types: {question_types}
- Use ONLY the provided content below
- For MCQs: Provide 4 options (A, B, C, D) and indicate correct answer
- For Short Answer: Specify 5-7 marks and expected answer length
- For Long Answer: Specify 10-15 marks and expected answer length
- Number each question clearly (1, 2, 3, etc.)

SYLLABUS CONTENT:
{limited_context}

Generate exactly {num_questions} questions now:"""

            print("🤖 Sending request to AI...")
            
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=1000,  # Reduced tokens
                timeout=60  # 60 second timeout
            )
            
            result = response.choices[0].message.content
            print("✅ Questions generated successfully!")
            return result
            
        except Exception as e:
            print(f"❌ Attempt {attempt + 1} failed: {e}")
            
            if attempt < max_retries - 1:
                wait_time = (attempt + 1) * 5  # 5, 10, 15 seconds
                print(f"⏳ Waiting {wait_time} seconds before retry...")
                time.sleep(wait_time)
            else:
                print("❌ All attempts failed")
                
                # Provide specific guidance
                error_str = str(e).lower()
                if "timeout" in error_str:
                    return "❌ Connection timeout. Try:\n1. Check internet connection\n2. Try again later\n3. Use mobile hotspot"
                elif "connection" in error_str:
                    return "❌ Connection refused. Try:\n1. Use VPN\n2. Try different network\n3. Check firewall settings"
                else:
                    return f"❌ Network error: {e}\nTry again later or use different network."
    
    return "❌ Failed after all retries"

def main():
    print("🚀 Robust Question Generator")
    print("=" * 50)
    
    # Get API key
    api_key = None
    try:
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    break
    except:
        print("❌ Could not read .env file")
        return
    
    if not api_key:
        print("❌ No API key found in .env file")
        return
    
    print(f"✅ API key loaded: {api_key[:10]}...")
    
    # Check PDF file
    pdf_path = "source_documents/BCS403-module-2-pdf.pdf"
    if not os.path.exists(pdf_path):
        print(f"❌ PDF not found: {pdf_path}")
        return
    
    # Extract text (just first 2 pages for speed)
    print("📄 Extracting text from PDF...")
    try:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            for i in range(min(2, len(pdf.pages))):  # Only 2 pages
                page_text = pdf.pages[i].extract_text()
                if page_text:
                    text += page_text + "\n\n"
        
        if not text:
            print("❌ No text extracted")
            return
        
        print(f"✅ Extracted {len(text)} characters from 2 pages")
        
    except Exception as e:
        print(f"❌ PDF extraction error: {e}")
        return
    
    # Get user preferences for question generation
    num_questions, difficulty_level, question_types = get_user_preferences()
    
    # Show selected preferences
    print(f"\n✅ Selected preferences:")
    print(f"   📊 Number of questions: {num_questions}")
    print(f"   🎯 Difficulty level: {difficulty_level}")
    print(f"   📝 Question types: {question_types}")
    
    # Generate questions with retry logic
    print("\n" + "=" * 50)
    questions = generate_questions_robust(
        text, 
        num_questions,
        difficulty_level,
        question_types,
        api_key
    )
    
    # Display results
    print("\n📝 Generated Questions:")
    print("=" * 50)
    print(questions)
    print("=" * 50)
    
    # Save to file
    try:
        with open("robust_questions.txt", "w", encoding="utf-8") as f:
            f.write(questions)
        print("\n💾 Questions saved to: robust_questions.txt")
    except Exception as e:
        print(f"⚠️ Could not save: {e}")

if __name__ == "__main__":
    main()