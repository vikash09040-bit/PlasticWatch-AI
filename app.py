from pathlib import Path
from datetime import datetime
import sqlite3
import uuid
import json

import pandas as pd
import streamlit as st
from PIL import Image

# YOLO is loaded only when a report is submitted, so the dashboard can still open
# if the model has not downloaded yet.

# -------------------- APP CONFIG --------------------
APP_DIR = Path(__file__).resolve().parent
DB_PATH = APP_DIR / "plasticwatch.db"
UPLOAD_DIR = APP_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="PlasticWatch AI | Nova Minds",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -------------------- READABLE THEME --------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"], [data-testid="stAppViewContainer"] {
        font-family: 'Inter', Arial, sans-serif !important;
    }
    .stApp { background: #f3f6fb; color: #172b3a; }
    [data-testid="stHeader"] { background: rgba(243,246,251,.95); }
    [data-testid="stAppViewContainer"] .main .block-container {
        max-width: 1440px; padding-top: 1.6rem; padding-bottom: 3rem;
    }
    h1, h2, h3, h4, p, label, span, div {
        color: inherit;
    }
    h1, h2, h3 { color: #15324a !important; font-weight: 750 !important; }
    p, label, .stMarkdown, [data-testid="stCaptionContainer"] {
        color: #263d52;
    }
    .hero {
        background: linear-gradient(115deg, #10283d, #10515a);
        padding: 30px 34px; border-radius: 18px; margin-bottom: 18px;
        color: #ffffff !important; box-shadow: 0 8px 24px rgba(16,40,61,.12);
    }
    .hero h1, .hero p, .hero strong { color: #ffffff !important; }
    .hero h1 { font-size: 2.15rem; margin: 0 0 8px 0; }
    .hero p { margin: 5px 0; font-size: 1rem; }
    .notice {
        background: #e6f0f8; border-left: 5px solid #2878a5;
        padding: 13px 16px; border-radius: 8px; color: #17354d !important;
        margin: 12px 0 20px 0;
    }
    div[data-testid="stMetric"] {
        background: #ffffff; border: 1px solid #d9e2ec; border-radius: 13px;
        padding: 15px 18px; box-shadow: 0 3px 12px rgba(20,45,70,.04);
    }
    div[data-testid="stMetricLabel"] p { color: #40576b !important; font-weight: 600; }
    div[data-testid="stMetricValue"] { color: #15324a !important; }
    .stButton > button, .stFormSubmitButton > button {
        background: #176b72 !important; color: #ffffff !important;
        border: 0 !important; border-radius: 9px !important;
        font-weight: 650 !important; min-height: 2.7rem;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        background: #10545a !important; color: #ffffff !important;
    }
    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div,
    [data-baseweb="select"] > div {
        background: #ffffff !important;
        border: 1px solid #b8c7d6 !important;
        border-radius: 8px !important;
    }
    [data-testid="stFileUploader"] section {
        background: #ffffff; border: 1px dashed #91a8bb; border-radius: 10px;
    }
    [data-testid="stFileUploader"] * { color: #20394e !important; }
    [data-testid="stTabs"] button {
        color: #23445c !important; font-weight: 650 !important;
    }
    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #0d6970 !important; border-bottom-color: #0d6970 !important;
    }
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        background: #ffffff; border-radius: 10px; overflow: hidden;
    }
    /* Clean, single-layer Streamlit alert cards (no nested inner boxes). */
    [data-testid="stAlert"] {
        background: #eaf2f9 !important;
        color: #17354d !important;
        border: 1px solid #c7d8e7 !important;
        border-left: 4px solid #2878a5 !important;
        border-radius: 10px !important;
        padding: 12px 16px !important;
        box-shadow: none !important;
    }
    [data-testid="stAlert"] > div,
    [data-testid="stAlert"] [data-testid="stMarkdownContainer"],
    [data-testid="stAlert"] [data-testid="stMarkdownContainer"] > div {
        background: transparent !important;
        border: 0 !important;
        outline: 0 !important;
        box-shadow: none !important;
        border-radius: 0 !important;
        padding-top: 0 !important;
        padding-bottom: 0 !important;
    }
    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] div,
    [data-testid="stAlert"] li {
        color: #17354d !important;
        opacity: 1 !important;
    }
    [data-testid="stAlert"] svg {
        color: #2878a5 !important;
        fill: #2878a5 !important;
    }
    [data-testid="stAlert"] a { color: #075985 !important; }

    /* Make placeholders readable instead of near-white. */
    input::placeholder,
    textarea::placeholder,
    [data-baseweb="textarea"] textarea::placeholder {
        color: #718096 !important;
        -webkit-text-fill-color: #718096 !important;
        opacity: 1 !important;
    }
    input, textarea {
        color: #172b3a !important;
        -webkit-text-fill-color: #172b3a !important;
        caret-color: #176b72 !important;
    }
    [data-baseweb="select"] *,
    [data-baseweb="input"] *,
    [data-baseweb="textarea"] * {
        color: #172b3a !important;
    }
    [data-baseweb="select"] [data-testid="stMarkdownContainer"] {
        color: #172b3a !important;
    }
    /* Avoid unwanted inner borders around form controls. */
    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div,
    [data-baseweb="select"] > div {
        box-shadow: none !important;
    }
    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea {
        background: #ffffff !important;
        border: 0 !important;
    }
        .stException, [data-testid="stException"] {
        background: #fff1f0 !important; color: #7f1d1d !important;
    }
    .stException *, [data-testid="stException"] * { color: #7f1d1d !important; }
    .small-note { color: #52687b !important; font-size: .9rem; }
    hr { border-color: #d5dee8; }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------- DATABASE --------------------
def connect_db():
    con = sqlite3.connect(DB_PATH, check_same_thread=False)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    con = connect_db()
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location TEXT NOT NULL,
            area_type TEXT NOT NULL,
            waste_level TEXT NOT NULL,
            observation TEXT,
            reported_at TEXT NOT NULL,
            photo_path TEXT,
            status TEXT NOT NULL DEFAULT 'Open',
            after_photo_path TEXT,
            cleanup_note TEXT,
            cleaned_at TEXT,
            detections TEXT,
            detection_image_path TEXT
        )
        """
    )
    # Add fields safely if an earlier version of the app created the table.
    existing = {row["name"] for row in con.execute("PRAGMA table_info(reports)").fetchall()}
    additions = {
        "observation": "TEXT",
        "reported_at": "TEXT",
        "photo_path": "TEXT",
        "status": "TEXT DEFAULT 'Open'",
        "after_photo_path": "TEXT",
        "cleanup_note": "TEXT",
        "cleaned_at": "TEXT",
        "detections": "TEXT",
        "detection_image_path": "TEXT",
    }
    for column, datatype in additions.items():
        if column not in existing:
            con.execute(f"ALTER TABLE reports ADD COLUMN {column} {datatype}")
    con.commit()
    con.close()


def get_reports():
    con = connect_db()
    rows = con.execute("SELECT * FROM reports ORDER BY id DESC").fetchall()
    con.close()
    return [dict(row) for row in rows]


def save_upload(uploaded_file, prefix):
    if uploaded_file is None:
        return None
    suffix = Path(uploaded_file.name).suffix.lower()
    if suffix not in {".jpg", ".jpeg", ".png", ".webp"}:
        suffix = ".jpg"
    filename = f"{prefix}_{uuid.uuid4().hex}{suffix}"
    destination = UPLOAD_DIR / filename
    image = Image.open(uploaded_file).convert("RGB")
    image.save(destination, quality=88)
    return str(destination)


def image_if_exists(path, caption=None):
    if path and Path(path).exists():
        st.image(path, caption=caption, use_container_width=True)
    else:
        st.info("No photo available for this report.")


@st.cache_resource(show_spinner="Loading YOLO model (first run may download weights)...")
def load_yolo_model():
    from ultralytics import YOLO
    return YOLO("yolov8n.pt")


def run_waste_detection(image_path):
    """Detect common visible objects supported by the pretrained COCO model.
    This is a demo detector, not a plastic-specific or wrapper detector.
    """
    model = load_yolo_model()
    results = model.predict(source=image_path, conf=0.25, verbose=False)
    result = results[0]
    annotated = Image.fromarray(result.plot()[:, :, ::-1])
    annotated_path = UPLOAD_DIR / f"detected_{uuid.uuid4().hex}.jpg"
    annotated.save(annotated_path, quality=90)

    names = model.names
    supported = {"bottle", "cup", "bowl", "wine glass"}
    detections = []
    for box in result.boxes:
        class_id = int(box.cls[0].item())
        label = names[class_id]
        if label in supported:
            detections.append({
                "object": label,
                "confidence": round(float(box.conf[0].item()) * 100, 1),
            })
    return str(annotated_path), detections


init_db()

# -------------------- HEADER --------------------
st.markdown(
    """
    <div class="hero">
        <h1>♻️ PlasticWatch AI</h1>
        <p>See the waste. Track the pattern. Improve the follow-up.</p>
        <p><strong>NOVA MINDS</strong> · Vikash Kumar Singh · Nitin Kumar · Ratnesh Kumar</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="notice"><strong>Prototype status:</strong> location-based reporting, YOLO-assisted detection of selected common objects, repeat-location tracking and human-reviewed cleanup follow-up are integrated. The pretrained model is not plastic-waste-specific and has not been validated as a complete litter detector.</div>',
    unsafe_allow_html=True,
)

# -------------------- TABS --------------------
tab_report, tab_dashboard, tab_cleanup = st.tabs(
    ["➕  New waste report", "📊  Hotspot dashboard", "🧹  Cleanup review"]
)

# ==================== NEW REPORT ====================
with tab_report:
    st.header("Create a location-based waste report")
    with st.form("new_report_form", clear_on_submit=True):
        left, right = st.columns([1, 1], gap="large")
        with left:
            photo = st.file_uploader(
                "Upload a photo of the spot",
                type=["jpg", "jpeg", "png", "webp"],
                help="Use a clear photo of the waste area. Avoid people, faces and personal information.",
            )
            if photo:
                st.image(photo, caption="Photo preview", use_container_width=True)
        with right:
            location = st.text_input(
                "Location / campus zone",
                placeholder="e.g. VGU College Block B - Canteen side",
            )
            area_type = st.selectbox(
                "Area type",
                [
                    "Campus walkway",
                    "Canteen / food court",
                    "Parking area",
                    "Garden / open area",
                    "Classroom block",
                    "Roadside",
                    "Drain / water channel",
                    "Other",
                ],
            )
            waste_level = st.select_slider(
                "Visible waste level (human-assessed)",
                options=["Low", "Medium", "High"],
                value="Low",
            )
            observation = st.text_area(
                "Short observation",
                placeholder="Describe what is visible, e.g. plastic bottles and food wrappers near the bin.",
                height=105,
            )
        st.caption("Waste level is reporter-assessed. YOLO checks selected common object classes (such as bottles and cups); wrappers and other litter may be missed.")
        submitted = st.form_submit_button("Save waste report", use_container_width=True)

    if submitted:
        if not location.strip():
            st.error("Please enter the location before saving.")
        elif photo is None:
            st.error("Please upload a spot photo before saving.")
        else:
            try:
                photo_path = save_upload(photo, "before")
                detection_path = None
                detections = []
                detection_error = None
                try:
                    detection_path, detections = run_waste_detection(photo_path)
                except Exception as model_exc:
                    detection_error = str(model_exc)

                con = connect_db()
                con.execute(
                    """
                    INSERT INTO reports
                    (location, area_type, waste_level, observation, reported_at, photo_path, status,
                     detections, detection_image_path)
                    VALUES (?, ?, ?, ?, ?, ?, 'Open', ?, ?)
                    """,
                    (
                        location.strip(),
                        area_type,
                        waste_level,
                        observation.strip(),
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        photo_path,
                        json.dumps(detections),
                        detection_path,
                    ),
                )
                con.commit()
                con.close()
                st.success("Waste report saved successfully.")
                if detection_error:
                    st.warning(f"Report saved, but AI detection could not run: {detection_error}")
                elif detections:
                    st.info(f"YOLO detected {len(detections)} supported object(s): " + ", ".join(d['object'] for d in detections))
                else:
                    st.info("YOLO ran, but did not detect supported bottle/cup/bowl objects in this image. This does not mean the image is waste-free.")
                st.rerun()
            except Exception as exc:
                st.error(f"Could not save the report: {exc}")

# ==================== HOTSPOT DASHBOARD ====================
with tab_dashboard:
    st.header("Location history and recurring reports")
    reports = get_reports()

    if not reports:
        st.info("No reports yet. Add a sample report from the first tab to populate the dashboard.")
    else:
        df = pd.DataFrame(reports)
        total = len(df)
        open_count = int((df["status"].fillna("Open") != "Cleaned").sum())
        cleaned_count = int((df["status"].fillna("Open") == "Cleaned").sum())
        locations_count = int(df["location"].nunique())

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total reports", total)
        m2.metric("Open reports", open_count)
        m3.metric("Cleaned reports", cleaned_count)
        m4.metric("Reported locations", locations_count)

        st.subheader("Repeat-hotspot summary")
        summary = (
            df.groupby("location", dropna=False)
            .agg(
                reports=("id", "count"),
                latest_report=("reported_at", "max"),
                highest_level=("waste_level", lambda s: max(s, key=lambda x: {"Low": 1, "Medium": 2, "High": 3}.get(str(x), 0))),
                open_reports=("status", lambda s: int((s.fillna("Open") != "Cleaned").sum())),
            )
            .reset_index()
        )
        summary["Suggested review priority"] = summary.apply(
            lambda row: "High" if row["reports"] >= 3 or row["highest_level"] == "High"
            else ("Medium" if row["reports"] == 2 or row["highest_level"] == "Medium" else "Routine"),
            axis=1,
        )
        summary = summary.sort_values(["reports", "open_reports"], ascending=False)
        st.dataframe(summary, use_container_width=True, hide_index=True)

        st.subheader("All submitted reports")
        display_cols = ["id", "location", "area_type", "waste_level", "reported_at", "status"]
        st.dataframe(
            df[display_cols].rename(
                columns={
                    "id": "Report ID",
                    "location": "Location",
                    "area_type": "Area type",
                    "waste_level": "Waste level",
                    "reported_at": "Reported at",
                    "status": "Status",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

        st.subheader("Report photo details")
        selected_id = st.selectbox("Choose a report to inspect", [r["id"] for r in reports])
        selected = next(r for r in reports if r["id"] == selected_id)
        st.write(f"**Location:** {selected['location']}  ·  **Level:** {selected['waste_level']}  ·  **Status:** {selected['status'] or 'Open'}")
        if selected.get("observation"):
            st.write(f"**Observation:** {selected['observation']}")
        image_if_exists(selected.get("photo_path"), "Original spot photo")
        if selected.get("detection_image_path"):
            st.subheader("YOLO detection preview")
            image_if_exists(selected.get("detection_image_path"), "Objects detected by pretrained YOLO")
        raw_detections = selected.get("detections")
        if raw_detections:
            try:
                parsed = json.loads(raw_detections)
                if parsed:
                    st.dataframe(pd.DataFrame(parsed).rename(columns={"object": "Detected object", "confidence": "Confidence (%)"}), use_container_width=True, hide_index=True)
                else:
                    st.info("No supported bottle/cup/bowl objects detected in this photo.")
            except Exception:
                pass

# ==================== CLEANUP REVIEW ====================
with tab_cleanup:
    st.header("Before-and-after cleanup review")
    reports = get_reports()
    if not reports:
        st.info("Create a waste report first. It will appear here for cleanup review.")
    else:
        report_options = {f"Report #{r['id']} · {r['location']} · {r['reported_at']}": r for r in reports}
        selected_label = st.selectbox("Choose report ID", list(report_options.keys()))
        selected = report_options[selected_label]

        st.write(
            f"**Location:** {selected['location']}  |  "
            f"**Reported:** {selected['reported_at']}  |  "
            f"**Status:** {selected.get('status') or 'Open'}"
        )
        before_col, after_col = st.columns(2, gap="large")
        with before_col:
            st.subheader("Before / original report")
            image_if_exists(selected.get("photo_path"), "Original report photo")
        with after_col:
            st.subheader("After / cleanup photo")
            if selected.get("after_photo_path"):
                image_if_exists(selected.get("after_photo_path"), "Cleanup review photo")
            else:
                st.info("No cleanup photo has been added yet.")

        st.divider()
        st.subheader("Submit cleanup review")
        with st.form("cleanup_form", clear_on_submit=True):
            after_photo = st.file_uploader(
                "Upload after-cleanup photo",
                type=["jpg", "jpeg", "png", "webp"],
                key="cleanup_after_photo",
            )
            cleanup_note = st.text_area(
                "Cleanup observation",
                placeholder="Describe what changed. Try to take the after photo from a similar angle.",
            )
            mark_cleaned = st.checkbox("Mark this report as cleaned")
            cleanup_submitted = st.form_submit_button("Save cleanup review", use_container_width=True)

        if cleanup_submitted:
            if after_photo is None:
                st.error("Please upload an after-cleanup photo.")
            else:
                try:
                    after_path = save_upload(after_photo, "after")
                    new_status = "Cleaned" if mark_cleaned else "Open"
                    con = connect_db()
                    con.execute(
                        """
                        UPDATE reports
                        SET after_photo_path = ?, cleanup_note = ?, status = ?, cleaned_at = ?
                        WHERE id = ?
                        """,
                        (
                            after_path,
                            cleanup_note.strip(),
                            new_status,
                            datetime.now().strftime("%Y-%m-%d %H:%M:%S") if mark_cleaned else None,
                            selected["id"],
                        ),
                    )
                    con.commit()
                    con.close()
                    st.success("Cleanup review saved.")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Could not save cleanup review: {exc}")

        st.caption(
            "Note: before/after photos support a manual review only. Different camera angles, lighting or "
            "weather can affect comparison; this prototype does not automatically prove that cleanup is complete."
        )

# -------------------- FOOTER --------------------
st.divider()
st.markdown("**Built by NOVA MINDS** · Prototype for a focused campus / community pilot.")
st.markdown(
    '<p class="small-note">This prototype does not connect to municipal systems or claim city-wide deployment. '
    'The integrated pretrained YOLO model detects only selected common COCO objects (for example bottles and cups); '
    'it is not trained specifically for plastic waste and requires validation before performance claims.</p>',
    unsafe_allow_html=True,
)
