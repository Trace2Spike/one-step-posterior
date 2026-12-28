# Trace2Spike

**One-Step Diffusion Posterior Sampling for Cross-Stimulus Neuronal Prediction**

[Report · 8 pages](paper/report.pdf) · [Appendix · 8 pages](paper/extended-report.pdf) · [Experiment index](experiments/README.md) · [Model weights](artifacts/) · [Code](trace2spike/)

We use three voltage traces from a neuron to predict how likely it is to fire under a new current pulse. A one-step student distilled from a diffusion model draws samples from the posterior over the cell’s biophysical parameters. We simulate each new pulse with the same samples. The fraction of simulations that produce a spike gives its predicted probability.

![Three voltage traces, posterior conductance samples and 64 simulated outcomes for each of three new pulses](assets/three-pulses.png)

In this simulated example, the cell stayed silent in response to the 5 ms pulse and fired in response to the 10 ms pulse. For the 5 ms pulse, 40 of the 64 posterior draws produced a spike. [Inspect the predictions](experiments/response-transfer/README.md)

## Results

| Experiment | Finding |
| --- | --- |
| [Cross-stimulus prediction](experiments/response-transfer/README.md) | Across 4,096 simulated cells, replacing a single parameter estimate with 64 posterior draws reduced the 5 ms Brier score from **0.0947 to 0.0678**. The largest gains occurred [near the firing threshold](experiments/sampling-supplement/regions.csv). |
| [Posterior sampling](experiments/extended/README.md) | In the two-conductance benchmark, the student drew 256 pairs **101.5× faster** than the 32-step teacher. In the five-parameter model, [forward simulation](experiments/sampling-supplement/README.md) took most of the prediction time. |
| [Current selection](experiments/closed-loop/README.md) | From a cached trace, median decision time was **0.783 ms** for the student and **8.096 ms** for the flow. Replanning and an optimized fixed schedule gave similar count errors after three pulses. |
| [Adaptive stopping](experiments/active-inference/README.md) | With a fixed current order, stopping early saved **21.9%** of pulses. Synchrony accuracy was 91.9% with early stopping and 91.6% with three pulses. |
| [Recorded neurons](experiments/cross-waveform/README.md) | Across 44 cells, the student predicted a spike in **81.9%** of trials within the first 5 ms of a 50 ms pulse. We observed a spike in **4.5%** of trials. |

The student first learns to reproduce the teacher’s final samples, then minimizes the energy score against known simulation parameters. In [five paired runs](experiments/claim-check/README.md) on the five-parameter task, training the same network from scratch produced similar spike prediction errors.

## Check the results

Run this command from the repository root with Python 3.12. It checks the file manifests and recomputes the main comparisons from saved summaries offline, using the standard library.

```bash
python scripts/verify_results.py
```

## Run the models

The tested Linux environment uses Python 3.12 and PyTorch 2.9.1 on CPU. Install [uv](https://docs.astral.sh/uv/) and run the following commands from the root.

```bash
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install --index-url https://download.pytorch.org/whl/cpu 'torch==2.9.1+cpu'
uv pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest discover -s tests
```

After a neuron stays silent at 60 pA, the fitted count model can select the next current from six available levels.

```bash
python -m trace2spike.closed_loop --amps '[20,60,100,140,180,220]' --history '{"60":0}' --policy horizon
```

For voltage-based predictions, start with the [encoder and student](trace2spike/spectral_fit.py), [posterior weights](artifacts/active-inference/spectral-posterior.pt) and [pulse replay](trace2spike/response_transfer.py). The [experiment index](experiments/README.md) maps figures and tables to measurements, protocols and commands. The recording studies retrieve data from the original public archives.

## Build the reports

The main report and appendix compile independently. All eight figures are included in [paper/figures](paper/figures/). Run XeLaTeX twice per document to resolve references. See the [report guide](paper/README.md) for figure sources and regeneration commands.

```bash
cd paper
for report in report extended-report; do
  xelatex -halt-on-error "$report.tex"
  xelatex -halt-on-error "$report.tex"
done
```

[Third-party sources and licenses](third_party/README.md)
