import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers.api import router, set_predictor
from app.services.model import Predictor\nfrom app.services.history import init_db

app = FastAPI(title="ISL Sign Language Translator API", version="1.0.0")
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])
app.include_router(router)

@app.on_event("startup")
def startup():
    set_predictor(Predictor(os.getenv("MODEL_PATH","app/models/isl_lstm.pt")))

@app.get("/health")
def health():
    from app.routers.api import predictor
    return {"status":"ok", "model_ready": bool(predictor and predictor.ready)}
