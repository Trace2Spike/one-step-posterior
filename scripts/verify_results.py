"""Check the report against the archived numerical results using only Python."""

import csv
import hashlib
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments"


def read(path):
    return json.loads((EXP / path).read_text(encoding="utf-8"))


def check(value, expected, digits, label):
    if round(value, digits) != expected:
        raise ValueError(f"{label} differs from the report ({value} vs. {expected})")


def verify_files():
    count = 0
    manifests = sorted(EXP.glob("*/*.sha256")) + sorted((ROOT / "artifacts").glob("*/SHA256SUMS"))
    if not manifests:
        raise FileNotFoundError("Missing experiment manifests")
    for manifest in manifests:
        for line in manifest.read_text().splitlines():
            digest, name = line.split(maxsplit=1)
            path = Path(name.lstrip("*"))
            base = ROOT if path.parts[0] in ("experiments", "artifacts") else manifest.parent
            with (base / path).open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != digest:
                    raise ValueError(f"Checksum mismatch for {path}")
            count += 1
    print(f"Verified {count} checksums across {len(manifests)} manifests.")


def main():
    verify_files()
    cohorts = [read(f"response-transfer/{s}.json") for s in ("test", "repeat")]
    if any(c["n"] != 2048 or c["duration_ms"] != [2, 5, 10] for c in cohorts):
        raise ValueError("Unexpected cohort size or pulse order")
    point, student = [
        mean(c["methods"][method]["brier"][1] for c in cohorts)
        for method in ("point", "diffusion")
    ]
    check(point, .0947, 4, "Point prediction")
    check(student, .0678, 4, "Student prediction")
    check(100 * (1 - student / point), 28.4, 1, "Relative reduction")
    print(f"5 ms pulse, 4,096 cells    {point:.4f} to {student:.4f} Brier")

    with (EXP / "extended/hh.csv").open(newline="") as f:
        times = {r["method"]: float(r["ms"]) for r in csv.DictReader(f)}
    speed = times["NPSE-32"] / times["Energy-warm"]
    check(speed, 101.5, 1, "Two-conductance sampler")
    print(f"256 conductance pairs    {speed:.1f}x speedup over the teacher")

    timing = read("closed-loop/latency.json")
    ratio = timing["flow/risk"]["median_ms"] / timing["one-step/risk"]["median_ms"]
    check(ratio, 10.3, 1, "Current selection")
    errors = read("closed-loop/horizon.json")["independent"]
    check(errors["static"], 3.13, 2, "Fixed plan")
    check(errors["one-step/rolling"]["mae"], 3.16, 2, "Replanning")
    print(f"Current selection        {ratio:.1f}x speedup over the flow")

    fixed = read("active-inference/summary.json")["methods"]["5/fixed/diffusion"]
    saved = 100 * (1 - fixed["shots"] / 3)
    check(saved, 21.9, 1, "Pulses saved")
    check(fixed["accuracy"] * 100, 91.9, 1, "Synchrony classification")
    print(f"Adaptive stopping        {saved:.1f}% fewer pulses at {fixed['accuracy']:.1%} accuracy")

    events = read("cross-waveform/scores.json")["families"]["APWaveform"]
    time = read("cross-waveform/time-scores.json")["methods"]["APWaveform"]["diffusion"]
    brier = events["methods"]["diffusion"]["brier"]
    error = time["capped_time_mae_ms"]
    check(brier, .0477, 4, "Recorded event probability")
    check(error, 12.34, 2, "First-spike time")
    print(f"Recorded 50 ms pulses    {brier:.4f} Brier, {error:.2f} ms timing error")


if __name__ == "__main__":
    main()
