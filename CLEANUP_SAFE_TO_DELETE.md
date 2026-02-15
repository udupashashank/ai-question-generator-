# Safe to Delete Files

## ⚠️ These files can be SAFELY DELETED without affecting the project

### **Duplicate/Old Versions**
```
app.py                        # Duplicate - use backend/app.py instead
generator.py                  # Old version - backend has updated one
robust_generator.py           # Old version
qgen_prototype.py             # Prototype - not needed
working_app.py                # Old version
server.py                     # Duplicate server
```

### **Test/Debug Files (Optional - Keep if testing)**
```
test_api_key.py              # Testing only
test_backend.py              # Testing only
simple_test.py               # Testing only
test_groq_fix.py             # Testing only
test_5_modules.py            # Testing only
quick_test_5_modules.py      # Testing only
test_upload_direct.py        # Testing only
check_backend.py             # Testing only
diagnose_issues.py           # Testing only
fix_groq_error.py            # Testing only
fix_all_issues.py            # Testing only
```

### **Debug HTML Files**
```
debug.html                   # Debug only
debug_upload.html            # Debug only
test.html                    # Testing only
test_upload.html             # Testing only
test_connection.html         # Testing only
simple.html                  # Simplified version - not needed
standalone.html              # Standalone version - not needed
```

### **Duplicate Root Files (Frontend folder has originals)**
```
index.html                   # Duplicate - use frontend/index.html
script.js                    # Duplicate - use frontend/script.js
style.css                    # Duplicate - use frontend/style.css
```

### **Old Startup Scripts**
```
start.bat                    # Old version
start_app.py                 # Old version
run.py                       # Old version
run_now.py                   # Old version
simple_start.py              # Old version
start_enhanced.py            # Old version
start_server_now.py          # Old version
START_HERE.py                # Old version
CONNECT_BACKEND.bat          # Old version
start_separated.bat          # Old version
```

### **Generated Output Files**
```
generated_questions.txt      # Generated output - can regenerate
robust_questions.txt         # Generated output - can regenerate
newspaper. html.txt          # Unknown/unused file
```

### **Old Generator Files**
```
final_generator.py           # Root version - use backend/final_generator.py
```

---

## ✅ KEEP THESE FILES (Essential)

### **Configuration**
- `.env` (but add to .gitignore)
- `requirements.txt`
- `.gitignore`

### **Backend**
- `backend/app.py`
- `backend/final_generator.py`

### **Frontend**
- `frontend/index.html`
- `frontend/script.js`
- `frontend/style.css`
- `frontend/start_frontend.bat`

### **Startup Scripts (Keep Best Ones)**
- `START_EVERYTHING.bat` (starts both servers)
- `START_BACKEND_NOW.bat` (backend only)

### **Documentation**
- `PROJECT_WORKFLOW.md`
- `USER_GUIDE.md`
- `CLEANUP_SAFE_TO_DELETE.md` (this file)

### **Data Folders**
- `sample_papers/` (templates)
- `source_documents/` (input files)

---

## 🗑️ DELETION COMMAND

Run this to delete all safe-to-remove files:

```bash
# Delete duplicate root files
del index.html script.js style.css

# Delete old versions
del app.py generator.py robust_generator.py qgen_prototype.py working_app.py server.py final_generator.py

# Delete test files
del test_*.py check_backend.py diagnose_issues.py fix_*.py quick_test_5_modules.py

# Delete debug HTML
del debug.html debug_upload.html test.html test_upload.html test_connection.html simple.html standalone.html

# Delete old startup scripts
del start.bat start_app.py run.py run_now.py simple_start.py start_enhanced.py start_server_now.py START_HERE.py CONNECT_BACKEND.bat start_separated.bat

# Delete generated files
del generated_questions.txt robust_questions.txt "newspaper. html.txt"
```

---

## 📊 BEFORE vs AFTER

### Before Cleanup: ~50+ files
### After Cleanup: ~15 essential files

**Project will still work perfectly!**
