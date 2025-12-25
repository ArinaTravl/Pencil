import torch
import clip
from PIL import Image

device = "cuda" if torch.cuda.is_available() else "cpu"

model, preprocess = clip.load("ViT-B/32", device=device)

def is_pencil(image_path):
    image = preprocess(Image.open(image_path)).unsqueeze(0).to(device)

    text = clip.tokenize(["a pencil", "not a pencil"]).to(device)

    with torch.no_grad():
        image_features = model.encode_image(image)
        text_features = model.encode_text(text)

        similarity = (image_features @ text_features.T).softmax(dim=-1)

    return similarity[0][0].item() > 0.5

path = input("Enter image path: ")

if is_pencil(path):
    print("✅ Pencil detected")
else:
    print("❌ Not a pencil")
