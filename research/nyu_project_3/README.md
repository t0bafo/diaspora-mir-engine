# NYU Project 3 — Comparative Production Analysis (research only)

This directory is **assignment research output**. It does not modify the production MIR app, corpus JSON, or models.

## Start here

1. `01_song_pair_recommendations.md` — ranked pairs; **use Sungba vs MMS**
2. `02_comparative_features.csv` — corpus + preview metrics
3. `03_timestamped_listening_guide.md` — fill song-clock times after you supply full audio
4. `04_production_analysis.md` — eight-dimension comparison
5. `05_sources_and_credits.md` — credits + citations
6. `06_essay_outline.md` — three theses + ~1,000-word outline

## Audio required from you

```text
research/nyu_project_3/audio_full/Asake - Sungba.mp3          # original ~190s
research/nyu_project_3/audio_full/Asake - MMS ft Wizkid.mp3   # Lungu Boy ~219s
```

Then:

```bash
python3 research/nyu_project_3/analyze_pair_windows.py \
  --sungba "research/nyu_project_3/audio_full/Asake - Sungba.mp3" \
  --mms "research/nyu_project_3/audio_full/Asake - MMS ft Wizkid.mp3" \
  --out research/nyu_project_3/analysis/full_run
```

`*.mp3` files are gitignored.
