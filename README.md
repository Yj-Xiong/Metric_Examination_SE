# Metric_Examination_SE

Code and supplementary resources for “A Review for Speech Quality Assessment in Speech Enhancement: From Traditional to Neural Prediction Metrics.” The repository includes the metric implementations and configurations used in the review, the data behind Figures 5–7, and a standalone evaluation package.

Open the [evaluation resource page](https://yj-xiong.github.io/Metric_Examination_SE/) for the figures and searchable result tables.

## Metric implementations

The implementation index records each metric’s primary reference, runner entry point, required inputs, and availability: [`metric_implementation_guide.csv`](data/versions/metric_implementation_guide.csv).

| Metric group | Main implementation entry points |
|---|---|
| Conditional signal and spectral measures | `score_audio.py:make("classical")` → `scripts/acoustic.py:score()`; LPC measures use `scripts/acoustic.py:spectral_envelope()` |
| Perceptual and intelligibility measures | `score_audio.py:make()` → `scripts/predict.py:predict_function()`; non-matching-reference methods use `scripts/auxiliary.py:scorer()` |
| Non-intrusive acoustic measures | `scripts/predict.py:predict_function("acoustic")` → SRMR, nSRMR, and ModA implementations in `scripts/acoustic.py` |
| Downstream measures | Whisper WER/CER and LID in `scripts/predict.py`; speaker and emotion similarity in `scripts/identity.py`; EER and Beep-PER use `scripts/verification.py` and `scripts/beep.py` |

Detailed setup and metric-specific handling are in the [evaluator README](docs/full_evaluation_lite_README.md). The [metric implementation notes](docs/METRIC_IMPLEMENTATIONS.md) describe the runner paths and configuration choices.

## Results

- [Compact values for Figures 5–7](data/generated/figure_5_7_appendix_values.csv)
- [Complete plotted coefficient table](data/generated/figure_5_7_coefficients_wide.csv)
- [Long-format coefficient table](data/generated/figure_5_7_coefficients_long.csv)
- [Editable taxonomy table from Section V](docs/objective_metric_taxonomy_table.tex)

The resource page displays the paper figures and lets readers filter each result table by case, year, and recording group.

## Run the evaluation package

```bash
unzip -q tools/full_evaluation_lite.zip
cd full_evaluation_lite
python3 score_audio.py --list
python3 score_audio.py ../recordings.zip -o ../results --metrics single --device cpu
```

See the [setup and usage guide](docs/full_evaluation_lite_README.md) for installation, input conditions, metric selection, alignment, and result files.

## Citation

If you use the implementation or aggregate results, cite the accompanying review manuscript.
