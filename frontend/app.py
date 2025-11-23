import streamlit as st
import requests
import os

BACKEND_URL = "http://127.0.0.1:8000"

st.title("Helmet Detection System")
st.write("Upload an image or video to detect helmets.")

# IMAGE UPLOAD
st.header("Image Upload")
image_file = st.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

if image_file is not None:
    if st.button("Process Image"):
        files = {"file": (image_file.name, image_file, image_file.type)}
        response = requests.post(f"{BACKEND_URL}/upload-image", files=files)

        if response.status_code == 200:
            with open("output_image.jpg", "wb") as f:
                f.write(response.content)
            st.image("output_image.jpg", caption="Processed Image")
        else:
            st.error("Error processing image")

# VIDEO UPLOAD
st.header("Video Upload")
video_file = st.file_uploader("Upload Video", type=["mp4", "mov", "avi"])

if video_file is not None:
    if st.button("Process Video"):
        files = {"file": (video_file.name, video_file, video_file.type)}
        response = requests.post(f"{BACKEND_URL}/upload-video", files=files)

        if response.status_code == 200:
            with open("output_video.mp4", "wb") as f:
                f.write(response.content)

            st.video("output_video.mp4")
        else:
            st.error("Error processing video")
