
import gradio as gr
import numpy as np
import joblib
import os
from PIL import Image, ImageOps

MODEL_PATH = "digit_model.joblib"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "digit_model.joblib not found. Please place it beside app.py."
    )

model = joblib.load(MODEL_PATH)
print("MNIST model loaded successfully!")


def preprocess_sketch(image):
    if image is None:
        raise gr.Error("Please draw or upload a digit.")

    image = np.array(image)

    if image.dtype != np.uint8:
        if image.max() <= 1:
            image = (image * 255).astype("uint8")
        else:
            image = image.astype("uint8")

    image = Image.fromarray(image).convert("L")

    if np.array(image).mean() > 127:
        image = ImageOps.invert(image)

    arr = np.array(image)
    mask = arr > 30

    if not mask.any():
        raise gr.Error("No digit detected. Please draw again.")

    y, x = np.where(mask)
    cropped = image.crop(
        (x.min(), y.min(), x.max() + 1, y.max() + 1)
    )

    cropped.thumbnail((20, 20), Image.Resampling.LANCZOS)

    canvas = Image.new("L", (28, 28), 0)
    left = (28 - cropped.width) // 2
    top = (28 - cropped.height) // 2
    canvas.paste(cropped, (left, top))

    arr = np.array(canvas).astype("float32") / 255.0
    return arr.reshape(1, 784)


def predict_digit(image):
    try:
        if isinstance(image, dict):
            image = image.get("composite")

        processed = preprocess_sketch(image)
        probabilities = model.predict_proba(processed)[0]

        top3 = np.argsort(probabilities)[-3:][::-1]

        results = {
            str(int(i)): float(probabilities[i])
            for i in top3
        }

        return results, processed.reshape(28, 28)

    except gr.Error:
        raise
    except Exception:
        raise gr.Error(
            "Unable to process image. Please upload a clear digit."
        )


with gr.Blocks(title="VisionAI Digit Recognition") as demo:

    gr.Markdown("# VisionAI - Handwritten Digit Recognition")

    with gr.Tab("Draw a Digit"):
        sketch = gr.Sketchpad(
            label="Draw a digit",
            type="numpy",
            image_mode="RGB"
        )
        draw_button = gr.Button("Predict Digit")
        draw_result = gr.Label(num_top_classes=3)
        draw_preview = gr.Image()

        draw_button.click(
            predict_digit,
            inputs=sketch,
            outputs=[draw_result, draw_preview]
        )

    with gr.Tab("Upload an Image"):
        upload = gr.Image(
            label="Upload handwritten digit",
            type="numpy"
        )
        upload_button = gr.Button("Predict Uploaded Digit")
        upload_result = gr.Label(num_top_classes=3)
        upload_preview = gr.Image()

        upload_button.click(
            predict_digit,
            inputs=upload,
            outputs=[upload_result, upload_preview]
        )


if __name__ == "__main__":
    demo.launch(share=True)
