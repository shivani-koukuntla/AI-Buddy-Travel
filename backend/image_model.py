import torch
from diffusers import StableDiffusionPipeline
import os

# Select device
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🚀 Using device: {device}")

# Use efficient dtype
dtype = torch.float16 if device == "cuda" else torch.float32

# Load model
print("⚙️ Starting to load Stable Diffusion pipeline...")

pipeline = StableDiffusionPipeline.from_pretrained(
    "CompVis/stable-diffusion-v1-4",
    torch_dtype=dtype
).to(device)

print("✅ Model loaded.")


# Reduce memory usage
pipeline.enable_attention_slicing()
print("📥 generate_image() called")
# Safe image generator
def generate_image(prompt, filename="generated.png"):
    try:
        print("📥 generate_image() called")
        prompt = prompt.strip()[:500]

        if not prompt:
            print("⚠️ Empty prompt received. Skipping.")
            return None

        print(f"🖼️ Generating image for: {prompt[:100]}...")

        image = pipeline(prompt, height=384, width=384).images[0]

        output_path = os.path.join("static", filename)
        print(f"📁 Saving to: {os.path.abspath(output_path)}")

        image.save(output_path)
        print(f"✅ Image saved to: {output_path}")

        return output_path

    except Exception as e:
        print(f"❌ Generation failed: {str(e)}")
        return None

