# Synthetic data

All 2,000 messages are **synthetic**. An AI assistant (Claude) wrote 900 sentence patterns, and a script
filled in products, cities, days and order numbers and added typos. No customer data was used.

- `train.jsonl` 1,400, `validation.jsonl` 200, `test.jsonl` 400; balanced by action and language group
- Languages: `gulf`, `egy`, `msa` (standard Arabic), `en`, `mix` (Arabic + English, and Arabic in Latin letters)
- Fields: `text`, `action`, `language`, `tricky`, `typo`, `pattern_id`
- Lookalikes and same-meaning twins across languages stay in one split
- Recreate: `python scripts/make_data.py`, then check: `python scripts/check_data.py`
  (`same_meaning.tsv` was made by `scripts/find_same_meaning.py 0.94 0.92`, which needs torch)

Labels follow the project's action rules. The project owner checked 100 of the 400 test messages by hand (2026-12-31): no corrections.
