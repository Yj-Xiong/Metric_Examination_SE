#!/usr/bin/env python3
"""Build a reader-facing metric/reference/implementation catalog."""
from pathlib import Path
import csv
import re

ROOT = Path(__file__).resolve(strict=True).parents[1]
PAPER = ROOT.parent


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def brace_value(block, key):
    match = re.search(r"(?im)^\s*" + re.escape(key) + r"\s*=\s*\{", block)
    if not match:
        return ""
    start = match.end()
    depth = 1
    pos = start
    while pos < len(block) and depth:
        if block[pos] == "{":
            depth += 1
        elif block[pos] == "}":
            depth -= 1
        pos += 1
    return block[start:pos - 1]


def bib_entries(text):
    found = list(re.finditer(r"(?m)^@(\w+)\s*\{\s*([^,\s]+)\s*,", text))
    entries = {}
    for i, match in enumerate(found):
        stop = found[i + 1].start() if i + 1 < len(found) else len(text)
        block = text[match.start():stop]
        author = brace_value(block, "author")
        title = brace_value(block, "title")
        year = brace_value(block, "year")
        doi = brace_value(block, "doi")
        url = brace_value(block, "url") or brace_value(block, "URL")
        protected_org = re.fullmatch(r"\{[^{}]*\}", author.strip())
        author = author.replace("{", "").replace("}", "").replace("~", " ").replace(r"\,", " ")
        first_author = author.strip() if protected_org else author.split(" and ", 1)[0].strip()
        first_author = (first_author.replace(r"\o", "ø").replace(r"\O", "Ø")
                        .replace(r"\ae", "æ").replace(r"\AE", "Æ")
                        .replace(r"\aa", "å").replace(r"\AA", "Å")
                        .replace(r"\ss", "ß").replace(r"\`a", "à")
                        .replace(r"\'a", "á"))
        if "," in first_author:
            first_author = first_author.split(",", 1)[0].strip()
        title = (title.replace(r"\textendash", "–").replace(r"\textit{", "").replace(r"\emph{", "")
                 .replace(r"\o", "ø").replace(r"\O", "Ø").replace(r"\ae", "æ")
                 .replace(r"\AE", "Æ").replace(r"\aa", "å").replace(r"\AA", "Å")
                 .replace(r"\ss", "ß").replace(r"\`a", "à").replace(r"\'a", "á")
                 .replace("{", "").replace("}", "").replace(r"\&", "&").replace("~", " "))
        link = "https://doi.org/" + doi.strip() if doi else url.strip()
        entries[match.group(2)] = {
            "author": first_author,
            "title": re.sub(r"\s+", " ", title).strip(),
            "year": year.strip(),
            "link": link,
        }
    return entries


def latex_metric_name(line):
    cell = line.split(" & ", 1)[0]
    cell = re.split(r"~\\cite\{", cell, 1)[0]
    cell = cell.split("$", 1)[0]
    cell = cell.replace(r"\MetricOverviewCell{", "").replace(r"\mbox{", "")
    cell = cell.replace(r"\,", " ").replace(r"\&", "&")
    cell = cell.replace(r"--", "–")
    return re.sub(r"\s+", " ", cell).strip()


def norm(value):
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def source_index(tex):
    index = {}
    for line in tex.splitlines():
        if line.lstrip().startswith("%") or " & " not in line:
            continue
        match = re.search(r"\\cite\{([^}]+)\}", line)
        if not match:
            continue
        name = latex_metric_name(line)
        keys = [key.strip() for key in match.group(1).split(",") if key.strip()]
        index[norm(name)] = keys
    return index


REF_ALIASES = {}

ENTRY = {
    "classical": 'score_audio.py:make("classical") → scripts/acoustic.py:score()',
    "envelope": 'score_audio.py:make("envelope") → scripts/acoustic.py:spectral_envelope()',
    "acoustic": 'score_audio.py:make("acoustic") → scripts/predict.py:predict_function("acoustic")',
    "bss": 'score_audio.py:make("bss") → mir_eval.separation.bss_eval_sources()',
    "siib": 'score_audio.py:make("siib") → pysiib.SIIB()',
    "visqol": 'score_audio.py:make("visqol") → scripts/acoustic.py:sure_model()',
    "lps": 'score_audio.py:make("lps") → scripts/acoustic.py:sure_model()',
    "noresqa": 'score_audio.py:make("noresqa") → scripts/predict.py:predict_function() → scripts/auxiliary.py:scorer()',
    "squim_nmr": 'score_audio.py:make("squim_nmr") → scripts/predict.py:predict_function() → scripts/auxiliary.py:scorer()',
    "scoreq_nmr": 'score_audio.py:make("scoreq_nmr") → scripts/predict.py:predict_function() → scripts/auxiliary.py:scorer()',
    "nomad": 'score_audio.py:make("nomad") → scripts/predict.py:predict_function() → scripts/auxiliary.py:scorer()',
    "dnsmos": 'score_audio.py:make("dnsmos") → scripts/predict.py:predict_function()',
    "nisqa": 'score_audio.py:make("nisqa") → scripts/predict.py:predict_function()',
    "sq_ast": 'score_audio.py:make("sq_ast") → scripts/predict.py:predict_function()',
    "squim": 'score_audio.py:make("squim") → scripts/predict.py:predict_function()',
    "scoreq_nr": 'score_audio.py:make("scoreq_nr") → scripts/predict.py:predict_function()',
    "urgentmos": 'score_audio.py:make("urgentmos") → scripts/predict.py:predict_function()',
    "urgent_pair": 'score_audio.py:make("urgent_pair") → scripts/predict.py:load() and infer_pairs()',
    "wawenets": 'score_audio.py:make("wawenets") → scripts/appendix/score_extra.py:initialize()',
    "utmos": 'score_audio.py:make("utmos") → scripts/predict.py:predict_function()',
    "utmosv2": 'score_audio.py:make("utmosv2") → scripts/appendix/challenge_predictors.py:predictor()',
    "mosnet": 'score_audio.py:make("mosnet") → scripts/appendix/score_extra.py:initialize()',
    "mosanet": 'score_audio.py:make("mosanet") → scripts/appendix/score_extra.py:initialize()',
    "stoi_net": 'score_audio.py:make("stoi_net") → scripts/appendix/score_extra.py:initialize()',
    "ssl_mos": 'score_audio.py:make("ssl_mos") → scripts/appendix/challenge_predictors.py:predictor()',
    "plcmos_nr": 'score_audio.py:make("plcmos_nr") → scripts/appendix/score_extra.py:initialize()',
    "vq_distill": 'score_audio.py:make("vq_distill") → scripts/predict.py:predict_function()',
    "sigmos": 'score_audio.py:make("sigmos") → scripts/predict.py:predict_function()',
    "audiobox": 'score_audio.py:make("audiobox") → scripts/appendix/score_extra.py:initialize()',
    "arecho": 'score_audio.py:make("arecho") → scripts/appendix/score_extra.py:initialize()',
    "universa_base": 'score_audio.py:make("universa_base") → scripts/appendix/score_extra.py:initialize()',
    "uni_versa_ext22": 'score_audio.py:make("uni_versa_ext22") → scripts/appendix/score_extra.py:initialize()',
    "pam": 'score_audio.py:make("pam") → scripts/appendix/appendix_pam.py:make_scorer()',
    "speechbert": 'score_audio.py:make("speechbert") → WavLM-Large layer-14 similarity',
    "asr": 'score_audio.py:make("asr") → Whisper transcription and scripts/wordunits.py',
    "speaker": 'score_audio.py:make("speaker") → scripts/identity.py:load_speaker()',
    "emotion": 'score_audio.py:make("emotion") → scripts/identity.py:load_emotion()',
    "lid": 'score_audio.py:make("lid") → Whisper language detection',
    "verification.py": 'scripts/verification.py:main() (separate trial-file command)',
    "beep.py": 'scripts/beep.py:main() (separate English-phone command)',
}

CONFIG = {
    "classical": "Requires a matched clean reference. Default scoring does not shift or level-match the pair; --align-ms applies to this family.",
    "envelope": "Requires a matched clean reference. Default scoring does not shift or level-match the pair; --align-ms applies to this family.",
    "acoustic": "No reference. ModA uses the release calibration values documented in the runner README.",
    "bss": "Requires a matched target reference. This release reports single-target SDR; it does not decompose SIR/SAR without isolated sources.",
    "siib": "Requires a matched clean reference. Results below 20 s are flagged as exploratory.",
    "visqol": "Requires a matched clean reference. The runner uses ViSQOL speech mode.",
    "mosnet": "No reference. Uses the MOSNet model implementation and checkpoint included in the runner release.",
    "mosanet": "No reference. CUDA is required by this runner release.",
    "stoi_net": "No reference. Uses the STOI-Net predictor in the runner package.",
    "ssl_mos": "No reference. CUDA is required by this runner release.",
    "utmos": "No reference. Uses the UTMOS model provider packaged with the evaluator.",
    "utmosv2": "No reference. CUDA is required by this runner release.",
    "vq_distill": "No reference. VQScore and Distill-MOS are emitted by one model-loading path.",
    "sigmos": "No reference. Reports the SIGMOS multidimensional outputs from the bundled ONNX model.",
    "audiobox": "No reference. CUDA is required by this runner release.",
    "arecho": "No reference. CUDA is required by this runner release.",
    "universa_base": "No reference. CUDA is required by this runner release.",
    "uni_versa_ext22": "No reference. CUDA is required by this runner release.",
    "lps": "Requires a matched clean reference and the fixed phone-recognition pipeline in the package.",
    "noresqa": "Requires a separate, non-matching clean recording. Supply --nmr or use --cycle-nmr only when utterance groups are verified.",
    "squim_nmr": "Requires a separate, non-matching clean recording. Supply --nmr or use --cycle-nmr only when utterance groups are verified.",
    "scoreq_nmr": "Requires a separate, non-matching clean recording. Supply --nmr or use --cycle-nmr only when utterance groups are verified.",
    "nomad": "Requires a separate, non-matching clean recording and the NOMAD model files listed in the runner README.",
    "wawenets": "Uses valid, non-overlapping 3-s windows with more than 45% active speech; other clips are not scored.",
    "sq_ast": "No reference. Clips longer than 12 s are split into segments and duration-weighted.",
    "urgentmos": "No reference. Uses the separate Python 3.11 environment in requirements-urgent.txt.",
    "urgent_pair": "Requires a second candidate recording through the anchor input; candidate order is meaningful.",
    "pam": "No reference. Uses the fixed prompt descriptions supplied with the model.",
    "speechbert": "Requires a matched clean reference. Uses WavLM-Large layer 14 and frame-level precision.",
    "asr": "Requires a matched clean reference; both signals use the same Whisper large-v3-turbo setup and text normalization.",
    "speaker": "Requires enrollment or matched speech and a speaker encoder.",
    "emotion": "Requires matched speech and an emotion representation model.",
    "lid": "Requires a gold language label for each recording.",
    "verification.py": "Requires an enrollment/test trial CSV with target and impostor trials.",
    "beep.py": "Requires an English phoneme sequence and a locally supplied BEEP pronunciation dictionary.",
}

LIMITS = {
    "需通道响应或标准测试信号": "Requires a channel response or a standardized test signal.",
    "需回声分量和抵消条件": "Requires an echo component and a defined echo-cancellation condition.",
    "单目标仅计算 BSS Eval SDR。SIR、SAR 分解需独立干扰源": "Partial: single-target BSS Eval SDR is available. SIR/SAR require separate interference and artifact sources.",
    "缺少经验证的 PEMO-Q 运行实现": "Not included: no verified PEMO-Q implementation is bundled.",
    "缺少单独通过处理链的目标语音分量": "Requires a target-speech component propagated separately through the processing chain.",
    "未提供听力图": "Requires an audiogram input.",
    "未提供获授权的 POLQA 运行库": "Not included: an authorized POLQA runtime is unavailable.",
    "需独立源及 PEASS 运行库": "Requires isolated source signals and the PEASS runtime.",
    "缺少已验证的模型及对应输入": "Not included: a verified model and its required inputs are unavailable.",
    "无设备参数或专用实现": "Requires device parameters or a dedicated implementation.",
    "无听力图及专用实现": "Requires an audiogram and a dedicated implementation.",
    "计算 SI-SDR、SI-SNR。无独立干扰源，未分解 SI-SIR、SI-SAR": "Partial: SI-SDR and SI-SNR are computed. SI-SIR/SI-SAR are not decomposed without independent interference sources.",
    "短于 20 s 时仅供探索": "Scores below 20 s are flagged as exploratory.",
    "缺少所需的 PEAQ 特征实现": "Not included: the required PEAQ feature implementation is unavailable.",
    "无麦克风与远端信号对": "Requires paired microphone and far-end signals.",
    "缺少听力图和对应权重": "Requires an audiogram and the corresponding model weights.",
    "TorchAudio SQUIM subjective 只计一次": "The SQUIM subjective head is counted once under its non-matching-reference entry.",
    "缺少 v0 双端权重，v2 单端另列": "Not included: PLCMOS v0 intrusive weights are unavailable; the single-ended v2 model is listed separately.",
    "无指定提示词、版本和可离线运行的语言模型": "Not included: a fixed prompt, model version, and offline-capable language model are not specified.",
    "使用随模型提供的固定文本提示词": "Uses the fixed text prompts supplied with the model.",
    "WavLM-Large 第 14 层，precision": "Uses WavLM-Large layer 14 and the precision aggregation.",
    "需显式指定第二条候选录音": "Requires a second candidate recording as an explicit anchor input.",
    "缺少 ANIQUE+ 实现": "Not included: an ANIQUE+ implementation is unavailable.",
    "缺少已训练的支持向量回归器": "Not included: the trained SVR is unavailable.",
    "缺少可复现的训练权重": "Not included: reproducible model weights are unavailable.",
    "缺少对应权重": "Not included: the corresponding model weights are unavailable.",
    "缺少可核验的模型和权重": "Not included: a verifiable model and weights are unavailable.",
    "缺少该模型使用的微调特征提取器": "Not included: the fine-tuned feature extractor used by this model is unavailable.",
    "缺少匹配的离散单元聚类器": "Not included: the matching discrete-unit clusterer is unavailable.",
    "未取得原始 WV-MOS 权重": "Not included: the original WV-MOS weights are unavailable.",
    "缺少对应预训练权重": "Not included: the corresponding pretrained weights are unavailable.",
    "需独立注册录音与目标、冒认试验": "Requires a separately registered enrollment set and target/impostor trials.",
    "自动转写对照。人工文本用 asr_text": "Uses automatic transcription of the clean reference; use asr_text when an official transcript is supplied.",
    "仅英文，需要自备 BEEP 词典": "English only; provide a BEEP pronunciation dictionary.",
    "需真实语种标签，未提供时跳过": "Requires a gold language label; skipped when one is not supplied.",
}

# Direct public landing pages for sources whose BibTeX records do not contain a
# URL. These are kept here so the repository index can expose the original
# source without putting implementation-specific URLs in the paper table.
DIRECT_LINKS = {
    "itakurasaito1968": "https://cir.nii.ac.jp/crid/1574231875716873856",
    "houtgast1970sti": "https://kivi.nl/_Resources/Persistent/9/4/0/0/94000c2e88ebb80a9db645646fa593741018b9eb/NERG%201970%20Deel%2035%20nr.%2010.pdf#page=8",
    "houtgast1971sti": "https://www.steeneken.nl/wp-content/uploads/2017/08/STI-references-2014.pdf",
    "houtgast1971sti": "https://www.steeneken.nl/wp-content/uploads/2017/08/STI-references-2014.pdf",
    "noll1974": "https://www.static.tu.berlin/fileadmin/www/10002201/P.NOLL-VEROEFF.pdf#page=7",
    "campanella1972erle": "https://www.comsathistory.com/COMSAT%20Technical%20Review/CTR%20Spring%201972%2C%20V.%202-1%2C%20.PDF#page=3",
    "rix2000pesq": "https://aes.org/publications/elibrary-page/?id=11063",
    "papamichalis1983lar": "https://repository.gatech.edu/bitstreams/b7d80cab-35d1-4057-8b0d-ba2d0482ac9d/download#page=12",
    "gribonval2003bss": "https://citeseerx.ist.psu.edu/document?doi=0f1a03795c6c510b8488f8bc73d1bf7ed2a56bc9&repid=rep1&type=pdf",
    "kates2010": "https://aes.org/publications/elibrary/elibrary-page/?id=15451",
    "polqa2010release": "https://www.itu.int/rec/T-REC-P.863/en",
    "emiya2011peass": "https://doi.org/10.1109/TASL.2011.2109381",
    "hines2012source": "https://arrow.tudublin.ie/scschcomcon/163/",
    "manocha2021noresqa": "https://papers.nips.cc/paper_files/paper/2021/hash/bc6d753857fe3dd4275dff707dedf329-Abstract.html",
    "falk2008": "https://musaelab.ca/pdfs/C24.pdf",
    "zezario2020stoinet": "https://arxiv.org/abs/2011.04292",
    "catellier2020wawenets": "https://www.its.ntia.gov/publications/details?pub=3242",
    "fu2024vqscore": "https://proceedings.iclr.cc/paper_files/paper/2024/hash/2375085c9e5afdfcab8c564e42ec0019-Abstract-Conference.html",
    "hub1997": "https://catalog.ldc.upenn.edu/docs/LDC2001S91/h4ne97ep.htm",
    "atisanique": "https://webstore.ansi.org/standards/atis/ATIS01000052006",
    "beerends2013polqa2": "https://aes.org/publications/elibrary/elibrary-page/?id=16829",
    "p862": "https://www.itu.int/rec/T-REC-P.862/en",
    "p863": "https://www.itu.int/rec/T-REC-P.863/en",
    "p863_2011": "https://www.itu.int/rec/T-REC-P.863-201110-I/en",
    "polqa2010release": "https://www.opticom.de/esystems/cms_opticom/news/pics/n73.pdf",
    "p862": "https://www.itu.int/rec/T-REC-P.862/en",
    "p863": "https://www.itu.int/rec/T-REC-P.863/en",
    "p863_2011": "https://www.itu.int/rec/T-REC-P.863-201110-I/en",
}


def main():
    bib = bib_entries((PAPER / "standard_references-clean.bib").read_text(encoding="utf-8"))
    tex = source_index((PAPER / "metric_overview_monaural_ieee.tex").read_text(encoding="utf-8"))
    scope = read_csv(ROOT / "data/versions/metric_scope.csv")
    rows = []
    missing = []
    for item in scope:
        name = item["metric"]
        lookup = REF_ALIASES.get(name, name)
        keys = tex.get(norm(lookup), [])
        if not keys:
            missing.append(name)
        primary = bib.get(keys[0], {}) if keys else {}
        citation = ""
        if primary:
            citation = f'{primary.get("author", "")}, “{primary.get("title", "")},” {primary.get("year", "")}.'.strip()
        family = item["family"]
        source_entry = ENTRY.get(family, "Not included in this evaluator package.")
        config = CONFIG.get(family, "No additional input is required; the package applies the model-specific preprocessing stated in its README.")
        original_note = item.get("condition_or_limitation", "")
        if original_note:
            config = LIMITS.get(original_note, original_note)
        status = {"included": "Implemented", "partial": "Partial", "not included": "Not included", "extra input": "Additional input"}.get(item["status"], item["status"])
        if status == "Not included":
            source_entry = "Not included in this evaluator package."
        if family == "asr" and name in ("WER", "CER"):
            source_entry = ENTRY["asr"]
        if name == "EER":
            source_entry = ENTRY["verification.py"]
        if name == "Beep-PER":
            source_entry = ENTRY["beep.py"]
        if name == "NORESQA-MOS":
            source_entry = ENTRY["squim_nmr"]
        link = primary.get("link", "") or DIRECT_LINKS.get(keys[0] if keys else "", "")
        rows.append({
            "category": {"A": "Conditional", "B": "Non-intrusive", "C": "Downstream task"}.get(item["category"], item["category"]),
            "metric": name,
            "status": status,
            "primary_reference": citation,
            "reference_key": keys[0] if keys else "",
            "reference_link": link,
            "runner_entry": source_entry,
            "configuration_note": config,
        })

    out = ROOT / "data/versions/metric_implementation_guide.csv"
    with out.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    if missing:
        raise SystemExit("Missing source mapping for: " + ", ".join(missing))
    print(f"Wrote {len(rows)} metric entries to {out.name}; all have a table citation key.")


if __name__ == "__main__":
    main()
