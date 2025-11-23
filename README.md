# Helmet Detection System 

This project detects whether a motorbike rider is wearing a helmet or not from images and videos.

## Tech Stack
- YOLOv8 Object Detection (Ultralytics)
- FastAPI Backend
- Streamlit Frontend
- OpenCV Video Processing

## How to Run
### 1. Backend
```
cd backend
uvicorn main:app --reload
```

### 2. Frontend
```
cd frontend
streamlit run app.py
```

## Project Structure
```
helmet_detection/
├── backend/
│ ├── main.py
│ ├── inference.py
│ ├── video_processor.py
│ ├── utils.py
│ ├── model/
│ ├── uploads/
│ └── outputs/
└── frontend/
└── app.py
```


## Note
Model weights (.pt files) are not included. Add them manually in:
```
backend/model/
```

