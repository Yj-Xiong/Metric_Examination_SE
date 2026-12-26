#!/usr/bin/env python3
"""Recompute condition-level LCC, SRCC and clustered bootstrap intervals.

Input CSV columns are metric, score, mos and optionally cluster. Rows must be
condition-level observations. The script does not infer references or fill
missing metric values.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr


def coefficients(frame, score, mos):
    x = pd.to_numeric(frame[score], errors="coerce")
    y = pd.to_numeric(frame[mos], errors="coerce")
    ok = x.notna() & y.notna() & np.isfinite(x) & np.isfinite(y)
    x, y = x[ok].to_numpy(float), y[ok].to_numpy(float)
    if len(x) < 3 or np.std(x) == 0 or np.std(y) == 0:
        return np.nan, np.nan, int(len(x))
    pearson = pearsonr(x, y)
    spearman = spearmanr(x, y)
    # scipy returns named results in current releases and plain tuples in older ones.
    r = getattr(pearson, "statistic", pearson[0])
    rho = getattr(spearman, "statistic", spearman[0])
    return float(r), float(rho), int(len(x))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("-o", "--output", default="correlations.json")
    ap.add_argument("--score-column", default="score")
    ap.add_argument("--mos-column", default="mos")
    ap.add_argument("--metric-column", default="metric")
    ap.add_argument("--cluster-column", default="cluster")
    ap.add_argument("--replicates", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=20261129)
    args = ap.parse_args()
    data = pd.read_csv(args.csv)
    needed = {args.metric_column, args.score_column, args.mos_column}
    missing = needed.difference(data.columns)
    if missing:
        raise SystemExit(f"Missing columns: {sorted(missing)}")
    rng = np.random.default_rng(args.seed)
    out = []
    for metric, g in data.groupby(args.metric_column, sort=False):
        r, rho, n = coefficients(g, args.score_column, args.mos_column)
        if args.cluster_column in g.columns:
            clusters = [x for _, x in g.groupby(args.cluster_column, sort=False)]
        else:
            clusters = [g.iloc[[i]] for i in range(len(g))]
        boot_r, boot_rho = [], []
        if len(clusters) >= 3:
            for _ in range(args.replicates):
                sample = pd.concat([clusters[i] for i in rng.integers(0, len(clusters), len(clusters))], ignore_index=True)
                br, bs, _ = coefficients(sample, args.score_column, args.mos_column)
                if np.isfinite(br) and np.isfinite(bs):
                    boot_r.append(br); boot_rho.append(bs)
        out.append({
            "metric": metric, "lcc": r, "srcc": rho, "mean_lcc_srcc": (r + rho) / 2 if np.isfinite(r) and np.isfinite(rho) else np.nan,
            "lcc_lower": float(np.quantile(boot_r, .025)) if boot_r else np.nan,
            "lcc_upper": float(np.quantile(boot_r, .975)) if boot_r else np.nan,
            "srcc_lower": float(np.quantile(boot_rho, .025)) if boot_rho else np.nan,
            "srcc_upper": float(np.quantile(boot_rho, .975)) if boot_rho else np.nan,
            "n": n, "clusters": len(clusters), "replicates": args.replicates, "seed": args.seed,
        })
    Path(args.output).write_text(json.dumps(out, indent=2, allow_nan=False) + "\n")
    print(f"Wrote {len(out)} metric rows to {args.output}")


if __name__ == "__main__":
    main()
