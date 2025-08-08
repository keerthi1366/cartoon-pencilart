import streamlit as st
from PIL import Image
import zipfile
import os
import io
from image_processing import cartoonize_image, pencil_sketch

st.set_page_config(page_title="Cartoon & Sketch Studio", layout="wide")

st.title("🎨 Cartoon & Pencil Sketch Studio")
st.write("Upload an image and transform it into a cartoon or pencil sketch (HB / Charcoal).")

mode = st.radio("Choose mode:", ["Cartoon", "Pencil Sketch"])
uploaded_files = st.file_uploader("Upload images", type=["jpg", "jpeg", "png"], accept_multiple_files=True)

if uploaded_files:
    smoothness = st.slider("Smoothness", 1, 10, 5)
    edge_strength = st.slider("Edge Strength", 50, 200, 150)
    saturation = st.slider("Saturation", 0.5, 2.0, 1.0)

    detail = st.slider("Sketch Detail", 1, 10, 5)
    sketch_type = st.radio("Sketch Type", ["HB", "Charcoal"])

    output_images = []
    for file in uploaded_files:
        image = Image.open(file).convert("RGB")

        if mode == "Cartoon":
            processed = cartoonize_image(image, smoothness, edge_strength, saturation)
        else:
            processed = pencil_sketch(image, mode=sketch_type, detail=detail)

        st.image([image, processed], caption=["Original", "Processed"], width=300)
        output_images.append((file.name, processed))

    # Zip download
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zip_file:
        for name, img in output_images:
            img_bytes = io.BytesIO()
            img.save(img_bytes, format="PNG")
            zip_file.writestr(name, img_bytes.getvalue())
    buf.seek(0)
    st.download_button("Download All as ZIP", data=buf, file_name="processed_images.zip")
