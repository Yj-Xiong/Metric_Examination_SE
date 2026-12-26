# Metric_Examination_SE

Companion resources for the review of objective speech-enhancement evaluation. The repository follows a reader-first layout: metric references and implementation entry points, aggregate paper results, then the reusable evaluation package.

## Open the resource page

Open [`index.html`](index.html) in a browser. It works offline and provides:

- vector figures and searchable, appendix-style correlation tables for Figures 5–7;
- a searchable metric guide linking each measure to its primary cited source, implementation entry point, input requirements, and availability;
- the standalone evaluator and its setup instructions.

CSV files are provided for the result tables and the metric guide. The full coefficient export is separate from the compact table values.

## Run the evaluator

The package uses Linux x86-64 and Python 3.10. UrgentMOS uses a separate Python 3.11 environment. For installation, input requirements, metric selection, alignment behavior, and output files, see [`docs/full_evaluation_lite_README.md`](docs/full_evaluation_lite_README.md).

```bash
unzip -q tools/full_evaluation_lite.zip
cd full_evaluation_lite
python3 score_audio.py --list
python3 score_audio.py ../recordings.zip -o ../results --metrics single --device cpu
```

Review `scores.csv`, `coverage.csv`, `families.csv`, and `issues.csv` together. Conditional measures and non-matching-reference methods require the corresponding additional audio inputs.

## Files

- `data/generated/figure_5_7_appendix_values.csv` contains only the displayed metric values, confidence intervals, and means.
- `data/generated/figure_5_7_coefficients_wide.csv` and `figure_5_7_coefficients_long.csv` contain the complete plotted coefficient records.
- `data/versions/metric_implementation_guide.csv` is the human-readable metric, source, code, and configuration index.
- `data/versions/metric_implementation_versions.csv`, `model_assets.csv`, `runtime_assets.csv`, and `assets.json` are technical version and integrity records.
- `docs/objective_metric_taxonomy_table.tex` is the editable Section V taxonomy table.
- `docs/PAPER_SCORING_PROTOCOL.md` summarizes the calculation units and analysis choices used for Figures 5–7.
- `tools/full_evaluation_lite.zip` is the standalone evaluator package.

No speech recordings, listener-level ratings, utterance identifiers, or per-utterance score pairs are distributed. The aggregate results and original project text follow [`LICENSE`](LICENSE). Bundled third-party code, runtime components, and model files retain their own terms; see [`NOTICE.md`](NOTICE.md).
