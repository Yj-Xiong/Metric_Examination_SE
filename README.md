# Metric_Examination_SE

Code and metric-source references accompanying “A Review for Speech Quality Assessment in Speech Enhancement: From Traditional to Neural Prediction Metrics.” The evaluation page hosts the implementation paths, settings, figures, and results.

[Evaluation page](https://yj-xiong.github.io/Metric_Examination_SE/) · [Standalone evaluator](tools/full_evaluation_lite.zip)

## Metric sources

Primary references cited in the review are grouped below by evaluation type. Multiple papers are listed where the metric row cites several sources.

### Conditional measures

- **SNR** — [The philosophy of PCM](https://doi.org/10.1109/jrproc.1948.231941) (1948)
- **Itakura--Saito** — [Analysis synthesis telephony based on the maximum likelihood method](https://cir.nii.ac.jp/crid/1574231875716873856) (1968)
- **STI** — [Beoordelen van spraakcommunicatiekanalen langs fysische weg](https://kivi.nl/_Resources/Persistent/9/4/0/0/94000c2e88ebb80a9db645646fa593741018b9eb/NERG%201970%20Deel%2035%20nr.%2010.pdf#page=8) (1970); [Evaluation of speech transmission channels by using artificial signals](https://www.steeneken.nl/wp-content/uploads/2017/08/STI-references-2014.pdf) (1971); [A physical method for measuring speech-transmission quality](https://doi.org/10.1121/1.384464) (1980)
- **Segmental SNR** — [Adaptive quantizing in speech coding systems](https://www.static.tu.berlin/fileadmin/www/10002201/P.NOLL-VEROEFF.pdf#page=7) (1974)
- **LLR** — [Minimum prediction residual principle applied to speech recognition](https://doi.org/10.1109/tassp.1975.1162641) (1975)
- **CD (CEP)** — [Distance measures for speech processing](https://doi.org/10.1109/tassp.1976.1162849) (1976)
- **LSD** — [Distance measures for speech processing](https://doi.org/10.1109/tassp.1976.1162849) (1976)
- **fwSNRseg** — [A study of complexity and quality of speech waveform coders](https://doi.org/10.1109/icassp.1978.1170567) (1978)
- **WSS** — [Prediction of perceived phonetic distance from critical-band spectra: A first step](https://doi.org/10.1109/icassp.1982.1171512) (1982)
- **BSD** — [An objective measure for predicting subjective quality of speech coders](https://doi.org/10.1109/49.138987) (1992)
- **ERLE** — [Analysis of an adaptive impulse response echo canceller](https://www.comsathistory.com/COMSAT%20Technical%20Review/CTR%20Spring%201972%2C%20V.%202-1%2C%20.PDF#page=3) (1972)
- **MCD** — [Mel-cepstral distance measure for objective speech quality assessment](https://doi.org/10.1109/pacrim.1993.407206) (1993)
- **PESQ** — [PESQ—The new ITU standard for end-to-end speech quality assessment](https://aes.org/publications/elibrary-page/?id=11063) (2000); [Perceptual evaluation of speech quality (PESQ): An objective method for end-to-end speech quality assessment of narrow-band telephone networks and speech codecs](https://www.itu.int/rec/T-REC-P.862/en) (2001); [Perceptual evaluation of speech quality (PESQ)-a new method for speech quality assessment of telephone networks and codecs](https://doi.org/10.1109/icassp.2001.941023) (2001)
- **LAR** — [Variable rate speech compression by encoding subsets of the PARCOR coefficients](https://repository.gatech.edu/bitstreams/b7d80cab-35d1-4057-8b0d-ba2d0482ac9d/download#page=12) (1983); [Neural networks versus codebooks in an application for bandwidth extension of speech signals](https://doi.org/10.21437/eurospeech.2003-227) (2003)
- **SDR, SIR, SAR** — [Proposals for performance measurement in source separation](https://citeseerx.ist.psu.edu/document?doi=0f1a03795c6c510b8488f8bc73d1bf7ed2a56bc9&repid=rep1&type=pdf) (2003); [Performance measurement in blind audio source separation](https://doi.org/10.1109/tsa.2005.858005) (2006)
- **NCM** — [Analysis of speech-based speech transmission index methods with implications for nonlinear operations](https://doi.org/10.1121/1.1804628) (2004)
- **CSII** — [Coherence and the speech intelligibility index](https://doi.org/10.1121/1.1862575) (2005)
- **PEMO-Q** — [PEMO-Q—a new method for objective audio quality assessment using a model of auditory perception](https://doi.org/10.1109/tasl.2006.883259) (2006)
- **CSIG, CBAK, COVL** — [Evaluation of objective measures for speech enhancement](https://doi.org/10.21437/interspeech.2006-84) (2006); [Evaluation of objective quality measures for speech enhancement](https://doi.org/10.1109/tasl.2007.911054) (2008)
- **SSDR** — [Quality assessment of speech enhancement systems by separation of enhanced speech, noise, and echo](https://doi.org/10.21437/interspeech.2007-307) (2007)
- **HASQI** — [The hearing-aid speech quality index (HASQI)](https://aes.org/publications/elibrary/elibrary-page/?id=15451) (2010); [The hearing-aid speech quality index (HASQI) version 2](https://doi.org/10.17743/jaes.2014.0006) (2014)
- **POLQA** — [OPTICOM, SwissQual and TNO win ITU competition and announce POLQA, the next-generation mobile voice quality testing standard](https://www.opticom.de/esystems/cms_opticom/news/pics/n73.pdf) (2010); [Perceptual objective listening quality assessment](https://www.itu.int/rec/T-REC-P.863-201110-I/en) (2011); [Perceptual objective listening quality prediction](https://www.itu.int/rec/T-REC-P.863/en) (2018); [Perceptual objective listening quality assessment (POLQA), the third generation ITU-T standard for end-to-end speech quality measurement part II—Perceptual model](https://aes.org/publications/elibrary/elibrary-page/?id=16829) (2013)
- **STOI** — [A short-time objective intelligibility measure for time-frequency weighted noisy speech](https://doi.org/10.1109/ICASSP.2010.5495701) (2010); [An algorithm for intelligibility prediction of time–frequency weighted noisy speech](https://doi.org/10.1109/tasl.2011.2114881) (2011)
- **PEASS** — [Subjective and Objective Quality Assessment of Audio Source Separation](https://doi.org/10.1109/TASL.2011.2109381) (2011)
- **sEPSM** — [Predicting speech intelligibility based on the signal-to-noise envelope power ratio after modulation-frequency selective processing](https://doi.org/10.1121/1.3621502) (2011); [A multi-resolution envelope-power based model for speech intelligibility](https://doi.org/10.1121/1.4807563) (2013); [Predicting speech intelligibility based on a correlation metric in the envelope power spectrum domain](https://doi.org/10.1121/1.4964505) (2016)
- **ViSQOL (speech)** — [ViSQOL: The virtual speech quality objective listener](https://arrow.tudublin.ie/scschcomcon/163/) (2012); [ViSQOL: An objective speech quality model](https://doi.org/10.1186/s13636-015-0054-9) (2015)
- **SRMR-CI, SRMR-HA, SRMR-HAcomp** — [Objective speech intelligibility measurement for cochlear implant users in complex listening environments](https://doi.org/10.1016/j.specom.2013.04.001) (2013); [On a reference-free speech quality estimator for hearing aids](https://doi.org/10.1121/1.4802186) (2013); [Objective quality and intelligibility prediction for users of assistive listening devices: Advantages and limitations of existing tools](https://doi.org/10.1109/msp.2014.2358871) (2015)
- **HASPI** — [The hearing-aid speech perception index (HASPI)](https://doi.org/10.1016/j.specom.2014.06.002) (2014)
- **PEMO-Q-HI** — [Predicting the perceived sound quality of frequency-compressed speech](https://doi.org/10.1371/journal.pone.0110260) (2014)
- **eSTOI** — [An algorithm for predicting the intelligibility of speech masked by modulated noise maskers](https://doi.org/10.1109/taslp.2016.2585878) (2016)
- **SI-SDR, SI-SNR, SI-SIR, SI-SAR** — [TasNet: Time-domain audio separation network for real-time, single-channel speech separation](https://doi.org/10.1109/icassp.2018.8462116) (2018); [SDR – half-baked or well done?](https://doi.org/10.1109/icassp.2019.8683855) (2019)
- **SIIB** — [An instrumental intelligibility metric based on information theory](https://doi.org/10.1109/lsp.2017.2774250) (2018)
- **2f-model** — [An efficient model for estimating subjective quality of separated audio source signals](https://doi.org/10.1109/waspaa.2019.8937179) (2019)
- **wSTMI** — [Speech intelligibility prediction using spectro-temporal modulation analysis](https://doi.org/10.1109/taslp.2020.3039929) (2021)
- **AECMOS** — [AECMOS: A speech quality assessment metric for echo impairment](https://doi.org/10.1109/icassp43922.2022.9747836) (2022)
- **HASA-Net, HASA-Net+** — [HASA-Net: A non-intrusive hearing-aid speech assessment network](https://doi.org/10.1109/asru51503.2021.9687972) (2021); [Multi-objective non-intrusive hearing-aid speech assessment model](https://doi.org/10.1121/10.0034362) (2024)
- **NORESQA** — [NORESQA: A framework for speech quality assessment using non-matching references](https://papers.nips.cc/paper_files/paper/2021/hash/bc6d753857fe3dd4275dff707dedf329-Abstract.html) (2021)
- **STGI** — [A spectro-temporal glimpsing index (STGI) for speech intelligibility prediction](https://doi.org/10.21437/interspeech.2021-605) (2021)
- **NORESQA-MOS** — [Speech quality assessment through MOS using non-matching references](https://doi.org/10.21437/interspeech.2022-407) (2022)
- **PLCMOS v0** — [INTERSPEECH 2022 audio deep packet loss concealment challenge](https://doi.org/10.21437/interspeech.2022-10829) (2022); [PLCMOS – a data-driven non-intrusive metric for the evaluation of packet loss concealment algorithms](https://doi.org/10.21437/interspeech.2023-1532) (2023)
- **NOMAD** — [NOMAD: Unsupervised learning of perceptual embeddings for speech enhancement and non-matching reference audio quality assessment](https://doi.org/10.1109/icassp48485.2024.10448028) (2024)
- **SCOREQ (NMR)** — [SCOREQ: Speech quality assessment with contrastive regression](https://doi.org/10.52202/079017-3353) (2024)
- **GPT--Whisper** — [A study on zero-shot non-intrusive speech assessment using large language models](https://doi.org/10.1109/icassp49660.2025.10889809) (2025)
- **PAM** — [PAM: Prompting audio-language models for audio quality assessment](https://doi.org/10.21437/interspeech.2024-325) (2024)
- **SpeechBERTScore** — [SpeechBERTScore: Reference-aware automatic evaluation of speech generation leveraging NLP evaluation metrics](https://doi.org/10.21437/interspeech.2024-1508) (2024)
- **UrgentMOS (pairwise)** — [URGENT-MOS: Unified multi-metric and preference learning for robust speech quality assessment](https://doi.org/10.21437/interspeech.2026-1671) (2026)

### Non-intrusive measures

- **ANIQUE+** — [Enhanced perceptual model for non-intrusive speech quality assessment](https://doi.org/10.1109/ICASSP.2006.1660149) (2006); [Auditory non-intrusive quality estimation plus (ANIQUE+): Perceptual model for non-intrusive estimation of narrowband speech quality](https://webstore.ansi.org/standards/atis/ATIS01000052006) (2006); [ANIQUE+: A new American national standard for non-intrusive estimation of narrowband speech quality](https://doi.org/10.1002/bltj.20228) (2007)
- **SRMR, nSRMR** — [A non-intrusive quality measure of dereverberated speech](https://musaelab.ca/pdfs/C24.pdf) (2008); [A non-intrusive quality and intelligibility measure of reverberant and dereverberated speech](https://doi.org/10.1109/tasl.2010.2052247) (2010); [An improved non-intrusive intelligibility metric for noisy and reverberant speech](https://doi.org/10.1109/iwaenc.2014.6953337) (2014)
- **MFBE--SVR** — [Nonintrusive quality assessment of noise suppressed speech with mel-filtered energies and support vector regression](https://doi.org/10.1109/tasl.2011.2174223) (2012)
- **ModA (normalized)** — [Predicting the intelligibility of reverberant speech for cochlear implant listeners with a non-intrusive intelligibility measure](https://doi.org/10.1016/j.bspc.2012.11.007) (2013)
- **Andersen CNN** — [Nonintrusive speech intelligibility prediction using convolutional neural networks](https://doi.org/10.1109/taslp.2018.2847459) (2018)
- **Quality-Net** — [Quality-Net: An end-to-end non-intrusive speech quality assessment model based on BLSTM](https://doi.org/10.21437/interspeech.2018-1802) (2018)
- **MOSNet** — [MOSNet: Deep learning-based objective assessment for voice conversion](https://doi.org/10.21437/interspeech.2019-2003) (2019)
- **DNSMOS P.808** — [DNSMOS: A non-intrusive perceptual objective speech quality metric to evaluate noise suppressors](https://doi.org/10.1109/icassp39728.2021.9414878) (2021)
- **SESQA** — [SESQA: Semi-supervised learning for speech quality assessment](https://doi.org/10.1109/icassp39728.2021.9414052) (2021)
- **STOI-Net** — [STOI-Net: A deep learning based non-intrusive speech intelligibility assessment model](https://arxiv.org/abs/2011.04292) (2020)
- **WAWEnets** — [WAWEnets: A No-Reference Convolutional Waveform-Based Approach to Estimating Narrowband and Wideband Speech Quality](https://www.its.ntia.gov/publications/details?pub=3242) (2020)
- **DNSMOS P.835** — [DNSMOS P.835: A non-intrusive perceptual objective speech quality metric to evaluate noise suppressors](https://doi.org/10.1109/icassp43922.2022.9746108) (2022)
- **MOSA-Net** — [Deep learning-based non-intrusive multi-objective speech assessment model with cross-domain features](https://doi.org/10.1109/taslp.2022.3205757) (2023)
- **NISQA (NR)** — [NISQA: A deep CNN-Self-Attention model for multidimensional speech quality prediction with crowdsourced datasets](https://doi.org/10.21437/interspeech.2021-299) (2021)
- **SSL-MOS** — [Utilizing self-supervised representations for MOS prediction](https://doi.org/10.21437/interspeech.2021-2013) (2021); [Generalization ability of MOS prediction networks](https://doi.org/10.1109/icassp43922.2022.9746395) (2022)
- **MTI-Net** — [MTI-Net: A multi-target speech intelligibility prediction model](https://doi.org/10.21437/interspeech.2022-10828) (2022)
- **SpeechLMScore** — [SpeechLMScore: Evaluating speech generation using speech language model](https://doi.org/10.1109/icassp49357.2023.10095710) (2023)
- **UTMOS** — [UTMOS: UTokyo-SaruLab system for VoiceMOS challenge 2022](https://doi.org/10.21437/interspeech.2022-439) (2022)
- **WV-MOS** — [HiFi++: A unified framework for bandwidth extension and speech enhancement](https://doi.org/10.1109/icassp49357.2023.10097255) (2023)
- **PLCMOS (NR)** — [PLCMOS – a data-driven non-intrusive metric for the evaluation of packet loss concealment algorithms](https://doi.org/10.21437/interspeech.2023-1532) (2023)
- **SQUIM Objective model** — [TorchAudio-SQUIM: Reference-less speech quality and intelligibility measures in TorchAudio](https://doi.org/10.1109/icassp49357.2023.10096680) (2023)
- **SCOREQ (NR)** — [SCOREQ: Speech quality assessment with contrastive regression](https://doi.org/10.52202/079017-3353) (2024)
- **Distill-MOS** — [Distillation and pruning for scalable self-supervised representation-based speech quality assessment](https://doi.org/10.1109/icassp49660.2025.10888007) (2025)
- **MaskQSS** — [Unsupervised face-masked speech enhancement using generative adversarial networks with human-in-the-loop assessment metrics](https://doi.org/10.1109/taslp.2024.3426996) (2024)
- **SIGMOS** — [ICASSP 2024 speech signal improvement challenge](https://doi.org/10.1109/ojsp.2025.3526550) (2025)
- **UTMOSv2** — [The T05 system for the VoiceMOS Challenge 2024: Transfer learning from deep image classifier to naturalness MOS prediction of high-quality synthetic speech](https://doi.org/10.1109/slt61566.2024.10832315) (2024)
- **VQScore** — [Self-supervised speech quality estimation and enhancement using only clean speech](https://proceedings.iclr.cc/paper_files/paper/2024/hash/2375085c9e5afdfcab8c564e42ec0019-Abstract-Conference.html) (2024)
- **Audiobox Aesthetics** — [Meta Audiobox Aesthetics: Unified automatic assessment for speech, music and sound](https://doi.org/10.1109/asru65441.2025.11434623) (2025)
- **ARECHO** — [ARECHO: Autoregressive evaluation via chain-based hypothesis optimization for speech multi-metric estimation](https://doi.org/10.52202/085713-3000) (2025)
- **Uni-VERSA (NR)** — [Uni-VERSA: Versatile speech assessment with a unified network](https://doi.org/10.21437/Interspeech.2025-1960) (2025)
- **Uni-VERSA-Ext** — [Improving speech enhancement with multi-metric supervision from learned quality assessment](https://doi.org/10.1109/ASRU65441.2025.11434718) (2025)
- **SQ-AST** — [SQ-AST: A Transformer-based model for speech quality prediction](https://doi.org/10.21437/interspeech.2025-2683) (2025)
- **UrgentMOS (NR)** — [URGENT-MOS: Unified multi-metric and preference learning for robust speech quality assessment](https://doi.org/10.21437/interspeech.2026-1671) (2026)

### Downstream task measures

- **EER** — [New techniques for automatic speaker verification](https://doi.org/10.1109/tassp.1975.1162667) (1975); [VoiceID loss: Speech enhancement for speaker verification](https://doi.org/10.21437/interspeech.2019-1496) (2019)
- **WER** — [Performance assessment of automatic speech recognizers](https://doi.org/10.6028/jres.090.026) (1985)
- **CER** — [The 1997 Hub-4NE Evaluation Plan for Recognition of Broadcast News, in Spanish and Mandarin](https://catalog.ldc.upenn.edu/docs/LDC2001S91/h4ne97ep.htm) (1997)
- **Speaker similarity** — [Deep neural networks for small footprint text-dependent speaker verification](https://doi.org/10.1109/icassp.2014.6854363) (2014); [ICASSP 2026 URGENT speech enhancement challenge](https://doi.org/10.1109/icassp55912.2026.11461686) (2026)
- **LPS** — [Evaluation metrics for generative speech enhancement methods: Issues and perspectives](https://doi.org/10.30420/456164052) (2023)
- **Beep-PER** — [Are recent deep learning-based speech enhancement methods ready to confront real-world noisy environments?](https://doi.org/10.21437/Interspeech.2024-129) (2024)
- **Emotion similarity** — [emotion2vec: Self-supervised pre-training for speech emotion representation](https://doi.org/10.18653/v1/2024.findings-acl.931) (2024); [ICASSP 2026 URGENT speech enhancement challenge](https://doi.org/10.1109/icassp55912.2026.11461686) (2026)
- **LID accuracy** — [OWSM v3.1: Better and faster open Whisper-style speech models based on E-Branchformer](https://doi.org/10.21437/Interspeech.2024-1194) (2024); [ICASSP 2026 URGENT speech enhancement challenge](https://doi.org/10.1109/icassp55912.2026.11461686) (2026)

## Citation

If you use these resources, cite the accompanying review manuscript.
