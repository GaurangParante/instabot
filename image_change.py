from PIL import Image

def prepare_instagram_image(input_path, output_path):
    img = Image.open(input_path).convert("RGB")
    width, height = img.size
    ratio = width / height

    # Target: 4:5 portrait (best engagement)
    target_ratio = 4 / 5

    if ratio > target_ratio:
        # Too wide → crop width
        new_width = int(height * target_ratio)
        left = (width - new_width) // 2
        img = img.crop((left, 0, left + new_width, height))
    else:
        # Too tall → crop height
        new_height = int(width / target_ratio)
        top = (height - new_height) // 2
        img = img.crop((0, top, width, top + new_height))

    img = img.resize((1080, 1350), Image.LANCZOS)
    img.save(output_path, "JPEG", quality=95)

prepare_instagram_image("upload.jpeg", "image_ready.jpg")
