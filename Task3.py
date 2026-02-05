import torch
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration

# 1. Load the Pre-trained Model and Processor
# We use BLIP, which is a state-of-the-art model for image-to-text tasks
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

def generate_caption(image_path):
    """
    Takes an image path, processes the pixels, and generates a text description.
    """
    try:
        # Load and convert image to RGB
        raw_image = Image.open(image_path).convert('RGB')

        # Pre-process the image for the model
        inputs = processor(raw_image, return_tensors="pt")

        # Generate the caption using the model's 'generate' function
        # max_new_tokens limits the length of the sentence
        out = model.generate(**inputs, max_new_tokens=50)

        # Decode the tokens back into a human-readable string
        caption = processor.decode(out[0], skip_special_tokens=True)
        
        return caption.capitalize()

    except Exception as e:
        return f"Error: {e}"

# --- Execution ---
# Replace 'image.jpg' with the actual path to an image file on your computer
print("--- Image Captioning AI ---")
image_file = "image.jpg"  # Ensure you have an image in the same directory!
print(f"Processing: {image_file}...")

caption = generate_caption(image_file)
print(f"\nGenerated Caption: {caption}")