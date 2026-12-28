"""Rebuild Figures B1, C1, E1 and E2 from the archived simulations, scores and timings."""

import csv
import json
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


def five_spikes():
    """Compare the five-spike reference set with the NPSE-32 posterior for A."""
    with np.load(DOCS / "extended" / "five-spikes.npz") as data:
        time, traces = data["time_ms"], data["voltage_mV"]
        pairs = data["conductances"]
        counts, posterior = data["five_spike_pairs"], data["posterior_A"]
    fig = plt.figure(figsize=(6.47, 1.88))
    wave = fig.add_axes([.075, .288, .337, .58])
    joint = fig.add_axes([.497, .288, .238, .58])
    zoom = fig.add_axes([.785, .288, .208, .58])
    wave.set_title("a    Voltage traces", loc="left", pad=4, fontsize=9.6)
    joint.set_title("b    Conductance pairs", loc="left", pad=4, fontsize=9.6)
    zoom.set_title("c    Detail near A", loc="left", pad=4, fontsize=9.6)
    for name, voltage, pair, color in zip("AB", traces, pairs, (BLUE, RUST)):
        wave.plot(time, voltage, color=color, lw=.85,
                  label=f"{name}  ({pair[0]:.1f}, {pair[1]:.1f})")
    wave.set(xlim=(0, 120), ylim=(-90, 58), xticks=np.arange(0, 121, 20),
             yticks=[-80, -40, 0, 40], xlabel="Time (ms)", ylabel="Voltage (mV)")
    joint.set(xlim=(.5, 80), ylim=(0, 15), xticks=[20, 40, 60, 80], yticks=[0, 5, 10, 15],
              xlabel="Sodium (mS/cm²)", ylabel="Potassium (mS/cm²)")
    zoom.set(xlim=(18, 32), ylim=(2.5, 6.5), xticks=[18, 22, 26, 30], yticks=[3, 4, 5, 6],
             xlabel="Sodium (mS/cm²)")
    for ax, size in [(joint, 1.9), (zoom, 6.0)]:
        ax.scatter(*counts.T, s=size, color="#a3aeb5", lw=0, alpha=.58, label="Five spikes")
        ax.scatter(*posterior.T, s=1.15 * size, color=BLUE, lw=0, alpha=.58, label="Posterior for A")
        for name, pair in zip("AB", pairs):
            ax.plot(*pair, marker="x", mew=2.2, ms=5, color="white", ls="none")
            ax.plot(*pair, marker="x", mew=1, ms=5, color="black", ls="none")
            shift = (14, 5) if name == "A" else (4, 4)
            ax.annotate(name, pair, xytext=shift, textcoords="offset points",
                        weight="bold", size=8.6,
                        bbox={"facecolor": "white", "edgecolor": "none", "pad": .3})
    joint.add_patch(plt.Rectangle((18, 2.5), 14, 4, fill=False, lw=.7, color=BLUE))
    for ax, center, scale in [(wave, .244, 1), (zoom, .745, 2.1)]:
        ax.legend(loc="lower center", bbox_to_anchor=(center, .008),
                  bbox_transform=fig.transFigure, ncol=2, columnspacing=1.4,
                  markerscale=scale, handletextpad=.45, handlelength=1.4,
                  borderaxespad=0, borderpad=0)
    save(fig, "five-spikes")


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


def accuracy_by_deadline():
    """Reproduce the nine deadlines in the sequential synchrony experiment."""
    summary = json.loads((DOCS / "active-inference" / "summary.json").read_text())
    series = [
        ("fixed/diffusion", "Student, fixed", BLUE, "o", 3.5, BLUE, "-"),
        ("fixed/direct", "Direct classifier, fixed", RUST, "s", 3, "white", (0, (4, 2))),
        ("random/diffusion", "Student, random", "#237a72", "^", 3, "#237a72", (0, (1, 1.6))),
        ("fixed/additive", "Summed evidence, fixed", "#555f6b", "D", 4.5, "none", "-."),
        ("fixed/gaussian", "Gaussian, fixed", "#92959b", "v", 3, "#92959b", (0, (1.5, 2))),
    ]
    seconds = np.arange(1, 10) * .55
    fig = plt.figure(figsize=(6.47, 2.48))
    ax = fig.add_axes([.078, .195, .547, .76])
    ax.set(xlim=(.4, 5.1), ylim=(64, 98), yticks=range(65, 100, 5),
           xlabel="Time from acquisition onset (s)", ylabel="Classification accuracy (%)")
    ax.set_xticks(seconds[::2], [f"{x:.2f}" for x in seconds[::2]])
    ax.set_axisbelow(True)
    ax.grid(axis="y", lw=.4, color="#d6dce0")
    ax.axhline(90, color="#888888", ls=(0, (4, 3)), lw=.6)
    ax.axvline(seconds[2], color="#555555", lw=.7, ls=":")
    key = fig.add_axes([.66, .228, .332, .68], xlim=(0, 1), ylim=(0, 1))
    key.axis("off")
    key.text(0, .93, "Readout and order", weight="bold", va="center")
    key.text(1, .93, "1.65 s", weight="bold", ha="right", va="center")
    key.axhline(.85, color="#777777", lw=.55)
    for i, (name, label, color, marker, size, fill, style) in enumerate(series):
        scores = 100 * np.asarray(summary["methods"]["9/" + name]["budgets"])
        y = .74 - .16 * i
        opts = dict(color=color, ls=style, marker=marker, ms=size,
                    lw=1.12, mew=.72, mfc=fill)
        ax.plot(seconds, scores, **opts)
        key.plot([0, .065, .13], [y] * 3, markevery=[1], **opts)
        key.text(.16, y, label, va="center", size=8.5)
        key.text(1, y, f"{scores[2]:.1f}%", ha="right", va="center", size=8.5)
    key.axhline(.008, color="#777777", lw=.55)
    save(fig, "accuracy-by-deadline")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True, parents=True)
    with plt.rc_context(STYLE):
        five_spikes()
        stimulus_grid()
        timing()
        accuracy_by_deadline()
