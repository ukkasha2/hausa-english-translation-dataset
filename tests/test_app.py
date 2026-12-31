from app import app, load_checkpoint, save_checkpoint, save_translation

def test_health():
    assert app.test_client().get("/health").status_code == 200

def test_checkpoint_and_csv(tmp_path):
    cp = tmp_path/"checkpoint.txt"; save_checkpoint(3, cp); assert load_checkpoint(cp) == 3
    out = tmp_path/"translations.csv"; save_translation("Sannu", "Hello", out)
    assert "Sannu,Hello" in out.read_text(encoding="utf-8")
