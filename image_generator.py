from PIL import Image, ImageDraw

def generate_image(prompt, index):

    width = 600
    height = 400

    img = Image.new("RGB", (width, height), (240,240,240))
    draw = ImageDraw.Draw(img)

    text = prompt[:120]

    draw.text((50,180), text, fill=(0,0,0))

    path = f"static/images/scene_{index}.png"

    img.save(path)

    return path