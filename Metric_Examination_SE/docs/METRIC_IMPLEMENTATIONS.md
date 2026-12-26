# Metric references and implementations

The searchable catalog is available in the [resource page](../index.html) and as [`metric_implementation_guide.csv`](../data/versions/metric_implementation_guide.csv). Each row gives the metric name, primary source cited in the paper, code entry point in `full_evaluation_lite`, additional input or configuration, and package status.

Implementation paths refer to the standalone package bundled in this repository. Metric-specific values that affect interpretation are recorded in the package README, including matched and non-matching reference requirements, alignment options, fixed model inputs, and special handling for long or low-activity recordings.

The detailed implementation-version and model-asset manifests are separate technical records. They support package verification and are linked from the resource page without placing hashes in the main metric catalog.
