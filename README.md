# EduSaarthi 📚

### AI-Powered Multilingual Learning Assistant

EduSaarthi is an AI-powered learning assistant designed to help students learn more effectively. Students can upload PDF study materials, ask questions, and receive relevant answers using AI-powered document retrieval.

It also provides voice-based interaction and multilingual support to make learning easier and more accessible.

## Features

- 📄 PDF document upload
- 🤖 AI-powered question answering
- 🔍 Context-based document retrieval using ChromaDB
- 🎤 Voice input using speech recognition
- 🔊 Spoken responses using text-to-speech
- 🌐 Multilingual interaction
- 📖 Student-focused learning assistance

## Technologies Used

**Frontend**
- HTML
- CSS
- JavaScript

**Backend**
- Python
- FastAPI

**AI and Database**
- Ollama (Llama 3.2:3B)
- ChromaDB

**Speech and Language Processing**
- Sarvam AI Saaras V4
- Sarvam AI Bulbul V4 Flash
- Sarvam AI translation services

## How It Works

1. Students upload their PDF study materials.
2. The application processes and retrieves relevant document information.
3. Students ask questions through text or voice.
4. The AI generates answers based on the uploaded study materials.
5. Students can listen to spoken responses.

## Running the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd EduSaarthi
```

### 3. Create and activate virtual environment

```bash
py -3.12 -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file and add your own required API credentials.

Never share API keys publicly.

### 6. Start the backend

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

http://127.0.0.1:8000

## Project Goal

To make learning easier, interactive, and accessible through AI-powered assistance, voice interaction, and multilingual support.

---

**Developed as a hackathon project.**
