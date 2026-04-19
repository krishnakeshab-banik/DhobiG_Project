import torch
import torch.nn as nn
from torchvision import models
import os

_model = None

def get_model():
    global _model

    if _model is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

        # Use relative path to the model file
        path = os.path.join(os.path.dirname(__file__), 'best_model_version_1.pth')

        # 🔥 RECREATE EXACT ARCHITECTURE
        model = models.mobilenet_v2(pretrained=False)
        model.classifier[1] = nn.Linear(model.last_channel, 1)

        # 🔥 LOAD WEIGHTS
        state_dict = torch.load(path, map_location=device)
        model.load_state_dict(state_dict)

        # 🔥 FINAL SETUP
        model.to(device)
        model.eval()

        _model = model

    return _model