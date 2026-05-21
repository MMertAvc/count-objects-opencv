
import streamlit as st
import cv2
import numpy as np
from PIL import Image
import tempfile

st.set_page_config(page_title="Count Objects in Image", layout="centered")
st.title("🧮 Count Objects in an Image")
st.write("Upload an image to detect and count distinct objects using OpenCV.")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # Convert uploaded image to OpenCV format
    image = Image.open(uploaded_file).convert("RGB")
    image_np = np.array(image)
    image_cv = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)

    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Process image
    gray = cv2.cvtColor(image_cv, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    ret, thresh = cv2.threshold(blurred, 60, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    output = image_cv.copy()
    cv2.drawContours(output, contours, -1, (0, 255, 0), 2)
    count = len(contours)

    # Convert back to RGB for Streamlit display
    result_img = cv2.cvtColor(output, cv2.COLOR_BGR2RGB)
    st.image(result_img, caption=f"Detected Objects: {count}", use_column_width=True)
    st.success(f"✅ Total Objects Detected: {count}")
