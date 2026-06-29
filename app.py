import torch
import gradio as gr
from diffusers import StableDiffusionPipeline
from transformers import CLIPProcessor, CLIPModel

# 1. Setup device and load models
device = "cuda" if torch.cuda.is_available() else "cpu"

print(# 2. Prompt engineering helper
def engineer_prompt(text):
    return f"High quality product photography of {text}, studio lighting, 4k, detailed"

# 3. Image generation logic
def generate_image(prompt):
    engineered_text = engineer_prompt(prompt)
    # Using safety checker default from runwayml pipeline
    result = pipe(engineered_text)
    
    if result.images and len(result.images) > 0:
        image = result.images[0]
    else:
        image = None
        
    return engineered_text, image

# 4. Gradio Interface Layout
demo = gr.Interface(
    fn=generate_image,
    inputs=gr.Textbox(
        label="Product Description", 
        placeholder="e.g., a sleek black wireless headphone"
    ),
    outputs=[
        gr.Textbox(label="Engineered Prompt"),
        gr.Image(label="Generated Image")
    ],
    title="AI Product Image Generator",
    description="Enter a simple product description to generate high-quality studio photography using Stable Diffusion v1-5."
)

# 5. Launch the application
if __name__ == "__main__":
    # Setting share=True allows you to generate a public link when running remotely
    demo.launch(share=True)
