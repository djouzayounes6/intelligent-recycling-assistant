"""Waste category classifier with a compact CNN."""
import torch
from torch import nn
from PIL import Image
from torchvision import transforms

CATEGORIES = ["plastic", "paper", "glass", "metal", "organic", "electronic"]


class WasteClassifier:
    def __init__(self, weights=None):
        self.model = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Flatten(), nn.Linear(32 * 56 * 56, len(CATEGORIES)),
        )
        if weights:
            self.model.load_state_dict(torch.load(weights, map_location="cpu"))
        self.model.eval()
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)), transforms.ToTensor()])

    def predict(self, image):
        if isinstance(image, str):
            image = Image.open(image).convert("RGB")
        tensor = self.transform(image).unsqueeze(0)
        with torch.no_grad():
            logits = self.model(tensor)
        index = int(logits.argmax(dim=-1))
        return CATEGORIES[index], float(logits.softmax(dim=-1)[0, index])
