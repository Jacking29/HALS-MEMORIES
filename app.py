"""
HALS MEMORIES — Flask Backend
==============================
A minimalist photo memory app.
- Photos are saved to:  static/uploads/
- Metadata is saved to: data.json
- No database required.
"""

import os
import json
import uuid
from flask import Flask, request, redirect, url_for, render_template
from werkzeug.utils import secure_filename

# ─────────────────────────────────────────────────────────────
# Configuration
# ─────────────────────────────────────────────────────────────
UPLOAD_FOLDER   = os.path.join("static", "uploads")
DATA_FILE       = "data.json"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB upload limit

app = Flask(__name__)
app.config["UPLOAD_FOLDER"]      = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

# Create the uploads directory if it doesn't exist yet
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ─────────────────────────────────────────────────────────────
# Data Helpers  (read / write data.json)
# ─────────────────────────────────────────────────────────────

def load_data() -> dict:
    """
    Read data.json and return its contents as a dict.
    Structure: { "Category Title": ["filename1.jpg", "filename2.jpg"], ... }
    Returns an empty dict if the file doesn't exist yet.
    """
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    """Write the full data dict back to data.json (pretty-printed)."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def allowed_file(filename: str) -> bool:
    """Return True only if the file has an accepted image extension."""
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# ─────────────────────────────────────────────────────────────
# Routes
# ─────────────────────────────────────────────────────────────

@app.route("/")
def index():
    """
    Home page.
    Reads data.json, groups photos by category, and renders index.html.
    """
    memories = load_data()  # { "Category": ["file1.jpg", ...], ... }
    return render_template("index.html", memories=memories)


@app.route("/upload", methods=["POST"])
def upload():
    """
    Handle photo upload form submission.
    - Validates the file and category title.
    - Saves the image to static/uploads/ with a unique filename.
    - Appends the filename under the correct category in data.json.
    - Redirects back to the home page.
    """
    # 1. Get the category title from the form
    category = request.form.get("category", "").strip()
    if not category:
        return redirect(url_for("index"))  # silently skip if no title

    # 2. Get the uploaded file from the form
    file = request.files.get("photo")
    if not file or file.filename == "":
        return redirect(url_for("index"))  # silently skip if no file

    # 3. Validate file extension
    if not allowed_file(file.filename):
        return redirect(url_for("index"))

    # 4. Build a unique, safe filename (prevents collisions & path traversal)
    ext           = file.filename.rsplit(".", 1)[1].lower()
    unique_name   = f"{uuid.uuid4().hex}.{ext}"
    safe_name     = secure_filename(unique_name)
    save_path     = os.path.join(app.config["UPLOAD_FOLDER"], safe_name)

    # 5. Save the file to disk
    file.save(save_path)

    # 6. Update data.json
    data = load_data()
    if category not in data:
        data[category] = []
    data[category].append(safe_name)
    save_data(data)

    # 7. Redirect to home page so the new photo appears
    #    ?uploaded=1 tells the frontend JS to show the toast notification
    return redirect(url_for("index") + "?uploaded=1")


@app.route("/delete/<category>/<filename>", methods=["POST"])
def delete(category: str, filename: str):
    """
    Delete a single photo.
    - Removes the file from disk.
    - Removes the filename entry from data.json.
    - Removes the category key if it becomes empty.
    """
    data = load_data()

    # Remove from data.json
    if category in data and filename in data[category]:
        data[category].remove(filename)
        if not data[category]:          # remove empty category
            del data[category]
        save_data(data)

    # Delete the actual file
    file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    if os.path.exists(file_path):
        os.remove(file_path)

    return redirect(url_for("index"))


# ─────────────────────────────────────────────────────────────
# Entry point
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    # debug=True enables auto-reload on code changes (development only)
    app.run(debug=True, port=5000)
