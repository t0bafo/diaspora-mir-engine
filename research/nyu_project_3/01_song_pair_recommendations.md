# Song Pair Recommendations — NYU Comparative Production Analysis

**Repo audit date:** 2026-12-17 (ET)  
**Corpus:** `data/corpus/diaspora_corpus_features_v1_3.json` (294 tracks; genres: afrobeats / amapiano / afropiano)  
**Legacy feature tables:** `data/legacy_benchmarks/merged_dataset/final_labeled_dataset.csv`  
**Audio in this checkout:** none of the original full masters. Deezer **30-second previews** were used only for exploratory re-measurement.

---

## Immediate recommendation (use this tonight)

**Primary pair (Rank 1): Asake — “Sungba” (original) vs Asake featuring Wizkid — “MMS”**

| | Sungba (original) | MMS |
|---|---|---|
| Artist framing | Same lead artist (Asake) | Same lead + featured vocalist (Wizkid) |
| Producer | **Magicsticks** (verified) | **P.Priime** (verified) |
| Assignment fit | Criterion 1: same artist, different producers | Eligible |
| Corpus file (canonical) | `Asake - Sungba.mp3` | `Asake - MMS ft Wizkid.mp3` |
| Genre label in corpus | afropiano | afrobeats |
| Duration (external catalog) | ~190 s (Deezer / download log 190.8 s) | ~219–220 s (Deezer / iTunes) |
| BPM (corpus / Essentia) | **112.02** | **90.75** |
| Log-drum score | **1.0** | **0.0** |
| Pulse clarity | **0.8109** | **0.4851** |
| Danceability (engine) | **0.7085** | **0.4499** |
| Complexity | 0.5050 | 0.6481 |
| Syncopation | 0.3436 | 0.3972 |
| Onset rate | 5.675 /s | 4.161 /s |
| RMS energy | 0.293 | 0.363 |

### Why this pair wins

1. **Clean eligibility:** same artist, two different primary producers, both credits verified from multiple sources (Wikipedia tracklists, Qobuz metadata, Audiomack credit lines, press).
2. **Largest, most interpretable production contrast in the Asake subset:** house-leaning afropiano pulse + log-drum signature vs slower, lower pulse-clarity afrobeats groove.
3. **Argument-ready for ~1,000 words:** producer identity shift (Magicsticks era → Lungu Boy / P.Priime) maps onto measurable groove change without needing speculative intent claims.
4. **Corpus already analyzed both** with the same Essentia-backed pipeline (v1.3.0).

### Objective caveats (do not ignore)

- **Featured artist on MMS:** Wizkid’s vocal and songwriting presence means differences are **not** producer-only. Treat vocal contrast as a controlled confounder, not noise to hide.
- **Release gap:** Sungba (Feb 2022, *Ololade Asake*) vs MMS (Aug 2024, *Lungu Boy*). Career stage and market positioning differ.
- **Duplicate MMS entries in corpus:** Official Video / Official Visualizer variants exist; use **`Asake - MMS ft Wizkid.mp3`** as canonical (avoid mixing versions).
- **Sungba versions:** Remix featuring Burna Boy is a **different recording** (also Magicsticks). Use **original** only. Corpus download duration (~190.8 s) matches original, not remix (~210 s).
- **Full audio absent here:** song-clock timestamps for the essay require you to supply the two masters (see end of this file).

---

## Top five eligible pairings (ranked)

### 1. Asake — Sungba (Magicsticks) vs Asake ft. Wizkid — MMS (P.Priime) — **RECOMMENDED**

- **Eligibility:** strong (same artist / different producers).
- **Contrast:** very strong (BPM −21, log drum 1→0, pulse clarity −0.33, danceability −0.26).
- **Audio status:** features present; full files needed for timestamps.
- **Essay strength:** high.

### 2. Davido — Fall (Kiddominant) vs Davido ft. Musa Keys — Unavailable (Ragee + Magicsticks)

- **Eligibility:** strong (same artist / different production teams).
- **Contrast:** strong afrobeats vs afropiano (BPM ~104–106 vs 112.5; log drum 0 vs 1; Fall Official Video complexity outlier 0.975 vs Unavailable 0.576).
- **Flags:** prefer `Davido - Fall.mp3` over Official Video if available; Unavailable co-produced (Ragee primary + Magicsticks); Musa Keys is featured vocalist/writer, **not** producer.
- **Essay strength:** high, but slightly messier credit story than #1.

### 3. Rema — Dumebi (Ozedikus) vs Rema — Charm (London)

- **Eligibility:** strong.
- **Contrast:** solid (Dumebi afrobeats / Charm afropiano with log drum 1.0; Charm complexity 0.903 vs Dumebi audio ~0.65–0.87 depending on duplicate).
- **Flags:** two Dumebi corpus files with different BPMs (110.13 vs 119.95) — **must pick one version** before writing.
- **Essay strength:** good; less “producer brand rivalry” narrative than Asake/Magicsticks→P.Priime.

### 4. Burna Boy — Ye (Phantom) vs Burna Boy — Last Last (Chopstix / Off & Out / MD$ / Ruuben)

- **Eligibility:** strong (different producers), but Last Last is **multi-producer**.
- **Contrast:** tempo/energy story (Ye ~132–133 BPM vs Last Last ~88 BPM); both corpus-labeled afrobeats; log drum both 0.
- **Flags:** sample-based composition on Last Last (Toni Braxton) complicates “producer style” attribution; multi-producer credit weakens single-author claims.
- **Essay strength:** medium–high if carefully framed around arrangement/sample craft rather than sole-producer signature.

### 5. Wizkid — Essence ft. Tems (Legendury Beatz + P2J) vs Wizkid — Bad To Me (P2J + Sammy Soso)

- **Eligibility:** weak–moderate. **P2J appears on both**, so this is not a clean “different producer” contrast.
- **Contrast:** Bad To Me is afropiano/log-drum 1.0; Essence is afrobeats/log-drum 0 — musically interesting, credit-wise imperfect.
- **Better same-producer / different-artist alternative nearby:** P.Priime on Asake “MMS” vs another P.Priime cut (e.g. Wizkid “Pressure”) — **Pressure not in this corpus**.
- **Essay strength:** medium; only use if reframed as “shared producer, divergent collaborators/features.”

---

## Leading candidate vs alternatives (scorecard)

| Criterion (0–5) | Sungba / MMS | Fall / Unavailable | Dumebi / Charm | Ye / Last Last | Essence / Bad To Me |
|---|---:|---:|---:|---:|---:|
| Assignment eligibility | 5 | 5 | 5 | 4 | 2 |
| Production contrast | 5 | 4 | 4 | 4 | 4 |
| Credit clarity | 5 | 3 | 4 | 3 | 2 |
| Corpus audio-feature completeness | 5 | 4 | 3 | 4 | 4 |
| Timestamp / critical-listening potential | 5* | 4* | 4* | 4* | 4* |
| 1,000-word argument strength | 5 | 4 | 4 | 3 | 3 |
| **Total** | **30** | **24** | **24** | **22** | **19** |

\*All pairs need full local masters for defensible song-clock timestamps.

---

## Rejected / weakened Asake-internal options

| Pair | Why not |
|---|---|
| Sungba vs Why Love | **Same producer (Magicsticks)** — fails assignment criterion 1 |
| Sungba vs Amapiano (ft. Olamide) | **Same producer (Magicsticks)**; also feature confounds |
| MMS Official Video vs MMS Visualizer | Same recording family / not different producers |
| Sungba Remix (Burna Boy) vs MMS | Remix changes featured artist + arrangement; use original if comparing producers |

---

## Audio files you need to supply (exact)

Place them under `research/nyu_project_3/audio_full/` (gitignored via `*.mp3`):

1. **`Asake - Sungba.mp3`** — original from *Ololade Asake* (≈190 s). **Not** “Sungba (Remix)” / Burna Boy.
2. **`Asake - MMS ft Wizkid.mp3`** — *Lungu Boy* album cut (≈219 s). Prefer audio/album over Official Video / Visualizer rips.

If you still have the prior Mac download path from this project’s log:

`.../amapiano_corpus/downloads/Asake - Sungba.mp3` (190.8 s success entry)

Then re-run:

```bash
python3 research/nyu_project_3/analyze_pair_windows.py \
  --sungba research/nyu_project_3/audio_full/Asake\ -\ Sungba.mp3 \
  --mms research/nyu_project_3/audio_full/Asake\ -\ MMS\ ft\ Wizkid.mp3 \
  --out research/nyu_project_3/analysis/full_run
```

---

## Bottom line

**Proceed with Sungba (Magicsticks) vs MMS (P.Priime).** It is the strongest eligible pair in the corpus for a graduate comparative production paper tonight. Supply the two full masters to unlock song-clock timestamps; corpus + preview validation already support the metric argument.
