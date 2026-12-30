# ISL Sign Language Translator (Web + Android)

An educational starter implementation for Indian Sign Language (ISL):
- React web interface: camera capture in short segments, video upload, text-to-sign phrase cards.
- FastAPI backend: prediction API, video upload inference, phrase lookup, health check and SQLite prediction history.
- MediaPipe landmark extraction + trainable sequence classifier.
- Flutter Android starter: camera/upload-ready UI and API client.

## Important scope and limitations
This is a runnable **MVP starter project**, not a validated general-purpose ISL translator.
The included model begins as an untrained placeholder. Train it with correctly labelled,
consented ISL video clips before expecting useful predictions. The included text-to-sign
feature is a curated phrase/word visual dictionary, not generative sign-language synthesis.
ISL uses grammar, facial expression, body movement and context; isolated word classification
does not equal continuous sentence translation. Work with Deaf ISL users/interpreters to
validate vocabulary, glosses, grammar and usability. Do not present predictions as authoritative.

## Requirements
- Python 3.10 or 3.11
- Node.js 20+
- Flutter stable + Android Studio (for Android)
- Webcam for live mode

## 1. Backend setup (Windows PowerShell)
```powershell
cd backend
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```
Backend: http://127.0.0.1:8000
Swagger API docs: http://127.0.0.1:8000/docs

Linux/macOS:
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## 2. Web setup
Open a second terminal:
```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```
Open the Vite URL (usually http://localhost:5173). For webcam access, use localhost or HTTPS.
Set `VITE_API_URL=http://127.0.0.1:8000` in `frontend/.env`.

## 3. Android setup
Install Flutter and Android Studio, then:
```bash
cd mobile
flutter pub get
```
Set API base URL in `mobile/lib/services/api_service.dart`.
- Android emulator: `http://10.0.2.2:8000`
- Physical phone: use your computer's LAN IP, e.g. `http://192.168.1.10:8000`; both devices must share Wi-Fi.
Run:
```bash
flutter run
```
For Android camera permission, add camera permission to `android/app/src/main/AndroidManifest.xml` after creating platform files with `flutter create .`:
```xml
<uses-permission android:name="android.permission.CAMERA" />
<uses-permission android:name="android.permission.INTERNET" />
```
Use HTTPS for deployed apps. Do not ship an open HTTP API.

## 4. Train a model
Prepare a folder dataset:
```text
backend/training/data/
  HELLO/
    signer01_001.mp4
    signer02_001.mp4
  THANK_YOU/
    signer01_001.mp4
  HELP/
    signer01_001.mp4
```
Each folder name is the class label. Aim for multiple signers, backgrounds, lighting conditions,
camera angles and repetitions. Obtain informed consent and permission for every recording.
Avoid train/test leakage: split by signer, not random adjacent clips.

Run:
```bash
cd backend
python training/extract_landmarks.py --input training/data --output training/features.npz
python training/train_lstm.py --data training/features.npz --output app/models/isl_lstm.pt
```
The extraction script samples 30 frames and extracts 126 hand x/y/z values per frame
(21 landmarks x 3 per hand). This baseline is for isolated two-hand gestures; it does not
capture facial grammar or full-body information. Extend it with MediaPipe Holistic for
sentence-level research.

Prediction history is stored locally in SQLite (`backend/isl_history.db`) after the first successful inference.\nThe history endpoint is `GET /api/v1/history`. This starter has no user accounts or multi-user authorization;\ndo not deploy it with private user data until authentication, authorization and retention controls are added.\n\n## 5. API endpoints
- `GET /health`
- `GET /api/v1/signs` - supported phrase dictionary
- `POST /api/v1/predict` - JSON sequence of landmark frames
- `POST /api/v1/predict-video` - upload a video for server-side extraction
- `GET /api/v1/phrase/{phrase}` - curated text-to-sign reference

`POST /predict` expects:
```json
{"frames": [[0.1, 0.2], ...]}
```
Each frame must contain 126 numeric features. `frames` contains up to 30 frames;
missing frames are padded. Until a trained model is installed, API returns `model_ready:false`.

## Dataset and learning resources
See `docs/DATASETS.md`. Verify each dataset's licence, terms, intended research use,
and consent requirements before downloading or redistributing it.

## Suggested development milestones
1. Run backend health endpoint and React web app.
2. Verify camera permissions and landmark extraction.
3. Record an initial vocabulary with ISL signers.
4. Train and evaluate the isolated-sign baseline.
5. Add signer-independent testing and confusion matrix.
6. Add Flutter on-device inference (TFLite/ONNX) for offline mode.
7. Expand to Holistic landmarks, facial features, temporal segmentation and ISL grammar with expert review.
