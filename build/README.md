# Trips B Cup Series: how the site is built
`sh build/build.sh` writes `index.html` and `assets/` in the repo root. Do not hand-edit those.
- New Season 3 race: add it to `s3_results.json` (finish order, stage 1 and 2 top 10, most laps led, leaders, `ledN` laps led per car and `ledLaps` total), and its column to `s3_wade.json`
- Scoring: `scripts/s3_score.py`. Season 3 entry list: `scripts/s3_entries.py`
- History (Seasons 1 and 2): `tbcs_payload_backup.json`, `olddata.json`. Never invent results
- Screens: `scripts/patch_*.py`, applied in order by `scripts/build.py`
