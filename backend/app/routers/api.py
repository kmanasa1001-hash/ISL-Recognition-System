import os, tempfile
import numpy as np
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from app.services.landmarks import video_to_sequence, FEATURES, FRAMES
from app.services.history import save_prediction, get_history

router = APIRouter(prefix="/api/v1")
predictor = None

SIGNS = {
 "HELLO": {"english": "Hello", "description": "Greeting sign. Use a validated ISL reference video.", "video_url": None},
 "THANK_YOU": {"english": "Thank you", "description": "Expression of thanks. Use a validated ISL reference video.", "video_url": None},
 "HELP": {"english": "Help", "description": "Request assistance. Use a validated ISL reference video.", "video_url": None},
 "YES": {"english": "Yes", "description": "Affirmation. Use a validated ISL reference video.", "video_url": None},
 "NO": {"english": "No", "description": "Negation. Use a validated ISL reference video.", "video_url": None}
}

class PredictRequest(BaseModel):
    frames: list[list[float]] = Field(min_length=1, max_length=30)

@router.get("/history")\ndef history():\n    return get_history()\n\n@router.get("/signs")
def signs():
    return [{"gloss": k, **v} for k,v in SIGNS.items()]

@router.get("/phrase/{phrase}")
def phrase(phrase: str):
    key = phrase.strip().upper().replace(" ", "_")
    if key not in SIGNS:
        raise HTTPException(404, "No curated sign reference for this phrase yet.")
    return {"gloss": key, **SIGNS[key]}

@router.post("/predict")
def predict(payload: PredictRequest):
    frames = np.asarray(payload.frames, dtype=np.float32)
    if frames.ndim != 2 or frames.shape[1] != FEATURES:
        raise HTTPException(422, f"Each frame must contain exactly {FEATURES} features.")
    if len(frames) > FRAMES:
        frames = frames[:FRAMES]
    if len(frames) < FRAMES:
        frames = np.vstack([frames, np.repeat(frames[-1][None,:], FRAMES-len(frames), axis=0)])
    result = predictor.predict(frames)\n    if result.get('model_ready') and result.get('label'):\n        save_prediction(result['label'], result['confidence'], 'landmarks')\n    return result

@router.post("/predict-video")
async def predict_video(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith((".mp4",".mov",".avi",".mkv",".webm")):
        raise HTTPException(400, "Upload an MP4, MOV, AVI, MKV or WEBM video.")
    data = await file.read()
    max_bytes = int(os.getenv("MAX_UPLOAD_MB","80")) * 1024 * 1024
    if len(data) > max_bytes:
        raise HTTPException(413, "Video exceeds upload size limit.")
    suffix = os.path.splitext(file.filename)[1] or ".mp4"
    path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(data); path = tmp.name
        seq = video_to_sequence(path)
        result = predictor.predict(seq)
        return result
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    finally:
        if path and os.path.exists(path): os.remove(path)

def set_predictor(value):
    global predictor
    predictor = value
