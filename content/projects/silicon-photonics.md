Title: An automated design platform for silicon photonics
Organization: SiliconPhotonics · Independent engineering
Category: Photonics
Track: Scientific
Status: Benchmarked platform
Summary: From a measured microring spectrum to a calibrated model, a wafer-level variability map and a checked GDS layout, with every number reproducible from a single benchmark run.
Visual: photonics

## The problem
A photonic chip comes back from the fab and the lab returns thousands of transmission spectra. An engineer needs to know which device produced each trace, where its resonances lie, how the fabricated device differs from the design, and what to change in the next layout. I built a platform that does that end to end for the silicon microring resonator, and keeps every result traceable to its input data.
## What the platform does
- Registers each measured spectrum with its provenance in an append-only store, keyed by SHA-256.
- Removes the grating-coupler envelope, fits every resonance and calibrates the ring compact model with 95 % confidence intervals.
- Evaluates the calibration on held-out dies or spatial tiles, so a model is never scored on the devices it was fitted to.
- Maps cross-die variability with a Gaussian process and converts it into waveguide width and height deviations.
- Chooses a ring radius and gap that maximise yield for a spec, then draws the CORNERSTONE Si220 layout as GDS and checks it.
- Exposes all of it as ten typed tools that a local LLM agent can call, with operator approval for anything that touches measured data.
## Benchmarks on real measurements
The acceptance suite runs on 2,737 spectra: a synthetic six-die set, the UBC SiP-variability chip 10 (371 rings) and an IME A*STAR wafer (2,074 racetracks on 34 dies, plus a 244-device repeat run). The full suite takes about 90 seconds. It passes 12 of its 14 acceptance targets. The two misses are reported, not tuned away: they show the known limit of separating loss from coupling in a single intensity spectrum.
::figure photonics-holdout
| Benchmark | Result |
| --- | --- |
| Devices characterised, chip 10 | 370 / 371 (99.7 %) |
| Devices characterised, wafer | 2,057 / 2,074 (99.2 %) |
| Held-out resonance-wavelength error, wafer | 2.42 nm → 0.68 nm with the spatial model |
| Spatial model 95 % interval coverage | 0.953 (target 0.90–0.99) |
| Correlation length of fabrication variation | 4.6 mm (literature: 4–5 mm) |
| Recovered width / height deviation vs. published values | Δw 7.74 nm (paper 7.71), Δh −1.59 nm (paper −1.72) |
| Measurement repeatability, resonance position | 3 pm |
| Yield-maximised ring design (assumed variation) | 99.2 ± 0.2 %, vs. 0 % for the default design |
| Layout and design checks | 0 violations on both GDS files |
| Rerun against a reference run | every metric agrees at rtol 10⁻⁶ |
## Reading the numbers honestly
The measured devices were fabricated by IME A*STAR, not CORNERSTONE, and are labelled that way everywhere. The design yield uses an assumed fabrication variation, so it ranks designs rather than predicting a fab yield. The layout checks cover the open PDK's stated rules; it has no foundry DRC deck, so they are not a sign-off. Resonance wavelength varies by more than one free spectral range across a chip, so it needs thermal tuning rather than a layout change.
## Reproducibility
Every benchmark run records its config hash, git SHA, package versions, the SHA-256 of every input file and a fingerprint of each dataset, then writes a self-contained HTML report. The published report below is the run from 3 December 2026 on commit 26043c7, checked against an earlier run with zero metric differences.
[Open the full acceptance report](../../reports/silicon-photonics-acceptance.html) · [Source on GitHub](https://github.com/lubomir-angelov/automated-chip-design-platform)
