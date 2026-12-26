# Metric_Examination_SE

Code and supplementary resources accompanying “A Review for Speech Quality Assessment in Speech Enhancement: From Traditional to Neural Prediction Metrics.” The evaluation page hosts implementation paths, settings, figures, and results.

[Evaluation page](https://yj-xiong.github.io/Metric_Examination_SE/) · [Standalone evaluator](tools/full_evaluation_lite.zip)

## Metrics evaluated in Figures 5–7

Only outputs calculated with the source-backed evaluator and reported in Figures 5–7 are listed below. Output labels follow the paper figures. Multiple outputs from one predictor share its source reference.

### Conditional

- **SCOREQ (NMR)** — [SCOREQ: Speech quality assessment with contrastive regression](https://doi.org/10.52202/079017-3353) (2024); measured outputs: `SCOREQ-NMR*`.
- **CSIG, CBAK, COVL** — [Evaluation of objective measures for speech enhancement](https://doi.org/10.21437/interspeech.2006-84) (2006); measured outputs: `CBAK`, `COVL`.
- **PAM** — [PAM: Prompting audio-language models for audio quality assessment](https://doi.org/10.21437/interspeech.2024-325) (2024); measured outputs: `PAM*`.
- **Segmental SNR** — [Adaptive quantizing in speech coding systems](https://www.static.tu.berlin/fileadmin/www/10002201/P.NOLL-VEROEFF.pdf#page=7) (1974); measured outputs: `segSNR`.
- **PESQ** — [PESQ—The new ITU standard for end-to-end speech quality assessment](https://aes.org/publications/elibrary-page/?id=11063) (2000); measured outputs: `PESQ`.
- **SpeechBERTScore** — [SpeechBERTScore: Reference-aware automatic evaluation of speech generation leveraging NLP evaluation metrics](https://doi.org/10.21437/interspeech.2024-1508) (2024); measured outputs: `SpeechBERTScore*`.
- **wSTMI** — [Speech intelligibility prediction using spectro-temporal modulation analysis](https://doi.org/10.1109/taslp.2020.3039929) (2021); measured outputs: `wSTMI`.
- **NCM** — [Analysis of speech-based speech transmission index methods with implications for nonlinear operations](https://doi.org/10.1121/1.1804628) (2004); measured outputs: `NCM`.
- **eSTOI** — [An algorithm for predicting the intelligibility of speech masked by modulated noise maskers](https://doi.org/10.1109/taslp.2016.2585878) (2016); measured outputs: `eSTOI`.
- **ViSQOL (speech)** — [ViSQOL: The virtual speech quality objective listener](https://arrow.tudublin.ie/scschcomcon/163/) (2012); measured outputs: `ViSQOL`.
- **STOI** — [A short-time objective intelligibility measure for time-frequency weighted noisy speech](https://doi.org/10.1109/ICASSP.2010.5495701) (2010); measured outputs: `STOI`.
- **CSII** — [Coherence and the speech intelligibility index](https://doi.org/10.1121/1.1862575) (2005); measured outputs: `CSII-M`, `CSII-H`, `CSII-L`.
- **MCD** — [Mel-cepstral distance measure for objective speech quality assessment](https://doi.org/10.1109/pacrim.1993.407206) (1993); measured outputs: `MCD`.
- **STGI** — [A spectro-temporal glimpsing index (STGI) for speech intelligibility prediction](https://doi.org/10.21437/interspeech.2021-605) (2021); measured outputs: `STGI`.
- **fwSNRseg** — [A study of complexity and quality of speech waveform coders](https://doi.org/10.1109/icassp.1978.1170567) (1978); measured outputs: `fwSNRseg`.

### Non-intrusive

- **Uni-VERSA-Ext** — [Improving speech enhancement with multi-metric supervision from learned quality assessment](https://doi.org/10.1109/ASRU65441.2025.11434718) (2025); measured outputs: `UX NISQA MOS†`, `UX SCOREQ†`, `UX Distill-MOS†`, `UX PESQc2†`, `UX SIGMOS REV†`, `UX PESQ†`, `UX DNSMOS OVRL†`, `UX SIGMOS OVRL†`, `UX SIGMOS COL†`, `UX MOS*`, `UX eSTOI†`, `UX MCD†`, `UX Spk. sim.†`, `UX SIGMOS SIG†`, `UX SpeechBERT†`, `UX SDR†`, `UX SIGMOS NOI†`, `UX LPS†`, `UX SIGMOS DIS†`.
- **ARECHO** — [ARECHO: Autoregressive evaluation via chain-based hypothesis optimization for speech multi-metric estimation](https://doi.org/10.52202/085713-3000) (2025); measured outputs: `AR NISQA MOS†`, `AR AB CU†`, `AR NISQA LOUD†`, `AR PLCMOS†`, `AR AB PQ†`, `AR UTMOS†`, `AR SHEET-SSQA†`, `AR SCOREQ-NMR†`, `AR DNSMOS P.808†`, `AR WSS†`, `AR DNSMOS OVRL†`, `AR PESQ†`, `AR NISQA NOI†`, `AR SI-SNR†`, `AR SCOREQ-NR†`, `AR CSII-L†`.
- **SCOREQ (NR)** — [SCOREQ: Speech quality assessment with contrastive regression](https://doi.org/10.52202/079017-3353) (2024); measured outputs: `SCOREQ-NR*`.
- **Uni-VERSA (NR)** — [Uni-VERSA: Versatile speech assessment with a unified network](https://doi.org/10.21437/Interspeech.2025-1960) (2025); measured outputs: `UV MOS*`, `UV SHEET-SSQA†`, `UV PESQ†`, `UV DNSMOS P.808†`.
- **UrgentMOS (NR)** — [URGENT-MOS: Unified multi-metric and preference learning for robust speech quality assessment](https://doi.org/10.21437/interspeech.2026-1671) (2026); measured outputs: `UrgentMOS*`.
- **WAWEnets** — [WAWEnets: A No-Reference Convolutional Waveform-Based Approach to Estimating Narrowband and Wideband Speech Quality](https://www.its.ntia.gov/publications/details?pub=3242) (2020); measured outputs: `WE6 MOS*`, `WE6 ViSQOL†`, `WE6 PESQ†`, `WE6 POLQA†`, `WE6 NOI*`, `WE6 PEMO†`.
- **Audiobox Aesthetics** — [Meta Audiobox Aesthetics: Unified automatic assessment for speech, music and sound](https://doi.org/10.1109/asru65441.2025.11434623) (2025); measured outputs: `AB CE*`, `AB CU*`.
- **SQ-AST** — [SQ-AST: A Transformer-based model for speech quality prediction](https://doi.org/10.21437/interspeech.2025-2683) (2025); measured outputs: `SQ-AST NOI*`, `SQ-AST MOS*`.
- **SQUIM Objective model** — [TorchAudio-SQUIM: Reference-less speech quality and intelligibility measures in TorchAudio](https://doi.org/10.1109/icassp49357.2023.10096680) (2023); measured outputs: `SQUIM PESQ†`, `SQUIM SI-SDR†`, `SQUIM STOI†`.
- **NISQA (NR)** — [NISQA: A deep CNN-Self-Attention model for multidimensional speech quality prediction with crowdsourced datasets](https://doi.org/10.21437/interspeech.2021-299) (2021); measured outputs: `NISQA NOI*`, `NISQA MOS*`, `NISQA LOUD*`, `NISQA COL*`, `NISQA DIS*`.
- **DNSMOS P.835** — [DNSMOS P.835: A non-intrusive perceptual objective speech quality metric to evaluate noise suppressors](https://doi.org/10.1109/icassp43922.2022.9746108) (2022); measured outputs: `DNSMOS BAK*`.
- **PLCMOS (NR)** — [PLCMOS – a data-driven non-intrusive metric for the evaluation of packet loss concealment algorithms](https://doi.org/10.21437/interspeech.2023-1532) (2023); measured outputs: `PLCMOS*`.
- **SIGMOS** — [ICASSP 2024 speech signal improvement challenge](https://doi.org/10.1109/ojsp.2025.3526550) (2025); measured outputs: `SIGMOS NOI*`, `SIGMOS OVRL*`, `SIGMOS SIG*`.
- **Distill-MOS** — [Distillation and pruning for scalable self-supervised representation-based speech quality assessment](https://doi.org/10.1109/icassp49660.2025.10888007) (2025); measured outputs: `Distill-MOS*`.
- **UTMOS** — [UTMOS: UTokyo-SaruLab system for VoiceMOS challenge 2022](https://doi.org/10.21437/interspeech.2022-439) (2022); measured outputs: `UTMOS*`.
- **SSL-MOS** — [Utilizing self-supervised representations for MOS prediction](https://doi.org/10.21437/interspeech.2021-2013) (2021); [Generalization ability of MOS prediction networks](https://doi.org/10.1109/icassp43922.2022.9746395) (2022; implementation checkpoint); measured outputs: `SSL-MOS*`.

### Downstream task

- **Speaker similarity** — [Deep neural networks for small footprint text-dependent speaker verification](https://doi.org/10.1109/icassp.2014.6854363) (2014); measured outputs: `Spk. sim.*`.
- **LPS** — [Evaluation metrics for generative speech enhancement methods: Issues and perspectives](https://doi.org/10.30420/456164052) (2023); measured outputs: `LPS*`.

## Results and evaluator

- [Figure 5–7 values](data/generated/figure_5_7_appendix_values.csv)
- [Full coefficient data](data/generated/figure_5_7_coefficients_wide.csv) · [Long-format data](data/generated/figure_5_7_coefficients_long.csv)
- [Calculated output-to-source implementation map](data/generated/figure_5_7_source_implementations.csv)
- [Evaluation resource page](https://yj-xiong.github.io/Metric_Examination_SE/)
- [Standalone evaluator](tools/full_evaluation_lite.zip) · [Setup and use](docs/full_evaluation_lite_README.md)

```bash
unzip -q tools/full_evaluation_lite.zip
cd full_evaluation_lite
python3 score_audio.py --list
python3 score_audio.py ../recordings.zip -o ../results --metrics single --device cpu
```

## Citation

If you use these resources, cite the accompanying review manuscript.
