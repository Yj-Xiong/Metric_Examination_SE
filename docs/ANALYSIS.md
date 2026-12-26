# Recomputing correlations

The companion CSVs contain aggregate results, not the condition-level score pairs used to calculate them. If you have an authorized score table, use `scripts/recompute_correlations.py` with columns `metric`, `score`, `mos`, and optionally `cluster`.

```bash
python scripts/recompute_correlations.py condition_scores.csv \
  --score-column score --mos-column mos --cluster-column source_id \
  --replicates 2000 --seed 20261129 -o correlations.json
```

The script computes Pearson LCC, Spearman SRCC, their arithmetic mean, and pointwise 95% bootstrap intervals. When `cluster` is supplied, complete clusters are resampled together. This matches the cluster-level resampling principle used for the challenge cases. The script does not infer references, align audio, replace missing scores, or pool conditions automatically.
