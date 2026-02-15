#!/usr/bin/env python3
"""
Final Working Question Generator with API Key Setup
"""

import os
import pdfplumber
from groq import Groq

def setup_api_key():
    """Setup and validate API key"""
    print("🔑 Setting up API key...")
    
    # Method 1: Check environment variable
    api_key = os.getenv("GROQ_API_KEY")
    
    if api_key:
        print(f"✅ Found API key in environment: {api_key[:10]}...")
        return api_key
    
    # Method 2: Check .env file
    try:
        with open(".env", "r") as f:
            for line in f:
                if line.startswith("GROQ_API_KEY="):
                    api_key = line.split("=", 1)[1].strip()
                    print(f"✅ Found API key in .env file: {api_key[:10]}...")
                    return api_key
    except FileNotFoundError:
        pass
    
    # Method 3: Ask user to input
    print("❌ No API key found!")
    print("\n💡 How to get your API key:")
    print("1. Go to: https://console.groq.com/")
    print("2. Sign up/login")
    print("3. Get your API key (starts with 'gsk_')")
    print("\n💡 How to set it:")
    print("Option A: set GROQ_API_KEY=your_key_here")
    print("Option B: Put it in .env file")
    print("Option C: Enter it now")
    
    api_key = input("\nEnter your API key (or press Enter to exit): ").strip()
    
    if not api_key:
        print("❌ No API key provided. Exiting.")
        return None
    
    if not api_key.startswith("gsk_"):
        print("⚠️ Warning: API key should start with 'gsk_'")
    
    return api_key

def extract_pdf_text(pdf_path, max_pages=5):
    """Extract text from PDF file"""
    print(f"📄 Extracting text from: {pdf_path}")
    
    try:
        text = ""
        with pdfplumber.open(pdf_path) as pdf:
            total_pages = len(pdf.pages)
            pages_to_process = min(total_pages, max_pages)
            print(f"Processing {pages_to_process} out of {total_pages} pages...")
            
            for i in range(pages_to_process):
                page_text = pdf.pages[i].extract_text()
                if page_text:
                    text += f"\n\n--- Page {i+1} ---\n\n{page_text}"
            
            print(f"✅ Extracted {len(text)} characters")
            return text.strip()
            
    except Exception as e:
        print(f"❌ Error extracting PDF: {e}")
        return ""

def generate_questions(context_text, num_questions, difficulty_level, question_types, api_key):
    """Generate questions using Groq API"""
    
    try:
        # Initialize Groq client
        client = Groq(api_key=api_key)
        print("✅ Groq client initialized")
        
        # Limit context to avoid token limits
        limited_context = context_text[:6000]
        
        prompt = f"""You are an expert examiner for university courses. Create a question paper based on the provided context.

REQUIREMENTS:
- Generate exactly {num_questions} questions
- Difficulty Level: {difficulty_level}
- Question Types: {question_types}
- Use ONLY the provided context below
- For MCQs: Provide 4 options (A, B, C, D) and indicate correct answer
- For Short Answer: Specify 5-7 marks and expected answer length
- For Long Answer: Specify 10-15 marks and expected answer length
- Number each question clearly (1, 2, 3, etc.)

SYLLABUS CONTENT:
{limited_context}

Generate exactly {num_questions} questions now:"""

        print("🤖 Generating questions with AI...")
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        error_msg = f"❌ Error generating questions: {e}"
        
        # Provide specific error guidance
        error_str = str(e).lower()
        if "authentication" in error_str or "401" in error_str:
            error_msg += "\n💡 API Key Error: Your API key is incorrect or expired"
        elif "rate limit" in error_str or "429" in error_str:
            error_msg += "\n💡 Rate Limit: Wait 2-3 minutes and try again"
        elif "network" in error_str or "connection" in error_str:
            error_msg += "\n💡 Network Error: Check your internet connection"
        elif "token" in error_str:
            error_msg += "\n💡 Token Limit: Try with fewer questions or shorter text"
        
        return error_msg

def main():
    """Main execution function"""
    print("🚀 Final Question Generator")
    print("=" * 60)
    
    # Step 1: Setup API key
    api_key = setup_api_key()
    if not api_key:
        return
    
    # Step 2: Check source directory
    source_dir = "source_documents"
    if not os.path.exists(source_dir):
        print(f"❌ Directory '{source_dir}' not found!")
        return
    
    # Step 3: Get available files
    available_files = []
    for f in os.listdir(source_dir):
        if f.endswith(('.pdf', '.txt')) and os.path.isfile(os.path.join(source_dir, f)):
            available_files.append(f)
    
    if not available_files:
        print(f"❌ No PDF or TXT files found in '{source_dir}'!")
        return
    
    # Step 4: Show files and get user choice
    print(f"\n📁 Available files:")
    for i, filename in enumerate(available_files, 1):
        print(f"  {i}. {filename}")
    
    while True:
        try:
            choice = int(input(f"\nEnter file number (1-{len(available_files)}): "))
            if 1 <= choice <= len(available_files):
                break
            print("Invalid number. Try again.")
        except ValueError:
            print("Please enter a valid number.")
    
    chosen_file = available_files[choice - 1]
    file_path = os.path.join(source_dir, chosen_file)
    print(f"✅ Selected: {chosen_file}")
    
    # Step 5: Extract text
    if chosen_file.endswith('.pdf'):
        context_text = extract_pdf_text(file_path)
    else:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                context_text = f.read()
            print(f"✅ Loaded TXT file: {len(context_text)} characters")
        except Exception as e:
            print(f"❌ Error loading TXT: {e}")
            return
    
    if not context_text:
        print("❌ Failed to extract text")
        return
    
    # Step 6: Get user preferences for question generation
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
    
    num_questions, difficulty_level, question_types = get_user_preferences()
    
    # Show selected preferences
    print(f"\n✅ Selected preferences:")
    print(f"   📊 Number of questions: {num_questions}")
    print(f"   🎯 Difficulty level: {difficulty_level}")
    print(f"   📝 Question types: {question_types}")
    
    # Step 7: Generate questions
    print("\n" + "=" * 60)
    questions = generate_questions(context_text, num_questions, difficulty_level, question_types, api_key)
    
    # Step 8: Display and save results
    print("\n📝 Generated Question Paper:")
    print("=" * 60)
    print(questions)
    print("=" * 60)
    
    # Save to file
    try:
        with open("generated_questions.txt", "w", encoding="utf-8") as f:
            f.write(f"Generated Questions ({num_questions} questions, {question_types})\n")
            f.write("=" * 60 + "\n\n")
            f.write(questions)
        print("\n💾 Questions saved to: generated_questions.txt")
    except Exception as e:
        print(f"⚠️ Could not save to file: {e}")
    
    print("\n🎉 Generation complete!")

if __name__ == "__main__":
    main()