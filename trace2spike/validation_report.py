"""Assemble the joint-distribution and real-sweep checks into one report figure."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .replication import SEEDS


def render(root, output):
    scores = {s: json.loads((root / "joint-check" / f"seed-{s}/metrics.json").read_text()) for s in SEEDS}
    forecast = json.loads((root / "allen-forecast/results.json").read_text())
    student_seconds = {}
    for seed in SEEDS:
        source = root / "replication" / f"seed-{seed}" / "full-8192" / "results.json"
        student_seconds[seed] = json.loads(source.read_text())["training_seconds"]["student_including_targets"]
    fig, (joint, voltage) = plt.subplots(1, 2, figsize=(10.5, 4.1), layout="constrained")
    models = ["NPE", "NPSE-1", "NPSE-4", "NPSE-32", "Student-1"]
    names = models
    for offset, seed, color in zip([-.12, 0., .12], SEEDS, ["#285a74", "#e1812c", "#776e96"]):
        acc = [100 * scores[seed][m]["all"]["accuracy"] for m in models]
        joint.scatter(acc, np.arange(len(models)) + offset, s=27, color=color, label=str(seed))
    joint.axvline(50, ls=":", lw=1.3, color="0.4")
    joint.set(yticks=np.arange(len(models)), yticklabels=names, xlim=(47, 101),
              xlabel="Joint test accuracy (%)",
              title="Synthetic records · chance is 50%")
    joint.invert_yaxis()
    joint.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(.5,-.22), fontsize=8,
                 title="Fit seed")
    groups = ["prior", "ABC-128", *(f"NPSE-{s}" for s in SEEDS)]
    labels = groups
    for i, method in enumerate(groups):
        low, med, high = forecast["methods"][method]["late"][0]
        voltage.plot([low, high], [i, i], color="#7996a3", lw=3, solid_capstyle="round")
        voltage.plot(med, i, "o", color="#215468", ms=6)
    voltage.axvline(forecast["observed_late"][0], ls="--", color="#bd5426",
                    label="Observed spike count")
    voltage.set(yticks=np.arange(len(groups)), yticklabels=labels,
                xlabel="Spikes in last 500 ms (median and 90% interval)",
                title="Real sweep · predict the second half")
    voltage.invert_yaxis()
    voltage.legend(frameon=False, loc="upper center", bbox_to_anchor=(.5,-.22), fontsize=9)
    for ax in (joint,voltage):
        ax.spines[["top","right"]].set_visible(False)
    output.mkdir(parents=True, exist_ok=True)
    fig.savefig(output/"posterior-checks.png", dpi=155)
    plt.close(fig)
    result = dict(train_anchors_per_seed=2048, classifier_fit_pairs_per_seed=4096,
                  independent_test_pairs_per_seed=3072, joint_test_by_seed=scores,
                  student_training_seconds=student_seconds, allen=forecast)
    (output/"posterior-checks.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("runs"))
    parser.add_argument("--output", type=Path, default=Path("experiments"))
    args = parser.parse_args()
    render(args.root, args.output)
