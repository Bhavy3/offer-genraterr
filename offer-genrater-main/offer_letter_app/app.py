import streamlit as st
import csv
import datetime
import html
import io
import json
import os
import re
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys

st.set_page_config(page_title="Vibrant Offer Letter", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Inter:wght@400;500;700&display=swap');

    :root {
        --bg-deep: #050510;
        --glass-bg: rgba(13, 14, 38, 0.45);
        --glass-border: rgba(255, 255, 255, 0.08);
        --accent-cyan: #00f2fe;
        --accent-pink: #fa709a;
        --accent-purple: #c471ed;
        --text-main: #ffffff;
        --text-muted: #a0aec0;
    }

    /* Immersive Dark Website Background */
    .stApp {
        font-family: 'Inter', sans-serif;
        background-color: var(--bg-deep);
        background-image: 
            radial-gradient(ellipse at top left, rgba(250, 112, 154, 0.15), transparent 40%),
            radial-gradient(ellipse at bottom right, rgba(0, 242, 254, 0.15), transparent 40%),
            radial-gradient(circle at 50% 50%, rgba(196, 113, 237, 0.1), transparent 50%);
        background-attachment: fixed;
        color: var(--text-main);
    }

    [data-testid="stSidebar"] {
        background: rgba(5, 5, 16, 0.8) !important;
        backdrop-filter: blur(25px);
        -webkit-backdrop-filter: blur(25px);
        border-right: 1px solid var(--glass-border);
    }

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2.5rem;
    }

    h1, h2, h3, h4, h5, h6, .hero-title {
        font-family: 'Outfit', sans-serif !important;
    }

    /* Premium Glass Cards */
    .hero-card, .glass-card {
        background: var(--glass-bg);
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        border: 1px solid var(--glass-border);
        border-radius: 24px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
        padding: 2rem;
        margin-bottom: 1.5rem;
        transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .hero-card:hover, .glass-card:hover {
        transform: translateY(-5px);
        border: 1px solid rgba(0, 242, 254, 0.3);
        box-shadow: 0 15px 50px rgba(0, 242, 254, 0.15);
    }

    .hero-badge {
        display: inline-block;
        border-radius: 999px;
        padding: 0.5rem 1rem;
        background: rgba(250, 112, 154, 0.15);
        border: 1px solid rgba(250, 112, 154, 0.4);
        color: #ff9a9e;
        font-family: 'Outfit', sans-serif;
        font-size: 0.85rem;
        font-weight: 600;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }

    .hero-title {
        font-size: 3.2rem !important;
        font-weight: 800 !important;
        background: linear-gradient(to right, #fff, var(--accent-cyan));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.8rem !important;
        line-height: 1.1 !important;
    }

    .hero-subtitle {
        color: var(--text-muted) !important;
        font-size: 1.15rem !important;
        line-height: 1.7 !important;
        max-width: 80%;
    }

    /* Metric Boxes */
    .metric-box {
        background: rgba(20, 22, 50, 0.5);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        position: relative;
        overflow: hidden;
        transition: all 0.3s ease;
    }

    .metric-box::before {
        content: '';
        position: absolute;
        top: 0; left: 0; width: 4px; height: 100%;
        background: linear-gradient(to bottom, var(--accent-cyan), var(--accent-purple));
    }

    .metric-box:hover {
        transform: scale(1.02);
        background: rgba(20, 22, 50, 0.8);
        box-shadow: 0 0 30px rgba(196, 113, 237, 0.2);
    }

    .metric-label { 
        color: #8b9eb3; 
        font-size: 0.85rem; 
        text-transform: uppercase; 
        letter-spacing: 0.1em;
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
    }
    .metric-value { 
        color: #ffffff; 
        font-size: 1.8rem; 
        font-weight: 800; 
        font-family: 'Outfit', sans-serif;
        text-shadow: 0 0 15px rgba(0, 242, 254, 0.5);
    }

    /* Inputs */
    .stTextInput > div > div > input,
    .stDateInput > div > div > input {
        background-color: rgba(10, 11, 26, 0.7) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: #fff !important;
        border-radius: 12px !important;
        padding: 0.7rem !important;
        font-family: 'Inter', sans-serif !important;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus,
    .stDateInput > div > div > input:focus {
        border-color: var(--accent-cyan) !important;
        box-shadow: 0 0 15px rgba(0, 242, 254, 0.3) !important;
    }

    /* Vibrant Buttons */
    .stButton > button {
        background: linear-gradient(135deg, var(--accent-purple) 0%, var(--accent-cyan) 100%) !important;
        border: none !important;
        color: white !important;
        border-radius: 14px !important;
        padding: 0.8rem 1.5rem !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        letter-spacing: 0.05em !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 10px 20px rgba(0, 242, 254, 0.3) !important;
        text-transform: uppercase;
        width: 100%;
    }

    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 15px 30px rgba(0, 242, 254, 0.5) !important;
        background: linear-gradient(135deg, var(--accent-cyan) 0%, var(--accent-purple) 100%) !important;
    }

    /* Radio Buttons Container */
    div[role="radiogroup"] {
        background: rgba(10, 11, 26, 0.5);
        padding: 20px;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }

    /* Alerts and Dataframes */
    div[data-testid="stAlert"] > div { 
        background: rgba(10, 11, 26, 0.8);
        backdrop-filter: blur(15px);
        border-radius: 16px; 
        border: 1px solid rgba(250, 112, 154, 0.3); 
    }
    
    [data-testid="stDataFrame"] {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(255, 255, 255, 0.08);
        background: rgba(10, 11, 26, 0.5);
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-card">
  <div class="hero-badge">Premium Offer Letter Studio</div>
  <div class="hero-title">Create refined internship offers in minutes</div>
  <div class="hero-subtitle">Generate polished offer letters, store candidate records, and search them instantly by name or enrollment number.</div>
</div>
""", unsafe_allow_html=True)

col_a, col_b, col_c = st.columns(3)
with col_a:
    st.markdown("<div class='metric-box'><div class='metric-label'>Template</div><div class='metric-value'>DOCX-based</div></div>", unsafe_allow_html=True)
with col_b:
    st.markdown("<div class='metric-box'><div class='metric-label'>Search</div><div class='metric-value'>By name / ENO</div></div>", unsafe_allow_html=True)
with col_c:
    st.markdown("<div class='metric-box'><div class='metric-label'>Exports</div><div class='metric-value'>PDF + DOCX</div></div>", unsafe_allow_html=True)

main_left, _ = st.columns([1.15, 0.85])
with main_left:
    st.markdown("""
    <div class='glass-card'>
      <h3 style='margin-top:0;'>Generation Workspace</h3>
      <p style='color:#bfd2ea;'>Use the sidebar to enter candidate details, upload a custom template, and generate a refined offer letter instantly.</p>
    </div>
    """, unsafe_allow_html=True)

# ===================== DEFAULT TEMPLATE =====================
IS_FROZEN = getattr(sys, "frozen", False)
BASE_DIR = sys._MEIPASS if IS_FROZEN else os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.dirname(sys.executable) if IS_FROZEN else os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, os.pardir))

def _resolve_template(filename):
    for folder in (BASE_DIR, ROOT_DIR, DATA_DIR):
        candidate = os.path.join(folder, filename)
        if os.path.exists(candidate):
            return candidate
    return os.path.join(ROOT_DIR, filename)

DEFAULT_TEMPLATE_PATH = _resolve_template("ALAN BIJO VARGHESE.docx")
CONFIRMATION_TEMPLATE_PATH = _resolve_template("_Vibrant tech lab - kishan , hetansh.docx")
COMPLETION_TEMPLATE_PATH = _resolve_template("Chaitya shah  comp.docx")
NEP_OFFER_TEMPLATE_PATH = _resolve_template("Patel Het AshokKumar offer .docx")
HISTORY_FILE = os.path.join(DATA_DIR, "output", "offer_history.json")
DB_FILE = os.path.join(DATA_DIR, "output", "offers.db")


def _infer_legacy_doc_type(entry):
    if entry.get("doc_type"):
        return entry["doc_type"]
    if entry.get("student_name") == "Batch Confirmation":
        return "Confirmation Letter"
    if entry.get("college_name") == "-":
        return "Completion Certificate"
    return "Offer Letter"


def _get_db_conn():
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    conn = sqlite3.connect(DB_FILE, timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS offers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_type TEXT NOT NULL DEFAULT 'Offer Letter',
            student_name TEXT NOT NULL,
            college_name TEXT NOT NULL DEFAULT '',
            enrollment_no TEXT NOT NULL DEFAULT '',
            issue_date TEXT NOT NULL DEFAULT '',
            start_date TEXT NOT NULL DEFAULT '',
            end_date TEXT NOT NULL DEFAULT '',
            subject TEXT NOT NULL DEFAULT '',
            saved_at TEXT NOT NULL
        )
    """)
    if conn.execute("SELECT COUNT(*) FROM offers").fetchone()[0] == 0 and os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as handle:
                legacy = json.load(handle)
            if isinstance(legacy, list):
                rows = [
                    (
                        _infer_legacy_doc_type(item),
                        str(item.get("student_name", "")).strip(),
                        str(item.get("college_name", "")).strip(),
                        str(item.get("enrollment_no", "")).strip(),
                        str(item.get("issue_date", "")).strip(),
                        str(item.get("start_date", "")).strip(),
                        str(item.get("end_date", "")).strip(),
                        str(item.get("subject", "")).strip(),
                        str(item.get("saved_at", "")).strip(),
                    )
                    for item in reversed(legacy)
                    if isinstance(item, dict)
                ]
                conn.executemany(
                    """INSERT INTO offers (doc_type, student_name, college_name, enrollment_no,
                       issue_date, start_date, end_date, subject, saved_at)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    rows,
                )
        except Exception:
            pass
    conn.commit()
    return conn


def load_offer_history(limit=None):
    try:
        with _get_db_conn() as conn:
            sql = "SELECT id, doc_type, student_name, college_name, enrollment_no, issue_date, start_date, end_date, subject, saved_at FROM offers ORDER BY saved_at DESC, id DESC"
            rows = conn.execute(f"{sql} LIMIT ?" if limit else sql, (limit,) if limit else ()).fetchall()
            return [dict(r) for r in rows]
    except Exception:
        return []


def save_offer_history(entry):
    with _get_db_conn() as conn:
        cur = conn.execute(
            """INSERT INTO offers (doc_type, student_name, college_name, enrollment_no,
               issue_date, start_date, end_date, subject, saved_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                str(entry.get("doc_type", "Offer Letter")).strip(),
                str(entry.get("student_name", "")).strip(),
                str(entry.get("college_name", "")).strip(),
                str(entry.get("enrollment_no", "")).strip(),
                str(entry.get("issue_date", "")).strip(),
                str(entry.get("start_date", "")).strip(),
                str(entry.get("end_date", "")).strip(),
                str(entry.get("subject", "")).strip(),
                str(entry.get("saved_at") or datetime.datetime.now().isoformat(timespec="seconds")),
            ),
        )
        conn.commit()
        return cur.lastrowid


def delete_offer_record(record_id):
    with _get_db_conn() as conn:
        cur = conn.execute("DELETE FROM offers WHERE id = ?", (int(record_id),))
        conn.commit()
        return cur.rowcount > 0


def search_offer_history(query):
    term = (query or "").strip().lower()
    if not term:
        return load_offer_history()
    escaped = term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    pattern = f"%{escaped}%"
    try:
        with _get_db_conn() as conn:
            rows = conn.execute(
                """SELECT id, doc_type, student_name, college_name, enrollment_no, issue_date,
                          start_date, end_date, subject, saved_at
                   FROM offers
                   WHERE lower(student_name) LIKE ? ESCAPE '\\'
                      OR lower(enrollment_no) LIKE ? ESCAPE '\\'
                      OR lower(college_name) LIKE ? ESCAPE '\\'
                      OR lower(subject) LIKE ? ESCAPE '\\'
                      OR lower(doc_type) LIKE ? ESCAPE '\\'
                   ORDER BY saved_at DESC, id DESC""",
                (pattern, pattern, pattern, pattern, pattern),
            ).fetchall()
            return [dict(r) for r in rows]
    except Exception:
        return []

main_right = st.columns([1.15, 0.85])[1]
with main_right:
    recent = load_offer_history(limit=4)
    st.markdown("""
    <div class='glass-card'>
      <h3 style='margin-top:0;'>Recently Saved</h3>
      <p style='color:#bfd2ea;'>Quick access to the latest generated records.</p>
    </div>
    """, unsafe_allow_html=True)
    if recent:
        for item in recent:
            name_html = html.escape(str(item.get('student_name', 'Unknown')))
            type_html = html.escape(str(item.get('doc_type', 'Offer Letter')))
            eno_html = html.escape(str(item.get('enrollment_no', '-')))
            st.markdown(f"<div class='metric-box'><div class='metric-label'>{name_html} • {type_html}</div><div class='metric-value'>{eno_html}</div></div>", unsafe_allow_html=True)
    else:
        st.info("Generate an offer letter to populate this section.")

# ===================== SIDEBAR =====================
with st.sidebar:
    st.markdown("<div class='glass-card'><h3 style='margin-top:0;'>Document Settings</h3></div>", unsafe_allow_html=True)
    doc_type = st.radio("Select Document Type", ["Offer Letter", "120 Hr Internship", "Confirmation Letter", "Completion Certificate"])
    st.divider()

    if doc_type == "Offer Letter":
        st.markdown("<div class='glass-card'><h3 style='margin-top:0;'>Candidate Profile</h3><p style='color:#bfd2ea; margin-bottom:0;'>Fill the details below and generate a premium offer letter in one click.</p></div>", unsafe_allow_html=True)

        student_name = st.text_input("Student Full Name", value="bhavy gajjar")
        college_name = st.text_input("College / University", value="Vibrant University")
        enrollment_no = st.text_input("Enrollment Number", value="2204030100306")

        today = datetime.date.today()
        issue_date_obj = st.date_input("Issue Date", value=today)
        start_date_obj = st.date_input("Starting Date", value=today)
        end_date_obj = st.date_input("Ending Date", value=today + datetime.timedelta(days=30))
        subject = st.text_input("Domain / Subject", value="Java")

        issue_date = issue_date_obj.strftime("%d/%m/%Y")
        start_date = start_date_obj.strftime("%d/%m/%Y")
        end_date = end_date_obj.strftime("%d/%m/%Y")

        st.info("Default template is already loaded")
        uploaded_file = st.file_uploader("Upload Different Template (Optional)", type=["docx"])

    elif doc_type == "120 Hr Internship":
        st.markdown("<div class='glass-card'><h3 style='margin-top:0;'>120 Hr NEP Internship</h3><p style='color:#bfd2ea; margin-bottom:0;'>Fill candidate, college, and 120-hour training details below.</p></div>", unsafe_allow_html=True)

        student_name = st.text_input("Student Full Name", value="Patel Het AshokKumar", key="nep_student_name")
        college_name = st.text_input("College / University", value="narsinhbhai patel college of computer studies and management", key="nep_college_name")
        enrollment_no = st.text_input("Enrollment Number", value="24BCA24125", key="nep_enrollment_no")

        today = datetime.date.today()
        issue_date_obj = st.date_input("Issue Date", value=today, key="nep_issue_date")
        start_date_obj = st.date_input("Starting Date", value=today, key="nep_start_date")
        end_date_obj = st.date_input("Ending Date", value=today + datetime.timedelta(days=90), key="nep_end_date")
        subject = st.text_input("Domain / Technology", value="Python", key="nep_subject")

        issue_date = issue_date_obj.strftime("%d/%m/%Y")
        start_date = start_date_obj.strftime("%d/%m/%Y")
        end_date = end_date_obj.strftime("%d/%m/%Y")

        st.info("Default 120 Hr template is already loaded")
        uploaded_file = st.file_uploader("Upload Different Template (Optional)", type=["docx"], key="nep_uploaded_file")

    elif doc_type == "Confirmation Letter":
        st.markdown("<div class='glass-card'><h3 style='margin-top:0;'>Confirmation Details</h3><p style='color:#bfd2ea; margin-bottom:0;'>Enter details and student list to generate a confirmation letter.</p></div>", unsafe_allow_html=True)
        
        colleges = {
            "President Institute Of Computer Application": "President Institute Of Computer Application. Shayona Study Campus, Shayona City,\nGhatlodiya, Ahmedabad -380061",
            "K. K, SHASHTRI GOVERNMENT COLLEGES": "SHRI K. K, SHASHTRI GOVERNMENT COLLEGES CAMPUS, Khokhra Rd, Ambica Society,\nManinagar East, Maninagar, Ahmedabad, Gujarat 380008",
            "Asia Pacific Institute of Management": "Asia Pacific Institute of Management Ashram Road, 9, Vidya Vihar Colony Rd,\nopp. Fortune Landmark Hotel Usmanpura, Ahmedabad, Gujarat 380009"
        }
        selected_college = st.selectbox("Select College", list(colleges.keys()))
        college_address = colleges[selected_college]
        st.markdown(f"<div style='margin-bottom: 15px; color: #a0aec0; background: rgba(10, 11, 26, 0.5); padding: 10px; border-radius: 8px;'><b>Address:</b><br>{college_address.replace(chr(10), '<br>')}</div>", unsafe_allow_html=True)

        today = datetime.date.today()
        issue_date_obj = st.date_input("Issue Date", value=today)
        issue_date = issue_date_obj.strftime("%d/%m/%Y")
        
        project_name = st.text_input("Project Name", value="Travels with Strangers")
        technology = st.text_input("Technology / Domain", value="Php")
        
        st.markdown("#### Students List")
        default_data = [
            {"No": 1, "Student Name": "Varsani Jenish", "Enrollment Number": "202312101801"},
            {"No": 2, "Student Name": "", "Enrollment Number": ""},
        ]
        students_data = st.data_editor(default_data, num_rows="dynamic", width="stretch")
        
        uploaded_file = None

    elif doc_type == "Completion Certificate":
        st.markdown("<div class='glass-card'><h3 style='margin-top:0;'>Certificate Details</h3><p style='color:#bfd2ea; margin-bottom:0;'>Fill the details to generate a completion certificate.</p></div>", unsafe_allow_html=True)
        
        student_name = st.text_input("Student Full Name", value="Chaitya shah")
        enrollment_no = st.text_input("Enrollment Number", value="230020116060")
        subject = st.text_input("Domain / Subject", value="Python With Data Analytics")
        grade = st.text_input("Grade", value="A")
        
        today = datetime.date.today()
        issue_date_obj = st.date_input("Issue Date", value=today)
        start_date_obj = st.date_input("Starting Date", value=today - datetime.timedelta(days=30))
        end_date_obj = st.date_input("Ending Date", value=today)

        issue_date = issue_date_obj.strftime("%d/%m/%Y")
        start_date = start_date_obj.strftime("%d/%m/%Y")
        end_date = end_date_obj.strftime("%d/%m/%Y")
        
        st.info("Default template is already loaded")
        uploaded_file = st.file_uploader("Upload Different Template (Optional)", type=["docx"])

    st.divider()
    st.markdown("<div class='glass-card'><h3 style='margin-top:0;'>Search Archive</h3><p style='color:#bfd2ea; margin-bottom:0;'>Find stored offers quickly by candidate name or enrollment number.</p></div>", unsafe_allow_html=True)
    search_query = st.text_input("Name or Enrollment No", placeholder="Search saved offer records")

    if search_query:
        matches = search_offer_history(search_query)
        if matches:
            st.caption(f"{len(matches)} record(s) found")
            for item in matches[:8]:
                name_html = html.escape(str(item.get('student_name', 'Unknown')))
                eno_html = html.escape(str(item.get('enrollment_no', '-')))
                college_html = html.escape(str(item.get('college_name', '-')))
                type_html = html.escape(str(item.get('doc_type', 'Offer Letter')))
                st.markdown(f"- **{name_html}** ({type_html})\n  ENO: {eno_html}\n  College: {college_html}", unsafe_allow_html=True)
        else:
            st.info("No saved offer record matches your search.")
    else:
        recent = load_offer_history(limit=5)
        if recent:
            st.caption("Recent saved records")
            for item in recent:
                name_html = html.escape(str(item.get('student_name', 'Unknown')))
                eno_html = html.escape(str(item.get('enrollment_no', '-')))
                st.markdown(f"- **{name_html}**  •  ENO: {eno_html}", unsafe_allow_html=True)
        else:
            st.caption("No saved records yet. Generate one to populate this list.")

    st.divider()
    generate_btn = st.button(f"🚀 Generate {doc_type}", type="primary", width="stretch")

# ===================== GENERATION =====================
def _load_docx(default_path, uploaded):
    import docx
    if uploaded is not None:
        return docx.Document(io.BytesIO(uploaded.getvalue()))
    return docx.Document(default_path)

def _replace_runs(paragraph, replacements):
    for r in paragraph.runs:
        for old, new in replacements:
            if old in r.text:
                r.text = r.text.replace(old, new)

def _clean_cell(val):
    return "" if val is None else str(val).strip()

def _safe_filename(prefix, raw_name):
    cleaned = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', '_', (raw_name or "").strip()).strip(" .")
    cleaned = re.sub(r'\s+', '_', cleaned)
    return f"{prefix}_{cleaned or 'Document'}"

def _find_libreoffice():
    candidates = [
        shutil.which('libreoffice'),
        shutil.which('soffice'),
    ]
    if sys.platform == "win32":
        candidates.extend([
            r'C:\Program Files\LibreOffice\program\soffice.exe',
            r'C:\Program Files (x86)\LibreOffice\program\soffice.exe',
        ])
    else:
        candidates.extend([
            '/usr/bin/libreoffice',
            '/usr/bin/soffice',
            '/usr/lib/libreoffice/program/soffice',
            '/snap/bin/libreoffice',
        ])
    return next((path for path in candidates if path and os.path.exists(path)), None)

def _run_libreoffice(converter, source_path, destination_path, output_dir):
    lo_profile = os.path.join(output_dir, "lo_profile")
    os.makedirs(lo_profile, exist_ok=True)
    env = os.environ.copy()
    env["HOME"] = output_dir
    subprocess.run(
        [
            converter,
            '--headless',
            '--norestore',
            f'-env:UserInstallation={Path(lo_profile).as_uri()}',
            '--convert-to',
            'pdf',
            source_path,
            '--outdir',
            output_dir,
        ],
        check=True,
        capture_output=True,
        text=True,
        env=env,
        timeout=60,
    )
    if not os.path.exists(destination_path):
        raise FileNotFoundError(f"LibreOffice completed without creating {destination_path}")
    return True

def _convert_docx_to_pdf(source_path, destination_path, output_dir):
    if sys.platform == "win32":
        try:
            from docx2pdf import convert
            try:
                import pythoncom
                pythoncom.CoInitialize()
            except Exception:
                pass
            convert(source_path, destination_path)
            return True
        except Exception as first_error:
            converter = _find_libreoffice()
            if not converter:
                raise RuntimeError(f"Windows PDF conversion failed (ensure docx2pdf is installed or MS Word/LibreOffice is available). Inner Error: {first_error}") from first_error
            return _run_libreoffice(converter, source_path, destination_path, output_dir)
    else:
        converter = _find_libreoffice()
        if not converter:
            raise FileNotFoundError(
                'LibreOffice/soffice was not found for PDF conversion. '
                'Ensure packages.txt (with libreoffice) is at the repository root and reboot/redeploy the app.'
            )
        return _run_libreoffice(converter, source_path, destination_path, output_dir)

if generate_btn:
    import copy
    import tempfile
    import uuid
    from docx.oxml import OxmlElement
    from docx.text.paragraph import Paragraph

    try:
        final_filename = ""
        student_name_to_save = ""
        college_name_to_save = ""
        enrollment_no_to_save = ""
        subject_to_save = ""
        warning_msg = None

        if doc_type == "Offer Letter":
            student_name = student_name.strip()
            if not student_name:
                raise ValueError("Student Full Name cannot be empty.")
            if end_date_obj < start_date_obj:
                warning_msg = "Ending Date is earlier than Starting Date."
            doc = _load_docx(DEFAULT_TEMPLATE_PATH, uploaded_file)
            student_name_upper = student_name.upper()

            student_name_to_save = student_name
            college_name_to_save = college_name
            enrollment_no_to_save = enrollment_no
            subject_to_save = subject

            p8_handled = False
            if len(doc.paragraphs) > 8:
                p8 = doc.paragraphs[8]
                has_alan = any('ALAN' in r.text for r in p8.runs)
                if has_alan and len(p8.runs) >= 10:
                    from docx.enum.text import WD_TAB_ALIGNMENT
                    from docx.shared import Inches

                    p8.paragraph_format.tab_stops.add_tab_stop(Inches(7.0), alignment=WD_TAB_ALIGNMENT.RIGHT)

                    p8.runs[1].text = student_name_upper
                    p8.runs[1].bold = True
                    for i in range(2, 6):
                        p8.runs[i].text = ''

                    p8.runs[6].text = '\t'
                    p8.runs[7].text = ''
                    p8.runs[8].text = ''

                    date_run_idx = None
                    for idx_r, r in enumerate(p8.runs):
                        if '11/05/2026' in r.text:
                            r.text = r.text.replace('11/05/2026', issue_date)
                            date_run_idx = idx_r
                        elif '01/05/2026' in r.text:
                            r.text = r.text.replace('01/05/2026', issue_date)
                            date_run_idx = idx_r

                    for i in range(10, len(p8.runs)):
                        if i != date_run_idx:
                            p8.runs[i].text = ''
                    p8_handled = True

            for idx, p in enumerate(doc.paragraphs):
                if idx == 8 and p8_handled:
                    continue

                _replace_runs(p, [
                    ('11/05/2026', start_date),
                    ('11/08/2026', end_date),
                    ('2241230265', enrollment_no),
                    ('Data Science', subject),
                ])

                if 'lnternship' in p.text or 'Internship' in p.text:
                    for r in p.runs:
                        if r.text == '-':
                            r.text = ''
                        if 'lnternshi' in r.text:
                            r.text = r.text.replace('lnternshi', 'Internshi')

                has_alan = any('ALAN' in r.text for r in p.runs)
                has_bijo = any('BIJO' in r.text for r in p.runs)
                has_varghese = any('VARGHESE' in r.text for r in p.runs)

                if has_alan and has_bijo and has_varghese:
                    replaced_combined = False
                    for r in p.runs:
                        if 'ALAN BIJO VARGHESE' in r.text:
                            r.text = r.text.replace('ALAN BIJO VARGHESE', student_name_upper)
                            r.bold = True
                            replaced_combined = True
                            break

                    if not replaced_combined:
                        for r in p.runs:
                            if 'ALAN' in r.text:
                                r.text = r.text.replace('ALAN', student_name_upper)
                                r.bold = True
                            if 'BIJO' in r.text:
                                r.text = r.text.replace('BIJO', '')
                            if 'VARGHESE' in r.text:
                                r.text = r.text.replace('VARGHESE', '')
                else:
                    for r in p.runs:
                        if 'ALAN BIJO VARGHESE' in r.text:
                            r.text = r.text.replace('ALAN BIJO VARGHESE', student_name_upper)
                            r.bold = True
                        elif 'ALAN BIJO' in r.text:
                            r.text = r.text.replace('ALAN BIJO', student_name_upper)
                            r.bold = True

            final_filename = _safe_filename("Offer_Letter", student_name)

        elif doc_type == "Confirmation Letter":
            doc = _load_docx(CONFIRMATION_TEMPLATE_PATH, None)

            clean_students = []
            for row in (students_data or []):
                if isinstance(row, dict):
                    name = _clean_cell(row.get('Student Name'))
                    eno = _clean_cell(row.get('Enrollment Number'))
                    if name or eno:
                        clean_students.append((name, eno))

            if not clean_students:
                raise ValueError("Please enter at least one student name or enrollment number.")

            if len(clean_students) > 3:
                warning_msg = "Confirmation Letter template has 3 table rows; only the first 3 students were included."
                clean_students = clean_students[:3]

            student_name_to_save = ", ".join(n for n, _ in clean_students if n) or "Batch Confirmation"
            college_name_to_save = selected_college
            enrollment_no_to_save = ", ".join(e for _, e in clean_students if e) or "-"
            subject_to_save = technology
            start_date = issue_date
            end_date = issue_date

            addr_lines = college_address.split('\n')
            addr_line1 = addr_lines[0]
            addr_line2 = addr_lines[1] if len(addr_lines) > 1 else ""

            for p in doc.paragraphs:
                if 'President Institute Of Computer Application. Shayona Study Campus, Shayona City,' in p.text:
                    new_text = p.text.replace('President Institute Of Computer Application. Shayona Study Campus, Shayona City,', addr_line1)
                    if p.runs:
                        p.runs[0].text = new_text
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""

                if 'Ghatlodiya, Ahmedabad -380061' in p.text:
                    new_text = p.text.replace('Ghatlodiya, Ahmedabad -380061', addr_line2)
                    if p.runs:
                        p.runs[0].text = new_text
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""

                if '18/06/2026' in p.text:
                    _replace_runs(p, [('18/06/2026', issue_date)])
                    if '18/06/2026' in p.text and p.runs:
                        p.runs[0].text = p.text.replace('18/06/2026', issue_date)
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""

                if 'Travels with Strangers' in p.text or 'Php' in p.text:
                    p.clear()
                    p.add_run("The students will work on the ")

                    r_proj = p.add_run(project_name)
                    r_proj.bold = True

                    p.add_run(" Project using ")

                    r_tech = p.add_run(technology)
                    r_tech.bold = True

                    p.add_run(". During the training period, they will receive practical guidance from our mentors and work on assignments and project development activities. They will spend 14 hours per week, including learning, assignments, and project work, to gain hands-on experience and enhance their technical skills.")

            # 1. Find the 'No' column textbox to use as a template for paragraph alignment and spacing
            txbx_list = doc.element.xpath('//*[local-name()="txbxContent"]')
            no_txbx = next(tx for tx in txbx_list
                           if Paragraph(tx.xpath('*[local-name()="p"]')[0], doc._body).text.strip() == "No")
            no_paras = no_txbx.xpath('*[local-name()="p"]')
            no_pPrs = [copy.deepcopy(p.pPr) if p.pPr is not None else None for p in no_paras]

            # Blank unused row numbers in all 'No' textboxes (DrawingML + VML fallback)
            for txbx in txbx_list:
                p_elements = txbx.xpath('*[local-name()="p"]')
                if p_elements and Paragraph(p_elements[0], doc._body).text.strip() == "No":
                    for student_idx in range(len(clean_students), 3):
                        row_p_idx = 2 + student_idx * 2
                        if row_p_idx < len(p_elements):
                            for r in Paragraph(p_elements[row_p_idx], doc._body).runs:
                                r.text = ""

            # 2. Rebuild the Names textbox structurally to match the 7-paragraph 'No' textbox
            for txbx in txbx_list:
                p_elements = txbx.xpath('*[local-name()="p"]')
                if p_elements and "Student Name" in Paragraph(p_elements[0], doc._body).text:
                    for p in p_elements:
                        txbx.remove(p)
                    for row in range(7):
                        new_p = OxmlElement('w:p')
                        if row < len(no_pPrs) and no_pPrs[row] is not None:
                            new_p.append(copy.deepcopy(no_pPrs[row]))
                        if row == 0:
                            r = OxmlElement('w:r')
                            rPr = OxmlElement('w:rPr')
                            rFonts = OxmlElement('w:rFonts')
                            rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}ascii', 'Arial Black')
                            rPr.append(rFonts)
                            rPr.append(OxmlElement('w:b'))
                            r.append(rPr)
                            t = OxmlElement('w:t')
                            t.text = "Student Name"
                            r.append(t)
                            new_p.append(r)
                        elif row in [2, 4, 6]:
                            student_idx = (row - 2) // 2
                            name = clean_students[student_idx][0] if student_idx < len(clean_students) else ''
                            if name:
                                r = OxmlElement('w:r')
                                rPr = OxmlElement('w:rPr')
                                sz = OxmlElement('w:sz')
                                sz.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val', '24')
                                rPr.append(sz)
                                r.append(rPr)
                                t = OxmlElement('w:t')
                                t.text = name
                                r.append(t)
                                new_p.append(r)
                        txbx.append(new_p)

            # 3. Replace enrollment numbers (and any remaining placeholder names)
            all_paragraphs = list(doc.paragraphs)
            all_paragraphs.extend([Paragraph(p, doc._body) for p in doc.element.xpath('//*[local-name()="txbxContent"]//*[local-name()="p"]')])

            placeholders = [
                ('Khambhadiya Taksh Khodabhai', '202435802415'),
                ('Parmar Kishan S.', '202435802495'),
                ('Shah Hetansh Bipinbhai', '202435802587')
            ]

            for i in range(3):
                new_name, new_enrollment = clean_students[i] if i < len(clean_students) else ('', '')
                old_name, old_enrollment = placeholders[i]

                for p in all_paragraphs:
                    _replace_runs(p, [(old_name, new_name), (old_enrollment, new_enrollment)])
                    if old_name in p.text or old_enrollment in p.text:
                        p.text = p.text.replace(old_name, new_name).replace(old_enrollment, new_enrollment)

            final_filename = f"Confirmation_Letter_{issue_date.replace('/','_')}"

        elif doc_type == "Completion Certificate":
            student_name = student_name.strip()
            if not student_name:
                raise ValueError("Student Full Name cannot be empty.")
            if end_date_obj < start_date_obj:
                warning_msg = "Ending Date is earlier than Starting Date."
            doc = _load_docx(COMPLETION_TEMPLATE_PATH, uploaded_file)

            student_name_to_save = student_name
            college_name_to_save = "-"
            enrollment_no_to_save = enrollment_no
            subject_to_save = subject

            for p in doc.paragraphs:
                if 'Issued on:' in p.text and ('Enroll on:' in p.text or 'Enrollment on:' in p.text):
                    replacements = [
                        ('19/06/2026', issue_date),
                        ('2402106051', enrollment_no),
                        ('230020116060', enrollment_no),
                    ]
                    _replace_runs(p, replacements)
                    if any(old in p.text for old, _ in replacements) and p.runs:
                        new_text = p.text
                        for old, new in replacements:
                            new_text = new_text.replace(old, new)
                        p.runs[0].text = new_text
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""
                elif 'This is to certify that' in p.text:
                    p.clear()
                    p.add_run("This is to certify that ")
                    r_name = p.add_run(student_name)
                    r_name.font.name = "Arial Black"
                    p.add_run(f" successfully completed internship with grade {grade} for ")
                    r_subj = p.add_run(subject)
                    r_subj.font.name = "Arial Black"
                    p.add_run(f" conducted by Vibrant Technology from {start_date} to {end_date} at 801, Silicon Tower, Law Garden, opp. Axis Bank, Ellisbridge, Ahmedabad.")

            final_filename = _safe_filename("Completion_Certificate", student_name)

        elif doc_type == "120 Hr Internship":
            student_name = student_name.strip()
            if not student_name:
                raise ValueError("Student Full Name cannot be empty.")
            if end_date_obj < start_date_obj:
                warning_msg = "Ending Date is earlier than Starting Date."
            doc = _load_docx(NEP_OFFER_TEMPLATE_PATH, uploaded_file)

            student_name_to_save = student_name
            college_name_to_save = college_name
            enrollment_no_to_save = enrollment_no
            subject_to_save = subject

            for p in doc.paragraphs:
                if '30/11/2026' in p.text:
                    _replace_runs(p, [('30/11/2026', issue_date)])
                    if '30/11/2026' in p.text and p.runs:
                        p.runs[0].text = p.text.replace('30/11/2026', issue_date)
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""
                elif 'Patel' in p.text and 'Enrollment' in p.text:
                    _replace_runs(p, [('Patel Het AshokKumar', student_name), ('24BCA24125', enrollment_no)])
                    if 'Patel Het AshokKumar' in p.text:
                        patel_idx = next((i for i, r in enumerate(p.runs) if 'Patel' in r.text), None)
                        enroll_idx = next((i for i, r in enumerate(p.runs) if 'Enrollment' in r.text), None)
                        if patel_idx is not None and enroll_idx is not None and patel_idx < enroll_idx:
                            p.runs[patel_idx].text = f"{student_name}\n"
                            for i in range(patel_idx + 1, enroll_idx):
                                p.runs[i].text = ""
                            _replace_runs(p, [('24BCA24125', enrollment_no)])
                        elif p.runs:
                            p.runs[0].text = p.text.replace('Patel Het AshokKumar', student_name).replace('24BCA24125', enrollment_no)
                            for i in range(1, len(p.runs)):
                                p.runs[i].text = ""
                elif 'narsinhbhai patel college of computer studies and management' in p.text.lower():
                    if p.runs:
                        p.runs[0].text = college_name
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""
                elif 'Patel Het AshokKumar' in p.text:
                    _replace_runs(p, [('Patel Het AshokKumar', student_name)])
                    if 'Patel Het AshokKumar' in p.text:
                        patel_idx = next((i for i, r in enumerate(p.runs) if 'Patel' in r.text), None)
                        if patel_idx is not None:
                            p.runs[patel_idx].text = f"{student_name},"
                            for i in range(patel_idx + 1, len(p.runs)):
                                p.runs[i].text = ""
                elif 'Python' in p.text:
                    _replace_runs(p, [('Python', subject)])
                    if 'Python' in p.text and p.runs:
                        p.runs[0].text = p.text.replace('Python', subject)
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""
                elif '4/12/2026' in p.text or '28/02/2027' in p.text:
                    _replace_runs(p, [('4/12/2026', start_date), ('28/02/2027', end_date)])
                    if ('4/12/2026' in p.text or '28/02/2027' in p.text) and p.runs:
                        p.runs[0].text = p.text.replace('4/12/2026', start_date).replace('28/02/2027', end_date)
                        for i in range(1, len(p.runs)):
                            p.runs[i].text = ""

            final_filename = _safe_filename("120Hr_Offer_Letter", student_name)

        with tempfile.TemporaryDirectory() as temp_dir:
            unique_name = uuid.uuid4().hex
            docx_path = os.path.join(temp_dir, f"document_{unique_name}.docx")
            pdf_path = os.path.join(temp_dir, f"document_{unique_name}.pdf")
            doc.save(docx_path)

            with open(docx_path, "rb") as f:
                final_docx = f.read()

            final_pdf = None
            pdf_error = None
            try:
                _convert_docx_to_pdf(docx_path, pdf_path, temp_dir)
                with open(pdf_path, "rb") as f:
                    final_pdf = f.read()
            except Exception as e:
                pdf_error = f"PDF Conversion Failed: {e}"

        st.session_state["generated_doc"] = {
            "doc_type": doc_type,
            "final_filename": final_filename,
            "final_docx": final_docx,
            "final_pdf": final_pdf,
            "pdf_error": pdf_error,
            "warning": warning_msg,
            "logged": False,
            "history_entry": {
                "doc_type": doc_type,
                "student_name": student_name_to_save,
                "college_name": college_name_to_save,
                "enrollment_no": enrollment_no_to_save,
                "issue_date": issue_date,
                "start_date": start_date,
                "end_date": end_date,
                "subject": subject_to_save,
                "saved_at": datetime.datetime.now().isoformat(timespec="seconds"),
            },
        }

    except ValueError as e:
        st.session_state.pop("generated_doc", None)
        st.error(str(e))
    except Exception as e:
        st.session_state.pop("generated_doc", None)
        st.error(f"Error: {e}")
        st.info("Make sure the default template exists.")

# ===================== DISPLAY RESULT =====================
generated_doc = st.session_state.get("generated_doc")
if generated_doc:
    st.success(f"✅ {generated_doc['doc_type']} Generated Successfully!")
    if generated_doc.get("warning"):
        st.warning(generated_doc["warning"])

    def log_download():
        state = st.session_state.get("generated_doc")
        if state and not state.get("logged"):
            state["logged"] = True
            save_offer_history(state["history_entry"])

    final_pdf = generated_doc["final_pdf"]
    final_docx = generated_doc["final_docx"]
    final_filename = generated_doc["final_filename"]
    pdf_error = generated_doc["pdf_error"]

    if final_pdf:
        col1, col2 = st.columns([1, 1])
        with col1:
            st.download_button(
                label="📥 Download PDF",
                data=final_pdf,
                file_name=f"{final_filename}.pdf",
                mime="application/pdf",
                width="stretch",
                on_click=log_download
            )
        with col2:
            st.download_button(
                label="📝 Download Word (DOCX)",
                data=final_docx,
                file_name=f"{final_filename}.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                width="stretch",
                on_click=log_download
            )
        st.info("Live PDF Preview")
        import base64
        base64_pdf = base64.b64encode(final_pdf).decode('utf-8')
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="800" type="application/pdf"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)
    else:
        st.download_button(
            label="📝 Download Word (DOCX)",
            data=final_docx,
            file_name=f"{final_filename}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            width="stretch",
            on_click=log_download
        )
        st.warning("⚠️ Live PDF preview failed.")
        if pdf_error:
            st.code(pdf_error)
        st.info("You can still download the perfect DOCX file using the button above.")

else:
    st.info("Fill details on the left sidebar and click **Generate**")
    st.caption("Made for clean text replacement using native DOCX formatting")

# ===================== DATABASE RECORDS =====================
with st.expander("🗄️ Database Records", expanded=False):
    all_records = load_offer_history()
    if all_records:
        filter_options = ["All", "Offer Letter", "120 Hr Internship", "Confirmation Letter", "Completion Certificate"]
        selected_filter = st.selectbox("Filter by Document Type", filter_options, key="db_filter_type")
        filtered_records = all_records if selected_filter == "All" else [r for r in all_records if r.get("doc_type") == selected_filter]
        st.caption(f"Showing {len(filtered_records)} of {len(all_records)} stored record(s)")
        st.dataframe(filtered_records, width="stretch", hide_index=True)

        csv_buf = io.StringIO()
        fieldnames = ["id", "doc_type", "student_name", "enrollment_no", "college_name", "subject", "issue_date", "start_date", "end_date", "saved_at"]
        writer = csv.DictWriter(csv_buf, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(filtered_records)

        col_exp, col_del_id, col_del_btn = st.columns([1.2, 1.8, 1])
        with col_exp:
            st.download_button(
                label="📤 Export CSV",
                data=csv_buf.getvalue().encode("utf-8"),
                file_name="offers_database.csv",
                mime="text/csv",
                width="stretch",
            )
        if filtered_records:
            id_labels = {r["id"]: f"#{r['id']} — {r['student_name']} ({r['doc_type']})" for r in filtered_records}
            with col_del_id:
                del_id = st.selectbox("Select record to remove", list(id_labels.keys()), format_func=lambda rid: id_labels[rid], key="db_delete_id", label_visibility="collapsed")
            with col_del_btn:
                if st.button("🗑️ Delete Record", key="db_delete_btn", width="stretch"):
                    delete_offer_record(del_id)
                    st.rerun()
    else:
        st.info("No records stored in the database yet.")