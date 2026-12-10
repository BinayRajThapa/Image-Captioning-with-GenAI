
import requests
from PIL import Image
from transformers import AutoProcessor, BlipForConditionalGeneration

# Load the pretrained processor and model
processor = AutoProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

# Load your image
img_path = "sample.jpg"

# Convert the image into RGB format
image = Image.open(img_path).convert("RGB")

# Prepare the image for the model
text = "the image of"
inputs = processor(
    images=image,
    text=text,
    return_tensors="pt"
)

# Generate a caption
outputs = model.generate(**inputs, max_length=50)

# Decode the generated tokens into text
caption = processor.decode(
    outputs[0],
    skip_special_tokens=True
)

# Print the caption
print(caption)
