from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import os
from inference import process_image, process_video

app = FastAPI()

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

@app.get("/health")
def health_check():
    return {"status": "running"}

@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    
    with open(file_path, "wb") as f:
        f.write(await file.read())
    
    output_path = process_image(file_path)
    return FileResponse(output_path)

@app.post("/upload-video")
async def upload_video(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    
    with open(file_path, "wb") as f:
        f.write(await file.read())
    
    output_path = process_video(file_path)
    return FileResponse(output_path)
