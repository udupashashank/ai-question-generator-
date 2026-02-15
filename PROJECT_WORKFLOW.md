# AI Question Generator - Complete Workflow Documentation

## ✅ PROJECT STATUS: RUNNING & VERIFIED

**Backend**: ✅ Online at http://localhost:5001  
**Frontend**: ✅ Online at http://localhost:8000  
**API Key**: ✅ Configured  
**AI Generator**: ✅ Available (Groq + Llama 3.3)

---

## 🎯 CRITICAL FILES FOR WORKFLOW

### **1. Configuration Files**
```
.env                          # API key: GROQ_API_KEY
requirements.txt              # Python dependencies
```

### **2. Backend Core Files**
```
backend/
├── app.py                    # Main Flask API server (PORT 5001)
└── final_generator.py        # AI question generation logic
```

### **3. Frontend Core Files**
```
frontend/
├── index.html                # Main UI interface
├── script.js                 # Frontend logic (connects to backend)
└── style.css                 # UI styling
```

### **4. Startup Scripts**
```
START_EVERYTHING.bat          # Starts both backend + frontend
START_BACKEND_NOW.bat         # Backend only
frontend/start_frontend.bat   # Frontend only
```

---

## 🔄 COMPLETE WORKFLOW

### **Step 1: Environment Setup**
```bash
# Install dependencies (one-time)
pip install -r requirements.txt

# Verify API key exists
# Check .env file contains: GROQ_API_KEY=your_key_here
```

### **Step 2: Start Backend**
```bash
cd backend
python app.py
# Backend runs on: http://localhost:5001
```

### **Step 3: Start Frontend**
```bash
cd frontend
python -m http.server 8000
# Frontend runs on: http://localhost:8000
```

### **Step 4: Access Application**
```
Open browser: http://localhost:8000
```

---

## 📋 USER WORKFLOW

### **A. Input Syllabus Content**
1. Navigate to "Syllabus Content" tab
2. Either:
   - Upload PDF/TXT file (drag & drop or browse)
   - Paste text directly into textarea

### **B. Configure Settings**
1. Set number of questions (1-20)
2. Choose difficulty level:
   - Easy (L1-L2: Remember, Understand)
   - Medium (L3-L4: Apply, Analyze)
   - Hard (L5-L6: Evaluate, Create)
   - Mixed (All levels)
3. Select question types:
   - MCQ
   - Short Answer (5-7 marks)
   - Long Answer (10-15 marks)

### **C. Generate Questions**
1. Click "Generate Questions" button
2. Wait for AI processing (5-30 seconds)
3. View generated questions in results section

### **D. Export Results**
- **Copy**: Copy to clipboard
- **Download**: Save as .txt file
- **Print**: Print question paper

---

## 🔌 API ENDPOINTS

### **Backend API (Port 5001)**

#### 1. Health Check
```
GET /api/status
Response: {
  "status": "online",
  "api_key": "configured",
  "generator": "available",
  "version": "4.0.0"
}
```

#### 2. Generate Questions
```
POST /api/generate
Content-Type: application/json

Request Body:
{
  "numQuestions": 10,
  "difficulty": "mixed",
  "syllabusContent": "Module 1: ...",
  "courseCode": "CS101",
  "subjectName": "Computer Science"
}

Response:
{
  "success": true,
  "questions": "Generated question paper text...",
  "metadata": {
    "modules_found": 5,
    "num_questions": 10,
    "difficulty": "mixed"
  }
}
```

#### 3. File Upload
```
POST /api/upload
Content-Type: multipart/form-data

Form Data:
- file: [PDF or TXT file]
- type: "syllabus" or "sample"

Response:
{
  "success": true,
  "content": "Extracted text content...",
  "filename": "document.pdf",
  "size": 12345
}
```

---

## 🧪 TESTING WORKFLOW

### **Test 1: Backend Connection**
```bash
curl http://localhost:5001/api/status
# Should return: {"status": "online", ...}
```

### **Test 2: Question Generation**
```bash
python test_5_modules.py
# Tests generation for all 5 modules
```

### **Test 3: Frontend Connection**
```
1. Open http://localhost:8000
2. Check backend status indicator
3. Should show: "Backend online (AI Ready)"
```

---

## 📦 DEPENDENCIES VERIFICATION

### **Required Python Packages**
```
Flask==2.3.3              # Web framework
Flask-CORS==4.0.0         # CORS support
python-dotenv==1.0.0      # Environment variables
pdfplumber==0.9.0         # PDF processing
groq>=0.11.0              # AI API client
werkzeug==2.3.7           # File handling
```

### **Verify Installation**
```bash
pip list | findstr "Flask groq pdfplumber"
```

---

## 🎓 QUESTION GENERATION FEATURES

### **Module Detection**
- Automatically extracts 5 modules from syllabus
- Patterns: "Module", "Unit", "Chapter", "Section"
- Fallback: Splits content into 5 equal parts

### **Question Format**
```
                                CS101
                Model Question Paper - Computer Science
Time: 03 Hours                                          Max. Marks: 100

Note: Answer any FIVE full questions, choosing at least ONE from each MODULE.

                                Module-1                    | BL  | Marks
Q.01 | a | [Question text]                                 | L2  | 07
     | b | [Question text]                                 | L3  | 08
     | c | [Question text]                                 | L4  | 05
                                   OR
Q.02 | a | [Alternative question]                          | L2  | 07
     | b | [Alternative question]                          | L3  | 08
     | c | [Alternative question]                          | L5  | 05
```

### **Bloom's Taxonomy Levels**
- **L1**: Remember (recall facts)
- **L2**: Understand (explain concepts)
- **L3**: Apply (use knowledge)
- **L4**: Analyze (break down information)
- **L5**: Evaluate (make judgments)
- **L6**: Create (produce new work)

---

## 🚨 TROUBLESHOOTING

### **Issue: Backend Offline**
```bash
# Check if backend is running
curl http://localhost:5001/api/status

# If not running, start it:
cd backend
python app.py
```

### **Issue: Frontend Shows Demo Mode**
- Backend not running on port 5001
- CORS issues (use http.server, not file://)
- Check browser console for errors

### **Issue: API Key Error**
```bash
# Verify .env file exists and contains:
GROQ_API_KEY=gsk_...

# Test API key:
python test_api_key.py
```

### **Issue: PDF Upload Fails**
- Check file size < 16MB
- Verify pdfplumber installed
- Check backend logs for errors

---

## 📊 FILE STRUCTURE SUMMARY

### **Essential Files (Must Have)**
```
✅ .env                       # API configuration
✅ requirements.txt           # Dependencies
✅ backend/app.py            # Backend server
✅ frontend/index.html       # Frontend UI
✅ frontend/script.js        # Frontend logic
✅ frontend/style.css        # UI styling
```

### **Optional Files (Helper/Testing)**
```
⚪ START_EVERYTHING.bat      # Quick startup
⚪ test_5_modules.py         # Testing script
⚪ test_connection.html      # Connection tester
⚪ backend/final_generator.py # Standalone generator
```

---

## ✅ WORKFLOW VERIFICATION CHECKLIST

- [x] Backend running on port 5001
- [x] Frontend running on port 8000
- [x] API key configured in .env
- [x] Groq library installed
- [x] CORS enabled
- [x] 5-module support active
- [x] File upload working
- [x] Question generation tested
- [x] Frontend connects to backend

---

## 🎯 QUICK START COMMAND

```bash
# Single command to start everything:
START_EVERYTHING.bat

# Or manually:
# Terminal 1:
cd backend && python app.py

# Terminal 2:
cd frontend && python -m http.server 8000

# Browser:
http://localhost:8000
```

---

**Last Verified**: Working and tested  
**Status**: ✅ Production Ready  
**Version**: 4.0.0
