import csv, os
from pathlib import Path
from flask import Flask, redirect, render_template, request, url_for

BASE = Path(__file__).resolve().parent
HAUSA_FILE_PATH = Path(os.getenv("HAUSA_FILE_PATH", BASE / "data/hausa_sentences.txt"))
TRANSLATED_CSV_PATH = Path(os.getenv("TRANSLATED_CSV_PATH", BASE / "data/translations.csv"))
CHECKPOINT_FILE = Path(os.getenv("CHECKPOINT_FILE", BASE / "data/checkpoint.txt"))

app = Flask(__name__)

def load_sentences(path=HAUSA_FILE_PATH):
    return [line.strip() for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]

def load_checkpoint(path=CHECKPOINT_FILE):
    try: return int(Path(path).read_text(encoding="utf-8").strip())
    except (FileNotFoundError, ValueError): return 0

def save_checkpoint(index, path=CHECKPOINT_FILE):
    Path(path).parent.mkdir(parents=True, exist_ok=True); Path(path).write_text(str(index), encoding="utf-8")

def save_translation(hausa, english, path=TRANSLATED_CSV_PATH):
    Path(path).parent.mkdir(parents=True, exist_ok=True); exists = Path(path).exists()
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if not exists: w.writerow(["Hausa Sentence", "English Translation"])
        w.writerow([hausa, english])

@app.route("/", methods=["GET", "POST"])
def translate():
    sentences = load_sentences(); checkpoint = load_checkpoint()
    if checkpoint >= len(sentences): return "All sentences have been translated!"
    if request.method == "POST":
        action = request.form.get("action")
        if action == "translate": save_translation(request.form["hausa_sentence"], request.form["english_translation"])
        if action in {"translate", "delete"}: save_checkpoint(checkpoint + 1)
        return redirect(url_for("translate"))
    return render_template("translate.html", hausa_sentence=sentences[checkpoint], checkpoint=checkpoint+1, total=len(sentences))

@app.route("/health")
def health(): return {"status": "ok", "sentences": len(load_sentences())}

if __name__ == "__main__": app.run(host="127.0.0.1", port=5000)
