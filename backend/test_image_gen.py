from image_model import generate_image

image = generate_image("A peaceful village in Himachal Pradesh surrounded by snow mountains")
if image:
    with open("test_image.png", "wb") as f:
        f.write(image.read())
    print("✅ Image saved as test_image.png")
else:
    print("❌ Image generation failed")


