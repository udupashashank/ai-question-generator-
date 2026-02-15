# AI Question Generator 🎓

An intelligent web application that generates professional exam questions from syllabus content using AI. Built with Flask backend and vanilla JavaScript frontend, powered by Groq API with Llama models.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-2.3.3-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

- **AI-Powered Generation**: Uses Groq API with Llama-3.3-70b-versatile model for intelligent question creation
- **Multi-format Input**: Supports PDF and text file uploads plus direct text input
- **Bloom's Taxonomy**: Questions generated across all 6 cognitive levels (Remember, Understand, Apply, Analyze, Evaluate, Create)
- **Module-wise Distribution**: Automatically generates questions for all 5 modules
- **Difficulty Levels**: Easy, Medium, Hard, and Mixed difficulty options
- **Professional Format**: VTU-style question paper format with proper table layout
- **Fallback Mode**: Graceful degradation when API is unavailable
- **Responsive UI**: Modern, clean interface with drag-and-drop file uploads

## 📋 Table of Contents

- [Demo](#demo)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Technologies Used](#technologies-used)
- [Contributing](#contributing)
- [License](#license)

## 🚀 Demo

### Input
- Upload syllabus PDF or paste text content
- Select difficulty level and number of questions
- Click "Generate Questions"

### Output
- Professional question paper with college header
- Table format with Q.No, Part, Question, Module, BL, Marks
- VTU-style OR format (2 questions per module)
- Download as TXT or DOC, Copy, or Print

## 💻 Installation

### Prerequisites

- Python 3.x
- pip (Python package manager)
- Groq API key ([Get it here](https://console.groq.com/keys))

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-question-generator.git
   cd ai-question-generator
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file in the `backend` folder
   - Add your Groq API key:
     ```
     GROQ_API_KEY=your_api_key_here
     ```

5. **Add college logo (optional)**
   - Place your college logo as `logo.png` in the `frontend` folder
   - Recommended size: 200x200 pixels (PNG format)

## ⚙️ Configuration

### API Key Setup

1. Visit [Groq Console](https://console.groq.com/keys)
2. Create a new API key
3. Add to `backend/.env`:
   ```
   GROQ_API_KEY=gsk_your_api_key_here
   ```

### Customization

- **College Name**: Edit `frontend/script.js` line 393
- **Logo**: Replace `frontend/logo.png` with your logo
- **Default Course**: Edit `frontend/index.html` input values
- **Port**: Change port in `backend/app.py` (default: 5001)

## 🎯 Usage

### Starting the Application

**Windows:**
```bash
START_APP.bat
```

**Manual:**
```bash
cd backend
python app.py
```

### Accessing the Application

Open your browser and navigate to:
```
http://localhost:5001
```

### Generating Questions

1. **Input Syllabus**:
   - Upload PDF/TXT file, OR
   - Paste syllabus content directly

2. **Configure Settings**:
   - Course Code (e.g., BCG501)
   - Subject Name
   - Number of Questions (6-30)
   - Difficulty Level (Easy/Medium/Hard/Mixed)

3. **Generate**:
   - Click "Generate Questions"
   - Wait for AI processing (10-30 seconds)
   - View results in table format

4. **Export**:
   - Copy to clipboard
   - Download as TXT
   - Download as DOC
   - Print directly

## 📁 Project Structure

```
ai-question-generator/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── final_generator.py     # Core question generator
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # Environment variables (not in repo)
├── frontend/
│   ├── index.html            # Main web interface
│   ├── script.js             # Frontend JavaScript
│   ├── style.css             # UI styling
│   └── logo.png              # College logo (optional)
├── .gitignore                # Git ignore rules
├── README.md                 # This file
├── requirements.txt          # Root dependencies
└── START_APP.bat            # Windows startup script
```

## 🔌 API Endpoints

### Health Check
```http
GET /api/status
```
Returns backend status and configuration.

### Generate Questions
```http
POST /api/generate
Content-Type: application/json

{
  "numQuestions": 10,
  "difficulty": "mixed",
  "syllabusContent": "Module 1: ...",
  "courseCode": "BCG501",
  "subjectName": "Software Engineering"
}
```

### Upload File
```http
POST /api/upload
Content-Type: multipart/form-data

file: <PDF or TXT file>
type: "syllabus"
```

## 🛠️ Technologies Used

### Backend
- **Flask 2.3.3** - Web framework
- **Flask-CORS** - Cross-origin resource sharing
- **Groq API** - AI model integration
- **pdfplumber 0.9.0** - PDF text extraction
- **python-dotenv** - Environment management

### Frontend
- **HTML5, CSS3, JavaScript** - Core web technologies
- **Font Awesome 6.0.0** - Icons
- **Vanilla JS** - No frameworks for simplicity

### AI Model
- **Llama-3.3-70b-versatile** - Question generation
- **Groq Cloud** - Fast inference

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Groq for providing fast AI inference
- Llama model by Meta AI
- VTU for question paper format inspiration
- Shri Madhwa Vadiraja Institute of Technology and Management

## 📧 Contact

For questions or support, please open an issue on GitHub.

## 🔮 Future Enhancements

- [ ] Support for more question types (MCQ, Fill in the blanks)
- [ ] Question bank management
- [ ] Multiple language support
- [ ] Export to PDF format
- [ ] Question difficulty analysis
- [ ] Batch processing for multiple subjects
- [ ] User authentication and history
- [ ] Custom templates for different universities

---

**Note**: Remember to add your Groq API key to `backend/.env` before running the application. Never commit your `.env` file to version control.
