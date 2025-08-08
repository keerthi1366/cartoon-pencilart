import cv2
import numpy as np
from PIL import Image

def cartoonize_image(image, smoothness=5, edge_strength=150, saturation=1.0):
    img_rgb = np.array(image)
    img_rgb = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)

    # Edge detection
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)
    edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, 9, 9)

    # Color filtering
    color = cv2.bilateralFilter(img_rgb, smoothness * 2, 250, 250)

    # Saturation adjustment
    hsv = cv2.cvtColor(color, cv2.COLOR_BGR2HSV)
    hsv[..., 1] = np.clip(hsv[..., 1] * saturation, 0, 255)
    color = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    cartoon = cv2.bitwise_and(color, color, mask=edges)
    cartoon = cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB)
    return Image.fromarray(cartoon)

def pencil_sketch(image, mode="HB", detail=5):
    img_rgb = np.array(image)
    img_gray = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY)

    # Invert & blur
    inv_gray = 255 - img_gray
    blur = cv2.GaussianBlur(inv_gray, (detail*2+1, detail*2+1), 0)
    sketch = cv2.divide(img_gray, 255 - blur, scale=256)

    if mode == "Charcoal":
        sketch = cv2.multiply(sketch, 0.7)  # darker

    return Image.fromarray(sketch)
