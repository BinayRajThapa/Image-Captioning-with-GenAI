import gradio as gr
import numpy as np
from PIL import Image
from transformers import AutoProcessor, BlipForConditionalGeneration

# Load the pretrained BLIP model
processor = AutoProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

# Generate captions for uploaded images
def caption_image(input_image: np.ndarray):
    image = Image.fromarray(input_image).convert("RGB")

    inputs = processor(images=image, return_tensors="pt")

    outputs = model.generate(**inputs, max_length=50)

    caption = processor.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return caption

# Create the Gradio interface
iface = gr.Interface(
    fn=caption_image,
    inputs=gr.Image(),
    outputs="text",
    title="Image Captioning",
    description="Upload an image and let AI generate a caption for it."
)

# Launch the application
iface.launch()