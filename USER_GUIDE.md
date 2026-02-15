# 🎓 AI Question Generator - Complete User Guide

## 🚀 Quick Start

### 1. **Start the Application**
```bash
python start_app.py
```
This will automatically:
- Start the backend server (port 5001)
- Start the frontend server (port 3000)
- Open your browser to http://localhost:3000

### 2. **Access the Application**
- **Main Interface**: http://localhost:3000
- **Backend API**: http://localhost:5001
- **API Status**: http://localhost:5001/api/status

## 📋 Features Overview

### ✅ **Core Features**
- **Bloom's Taxonomy Integration**: All 6 levels (Remember, Understand, Apply, Analyze, Evaluate, Create)
- **Module-wise Distribution**: Questions generated from each module without repetition
- **University Format**: Exact academic format with proper headers and structure
- **File Upload Support**: PDF and TXT files for syllabus and model papers
- **Multiple Download Options**: TXT, DOC, and Print functionality
- **Course Customization**: Dynamic course code and subject name
- **Difficulty Levels**: Easy, Medium, Hard, and Mixed options

### 🎯 **Question Generation**
- **Intelligent Module Detection**: Automatically identifies modules from syllabus
- **Bloom's Level Distribution**: Ensures coverage of all cognitive levels
- **Academic Format**: Generates questions in standard university format
- **OR Alternatives**: Each module gets main + alternative questions
- **Sub-parts**: Questions with (a), (b), (c) parts as per university standards

## 📖 Step-by-Step Usage Guide

### **Step 1: Course Information**
1. **Course Code**: Enter your course code (e.g., BCG501, CSE401, etc.)
2. **Subject Name**: Enter the full subject name (e.g., "Software Engineering & Project Management")

### **Step 2: Upload Content**

#### **Syllabus Content Tab**
- **Upload PDF/TXT**: Click "Browse Files" to upload syllabus document
- **Or Paste Text**: Directly paste syllabus content in the text area
- **Module Detection**: System automatically identifies modules from content

#### **Sample Questions Tab**
- **Upload Model Paper**: Upload previous question papers for reference format
- **Or Paste Questions**: Directly paste sample questions for format reference

### **Step 3: Configure Settings**
- **Number of Questions**: Use slider to select 6-30 questions
- **Difficulty Level**: Choose from Easy, Medium, Hard, or Mixed
- **Backend Status**: Verify connection shows "Backend connected (AI Ready)"

### **Step 4: Generate Questions**
1. Click "Generate Bloom's Taxonomy Questions"
2. Wait for AI processing (usually 10-30 seconds)
3. Questions appear in university format

### **Step 5: Download/Export**
- **Copy**: Copy questions to clipboard
- **Download TXT**: Save as text file with course code and date
- **Download DOC**: Save as Word document with proper formatting
- **Print**: Open print dialog for direct printing

## 🎯 Best Practices

### **For Best Results:**

#### **Syllabus Content**
- Include clear module divisions (Module 1, Module 2, etc.)
- Provide detailed topic descriptions
- Include learning objectives if available
- Minimum 500 characters recommended

#### **Sample Questions**
- Upload recent question papers from same course
- Include variety of question types
- Ensure questions follow university format
- Multiple sample papers improve quality

#### **Question Generation**
- Start with 12 questions for balanced coverage
- Use "Mixed" difficulty for comprehensive assessment
- Review generated questions before finalizing
- Adjust course code and subject name for proper headers

## 🔧 Technical Specifications

### **System Requirements**
- Python 3.7 or higher
- Internet connection (for AI generation)
- Modern web browser
- 4GB RAM minimum

### **Supported File Formats**
- **Input**: PDF, TXT files up to 16MB
- **Output**: TXT, DOC, Print-ready format

### **API Integration**
- **AI Model**: Groq Llama-3.3-70b-versatile
- **Processing**: Real-time question generation
- **Fallback**: Works offline with demo questions

## 🎓 Academic Format Details

### **Generated Question Paper Includes:**
```
                                BCG501
                Model Question Paper with effect from 2023-24(CBCS Scheme)
USN
[    ][    ][    ][    ][    ][    ][    ][    ][    ][    ]
                            Fifth Semester B.E. Degree Examination
                        Software Engineering & Project Management
Time: 03 Hours                                                    Max. Marks: 100

Note: 01. Answer any FIVE full questions, choosing at least ONE question from each MODULE.

                                Module-1                                    | BL  | Marks
Q.01 | a | [Question text for Module 1 content]                          | L2  | 07
     | b | [Question text for Module 1 content]                          | L2  | 08  
     | c | [Question text for Module 1 content]                          | L2  | 05
                                   OR
Q.02 | a | [Alternative question for Module 1]                           | L2  | 07
     | b | [Alternative question for Module 1]                           | L2  | 08
     | c | [Alternative question for Module 1]                           | L2  | 05
```

### **Bloom's Taxonomy Levels:**
- **L1 (Remember)**: Recall facts, terms, basic concepts
- **L2 (Understand)**: Explain ideas or concepts
- **L3 (Apply)**: Use information in new situations
- **L4 (Analyze)**: Draw connections among ideas
- **L5 (Evaluate)**: Justify a stand or decision
- **L6 (Create)**: Produce new or original work

## 🛠️ Troubleshooting

### **Common Issues:**

#### **File Upload Fails**
- Check file size (max 16MB)
- Ensure PDF is text-based (not scanned image)
- Try TXT format if PDF fails
- Verify backend is running

#### **No Questions Generated**
- Check syllabus content is provided
- Verify backend connection status
- Ensure API key is configured
- Try with fallback mode

#### **Poor Question Quality**
- Provide more detailed syllabus content
- Upload better sample question papers
- Include module-wise content organization
- Use appropriate difficulty level

#### **Backend Connection Issues**
- Restart backend: `python backend/app.py`
- Check port 5001 is available
- Verify CORS settings
- Try different browser

## 📞 Support

### **For Technical Issues:**
1. Check console logs in browser (F12)
2. Verify both servers are running
3. Test API status endpoint
4. Review error messages in notifications

### **For Question Quality:**
1. Improve syllabus content structure
2. Add more sample question papers
3. Adjust difficulty settings
4. Review Bloom's taxonomy requirements

## 🎉 Success Tips

1. **Prepare Good Content**: Well-structured syllabus with clear modules
2. **Use Sample Papers**: Upload multiple reference question papers
3. **Review Output**: Always review generated questions before use
4. **Customize Settings**: Adjust difficulty and question count as needed
5. **Save Templates**: Keep good syllabus and sample combinations for reuse

---

**🎓 Happy Question Generation!**

*This system generates professional-quality question papers following university standards and Bloom's taxonomy principles.*