# Production Comparison — Asake: “Sungba” (Magicsticks) vs “MMS” (P.Priime)

This note supports a ~1,000-word comparative essay. It separates **engine measurements** from **listening-dependent claims**. It does **not** claim producer intent from correlation.

**Versions under discussion**

- Asake — “Sungba” (original), *Ololade Asake* (2022), produced by Magicsticks  
- Asake & Wizkid — “MMS”, *Lungu Boy* (2024), produced by P.Priime  

**Primary numeric source:** corpus / legacy Essentia v1.3 full-track features for `Asake - Sungba.mp3` and `Asake - MMS ft Wizkid.mp3`.

---

## Metric glossary (plain musical language)

| Metric | What it roughly means |
|---|---|
| **BPM** | Estimated tempo. |
| **Pulse clarity** | How strongly onsets reinforce a regular beat (higher ≈ more “locked” house/dance pulse). |
| **Syncopation** | Share of onsets landing near offbeat 16th-note phases. |
| **Rhythmic complexity** | Variability of inter-onset intervals (less grid-regular → higher). |
| **Log-drum signature** | Engine proxy for strong sub-bass + darker onset centroids associated with amapiano/afropiano log-drum practice. **Exploratory.** |
| **Danceability (custom)** | Weighted blend of pulse clarity, syncopation, and log-drum (v1.3). Not Spotify danceability. |
| **Onset rate** | Average detected attacks per second (density of rhythmic events). |
| **RMS energy** | Average loudness-ish energy. |

---

## 1. Rhythm, groove, and percussion programming

**Measured**

- Sungba ≈ **112 BPM**, MMS ≈ **91 BPM** (−21 BPM).  
- Pulse clarity **0.81 vs 0.49**.  
- Onset rate **5.68 vs 4.16 /s**.  
- Syncopation slightly **higher on MMS** (0.40 vs 0.34); complexity **higher on MMS** (0.65 vs 0.51).

**Interpretation (needs ears to refine):** Magicsticks’ Sungba behaves like a dance-floor afropiano hybrid: faster grid, clearer pulse, denser attacks. P.Priime’s MMS is slower and less pulse-rigid in the engine’s terms, with more IOI variability — consistent with a pocket that feels looser or more phrase-driven even if still danceable to humans.

**Do not overclaim:** Higher syncopation on MMS does not prove “more African rhythm”; it is a detector output.

---

## 2. Bass instrumentation and low-end treatment

**Measured**

- Log-drum score **1.0 (Sungba) vs 0.0 (MMS)** on full-track corpus.  
- This is one of the sharpest binary contrasts in the Asake subset.

**Interpretation:** Sungba is classified with the engine’s log-drum–forward profile (aligned with this repo’s afropiano definition). MMS is not. Essay listening should compare **FM-ish log-drum patterning / rolling subs** against **MMS’s bass design** (likely more sustained sub / R&B-leaning low end — verify by ear).

**Preview warning:** A 30 s MMS preview incorrectly scored log-drum = 1.0. Prefer full-track corpus value.

---

## 3. Melody, harmony, and instrumentation

**Measured (limited):** spectral centroid means on previews suggest Sungba excerpt brighter on average than MMS excerpt (~2.5 kHz vs ~1.7 kHz class), but previews are not whole-song summaries.

**Needs ears:** chord pad vs piano riffs; presence of amapiano-associated piano stabs on Sungba; guitar/synth color on MMS; how much harmonic rhythm changes across sections.

---

## 4. Vocal delivery, layering, and processing

**Structural confound:** MMS features **Wizkid**; Sungba original is Asake-led.

**Needs ears (do not fabricate):**

- Asake’s Fuji-inflected chant density on Sungba vs more spacious phrasing on MMS  
- Stacking, gang vocals, delays  
- Where Wizkid enters and how the mix makes room (level, EQ, stereo)

Treat the feature as an **arrangement event** and a limit on attributing vocal sound solely to P.Priime.

---

## 5. Arrangement and song structure

**Catalog durations:** Sungba ≈ 3:10; MMS ≈ 3:39.

Without full-file windowing on masters, section maps are **not asserted here**. After you listen / re-run the window script, compare:

- Time-to-full-groove  
- Hook frequency  
- Whether MMS spends more time in half-time / spacious sections matching the lower BPM and pulse clarity  

---

## 6. Timbre, texture, and spatial presentation

**Measured:** MMS higher mean RMS (0.36 vs 0.29) with lower onset density — louder average energy without denser attacks, which can indicate thicker sustained layers or hotter mastering rather than busier percussion.

**Needs ears:** reverb depth, stereo width of percussion vs vocals, presence of producer tags, saturation.

---

## 7. Dynamics, transitions, and emotional development

Preview windowing shows both excerpts contain RMS / centroid / onset change-points, but those times are **not** essay-ready track timestamps.

**Hypothesis for listening (unverified):** Sungba may feel more continuously propulsive (high pulse clarity); MMS may rely more on sectional contrast and featured-verse drama. Confirm or reject by ear.

---

## 8. Producer identity and artistic consistency

**Verified credits**

- Magicsticks as primary architect of early Asake breakthrough sound (including Sungba; also entire *Mr. Money with the Vibe*).  
- P.Priime as producer of MMS on *Lungu Boy*, part of a documented shift toward additional producers (P.Priime, Sarz, etc.) beyond Magicsticks-only eras.

**Consistency argument (careful):** Comparing Magicsticks-Asake to P.Priime-Asake is a strong way to discuss how **one vocal identity** sits inside two production dialects — street/fuji-amapiano hybrid propulsion vs slower, diaspora-facing afrobeats pocket — without claiming either producer “caused” Asake’s persona.

**Limits on attribution**

- Wizkid feature and co-writing on MMS  
- Two-year+ gap and different album concepts  
- Songwriting / performance choices independent of beat-making  
- Engine metrics are proxies, not studio stems  

---

## Comparative thesis materials (see also `06_essay_outline.md`)

The numbers support an argument that **Asake’s voice remains recognizable while the rhythmic chassis changes**: from a high-clarity, log-drum–marked ~112 BPM afropiano hybrid to a ~91 BPM, lower pulse-clarity, non–log-drum–classified groove co-starring Wizkid. The essay should use timestamps from your listening session to show *how* that chassis change is audible section by section.
