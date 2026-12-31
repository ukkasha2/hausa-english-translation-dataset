# Hausa–English Translation Dataset Tool

A Flask annotation tool and dataset project by **Ukasha Aminu Aliyu** for building Hausa–English parallel sentences for machine-translation research.

## What it does
- Presents one Hausa sentence at a time.
- Saves the English translation to CSV with a resumable checkpoint.
- Supports skipping unsuitable sentences.
- Includes a small sample parallel dataset; the full working collection contains multiple translated batches.

## Run
```bash
pip install -r requirements.txt
python app.py
# open http://127.0.0.1:5000/
```
Paths can be overridden with `HAUSA_FILE_PATH`, `TRANSLATED_CSV_PATH`, and `CHECKPOINT_FILE` environment variables. No API keys or tunnel tokens are required.

## Data notes
Sample rows are news-style Hausa sentences with author translations. Before redistributing the full corpus, source licences and translation quality should be reviewed and documented. Next steps: deduplication, train/validation/test splits, baseline MT model, BLEU/chrF evaluation.

## Tests
```bash
pip install -r requirements-dev.txt
pytest -q
```
