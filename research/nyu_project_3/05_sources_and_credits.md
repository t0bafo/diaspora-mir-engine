# Sources and Credits — NYU Project 3

## Recordings under analysis (canonical)

| Field | Sungba (original) | MMS |
|---|---|---|
| Primary artist | Asake (Ahmed Ololade) | Asake |
| Featured | — | Wizkid (Ayodeji Balogun) |
| Title | Sungba | MMS |
| Album / release | *Ololade Asake* EP | *Lungu Boy* |
| Release (approx.) | 2022-02-16 | 2024-08-09 (album cycle; Digital listings also show 2024-08-08/09) |
| Label | YBNL / Empire | YBNL Nation / Empire |
| Producer (primary) | Magicsticks (Temitayo Olasunkanmi Kareem) | P.Priime (Peace Emmanuel Oredope) |
| Duration (catalog) | ≈190 s | ≈219–220 s |
| Corpus filename | `Asake - Sungba.mp3` | `Asake - MMS ft Wizkid.mp3` |
| Corpus genre tag | afropiano | afrobeats |

### Versions to avoid mixing

- **Sungba (Remix) feat. Burna Boy** (~210 s) — different recording; still Magicsticks, but not the corpus “Sungba” row.  
- **MMS (Official Video)** / **MMS (Official Visualizer)** — near-duplicate feature rows in corpus; do not average them with the canonical audio file without noting duplication.

---

## Credit verification (external)

### Sungba — Magicsticks — **Verified**

- Audiomack upload metadata lists Producer: Magicsticks for Sungba.  
- PM News interview with Magicsticks (2022-09-13) discusses producing Asake records including Sungba.  
- Songlinks / writing credits list Ololade Ahmed and Temitayo Olasunkanmi Kareem.  
- Wikipedia *Mr. Money with the Vibe* contextualizes Magicsticks’ role on Asake’s 2022 album cycle (remix of Sungba appears there; original is on *Ololade Asake*).

### MMS — P.Priime — **Verified**

- Wikipedia *Lungu Boy* tracklist: “MMS” (with Wizkid) produced by P.Priime.  
- Qobuz album credits list P.Priime as producer on MMS.  
- Audiomack metadata: Producer P.Priime.  
- BusinessDay coverage of *Lungu Boy* production split (P.Priime / Sarz / Magicsticks on other cuts) consistent with MMS attributed to P.Priime.

### Writing / feature notes (limit producer-only claims)

- MMS writing credits commonly include Asake, Wizkid / Ayodeji Balogun, and P.Priime (Peace Oredope) among others depending on database.  
- Featured performance is a musical variable independent of “producer style.”

---

## Alternate-pair credits (for ranking transparency)

| Track | Producer credit | Verification status |
|---|---|---|
| Asake — Why Love | Magicsticks | Verified (Wikipedia / press) — **same producer as Sungba → ineligible pair** |
| Asake — Amapiano (ft. Olamide) | Magicsticks | Verified — ineligible vs Sungba |
| Davido — Fall | Kiddominant | Verified (Wikipedia) |
| Davido — Unavailable (ft. Musa Keys) | Ragee; Magicsticks co-producer | Verified (Wikipedia / Guardian feature on Ragee) — Musa Keys **not** producer |
| Rema — Dumebi | Ozedikus | Verified (Wikipedia) |
| Rema — Charm | London | Verified (Wikipedia *Rave & Roses*) |
| Burna Boy — Ye | Phantom | Verified (Wikipedia) |
| Burna Boy — Last Last | Chopstix, Off & Out, MD$, Ruuben | Verified (Wikipedia) — multi-producer |
| Wizkid — Essence (ft. Tems) | Legendury Beatz & P2J | Verified (Wikipedia / Rolling Stone oral history) |
| Wizkid — Bad To Me | P2J; Sammy Soso additional | Verified (Wikipedia) — **P2J overlap with Essence** |

---

## Computational / repository sources

1. `data/corpus/diaspora_corpus_features_v1_3.json` — track-level groove features v1.3.0  
2. `data/legacy_benchmarks/merged_dataset/final_labeled_dataset.csv` — file-level Essentia outputs + energy/onset_rate  
3. `data/legacy_benchmarks/amapiano_corpus/download_log.csv` — Sungba download duration 190.8 s (helps confirm original vs remix)  
4. `packages/mir_engine/extractor.py` — metric definitions (complexity, syncopation, pulse clarity, log drum, danceability)  
5. `docs/AMAPIANO_CRITERIA.md` — afropiano labeling rationale  
6. This folder’s Deezer 30 s preview remeasure (`analysis/preview_run/`) — exploratory only  

---

## Methodology statement (paste-friendly)

> Groove features were taken from the diaspora-mir-engine Essentia-backed pipeline (v1.3.0) previously run on local audio copies of the corpus. Where full masters were unavailable in the analysis environment, Deezer 30-second previews were used only to sanity-check tempo/pulse trends and to prototype windowed spectral features. Preview timelines are not song-clock timestamps. Log-drum, danceability, and related scores are culturally informed exploratory MIR proxies, not definitive evidence of studio technique or producer intent.

---

## Citation hygiene for tonight’s essay

- Cite **exact recording versions** in the first paragraph.  
- When quoting BPM/pulse/log-drum, cite the engine version and file name.  
- Flag any timestamp filled by ear as listening observation.  
- Do not present Wizkid’s feature as a Magicsticks vs P.Priime “result.”
