# full_evaluation 轻量版

打开 README.html 的“指标选择”页可按指标族生成预下载命令并估算大小。

## 1　从这里开始

输入单通道 WAV、FLAC、目录或 ZIP。主程序按录音输出 CSV，一条录音占一行。压缩包保留 40 个指标族的入口，模型文件在首次运行相应指标时下载。只选 `dnsmos,nisqa` 时，CPU 模式下载约 2.43 MB 的权重。

使用 Linux x86-64、Python 3.10 和可写的解压目录。系统需要 unzip、ripgrep、SoX、FFmpeg、libsndfile 和 C/C++ 编译工具。下文示例中的输入文件和输出目录放在评测目录外。若解压程序没有保留执行位，请执行下方的 chmod 命令。

```bash
unzip -q full_evaluation_lite.zip
cd full_evaluation_lite
chmod +x vendor/visqol data/challenge_assets/p563/p563 data/challenge_assets/stl/bin/{actlev,filter,sv56demo}

# 这三条命令只需 Python 标准库，无需安装深度学习框架
python3 score_audio.py --list
python3 download_weights.py --metrics dnsmos,nisqa --device cpu --plan
python3 scripts/check_install.py --files-only --hashes
```

### 安装主环境

已有完整版运行环境的用户可以直接复用。新环境使用以下命令，选 CPU 或 GPU 其中一条 PyTorch 安装命令。若仅跑 CPU 子集，跳过 UrgentMOS 环境。系统工具需要提前安装，Python 依赖只需安装一次。

```bash
conda create -n fe310 python=3.10 -y
conda activate fe310
python -m pip install numpy==1.26.4 Cython wheel 'setuptools<76'

# GPU 环境
python -m pip install torch==2.4.1 torchaudio==2.4.1 torchvision==0.19.1 --index-url https://download.pytorch.org/whl/cu121
# 仅 CPU 时，用下面这条替代上一条
# python -m pip install torch==2.4.1 torchaudio==2.4.1 torchvision==0.19.1 --index-url https://download.pytorch.org/whl/cpu

python -m pip install -r requirements.txt -r requirements-extra.txt
python -B score_audio.py ../demo.wav -o ../out_one --metrics dnsmos,nisqa --device cpu
```

首次运行会把选中且输入条件满足的模型写入当前解压目录。再次运行会先核对 SHA-256，同一模型供多个指标复用。评测时只向下载站请求模型或依赖文件，音频由本机处理。程序默认选择 `all` 和 `cuda`，只需要少数指标时请显式写 `--metrics`。

### 全量评测和 UrgentMOS

全量运行需要 NVIDIA GPU。建议按单卡 24 GB 显存、32 GB 主存和兼容 CUDA 12.4 的驱动配置。所有模型和按需运行库共需约 22 GB 解压空间，另为 Python 环境、音频和结果预留空间。部分 PyTorch 和 TensorFlow 依赖在不同指标的子进程内加载，请勿把整棵 lib 目录加入全局 PYTHONPATH。

```bash
conda create -n fe311 python=3.11 -y
conda activate fe311
python -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
python -m pip install -r requirements-urgent.txt
export FE_PY311="$(command -v python)"
conda activate fe310
python -B scripts/check_install.py
python -B score_audio.py ../wav.zip -o ../out_batch --cycle-nmr --align-ms 500
```

`FE_PY311` 只供 `urgentmos`、`urgent_pair` 两族使用。新终端可在 fe310 中执行 `export FE_PY311="$(conda run -n fe311 python -c 'import sys; print(sys.executable)')"`。最后一条命令假设 ZIP 内按语句分目录，每个目录有一条 `*_clean.wav`，且不同目录为不同语句。

## 2　下载、缓存与离线使用

| 命令或选项 | 行为 |
|---|---|
| `python score_audio.py --metrics single --plan` | 按所选族估算资源大小，不读取音频，不下载。 |
| `python download_weights.py --metrics squim,nisqa` | 提前下载两族所需文件。省略 --metrics 会准备全部资源。 |
| `python download_weights.py --metrics squim,nisqa --check` | 仅核验长度和 SHA-256。缺失或损坏时返回非零状态。 |
| `--source ../full_evaluation.zip` | 直接从原完整版提取选中资源，无需解压整个 ZIP。也支持解压后的根目录或同结构的 HTTPS 镜像。 |
| `--offline` | 不发起资源下载。可读取已缓存资源和指定的本地来源。 |
| `--import-available` | 仅供 download_weights.py，从指定目录、ZIP 或单个文件导入可匹配的权重，未匹配的文件留待下次下载。 |

```bash
# 两次命令使用相同的 --device 和 --metrics
python download_weights.py --metrics dnsmos,nisqa --device cpu
python score_audio.py ../recordings -o ../out_cached --metrics dnsmos,nisqa --device cpu --offline

# 原 ZIP 和轻量版目录在同一层时，直接从原包取缺少的文件
python score_audio.py ../recordings -o ../out_local --metrics sq_ast,urgentmos --source ../full_evaluation.zip --offline

# 也可先在联网机器上准备所有资源，再复制整个解压目录到计算节点
python download_weights.py --metrics all
python download_weights.py --metrics all --check
```

按需文件分布在 weights、models、data 和 lib 下，保留原相对路径。临时文件以 .partial 结尾。服务器支持断点传输时，再次运行会续传。缓存中的同名文件若已损坏，程序将停止使用该文件。将它移到评测目录外，再运行下载命令。

**网络受限时**可通过 `HF_ENDPOINT` 指定可用的 Hugging Face 镜像，通过 `FE_WHEEL_MIRROR` 指定提供 PyPI /packages/ 路径的 HTTPS 镜像。也可用 `FE_ASSET_SOURCE` 指定与 `--source` 相同的资源来源，或设 `FE_OFFLINE=1`。指定本地来源后只查该来源和已缓存文件。仅有部分权重时，先用 `--import-available` 导入，取消来源设置后再正常运行。

**手动导入 SQ-AST 或 NOMAD**。SQ-AST 采用[作者的改进版权重](https://tubcloud.tu-berlin.de/s/K9owXP3Fnj4pnJg)。NOMAD 对应 [nomad_audio 0.0.9](https://github.com/alessandroragano/nomad) 的权重。若 TU Berlin 或 Dropbox 无法直连，可先把同版文件保存到本地。

```bash
python download_weights.py --metrics sq_ast --source ../SQ-AST_weights.zip --import-available
python download_weights.py --metrics nomad --source ../nomad_best_model.pt --import-available
python download_weights.py --metrics sq_ast,nomad
```

最后一条用于补齐 AST 和 wav2vec 2.0 等共享文件。资源索引 `assets.json` 记录 45 个模型文件的来源、字节数、SHA-256 和指标对应关系。大体积运行库按需从 PyPI 的 Linux CPython 3.10 发行包提取，仅使用清单列明且通过校验的文件。同名的其他模型版本无法通过校验。模型与第三方代码各自遵循发布方的使用许可。

## 3　选择指标和参考

```bash
# 无干声的文件夹
python score_audio.py ../recordings -o ../out_single --metrics single

# 单条配对，常用传统指标，无需模型下载
python score_audio.py ../test.wav --reference ../clean.wav --metrics classical,envelope,acoustic --device cpu -o ../out_pair

# 干声目录与待测目录使用相同的相对文件名。额外提供一条内容不同的干净录音
python score_audio.py ../test --reference ../clean --nmr ../other_clean.wav --metrics classical,nisqa,squim_nmr,nomad -o ../out_mixed
```

文件夹与 ZIP 里的完整相对路径用于区分同名文件。输入应为非空、有限值的单通道 WAV 或 FLAC。请选择专用输入目录并使用普通文件，不要使用软链接、含反斜杠或冒号的文件名。结果目录需为空或尚未创建。默认不对输入作时移或电平校正。若只使用 CPU，可从 acoustic、classical、envelope、dnsmos、nisqa、plcmos_nr、sigmos 等族开始。PAM、ARECHO、Uni-VERSA、Uni-VERSA-Ext、UTMOSv2、MOSA-Net 和 SSL-MOS 需要 CUDA。

| 指标组 | 需要的材料 | 指标族示例 |
|---|---|---|
| single | 待测录音。PAM 使用配套固定文本提示 | acoustic, dnsmos, nisqa, squim, sq_ast |
| reference | 同一句、同一内容的干净参考 | classical, siib, visqol, lps, asr, speechbert |
| nmr | 另一条内容不同的干净录音 | squim_nmr, scoreq_nmr, nomad, noresqa |
| anchor | 第二条候选，用 --anchor 指定，顺序有意义 | urgent_pair |
| text | 用 --labels 提供转写和语种 | asr_text |
| gold_language | 用 --labels 提供真实语种 | lid |

--metrics 可混用类别与具体族名，以英文逗号分隔。--list 显示完整选择项。多个输出共用一次模型加载。完整性以 coverage.csv 为准。metric_scope.csv 逐行标明方法、输入缺口及未集成项。

### 参考语音和标签

- 每个目录只能有一个自动配对的 `*_clean` 文件。它仍占一行，配对指标留空。显式 --reference 优先。使用 --cycle-nmr 前请确认各组确实为不同语句。按干声路径升序取下一组，末组回到首组。可用 --nmr 指定独立干声或镜像目录。SQUIM MOS 只计一次。
- --labels labels.csv 使用 UTF-8，表头为 `key,language,text`。key 对应 manifest.csv，language 使用 zh、en 等 Whisper 代码。无文本可留空。--language 可固定自动转写语种，不据此产生语种真值。wer、cer 比较干声与处理语音的转写，wer_official_text、cer_official_text 才使用提供的人工稿。均为编辑数除以参考单位数，乘 100 后为百分数。Whisper large-v3-turbo 使用 5 路搜索、温度 0、ICU 58 分词，先按干声确定语种。
- 验证试验另用 `python -B scripts/verification.py trials.csv -o ../out_sv`。表头为 `enroll,test,target`，路径相对 CSV，目标和冒认分别记 1 和 0，两类都要有。使用独立注册录音。EER 在 ROC 相邻点间插值。
- 英语可用 `python -B scripts/beep.py ../out_batch/alignment_asr.csv beep-1.0.txt -o ../beep.csv`。自备 BEEP 词典，取首个读音，记录跳过的词。该脚本使用英语发音词典，限用于英语。

### 时序、电平和分数口径

--align-ms N 仅用于 classical、envelope、siib 和 bss。将信号重采样至 16 kHz 后，取去均值互相关绝对值的峰，搜索不超过 N 毫秒和较短信号时长三分之一。正值表示待测音频滞后。裁到共同区间，不反转极性，不做动态时间规整。其余方法保留各自的原生前处理。ViSQOL 用语音模式，PESQ 用 16 kHz 宽带 MOS-LQO。原始录音未统一 RMS，增益会影响 SNR 和部分谱距离。极性反转会改变波形误差。SI-SDR 允许整体缩放，不能消除滤波和时钟漂移。

- BSD 只平均干声 Bark 能量非零的帧。极低能量可造成大值。CSII 低电平组跳过干声严格静音帧。保留未截断的回归输出和 wSTMI 原始值。ModA 四带校准为 2.83、3.76、2.65、4.22。
- WAWEnets 只使用有效语音比例超过 45% 的完整 3 秒窗。SIIB 对少于 20 秒的语音有长度警告。SQ-AST 对长于 12 秒的语音均分为不超过 12 秒的片段，按长度平均。
- SpeechBERTScore 取 WavLM-Large 第 14 层的帧级最大余弦相似度并对待测帧取均值。BSS SDR 采用单目标 mir_eval。RawNet3 与 emotion2vec 分别计算说话人及情感表征的余弦相似度。
- 带 arecho_、universa_、wawenets_、squim_ 等前缀的列是预测器各自的输出。预测 POLQA 或 PESQ 不等同于运行标准算法。本包未集成原生 POLQA。依赖和检查点仍适用各自的许可条款。

## 4　结果和复跑

先查看 scores.csv，再核对 coverage.csv 和 issues.csv。每个输出的适用数取决于所提供的参考与标签。

| 文件 | 内容 |
|---|---|
| scores.csv | 每文件一行。先列输入和配对信息，再列指标 |
| manifest.csv | 音频 SHA-256、采样率、帧数、角色、参考及输入路径 |
| families.csv 和 coverage.csv | 各族与各输出的适用数、有效数 |
| alignment_asr.csv | 时延、重叠时长、波形余弦、RMS 差和自动转写 |
| issues.csv 和 logs | 未出分的样本、原因及运行日志 |

输入条件缺失的族在 families.csv 中显示 0，计算失败或筛窗后无有效数据会写入 issues.csv 并返回非零状态。磁盘中的 rows.json 和 parts 用于原地续跑。仅对同一份输入、相同选项和版本复用。变更配对、标签或对齐方式时新建输出目录。

```bash
python -B score_audio.py --mode run -o ../out_batch --metrics lps,sq_ast
python -B score_audio.py --mode merge -o ../out_batch --metrics all
```

一次运行只写入一个输出目录。若分节点运行，先执行 --mode prepare，再用 --mode run 分配互不重叠的指标族，全部结束后合并。每个节点需要相同的绝对输入和输出路径。
