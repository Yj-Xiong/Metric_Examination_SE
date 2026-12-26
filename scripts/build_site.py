#!/usr/bin/env python3
"""Build the offline, reader-facing Metric_Examination_SE page."""
from pathlib import Path
import csv
import html
import json

ROOT = Path(__file__).resolve(strict=True).parents[1]


def read_csv(rel):
    with (ROOT / rel).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(rel, rows, fields):
    with (ROOT / rel).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def esc(value):
    return html.escape(str(value or ""), quote=True)


def fixed(value):
    try:
        return f"{float(value):.3f}"
    except (TypeError, ValueError):
        return "—"


results = read_csv("data/generated/figure_5_7_coefficients_wide.csv")
inventory = read_csv("data/versions/metric_implementation_guide.csv")
inventory_by_name = {row["metric"]: row for row in inventory}

# The landing page indexes only outputs present in the plotted results. The
# full review inventory remains in the version data, while this table connects
# each evaluated output to the source-backed implementation that produced it.
prefix_methods = [
    ("universa_ext_", "Uni-VERSA-Ext"),
    ("universa_base_", "Uni-VERSA (NR)"),
    ("arecho_", "ARECHO"),
    ("wawenets_", "WAWEnets"),
    ("audiobox_", "Audiobox Aesthetics"),
    ("squim_", "SQUIM Objective model"),
    ("sq_ast_", "SQ-AST"),
    ("nisqa_", "NISQA (NR)"),
    ("sigmos_", "SIGMOS"),
]
exact_methods = {
    "classic_cbak": "CSIG, CBAK, COVL",
    "classic_covl": "CSIG, CBAK, COVL",
    "classic_seg_snr": "Segmental SNR",
    "csii_high": "CSII",
    "csii_low": "CSII",
    "csii_mid": "CSII",
    "distill_mos": "Distill-MOS",
    "dnsmos_bak": "DNSMOS P.835",
    "estoi": "eSTOI",
    "fwSNRseg": "fwSNRseg",
    "lps": "LPS",
    "mcd": "MCD",
    "ncm": "NCM",
    "pam_positive_quality": "PAM",
    "pesq": "PESQ",
    "plcmos_v2_nr": "PLCMOS (NR)",
    "scoreq_nr_natural": "SCOREQ (NR)",
    "scoreq_ref": "SCOREQ (NMR)",
    "speaker_sim_matched_clean": "Speaker similarity",
    "speechbert_precision": "SpeechBERTScore",
    "ssl_mos_bvcc": "SSL-MOS",
    "stgi": "STGI",
    "stoi": "STOI",
    "utmos": "UTMOS",
    "visqol_v3_speech": "ViSQOL (speech)",
    "wstmi": "wSTMI",
    "urgentmos": "UrgentMOS (NR)",
}
label_by_output = {}
for result in results:
    if result["metric"] in label_by_output and label_by_output[result["metric"]] != result["label"]:
        raise ValueError("Inconsistent display labels for " + result["metric"])
    label_by_output[result["metric"]] = result["label"]

methods = []
for output_name, output_label in label_by_output.items():
    source_name = exact_methods.get(output_name)
    if source_name is None:
        source_name = next((name for prefix, name in prefix_methods if output_name.startswith(prefix)), None)
    if source_name is None or source_name not in inventory_by_name:
        raise ValueError("No source implementation mapping for evaluated output " + output_name)
    source = inventory_by_name[source_name]
    if source["status"].lower() not in ("implemented", "partial", "additional input"):
        raise ValueError("Evaluated output maps to an unsupported source entry " + output_name)
    methods.append({
        "category": {"A": "Conditional", "B": "Non-intrusive", "C": "Downstream task"}.get(source["category"], source["category"]),
        "metric": output_label,
        "source_method": source_name,
        "status": source["status"],
        "primary_reference": source["primary_reference"],
        "reference_key": source["reference_key"],
        "reference_link": source["reference_link"],
        "runner_entry": source["runner_entry"],
        "configuration_note": source["configuration_note"],
    })
source_method_count = len({row["source_method"] for row in methods})

write_csv(
    "data/generated/figure_5_7_source_implementations.csv",
    methods,
    ["category", "metric", "source_method", "primary_reference", "reference_key", "reference_link", "runner_entry", "configuration_note", "status"],
)

# A compact, table-ready CSV accompanies the fuller coefficient export.
paper_rows = []
for row in results:
    scope = {"pooled": "Full", "simulated": "Simulated", "recorded": "Real", "acoustic": "Acoustic degradation"}.get(row["scene"], row["scene"])
    paper_rows.append({
        "Case": row["case"],
        "Scope": scope,
        "Year": row["edition"] if row["edition"] != "local" else "",
        "Order": row["position"],
        "Metric": row["label"],
        "LCC [95% CI]": f'{fixed(row["value_pearson"])} [{fixed(row["lower_pearson"])}, {fixed(row["upper_pearson"])}]',
        "SRCC [95% CI]": f'{fixed(row["value_spearman"])} [{fixed(row["lower_spearman"])}, {fixed(row["upper_spearman"])}]',
        "Mean": fixed(row["mean_lcc_srcc"]),
    })
write_csv(
    "data/generated/figure_5_7_appendix_values.csv",
    paper_rows,
    ["Case", "Scope", "Year", "Order", "Metric", "LCC [95% CI]", "SRCC [95% CI]", "Mean"],
)

figures = [
    ("Case 1 · Dereverberation", "figures/figure5_case1.png", "Simulated and recorded dereverberation conditions."),
    ("Case 2 · CCF-AATC 2025", "figures/figure6_case2.png", "Condition-level agreement on the acoustic-degradation subset."),
    ("Case 3 · URGENT SQA", "figures/figure7_urgent.png", "Full, simulated, and real-recording groups across 2024–2026."),
]
figure_html = "".join(
    '<article class="figure-card"><h3>' + esc(title) + '</h3><p>' + esc(desc) + '</p><a href="' + esc(src[:-4] + '.pdf') + '"><img alt="' + esc(title) + ' figure" src="' + esc(src) + '"></a></article>'
    for title, src, desc in figures
)

results_json = json.dumps(results, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
methods_json = json.dumps(methods, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

page = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Metric references, implementations, and aggregate results for speech enhancement evaluation">
<title>Metric_Examination_SE</title>
<style>
:root{--ink:#1f2933;--blue:#1f6078;--teal:#3b7f79;--muted:#5d6b73;--line:#d8e0e3;--bg:#f5f7f7;--soft:#eaf1f2;--white:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 Inter,"Segoe UI",Arial,sans-serif}a{color:#155e7b;text-decoration:underline;text-underline-offset:2px}a:hover{color:#0b394c}
.wrap{max-width:1160px;margin:auto;padding:0 24px}.hero{background:#183f50;color:#fff;padding:39px 0 30px}.eyebrow{font-size:.74rem;text-transform:uppercase;letter-spacing:.13em;color:#b9d9dc;font-weight:700}.hero h1{font:600 clamp(2.1rem,4.3vw,3.25rem)/1.05 Georgia,serif;margin:9px 0 12px}.hero p{max-width:780px;margin:0;color:#e2edef;font-size:1rem}.nav{background:var(--white);border-bottom:1px solid var(--line)}.nav .wrap{display:flex;gap:25px;padding-top:11px;padding-bottom:11px;overflow:auto;white-space:nowrap}.nav a{font-weight:650;font-size:.87rem;text-decoration:none;color:#345868}
main{padding-bottom:20px}.lead-grid{display:grid;grid-template-columns:1.2fr .8fr;gap:14px;margin:23px 0}.panel,.section,.figure-card{background:var(--white);border:1px solid var(--line);border-radius:9px}.panel{padding:17px 19px}.panel h2,.section h2{font:600 1.42rem/1.22 Georgia,serif;margin:4px 0 8px}.panel p,.section-intro{color:var(--muted);margin:0}.tag{font-size:.73rem;text-transform:uppercase;letter-spacing:.09em;font-weight:700;color:var(--teal)}.numbers{display:flex;gap:24px;margin-top:14px}.numbers b{display:block;font:700 1.5rem Georgia,serif;color:var(--blue)}.numbers span{font-size:.75rem;color:var(--muted)}.button{display:inline-block;border-radius:5px;background:var(--blue);color:#fff!important;text-decoration:none;font-weight:700;padding:8px 12px;margin:10px 7px 0 0}.button.light{background:#e5eff1;color:#174c60!important}
.section{margin:18px 0;padding:20px}.section-head{display:flex;align-items:end;justify-content:space-between;gap:20px;margin-bottom:13px}.section-head>div{max-width:780px}.figures{display:grid;grid-template-columns:repeat(3,1fr);gap:11px}.figure-card{padding:12px}.figure-card h3{font:600 1rem Georgia,serif;margin:0 0 3px}.figure-card p{font-size:.8rem;color:var(--muted);margin:0 0 7px}.figure-card img{width:100%;display:block;border:1px solid #e0e6e8;border-radius:3px}
.controls{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:12px 0}.controls label{font-size:.82rem;color:#455a64;font-weight:650}.controls select,.controls input{border:1px solid #becbd0;border-radius:5px;padding:7px 9px;background:#fff;color:var(--ink);font:inherit;font-size:.86rem}.controls input{min-width:210px;flex:1}.csv-link{margin-left:auto}.table-box{overflow:auto;border:1px solid var(--line);border-radius:6px;background:#fff;max-height:570px}table{width:100%;border-collapse:collapse;font-size:.79rem}th,td{padding:7px 9px;border-bottom:1px solid #e7ecee;vertical-align:top;text-align:left}th{position:sticky;top:0;background:#edf2f3;z-index:1;color:#3c5965;font-size:.72rem;text-transform:uppercase;letter-spacing:.035em}td.num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}.metric-col{min-width:165px}.source-col{min-width:190px;max-width:250px}.entry-col{min-width:245px;max-width:300px}.config-col{min-width:230px;max-width:300px}.status{font-size:.72rem;font-weight:700;padding:2px 7px;border-radius:12px;white-space:nowrap}.implemented{background:#e5f2ea;color:#28633e}.partial{background:#fff1d8;color:#76521e}.not-included{background:#f0eceb;color:#665a55}.additional-input{background:#e5edf6;color:#31567c}.table-tools{display:flex;gap:9px;align-items:center;flex-wrap:wrap}.small{font-size:.78rem;color:var(--muted);margin:7px 0 0}.callout{border-left:3px solid #6e9c9a;padding:8px 12px;background:#f0f6f5;color:#3e5557;font-size:.84rem;margin:10px 0}.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.step{padding:12px;border:1px solid var(--line);border-radius:6px;background:#fff}.step b{display:block;color:var(--blue);margin-bottom:5px}.step p{margin:0;font-size:.83rem}.code{font:.78rem ui-monospace,SFMono-Regular,Consolas,monospace;background:#eef2f3;border-radius:3px;padding:2px 4px;overflow-wrap:anywhere}.details{margin:9px 0 0;border:1px solid var(--line);border-radius:6px;padding:10px 12px;background:#fff}.details summary{cursor:pointer;font-weight:700;color:#345868}.details p{margin:8px 0 0;color:var(--muted);font-size:.84rem}.foot{padding:17px 0 27px;color:var(--muted);font-size:.78rem;border-top:1px solid var(--line);margin-top:20px}
@media(max-width:850px){.lead-grid,.figures,.steps{grid-template-columns:1fr}.wrap{padding-left:14px;padding-right:14px}.section{padding:15px;min-width:0}.panel,.lead-grid>*{min-width:0}.section-head{display:block}.csv-link{margin-left:0}.hero{padding-top:31px}.hero h1{font-size:1.8rem;overflow-wrap:normal;word-break:normal}}
</style>
</head>
<body>
<header class="hero"><div class="wrap"><div class="eyebrow">Speech enhancement · evaluation resources</div><h1>Metric_Examination_SE</h1><p>Code and supplementary resources for “A Review for Speech Quality Assessment in Speech Enhancement: From Traditional to Neural Prediction Metrics.” Find metric references and implementation paths, the data behind Figures 5–7, and the standalone evaluation package.</p></div></header>
<nav class="nav"><div class="wrap"><a href="#start">Start here</a><a href="#figures">Figures</a><a href="#results">Results tables</a><a href="#metrics">Metric implementation</a><a href="#run">Run evaluation</a></div></nav>
<main class="wrap">
<section id="start" class="lead-grid">
<article class="panel"><div class="tag">Contents</div><h2>From a metric citation to a runnable implementation</h2><p>The implementation directory connects each evaluated output in Figures 5–7 to the source method and code entry point used to produce it. The result tables follow the paper’s ordering and report LCC, SRCC, confidence intervals, and their mean.</p><div class="numbers"><div><b>__OUTPUT_COUNT__</b><span>evaluated outputs</span></div><div><b>__SOURCE_COUNT__</b><span>source implementations</span></div><div><b>270</b><span>case-specific result rows</span></div></div></article>
<article class="panel"><div class="tag">Reusable tool</div><h2>full_evaluation_lite</h2><p>Standalone Linux x86-64 package. The README lists the input formats, optional reference material, installation, metric selection, and outputs. Model files are fetched only for selected metric families.</p><a class="button" href="tools/full_evaluation_lite.zip">Download evaluation package</a><a class="button light" href="docs/full_evaluation_lite_README.md">Setup and command examples</a></article>
</section>

<section id="figures" class="section"><div class="section-head"><div><div class="tag">Paper figures</div><h2>Figures 5–7</h2><p class="section-intro">Select a preview to open its vector PDF.</p></div></div><div class="figures">__FIGURES__</div></section>

<section id="results" class="section"><div class="section-head"><div><div class="tag">Data behind Figures 5–7</div><h2>Correlation tables</h2><p class="section-intro">Values follow the ordering shown in the paper. The mean is computed from the unrounded LCC and SRCC estimates. The downloadable table contains only the displayed results; the full coefficient CSV is available separately.</p></div><div class="table-tools"><a class="button light" href="data/generated/figure_5_7_appendix_values.csv">Table CSV</a><a class="button light" href="data/generated/figure_5_7_coefficients_wide.csv">Full coefficient CSV</a></div></div>
<div class="controls"><label for="case">Case</label><select id="case"><option>Case 1-A</option><option>Case 1-B</option><option>Case 2</option><option>Case 3-A</option><option>Case 3-B</option><option>Case 3-C</option></select><label for="year">Year</label><select id="year"><option>2024</option><option>2025</option><option>2026</option></select><label for="scope">Pool</label><select id="scope"><option value="pooled">Full</option><option value="simulated">Simulated</option><option value="recorded">Real</option><option value="acoustic">Acoustic degradation</option></select><label for="search">Find metric</label><input id="search" type="search" placeholder="Metric name"></div>
<div class="table-box"><table><thead><tr><th class="metric-col">Metric</th><th>LCC [95% CI]</th><th>SRCC [95% CI]</th><th>Mean</th></tr></thead><tbody id="result-rows"></tbody></table></div><p id="result-note" class="small" aria-live="polite"></p></section>

<section id="metrics" class="section"><div class="section-head"><div><div class="tag">Evaluated outputs</div><h2>Source papers and implementation entry points</h2><p class="section-intro">This index covers outputs calculated with the source-backed evaluator and reported in Figures 5–7. Each entry links the source method to its implementation path and input configuration.</p></div><a class="button light" href="data/generated/figure_5_7_source_implementations.csv">Download evaluated-output CSV</a></div>
<div class="controls"><label for="metric-search">Search</label><input id="metric-search" type="search" placeholder="Metric, source title, code file, or input condition"><label for="category">Class</label><select id="category"><option value="">All</option><option>Conditional</option><option>Non-intrusive</option><option>Downstream task</option></select><label for="availability">Availability</label><select id="availability"><option value="">All</option><option>Implemented</option><option>Partial</option><option>Not included</option><option>Additional input</option></select></div>
<div class="table-box"><table><thead><tr><th>Evaluated output</th><th>Source paper</th><th>Implementation</th><th>Input and configuration</th><th>Status</th></tr></thead><tbody id="metric-rows"></tbody></table></div><p id="metric-note" class="small" aria-live="polite"></p>
<details class="details"><summary>Technical version records</summary><p>The package version and model asset manifests are available as <a href="data/versions/metric_implementation_versions.csv">implementation versions</a>, <a href="data/versions/model_assets.csv">model assets</a>, and <a href="data/versions/assets.json">asset index</a>.</p></details></section>

<section id="run" class="section"><div class="tag">Quick start</div><h2>Run selected metric families</h2><div class="steps"><article class="step"><b>1 · Unpack and inspect</b><p><span class="code">unzip full_evaluation_lite.zip<br>cd full_evaluation_lite<br>python3 score_audio.py --list</span></p></article><article class="step"><b>2 · Score audio</b><p><span class="code">python3 score_audio.py ../recordings.zip -o ../results --metrics single --device cpu</span></p></article><article class="step"><b>3 · Check coverage</b><p>Review <span class="code">scores.csv</span>, <span class="code">coverage.csv</span>, <span class="code">families.csv</span>, and <span class="code">issues.csv</span>.</p></article></div><div class="callout">Reference-based and non-matching-reference metrics need the inputs listed in the package README.</div></section>
</main><footer class="wrap foot">Metric_Examination_SE · Evaluation code and aggregate result tables accompanying the speech-enhancement metric review.</footer>
<script>
const RESULTS=__RESULTS__, METHODS=__METHODS__;
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const f=v=>{const n=Number(v);return Number.isFinite(n)?n.toFixed(3):'—'};
function updateResults(){
 const c=document.getElementById('case').value,y=document.getElementById('year').value,s=document.getElementById('scope').value,q=document.getElementById('search').value.toLowerCase();
 const isUrgent=c.startsWith('Case 3');
 document.getElementById('year').disabled=!isUrgent;document.getElementById('scope').disabled=!isUrgent;
 const rows=RESULTS.filter(r=>r.case===c&&(!isUrgent||(r.edition===y&&r.scene===s))&&(!q||(r.label+' '+r.metric).toLowerCase().includes(q))).sort((a,b)=>Number(a.position)-Number(b.position));
 document.getElementById('result-rows').innerHTML=rows.map(r=>'<tr><td>'+esc(r.label)+'</td><td class="num">'+f(r.value_pearson)+' ['+f(r.lower_pearson)+', '+f(r.upper_pearson)+']</td><td class="num">'+f(r.value_spearman)+' ['+f(r.lower_spearman)+', '+f(r.upper_spearman)+']</td><td class="num"><b>'+f(r.mean_lcc_srcc)+'</b></td></tr>').join('');
 const scopeName={pooled:'Full',simulated:'Simulated',recorded:'Real',acoustic:'Acoustic degradation'}[s];
 document.getElementById('result-note').textContent=rows.length+' rows · '+(isUrgent?c+' · '+y+' · '+scopeName:c)+' · confidence intervals are pointwise 95% intervals.';
}
function updateMethods(){
 const q=document.getElementById('metric-search').value.toLowerCase(),cat=document.getElementById('category').value,stat=document.getElementById('availability').value;
 const rows=METHODS.filter(m=>(!q||Object.values(m).join(' ').toLowerCase().includes(q))&&(!cat||m.category===cat)&&(!stat||m.status===stat));
 document.getElementById('metric-rows').innerHTML=rows.map(m=>{
  const ref=m.reference_link?'<a href="'+esc(m.reference_link)+'" target="_blank" rel="noopener">'+esc(m.primary_reference)+'</a>':esc(m.primary_reference);
  const statusClass=m.status.toLowerCase().replace(/\s+/g,'-');
  return '<tr><td><b>'+esc(m.metric)+'</b><br><span class="small">'+esc(m.category)+' · '+esc(m.source_method)+'</span></td><td class="source-col">'+ref+'</td><td class="entry-col"><code>'+esc(m.runner_entry)+'</code></td><td class="config-col">'+esc(m.configuration_note)+'</td><td><span class="status '+statusClass+'">'+esc(m.status)+'</span></td></tr>';
 }).join('');
 document.getElementById('metric-note').textContent=rows.length+' of '+METHODS.length+' metric entries.';
}
['case','year','scope','search'].forEach(id=>document.getElementById(id).addEventListener('input',updateResults));
['metric-search','category','availability'].forEach(id=>document.getElementById(id).addEventListener('input',updateMethods));
updateResults();updateMethods();
</script>
</body>
</html>'''

page = page.replace("__FIGURES__", figure_html).replace("__RESULTS__", results_json).replace("__METHODS__", methods_json).replace("__OUTPUT_COUNT__", str(len(methods))).replace("__SOURCE_COUNT__", str(source_method_count))
(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"Built offline page: {len(page.encode('utf-8')):,} bytes; {len(results)} plotted rows; {len(methods)} metric entries.")
