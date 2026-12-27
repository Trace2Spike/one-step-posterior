"""Rebuild Figures C1 and E1 from the archived cell scores and timing samples."""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "experiments"
OUT = ROOT / "paper" / "figures"
BLUE, RUST = "#265779", "#b54c35"
STYLE = {
    "font.family": "STIXGeneral", "font.size": 8.7, "pdf.fonttype": 42,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.linewidth": 0.5,
    "axes.spines.right": False, "axes.spines.top": False,
    "axes.edgecolor": "#777777", "axes.labelpad": 2.5,
    "xtick.major.size": 2, "ytick.major.size": 2,
    "xtick.major.pad": 2, "ytick.major.pad": 2,
    "legend.frameon": False, "legend.fontsize": 8.3, "path.simplify": False,
}


def save(fig, name):
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)


def stimulus_grid():
    with (DOCS / "sampling-supplement" / "grid.csv").open() as stream:
        scores = {(r["method"], float(r["duration_ms"]), float(r["current_pA"])): float(r["brier"])
                  for r in csv.DictReader(stream)}
    currents = sorted({key[2] for key in scores})
    durations = sorted({key[1] for key in scores}, reverse=True)
    methods = [
        ("point", "Point estimate"), ("diffusion", "One-step student"),
        ("scratch", "Student from scratch"), ("point-residual", "Point estimate + residuals"),
        ("mdn", "Mixture density network"), ("flow", "Conditional spline flow"),
    ]
    scale = LinearSegmentedColormap.from_list(
        "sequential", ["#f6f8fa", "#deebf3", "#98b9ce", "#427396", "#103d5b"])
    fig = plt.figure(figsize=(6.47, 3.22))
    for n, (key, title) in enumerate(methods):
        row, col = divmod(n, 3)
        ax = fig.add_axes([.077 + .301 * col, .56 - row * .375, .28, .281])
        grid = np.array([[scores[key, d, c] for c in currents] for d in durations])
        im = ax.imshow(grid, cmap=scale, vmin=0, vmax=.16, aspect="auto", interpolation="none")
        if grid.max() > im.get_clim()[1]:
            raise ValueError("Brier score exceeds the shared scale")
        ax.set_xticks(range(len(currents)), [f"{c:g}" for c in currents], rotation=47, ha="right")
        ax.set_yticks(range(len(durations)), [f"{d:g}" for d in durations])
        ax.tick_params(labelbottom=(row == 1), labelleft=(col == 0), length=0, pad=2.5)
        ax.set_title(title, fontsize=9.1, loc="center", pad=3)
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_linewidth(.3)
            spine.set_edgecolor("#bccbd5")
    fig.text(.019, .515, "Pulse duration (ms)", rotation=90, ha="center", va="center")
    fig.text(.52, .028, "Current (pA)", ha="center")
    cax = fig.add_axes([.25, .951, .54, .023])
    cbar = fig.colorbar(im, cax=cax, orientation="horizontal", ticks=np.linspace(0, .16, 5))
    cbar.outline.set_visible(False)
    cbar.ax.tick_params(length=0, pad=1.5)
    fig.text(.206, .962, "Brier score", va="center", ha="right")
    save(fig, "stimulus-grid-methods")


def ecdf(ax, values, label, color, style="-"):
    times = np.sort(values)
    ax.step(times, np.arange(1, len(times) + 1) / len(times), where="post",
            label=label, color=color, ls=style, lw=1.12)


def timing():
    fig = plt.figure(figsize=(6.47, 2.14))
    left = fig.add_axes([.088, .23, .405, .63])
    right = fig.add_axes([.574, .23, .409, .63])
    for ax, title in [(left, "a    Selecting the next current"),
                      (right, "b    Replaying a recorded voltage trace")]:
        ax.set_title(title, loc="left", pad=5, fontsize=9.6)
        ax.set_ylim(0, 1.02)
        ax.set_yticks(np.arange(0, 1.1, .2))
        ax.axvline(1, color="#575757", lw=.7, ls=":")
        ax.grid(axis="y", lw=.39, color="#d6dce0")
        ax.set_axisbelow(True)
    left.set_ylabel("Fraction completed")
    left.set_xlabel("Time from cached voltage (ms)")
    left.set_xscale("log")
    left.set_xlim(.5, 15)
    left.set_xticks([.5, 1, 2, 5, 10, 15], ["0.5", "1", "2", "5", "10", "15"])
    left.minorticks_off()
    with np.load(DOCS / "closed-loop" / "latency-samples.npz") as data:
        ecdf(left, data["one-step/risk"], "One-step student", BLUE)
        ecdf(left, data["flow/risk"], "Spline flow", RUST, "--")
    left.legend(loc="center", bbox_to_anchor=(.54, .49), handlelength=1.7)
    right.set_xlabel("Time from pulse onset (ms)")
    right.set_xlim(.87, 1.33)
    right.set_xticks([.9, 1, 1.1, 1.2, 1.3])
    for suffix, name, color, style in [("", "Run 1", BLUE, "-"), ("-repeat", "Run 2", RUST, "--")]:
        with np.load(DOCS / "active-inference" / f"latency{suffix}.npz") as data:
            # The timer starts when the first half millisecond of voltage is available.
            ecdf(right, .5 + data["0.5"], name, color, style)
    right.legend(loc="lower right", bbox_to_anchor=(.99, .02), handlelength=1.7)
    save(fig, "decision-time")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    with plt.rc_context(STYLE):
        stimulus_grid()
        timing()
