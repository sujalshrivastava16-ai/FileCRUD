import streamlit as st
from pathlib import Path
import os

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="File Manager",
    page_icon="🗂️",
    layout="wide",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Syne:wght@400;600;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
}

/* Background */
.stApp {
    background: #0d0f14;
    color: #e8eaf0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #13151c !important;
    border-right: 1px solid #1e2130;
}

[data-testid="stSidebar"] .stRadio > label {
    color: #8892a4 !important;
    font-size: 0.75rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    font-weight: 600;
}

/* Radio buttons styled as nav items */
[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 10px 14px !important;
    margin: 3px 0 !important;
    color: #8892a4 !important;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    cursor: pointer;
    transition: all 0.2s;
    display: block;
}

[data-testid="stSidebar"] .stRadio div[role="radiogroup"] label:hover {
    background: #1e2130;
    color: #e8eaf0 !important;
    border-color: #2a3045;
}

/* Title */
h1 {
    font-family: 'Syne', sans-serif !important;
    font-weight: 800 !important;
    letter-spacing: -0.02em !important;
    color: #e8eaf0 !important;
}

/* Cards / panels */
.panel {
    background: #13151c;
    border: 1px solid #1e2130;
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 16px;
}

.file-item {
    background: #181b24;
    border: 1px solid #1e2130;
    border-radius: 8px;
    padding: 10px 14px;
    margin: 4px 0;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    color: #8892a4;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* Inputs */
.stTextInput input, .stTextArea textarea {
    background: #181b24 !important;
    border: 1px solid #2a3045 !important;
    border-radius: 8px !important;
    color: #e8eaf0 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.88rem !important;
}

.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #4f6ef7 !important;
    box-shadow: 0 0 0 2px rgba(79,110,247,0.2) !important;
}

/* Buttons */
.stButton > button {
    background: #4f6ef7 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    padding: 10px 22px !important;
    letter-spacing: 0.02em !important;
    transition: all 0.2s !important;
    width: 100%;
}

.stButton > button:hover {
    background: #3d5ce6 !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 16px rgba(79,110,247,0.35) !important;
}

/* Success / Error / Info messages */
.stSuccess {
    background: #0f2318 !important;
    border: 1px solid #1a4d2e !important;
    border-radius: 8px !important;
    color: #4ade80 !important;
}

.stError {
    background: #200f0f !important;
    border: 1px solid #4d1a1a !important;
    border-radius: 8px !important;
    color: #f87171 !important;
}

.stInfo {
    background: #0f1a30 !important;
    border: 1px solid #1a2d50 !important;
    border-radius: 8px !important;
    color: #60a5fa !important;
}

.stWarning {
    background: #201a0a !important;
    border: 1px solid #4d3a10 !important;
    border-radius: 8px !important;
    color: #fbbf24 !important;
}

/* Select box */
.stSelectbox select, [data-baseweb="select"] {
    background: #181b24 !important;
    border-color: #2a3045 !important;
    color: #e8eaf0 !important;
}

/* Code blocks */
.stCodeBlock {
    background: #181b24 !important;
    border: 1px solid #2a3045 !important;
    border-radius: 8px !important;
}

/* Section badge */
.badge {
    display: inline-block;
    background: rgba(79,110,247,0.15);
    color: #4f6ef7;
    border: 1px solid rgba(79,110,247,0.3);
    border-radius: 6px;
    padding: 3px 10px;
    font-size: 0.72rem;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 12px;
}

/* Divider */
hr {
    border: none;
    border-top: 1px solid #1e2130;
    margin: 20px 0;
}

/* File explorer header */
.explorer-header {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #4f6ef7;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    font-weight: 600;
    margin-bottom: 10px;
}

/* Metric style numbers */
.stat-number {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #4f6ef7;
    line-height: 1;
}

.stat-label {
    font-size: 0.75rem;
    color: #8892a4;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-top: 4px;
}
</style>
""", unsafe_allow_html=True)


# ─── Helper Functions ──────────────────────────────────────────────────────────

def get_all_items():
    p = Path('.')
    return list(p.rglob('*'))

def get_files_only():
    return [f for f in get_all_items() if f.is_file()]

def get_folders_only():
    return [f for f in get_all_items() if f.is_dir()]


# ─── Sidebar Navigation ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🗂️ File Manager")
    st.markdown("<hr>", unsafe_allow_html=True)

    operation = st.radio(
        "OPERATIONS",
        options=[
            "📊 Dashboard",
            "📄 Create File",
            "👁️ Read File",
            "✏️ Update File",
            "🗑️ Delete File",
            "🔤 Rename File",
            "📁 Create Folder",
            "❌ Delete Folder",
        ],
        label_visibility="visible"
    )

    st.markdown("<hr>", unsafe_allow_html=True)
    items = get_all_items()
    files = [i for i in items if i.is_file()]
    folders = [i for i in items if i.is_dir()]

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="stat-number">{len(files)}</div><div class="stat-label">Files</div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="stat-number">{len(folders)}</div><div class="stat-label">Folders</div>', unsafe_allow_html=True)


# ─── File Explorer Panel (Right Column) ───────────────────────────────────────
main_col, explorer_col = st.columns([3, 2])

with explorer_col:
    st.markdown('<div class="explorer-header">📂 Current Directory</div>', unsafe_allow_html=True)
    items = get_all_items()
    if items:
        for item in items[:30]:
            icon = "📄" if item.is_file() else "📁"
            size = ""
            if item.is_file():
                try:
                    sz = item.stat().st_size
                    size = f" · {sz}B" if sz < 1024 else f" · {sz//1024}KB"
                except:
                    pass
            st.markdown(
                f'<div class="file-item">{icon} <span>{item}</span><span style="margin-left:auto;color:#4a5568;font-size:0.75rem">{size}</span></div>',
                unsafe_allow_html=True
            )
        if len(items) > 30:
            st.caption(f"... and {len(items)-30} more items")
    else:
        st.info("Directory is empty")


# ─── Main Panel ───────────────────────────────────────────────────────────────
with main_col:

    # ── Dashboard ──────────────────────────────────────────────────────────────
    if operation == "📊 Dashboard":
        st.markdown("# File Manager")
        st.markdown('<span class="badge">CRUD Operations</span>', unsafe_allow_html=True)
        st.markdown("Manage your files and folders from one place.")
        st.markdown("<hr>", unsafe_allow_html=True)

        all_items = get_all_items()
        files     = [i for i in all_items if i.is_file()]
        folders   = [i for i in all_items if i.is_dir()]

        c1, c2, c3 = st.columns(3)
        c1.metric("Total Items", len(all_items))
        c2.metric("Files", len(files))
        c3.metric("Folders", len(folders))

        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("### Quick Guide")
        ops = {
            "📄 Create File": "Create a new text file with custom content",
            "👁️ Read File":   "View the contents of any existing file",
            "✏️ Update File": "Overwrite or append content to a file",
            "🗑️ Delete File": "Permanently remove a file",
            "🔤 Rename File": "Rename a file to a new name",
            "📁 Create Folder": "Make a new directory",
            "❌ Delete Folder": "Remove an empty directory",
        }
        for op, desc in ops.items():
            st.markdown(f"**{op}** — {desc}")

    # ── Create File ────────────────────────────────────────────────────────────
    elif operation == "📄 Create File":
        st.markdown("# Create File")
        st.markdown('<span class="badge">NEW</span>', unsafe_allow_html=True)

        file_name = st.text_input("File name", placeholder="e.g. notes.txt")
        content   = st.text_area("File content", placeholder="Type your content here...", height=180)

        if st.button("Create File"):
            if not file_name.strip():
                st.error("Please enter a file name.")
            else:
                p = Path(file_name)
                if p.exists():
                    st.warning(f"⚠️ '{file_name}' already exists!")
                else:
                    try:
                        with open(file_name, 'w') as f:
                            f.write(content)
                        st.success(f"✅ '{file_name}' created successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")

    # ── Read File ──────────────────────────────────────────────────────────────
    elif operation == "👁️ Read File":
        st.markdown("# Read File")
        st.markdown('<span class="badge">VIEW</span>', unsafe_allow_html=True)

        files = [str(f) for f in get_files_only()]
        if not files:
            st.info("No files found in the current directory.")
        else:
            selected = st.selectbox("Select a file", ["— choose —"] + files)
            if st.button("Read File"):
                if selected == "— choose —":
                    st.warning("Please select a file.")
                else:
                    try:
                        with open(selected, 'r') as f:
                            data = f.read()
                        st.markdown(f"**Content of `{selected}`:**")
                        st.code(data, language="text")
                    except Exception as e:
                        st.error(f"Error reading file: {e}")

    # ── Update File ────────────────────────────────────────────────────────────
    elif operation == "✏️ Update File":
        st.markdown("# Update File")
        st.markdown('<span class="badge">EDIT</span>', unsafe_allow_html=True)

        files = [str(f) for f in get_files_only()]
        if not files:
            st.info("No files found.")
        else:
            selected = st.selectbox("Select a file", ["— choose —"] + files)
            mode     = st.radio("Update mode", ["Overwrite", "Append"], horizontal=True)
            new_content = st.text_area("New content", height=160)

            if st.button("Update File"):
                if selected == "— choose —":
                    st.warning("Please select a file.")
                elif not new_content.strip():
                    st.warning("Content cannot be empty.")
                else:
                    try:
                        flag = 'w' if mode == "Overwrite" else 'a'
                        with open(selected, flag) as f:
                            f.write(new_content)
                        st.success(f"✅ '{selected}' updated ({mode.lower()})!")
                    except Exception as e:
                        st.error(f"Error: {e}")

    # ── Delete File ────────────────────────────────────────────────────────────
    elif operation == "🗑️ Delete File":
        st.markdown("# Delete File")
        st.markdown('<span class="badge">DANGER</span>', unsafe_allow_html=True)

        files = [str(f) for f in get_files_only()]
        if not files:
            st.info("No files found.")
        else:
            selected = st.selectbox("Select a file to delete", ["— choose —"] + files)
            confirm  = st.checkbox("I understand this action is irreversible")

            if st.button("Delete File"):
                if selected == "— choose —":
                    st.warning("Please select a file.")
                elif not confirm:
                    st.warning("Please confirm the deletion.")
                else:
                    try:
                        os.remove(selected)
                        st.success(f"🗑️ '{selected}' deleted.")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")

    # ── Rename File ────────────────────────────────────────────────────────────
    elif operation == "🔤 Rename File":
        st.markdown("# Rename File")
        st.markdown('<span class="badge">RENAME</span>', unsafe_allow_html=True)

        files = [str(f) for f in get_files_only()]
        if not files:
            st.info("No files found.")
        else:
            selected = st.selectbox("Select a file", ["— choose —"] + files)
            new_name = st.text_input("New name", placeholder="e.g. renamed.txt")

            if st.button("Rename File"):
                if selected == "— choose —":
                    st.warning("Please select a file.")
                elif not new_name.strip():
                    st.warning("Please enter a new name.")
                else:
                    try:
                        Path(selected).rename(new_name)
                        st.success(f"✅ Renamed to '{new_name}'")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")

    # ── Create Folder ──────────────────────────────────────────────────────────
    elif operation == "📁 Create Folder":
        st.markdown("# Create Folder")
        st.markdown('<span class="badge">DIRECTORY</span>', unsafe_allow_html=True)

        folder_name = st.text_input("Folder name", placeholder="e.g. my_project")

        if st.button("Create Folder"):
            if not folder_name.strip():
                st.error("Please enter a folder name.")
            else:
                p = Path(folder_name)
                if p.exists():
                    st.warning(f"⚠️ '{folder_name}' already exists!")
                else:
                    try:
                        p.mkdir()
                        st.success(f"✅ Folder '{folder_name}' created!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {e}")

    # ── Delete Folder ──────────────────────────────────────────────────────────
    elif operation == "❌ Delete Folder":
        st.markdown("# Delete Folder")
        st.markdown('<span class="badge">DANGER</span>', unsafe_allow_html=True)

        folders = [str(f) for f in get_folders_only()]
        if not folders:
            st.info("No folders found.")
        else:
            selected = st.selectbox("Select a folder to delete", ["— choose —"] + folders)
            confirm  = st.checkbox("I understand this action is irreversible")

            if st.button("Delete Folder"):
                if selected == "— choose —":
                    st.warning("Please select a folder.")
                elif not confirm:
                    st.warning("Please confirm the deletion.")
                else:
                    try:
                        Path(selected).rmdir()
                        st.success(f"✅ Folder '{selected}' deleted.")
                        st.rerun()
                    except OSError:
                        st.error("Folder must be empty before deleting.")
                    except Exception as e:
                        st.error(f"Error: {e}")