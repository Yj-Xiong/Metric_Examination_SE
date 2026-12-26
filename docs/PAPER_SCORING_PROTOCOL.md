# Paper scoring protocol

This file records the calculation choices used for the aggregate tables behind Figures 5–7. It does not distribute the input recordings, listener-level ratings, or per-utterance score pairs.

## Correlation unit

Each condition-level observation pairs an objective output with the mean listener rating for the same enhanced output. Pearson LCC and Spearman SRCC are computed on these pairs. Error and distance measures are sign-reversed before correlation so that larger values represent better quality. The reported mean is `(LCC + SRCC) / 2`, computed before display rounding.

Case 1-A contains 224 utterance-system pairs and Case 1-B contains 96. Case 2 contains 900 pairs. URGENT is analyzed by year and by Full, Simulated, and Real scopes. Bootstrap intervals use 2,000 replicates. Case 1 resamples individual pairs. Cases 2 and 3 resample source utterances together with all enhanced outputs derived from each source.

## Implementations and preprocessing

- Cases 1 and 2 use the absolute MOS head of UrgentMOS.
- NORESQA, NOMAD, and SCOREQ-NMR receive cyclic non-matching clean recordings according to the paper's documented sample-ID rule. This is an evaluation condition, not a matched reference.
- Case 1 WAWEnets outputs are averaged over non-overlapping 3-s windows with more than 45% active speech.
- Automatic transcripts use multilingual Whisper large-v3-turbo with beam size 5 and temperature 0. Case 3 challenge transcript scores against official transcripts remain separate from automatic-transcript comparisons.
- Text normalization applies case and Unicode compatibility normalization. Chinese text is converted to simplified characters, and word boundaries use ICU 58.2.
- LPS uses a separate phoneme recognizer. Speaker and emotion similarity use cosine similarity of RawNet3 and emotion2vec embeddings against the matched clean utterance.

The metric guide maps each displayed measure to the source cited in the paper, its implementation entry point, and the input conditions needed to run it. Detailed package and asset verification records are separate from the human-readable metric guide. The paper's displayed tables contain aggregate results only.
