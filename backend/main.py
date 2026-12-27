import time
from backend.translate import detect_language, translate_text
from backend.translate import translate_text
from backend.transcription import speech_to_text
from fastapi import FastAPI, Query, UploadFile, File, Body, Response
from fastapi.middleware.cors import CORSMiddleware
import shutil

from backend.pdfreader import read_pdf
from backend.chunker import chunk_text
from backend.embedding import create_embeddings
from backend.database import store_chunks
from backend.retrieval import retrieve
from backend.llm import ask_llm
from backend.speech import text_to_speech

app = FastAPI()
#creates application
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Welcome to my RAG application!"}


@app.get("/about")
def about():
    return {
        "project": "RAG Learning",
        "version": "1.0"
    }

@app.get("/greet")
def greet(name: str = Query(...)):
    return {
        "message": f"Hello {name}"
    }

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    print("1. Upload request received")

    if not file.filename.lower().endswith(".pdf"):
        print("2. Not a PDF")
        return {
            "success": False,
            "message": "Only PDF files are allowed."
        }

    import os
    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    print("3. Saving file...")

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    print("4. Reading PDF...")

    text = read_pdf(file_path)

    print("5. PDF read complete")

    if text is None:
        return {
            "success": False,
            "message": "Invalid or corrupted PDF."
        }

    print("6. Chunking...")

    chunks = chunk_text(text)

    print("7. Creating embeddings...")

    embeddings = create_embeddings(chunks)

    print("8. Storing in ChromaDB...")

    store_chunks(chunks, embeddings, file.filename)

    print("9. Finished!")

    return {
        "message": "Uploaded Successfully"
    }
from fastapi import Body


@app.post("/ask")
async def ask(data: dict = Body(...)):
    start = time.time()

    question = data["question"].strip()

    detected = detect_language(question)
    print("Language detection:", round(time.time() - start, 2), "sec")

    language = detected["language_code"]

    t = time.time()
    if language != "en-IN":
        english_question = translate_text(question, language, "en-IN")
    else:
        english_question = question
    print("Question translation:", round(time.time() - t, 2), "sec")

    t = time.time()
    docs = retrieve(english_question)
    context = "\n\n".join(docs)
    print("PDF retrieval:", round(time.time() - t, 2), "sec")

    t = time.time()
    answer = ask_llm(english_question, context)
    print("Ollama answer generation:", round(time.time() - t, 2), "sec")

    t = time.time()
    if language != "en-IN":
        answer = translate_text(answer, "en-IN", language)
    print("Answer translation:", round(time.time() - t, 2), "sec")

    print("Total time:", round(time.time() - start, 2), "sec")

    return {
        "answer": answer,
        "language": language
    }

@app.post("/speak")
def speak(data: dict):
    text = data["text"]

    audio = text_to_speech(text)

    return Response(
        content=audio,
        media_type="audio/wav"
    )
@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    audio_bytes = await file.read()

    print("Audio filename:", file.filename)
    print("Audio content type:", file.content_type)
    print("Audio size:", len(audio_bytes), "bytes")

    transcript = speech_to_text(
        audio_bytes,
        file.filename,
        file.content_type
    )

    return {
        "transcript": transcript
    }
@app.post("/translate")
def translate(data: dict):
    text = data["text"]
    target_language = data["target_language"]

    translated_text = translate_text(text, target_language)

    return {
        "translated_text": translated_text
    }