# 📷 HALS MEMORIES

<div align="center">

![HALS MEMORIES](https://img.shields.io/badge/HALS%20MEMORIES-v1.0.0-c9a84c?style=for-the-badge)

**A warm, minimalist personal photo archive. Runs entirely on your own machine.**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0+-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-CDN-38B2AC?style=flat-square&logo=tailwind-css&logoColor=white)](https://tailwindcss.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

</div>

---

## ✨ What It Does

HALS MEMORIES is a lightweight, single-server web app to upload, organize, and browse your personal photos — grouped by the category titles you choose (e.g. *"Obihiro First Date"*, *"Summer 2024"*, *"Family Trip"*).

**No cloud. No accounts. No external databases. Everything stays on your computer.**

---

## 🗂️ Project Structure

```
hals-memories/
│
├── app.py                  ← The entire Flask backend (one file)
├── requirements.txt        ← Python dependencies (just Flask)
│
├── templates/
│   └── index.html          ← The entire frontend (Jinja2 + Tailwind CDN)
│
├── static/
│   └── uploads/            ← ⚠️  Auto-created. IGNORED by Git. Your photos live here.
│
├── data.json               ← ⚠️  Auto-created. IGNORED by Git. Stores photo metadata.
│
├── .gitignore              ← Keeps your photos & data off GitHub
├── LICENSE
└── README.md
```

> ⚠️ **`static/uploads/`** and **`data.json`** are created automatically the first time you run the app. They are excluded from Git by `.gitignore` — your photos will **never** be pushed to GitHub.

---

## 🚀 Running Locally — Step by Step

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/hals-memories.git
cd hals-memories
```

### 2. Create and activate a Python virtual environment

```bash
# Create the virtual environment
python -m venv venv

# Activate it:
# macOS / Linux:
source venv/bin/activate

# Windows (Command Prompt):
venv\Scripts\activate.bat

# Windows (PowerShell):
venv\Scripts\Activate.ps1
```

You should see `(venv)` appear in your terminal prompt.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

This installs only one package: **Flask**.

### 4. Run the app

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### 5. Open in your browser

Navigate to → **[http://localhost:5000](http://localhost:5000)**

---

## 🧭 How to Use

| Action | How |
|--------|-----|
| **Upload a photo** | Fill in a *Category Title*, choose a photo file, click **Save Memory** |
| **View full size** | Click any photo to open it in the lightbox |
| **Delete a photo** | Hover over a photo → click the **×** button (confirms before deleting) |
| **Add to an existing category** | Type the exact same category title when uploading another photo |

---

## 🗃️ How Data Is Stored

There is no SQL database. The app uses two simple storage mechanisms:

**`data.json`** — a plain JSON file mapping categories to filenames:
```json
{
  "Obihiro First Date": ["a3f1c2d4.jpg", "9b8e7f6a.png"],
  "Summer 2024": ["1d2e3f4a.jpg"]
}
```

**`static/uploads/`** — the actual image files, renamed to random UUIDs to prevent conflicts.

Both are ignored by `.gitignore` and stay on your machine only.

---

## ⚙️ Configuration

Open `app.py` and look for the **Configuration** section at the top:

| Setting | Default | Description |
|---------|---------|-------------|
| `UPLOAD_FOLDER` | `static/uploads` | Where photos are saved |
| `DATA_FILE` | `data.json` | Where metadata is stored |
| `MAX_CONTENT_LENGTH` | `16 MB` | Maximum upload file size |
| `ALLOWED_EXTENSIONS` | `png, jpg, jpeg, gif, webp` | Accepted image types |

To change the port, edit the last line of `app.py`:
```python
app.run(debug=True, port=8080)  # ← change to any free port
```

---

## 🧯 Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: flask` | Run `pip install -r requirements.txt` inside your active `venv` |
| Photos not showing | Make sure `static/uploads/` exists (it's created automatically on first run) |
| `413 Request Entity Too Large` | Increase `MAX_CONTENT_LENGTH` in `app.py` |
| Port 5000 already in use | Change the port in the last line of `app.py` |

---

## 📄 License

MIT — do whatever you like with this code.

---

<div align="center">
  Made with warmth by <strong>HALS</strong> 🌿
</div>
