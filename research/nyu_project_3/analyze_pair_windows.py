#!/usr/bin/env python3
"""
Windowed comparative MIR analysis for NYU Project 3.

Uses diaspora-mir-engine groove metrics where possible, plus lightweight
librosa window features (spectral centroid, band energy, RMS, onset density).

Does NOT modify corpus JSON or retrain models.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "packages"))

from mir_engine.extractor import extract_features, build_result  # noqa: E402


def load_audio(path: Path, sr: int = 22050):
    import librosa

    y, sr = librosa.load(str(path), sr=sr, mono=True)
    return y, sr


def window_features(y: np.ndarray, sr: int, win_s: float = 5.0, hop_s: float = 2.5) -> list[dict]:
    import librosa

    hop = int(hop_s * sr)
    win = int(win_s * sr)
    rows = []
    if len(y) < win:
        segments = [(0, len(y))]
    else:
        segments = [(i, min(i + win, len(y))) for i in range(0, len(y) - win + 1, hop)]

    for start, end in segments:
        seg = y[start:end]
        t0 = start / sr
        t1 = end / sr
        rms = float(np.sqrt(np.mean(seg**2) + 1e-12))
        cent = librosa.feature.spectral_centroid(y=seg, sr=sr)[0]
        spec = np.abs(librosa.stft(seg, n_fft=2048, hop_length=512))
        freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
        band_energy = spec.mean(axis=1)
        total = float(band_energy.sum() + 1e-12)
        low = float(band_energy[(freqs >= 30) & (freqs < 120)].sum() / total)
        mid = float(band_energy[(freqs >= 120) & (freqs < 2000)].sum() / total)
        high = float(band_energy[(freqs >= 2000) & (freqs < 8000)].sum() / total)
        onset_env = librosa.onset.onset_strength(y=seg, sr=sr)
        onset_frames = librosa.onset.onset_detect(onset_envelope=onset_env, sr=sr)
        dens = float(len(onset_frames) / max((end - start) / sr, 1e-6))
        rows.append(
            {
                "t_start": round(t0, 2),
                "t_end": round(t1, 2),
                "rms": round(rms, 6),
                "spectral_centroid_hz": round(float(np.mean(cent)), 2),
                "low_band_ratio_30_120": round(low, 4),
                "mid_band_ratio_120_2k": round(mid, 4),
                "high_band_ratio_2k_8k": round(high, 4),
                "onset_density_per_s": round(dens, 4),
            }
        )
    return rows


def change_points(rows: list[dict], key: str, z: float = 1.25) -> list[dict]:
    vals = np.array([r[key] for r in rows], dtype=float)
    if len(vals) < 4:
        return []
    deltas = np.diff(vals)
    mu, sd = float(np.mean(deltas)), float(np.std(deltas) + 1e-12)
    hits = []
    for i, d in enumerate(deltas):
        if abs(d - mu) >= z * sd:
            hits.append(
                {
                    "t_approx": rows[i + 1]["t_start"],
                    "metric": key,
                    "delta": round(float(d), 5),
                    "from": rows[i][key],
                    "to": rows[i + 1][key],
                }
            )
    return hits


def analyze_file(path: Path, label: str, out_dir: Path) -> dict:
    print(f"Analyzing {label}: {path}")
    raw = extract_features(path)
    global_res = build_result(path, raw)

    y, sr = load_audio(path)
    windows = window_features(y, sr)
    cps = []
    for key in ["rms", "onset_density_per_s", "spectral_centroid_hz", "low_band_ratio_30_120"]:
        cps.extend(change_points(windows, key))
    cps.sort(key=lambda x: x["t_approx"])

    payload = {
        "label": label,
        "file": str(path),
        "duration_seconds": round(len(y) / sr, 3),
        "engine_global": global_res,
        "window_features": windows,
        "candidate_change_points": cps,
        "notes": {
            "engine_metrics": "tempo/groove from mir_engine (Essentia preferred)",
            "window_metrics": "new lightweight librosa calculations for this assignment",
            "change_points": "computational candidates only; require human listening confirmation",
        },
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / f"{label}_analysis.json"
    json_path.write_text(json.dumps(payload, indent=2))

    csv_path = out_dir / f"{label}_windows.csv"
    with csv_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(windows[0].keys()) if windows else [])
        if windows:
            w.writeheader()
            w.writerows(windows)
    return payload


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--sungba", type=Path, required=True)
    p.add_argument("--mms", type=Path, required=True)
    p.add_argument("--out", type=Path, default=Path(__file__).parent / "analysis")
    args = p.parse_args()

    a = analyze_file(args.sungba, "sungba", args.out)
    b = analyze_file(args.mms, "mms", args.out)

    summary = {
        "pair": "Asake — Sungba (original) vs Asake ft. Wizkid — MMS",
        "sungba_file": str(args.sungba),
        "mms_file": str(args.mms),
        "sungba_duration": a["duration_seconds"],
        "mms_duration": b["duration_seconds"],
        "sungba_engine": a["engine_global"]["features"],
        "mms_engine": b["engine_global"]["features"],
    }
    (args.out / "pair_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
