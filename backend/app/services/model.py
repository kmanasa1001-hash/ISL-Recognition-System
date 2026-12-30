import os
import json
import numpy as np
import torch
from torch import nn

class SignLSTM(nn.Module):
    def __init__(self, input_size=126, hidden=128, classes=2):
        super().__init__()
        self.lstm = nn.LSTM(input_size, hidden, num_layers=2,
                            batch_first=True, dropout=0.2, bidirectional=True)
        self.head = nn.Sequential(nn.LayerNorm(hidden * 2), nn.Linear(hidden * 2, classes))
    def forward(self, x):
        out, _ = self.lstm(x)
        return self.head(out[:, -1, :])

class Predictor:
    def __init__(self, model_path):
        self.model_path = model_path
        self.model = None
        self.labels = []
        self.device = "cpu"
        self._load()

    def _load(self):
        if not os.path.exists(self.model_path):
            return
        try:
            checkpoint = torch.load(self.model_path, map_location=self.device, weights_only=False)
            self.labels = checkpoint["labels"]
            self.model = SignLSTM(classes=len(self.labels))
            self.model.load_state_dict(checkpoint["state_dict"])
            self.model.eval()
        except Exception as exc:
            print(f"Model could not be loaded: {exc}")
            self.model = None

    @property
    def ready(self):
        return self.model is not None

    def predict(self, frames):
        if not self.ready:
            return {"model_ready": False, "message": "Train a model and place it at MODEL_PATH.", "label": None, "confidence": 0.0}
        x = torch.tensor(np.asarray(frames, dtype=np.float32)).unsqueeze(0)
        with torch.no_grad():
            probs = torch.softmax(self.model(x), dim=1)[0]
        idx = int(torch.argmax(probs))
        return {"model_ready": True, "label": self.labels[idx], "confidence": float(probs[idx])}
