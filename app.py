import os
import json
from datetime import datetime
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
from azure_fast_stt import get_transcription
from transcript_utils import process_transcript
app = FastAPI()

# Create uploads directory if it doesn't exist
for directory in ["static", "uploads"]:
    if not os.path.exists(directory):
        os.makedirs(directory)

# Mount the uploads directory
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

@app.get("/")
async def root():
    return FileResponse("static/index.html") 

@app.post("/upload")
async def upload_audio(audio_file: UploadFile = File(...)):
    try:
        contents = await audio_file.read()
        transcription = get_transcription(contents)
        resp_json = process_transcript(transcription)
        return resp_json
    except Exception as e:
        print("Error:", e)
        return {"error": str(e), "source": "upload_audio"}

if __name__ == "__main__":
    # uvicorn.run("app:app", host="0.0.0.0", port=80)
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)