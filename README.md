# PlasticWatch AI — NOVA MINDS

**Tagline:** See the waste. Track the pattern. Improve the follow-up.

## Project summary
PlasticWatch AI is a focused campus/community pilot prototype for recording visible litter, identifying repeat-report locations, and supporting human-reviewed cleanup follow-up. A user uploads a spot photo, enters a location and area type, selects a human-assessed waste level, and saves a timestamped report. The dashboard groups reports by location and suggests review priority. The cleanup tab stores an after-photo and lets a reviewer mark the report as cleaned.

## Current implemented features
- Streamlit web application with three workflows: New Waste Report, Hotspot Dashboard, Cleanup Review.
- SQLite storage for reports and local uploaded images.
- Pretrained Ultralytics YOLOv8n (COCO) inference when a report is saved.
- Annotated detection preview and a table of selected supported classes.
- Repeat-location summary and rule-based review-priority suggestion.
- Before/after photo display and human-entered cleanup note/status.

## AI scope — read carefully
The current model is **YOLOv8n pretrained on COCO**, not a model trained specifically for plastic litter. The app retains detections for selected common COCO classes: `bottle`, `cup`, `bowl`, and `wine glass`. It may miss wrappers, bags, thin films, small or occluded litter, and other waste. It may also produce false positives. The confidence score is a model score, **not a verified accuracy percentage**. Do not claim that the system detects all plastic waste or has a measured accuracy unless a separate evaluation has been conducted.

The waste-level field is selected by the reporter. The cleanup comparison is for human review; it does not automatically prove that cleanup is complete.

## Tech stack
Python · Streamlit · Ultralytics YOLOv8n · PyTorch · Pillow · Pandas · SQLite

## Run locally (Windows PowerShell)
1. Extract this folder.
2. Open VS Code in this folder.
3. In the VS Code terminal run:
   ```powershell
   python -m pip install -r requirements.txt
   python -m streamlit run app.py
   ```
4. Open the Local URL printed by Streamlit.
5. On the first report submission, Ultralytics may download `yolov8n.pt`; keep the terminal open and allow internet access.

If you use a virtual environment:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Data files
The app creates `plasticwatch.db` and `uploads/` beside `app.py`. These are runtime data and are intentionally excluded from this source submission package. Back them up before replacing source files in an existing local project.

## Demo flow (about 2–3 minutes)
1. Introduce the recurring-litter problem in a bounded campus pilot.
2. Upload a sample litter photo and enter a campus-zone location.
3. Save the report; show the YOLO annotated image and detection table.
4. Open Hotspot Dashboard; show total/open/cleaned reports and repeat-location summary.
5. Open Cleanup Review; choose a report, add an after-photo and note, and optionally mark cleaned.
6. Explain the current model limits and the next validation step.

## Team
- Vikash Kumar Singh — Team lead
- Nitin Kumar — Team member
- Ratnesh Kumar — Team member

Confirm that these role labels accurately reflect each person's real contribution before submission.
