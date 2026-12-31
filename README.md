# Awesome Local AI

Tools for running, using, evaluating, and maintaining AI on your own hardware.
Browse by task, or ask your agent to find tools that fit your machine and workflow.

Local includes personal computers and self-hosted clusters. Hosted providers may
be optional, but every listing must be built around local AI execution or a
documented, working local-runtime workflow.

## Start here

- [Find tools by task](#find-tools-by-task)
- [Browse by category](#browse-by-category)
- [Weekly catalog changelog](CHANGELOG.md)
- [Understand review and activity dates](docs/maintenance.md)
- [What qualifies for this list](#submission-bar)
- [Submit or update a project](CONTRIBUTING.md)
- [Let an agent help you choose](AGENTS.md)
- [Machine-readable catalog index (JSON)](data/catalog.json)
- [Read the catalog format](docs/catalog-format.md)

Try asking your agent:

> Read this repository and help me choose a local coding setup for my Mac.
> Ask about my hardware and requirements first. Compare relevant tools, cite
> their documentation, and explain what is documented versus untested.
> Recommend a setup without installing anything.

Each entry links to structured metadata and upstream evidence. Hardware tags are
a starting point, not a compatibility certification; check each project's
requirements for model, memory, OS, and driver limits. Local-capable does not
mean offline, private, or safe to run.

`last_reviewed` marks when a human read the cited sources. GitHub metadata
checks live separately in `data/health.json` (reachability, default-branch
commit date, last push, archived or disabled flags, and redirects). See
[maintenance](docs/maintenance.md).

<!-- catalog:start -->

## Find tools by task

- **Run a model on my hardware:**
  [AudioSmith](#project-audiosmith),
  [AX Engine SGLang](#project-ax-engine-sglang),
  [DecisionGator](#project-decisiongator),
  [DwarfStar / ds4](#project-dwarfstar),
  [EIE — Elyne Inference Engine](#project-eie),
  [Kapitsa](#project-kapitsa),
  [Live Translator](#project-live-translator),
  [mimi](#project-mimi),
  [mlx-serve](#project-mlx-serve),
  [Off Grid AI](#project-off-grid-ai),
  [oMLX](#project-omlx),
  [Plainsay](#project-plainsay),
  [RAI](#project-rai),
  [spark-vllm-docker](#project-spark-vllm-docker),
  [sparkrun](#project-sparkrun),
  [Splash](#project-splash),
  [Strata](#project-strata),
  [TandemEngine (TandemLLM)](#project-tandemllm),
  [TensorFold](#project-tensorfold),
  [Tingo (听过)](#project-tingo),
  [vLLM Windows Build](#project-vllm-windows-build),
  [Voltip with TinyASR](#project-voltip-with-tinyasr),
  [VoxtMini](#project-voxtmini)
- **Connect a coding agent to a local model:**
  [DeepSeek Harness](#project-deepseek-harness),
  [DwarfStar / ds4](#project-dwarfstar),
  [Kapitsa](#project-kapitsa),
  [mimi](#project-mimi),
  [mlx-serve](#project-mlx-serve),
  [Oh My Pi](#project-oh-my-pi),
  [oMLX](#project-omlx),
  [Pi](#project-pi),
  [Splash](#project-splash),
  [Strata](#project-strata),
  [TandemEngine (TandemLLM)](#project-tandemllm),
  [TensorFold](#project-tensorfold)
- **Run autonomous agents with local models:**
  [Contemplative Agent](#project-contemplative-agent)
- **Test tool-calling quality:**
  [tool-eval-bench](#project-tool-eval-bench)
- **Compare inference speed:**
  [llama-benchy](#project-llama-benchy),
  [tool-eval-bench](#project-tool-eval-bench)
- **Deploy or manage a cluster:**
  [spark-vllm-docker](#project-spark-vllm-docker),
  [sparkrun](#project-sparkrun)
- **Set up local AI:**
  [RAI](#project-rai),
  [sparkrun](#project-sparkrun),
  [vLLM Windows Build](#project-vllm-windows-build),
  [whichquant](#project-whichquant)
- **Monitor or troubleshoot my setup:**
  [Spark Doctor](#project-spark-doctor),
  [SparkDash](#project-sparkdash)
- **Chat with a local model:**
  [DwarfStar / ds4](#project-dwarfstar),
  [EIE — Elyne Inference Engine](#project-eie),
  [Kapitsa](#project-kapitsa),
  [Knovum](#project-knovum),
  [mimi](#project-mimi),
  [mlx-serve](#project-mlx-serve),
  [Off Grid AI](#project-off-grid-ai),
  [oMLX](#project-omlx),
  [RAI](#project-rai),
  [Splash](#project-splash),
  [Strata](#project-strata),
  [ThreadShelf](#project-threadshelf),
  [UniqueChat](#project-uniquechat)
- **Add skills, extensions, or MCP tools:**
  [AudioSmith](#project-audiosmith),
  [ClickHouse Loom](#project-clickhouse-loom),
  [CocoIndex Code (ccc)](#project-cocoindex-code),
  [DeepSeek Harness](#project-deepseek-harness),
  [Knovum](#project-knovum),
  [Oh My Pi](#project-oh-my-pi),
  [Pi](#project-pi),
  [ThreadShelf](#project-threadshelf)

## Browse by category

- [Inference and serving](#inference)
- [Deployment and bootstrapping](#deployment)
- [Agent harnesses](#harnesses)
- [Evaluation and benchmarking](#evaluation)
- [Monitoring and diagnostics](#monitoring)
- [Applications and model management](#applications)
- [MCP servers](#mcp)
- [Open categories](#open-categories): [Agent skills and extensions](#skills)

Mode: **Local** runs the main AI workload locally; **Client** connects to a separate local model server or hardware runtime. Platforms and hardware reflect physically tested targets; `Not recorded` means unverified, not universal support. Activity shows the latest observed default-branch commit date from [the health snapshot](data/health.json), last updated 2026-12-28, or a bold alert when unchecked or flagged. Expand the notes block under each category for compatibility, limitations, and human documentation-review dates.

<a id="inference"></a>

### Inference and serving

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-ax-engine-sglang"></a>[AX Engine SGLang](https://github.com/defai-digital/ax-engine-sglang) | Add model-specific speculative decoding and recurrent-state replay to a local SGLang server on compatible NVIDIA GPUs. | Local | Linux | NVIDIA GPU | [Apache-2.0](https://raw.githubusercontent.com/defai-digital/ax-engine-sglang/16bc3411c3932c6b273f9ec220913659056cd0cd/LICENSE) | 2026-12-28; [JSON](data/projects/ax-engine-sglang.json) |
| <a id="project-decisiongator"></a>[DecisionGator](https://github.com/CarlFreeAiEngineer/DecisionGator) | Offline library with a small built-in model that answers yes/no questions about English text, or picks one option from a list, with a probability. | Local | Linux, macOS, Windows | Apple Silicon, CPU | [Apache-2.0](https://raw.githubusercontent.com/CarlFreeAiEngineer/DecisionGator/0dccf8d713443cfe0011b8d7850df24f2f5749c1/LICENSE) | 2026-12-28; [JSON](data/projects/decisiongator.json) |
| <a id="project-dwarfstar"></a>[DwarfStar / ds4](https://github.com/antirez/ds4) | Run a focused native inference engine and coding agent for selected large models on consumer hardware. | Local | macOS, Linux | Apple Silicon, NVIDIA GPU, AMD GPU, DGX Spark / GB10 | [MIT](https://raw.githubusercontent.com/antirez/ds4/dd23541a2df726dae82fbba1cbb4fb233a6e5f02/LICENSE) | 2026-12-27; [JSON](data/projects/dwarfstar.json) |
| <a id="project-eie"></a>[EIE — Elyne Inference Engine](https://github.com/ELYNE-CORP/EIE) | C++ GGUF inference server for local chat, embeddings and optional multi-model execution, with experimental MoE expert-weight streaming. | Local | Windows, macOS | CPU, NVIDIA GPU, AMD GPU, Apple Silicon | [Apache-2.0](https://raw.githubusercontent.com/ELYNE-CORP/EIE/b21d3fe067a1c676a24311b29e7a0476e55f9ce3/LICENSE) | 2026-12-09; [JSON](data/projects/eie.json) |
| <a id="project-kapitsa"></a>[Kapitsa](https://github.com/nace-ai/kapitsa) | Serve Qwen, Nemotron, Flint and Clover models on Apple Silicon with a native C++ engine on Metal kernels and the Neural Engine, without an MLX or llama.cpp runtime. | Local | macOS | Apple Silicon | [Apache-2.0](https://raw.githubusercontent.com/nace-ai/kapitsa/95a0a552fab5c359dd91b716e9936918d436d713/LICENSE) | 2026-12-22; [JSON](data/projects/kapitsa.json) |
| <a id="project-mlx-serve"></a>[mlx-serve](https://github.com/ddalcu/mlx-serve) | Serve MLX and GGUF models natively on Apple Silicon, with Linux and Windows NVIDIA builds, OpenAI/Anthropic/Ollama APIs, and a macOS companion app. | Local | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/ddalcu/mlx-serve/1d8579e80c36ed4a754e5cbc5e407d058500bfb8/LICENSE) | 2026-12-28; [JSON](data/projects/mlx-serve.json) |
| <a id="project-omlx"></a>[oMLX](https://github.com/jundot/omlx) | Serve local MLX models with continuous batching, tiered memory/SSD caching, and menu-bar management. | Local | macOS | Apple Silicon | [Apache-2.0](https://raw.githubusercontent.com/jundot/omlx/dca25f1d6b5a893ea03c25af6f0dd971508b0a38/LICENSE) | 2026-12-28; [JSON](data/projects/omlx.json) |
| <a id="project-rai"></a>[RAI](https://github.com/Classevelabs/rai) | Run 4-bit language models on the CPU with a Rust engine, a local chat page and HTTP API, and one-step installers for Windows, macOS and Linux. | Local | Linux, macOS, Windows | CPU, Apple Silicon | [Apache-2.0](https://raw.githubusercontent.com/Classevelabs/rai/02b0b95c5e2225e6ea72d5fb3289ce368cb9b7d1/LICENSE) | 2026-11-17; [JSON](data/projects/rai.json) |
| <a id="project-splash"></a>[Splash](https://github.com/incoai/splash) | Serve supported models on Apple Silicon with DFlash2 speculative decoding, Metal kernels, a desktop app, and coding-agent launchers. | Local | macOS | Apple Silicon | [Apache-2.0](https://raw.githubusercontent.com/incoai/splash/4250b8664936b2cfb21d556bea517c9dfe1961a8/LICENSE) | 2026-12-28; [JSON](data/projects/splash.json) |
| <a id="project-strata"></a>[Strata](https://github.com/Niko1221/Strata) | Run supported open-weight models locally with a desktop app, terminal CLI, and OpenAI- or Anthropic-compatible APIs. | Local | Windows, Linux | NVIDIA GPU, AMD GPU | [MIT](https://raw.githubusercontent.com/Niko1221/Strata/b931c30634583e5db46bb8ef95433b13d588c249/LICENSE) | 2026-12-25; [JSON](data/projects/strata.json) |
| <a id="project-tandemllm"></a>[TandemEngine (TandemLLM)](https://github.com/TandemLLM/TandemEngine) | Serve supported LLMs on a single DGX Spark with speculative decoding, conversation caches, and an OpenAI-compatible API. | Local | Linux | DGX Spark / GB10 | [AGPL-3.0-only](https://raw.githubusercontent.com/TandemLLM/TandemEngine/da76b01a499d8014d57bf16721d5354dc6d67350/LICENSE) | 2026-12-27; [JSON](data/projects/tandemllm.json) |
| <a id="project-tensorfold"></a>[TensorFold](https://github.com/ashhart/TensorFold) | Serve supported language models from a native Zig binary using Metal, CUDA, or HIP kernels, with an API and MCP tools. | Local | macOS, Linux | Apple Silicon, NVIDIA GPU, DGX Spark / GB10 | [Apache-2.0](https://raw.githubusercontent.com/ashhart/TensorFold/2b97c0eda16c4bbe7e5750edc8f232e949356582/LICENSE) | 2026-12-28; [JSON](data/projects/tensorfold.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **AX Engine SGLang**, reviewed 2026-12-11; last commit 2026-12-28; [record](data/projects/ax-engine-sglang.json)
  - **Compatibility:**
    - Pins sglang==1.0.0 for standard launches and uses its OpenAI-compatible HTTP API. When enabled, the tree worker is generated at startup from the installed SGLang package.
    - Documented routes include Qwen3.5-9B with DFlash v1, Qwen3.8-27B with DFlash2, Qwen4-35B-A3B with DFlash2, and Qwen3.8-Flash-Next with SGLang MTP and an AX QSA pending-ring fix. Tree verification applies only to eligible greedy requests.
    - The opt-in Qwen4-35B-A3B native MTP3 profile requires the separate Qwen4-capable SGLang build 0.5.24.dev1+gcd1dc28.
  - **Limitations:**
    - Requires Linux, Python 3.11 or 3.12, and an NVIDIA Hopper, Blackwell, or Jetson Thor GPU with a CUDA 13-compatible driver.
    - Speculative routes depend on the model, drafter, GPU, and launch configuration. Target and draft weights are obtained separately under their own licenses.
    - Native FP4 GEMMs and the Blackwell-specific NVFP4 verification and GDN recurrent kernels stay off on Hopper (SM90). Hopper NVFP4 serving uses a W4A16 path.
    - AX\_QUALITY\_PROFILE=verified refuses SGLang 1.0.0 because the existing exact-output verification covers SGLang 0.5.23 only.
    - On Jetson Thor, the 32-node tree matched stock DFlash2 block 16 on 2 of 20 requests at each of 1, 2, 4 and 8 concurrent clients. Block-8 replay matched stock DFlash2 block 8 on 18 of 20 requests at eight clients.
    - Adaptive tree sizing (AX\_BTREE\_NODES\_BY\_BATCH=adaptive), static chain width by batch size (AX\_CHAIN\_WIDTH\_BY\_BATCH), and adaptive chain width (AX\_POLICY\_MODE=adaptive) are experimental opt-ins.
    - The package NOTICE attributes code to DForkTree v0.1.0 and SGLang under Apache-2.0 and to Flash Linear Attention under MIT.

- **DecisionGator**, reviewed 2026-12-25; last commit 2026-12-28; [record](data/projects/decisiongator.json)
  - **Compatibility:**
    - Exposes is\_yes(text, question) and choose(text, question, options) as packages for Python, Java, TypeScript/JavaScript (Node.js) and C#, and as a C library with a header. Rust and Go are covered by examples that call that C library (C ABI and cgo), not by packages of their own. A WebAssembly build runs in desktop browsers.
    - Runs a DeBERTa-v3-large model (435M parameters, mixed 4-bit and 8-bit weights, about 578 MB) on the CPU inside the application process, with no network, API key or telemetry.
  - **Limitations:**
    - Total input is capped at 256 tokens, counting content, question, criteria and special tokens together. Longer input returns an explicit error; it is not truncated.
    - All three native bundles (macOS arm64, Windows x64, Linux x64) are marked 'experimental native prototype' in their manifests.
    - OS and runtime floors: macOS 13.3+ (the Python wheel targets macOS 14+), Linux with glibc 2.34+, and Windows x64 with the Microsoft Visual C++ 2015-2022 x64 Redistributable. Tested on macOS 26.6.2 (Apple silicon), Windows 11 x64 and one Linux x64 machine with glibc 2.44; other systems are untested.
    - Browser tests ran in Chromium, Firefox and Playwright's WebKit build, not in the installed Safari application. Mobile browsers are untested.
    - The 0.4.0 and 0.4.1 weights derive from MoritzLaurer/deberta-v3-large-zeroshot-v2.0, the variant without '-c'. Its model card declares MIT but warns that its training data includes datasets with non-commercial licenses, and recommends the '-c' variant for strict commercial or legal requirements.
    - notices/README.md says the inventory of bundled ONNX Runtime and Rust crate notices is not a completed release audit.
    - English text only. Accuracy was 90.6% (435 of 480) on held-out synthetic, machine-written yes/no tests. On public human-labeled samples of 500 each it was 95.8% on SMS spam, 91.2% on movie reviews and 79.4% on offensive tweets; some of the spam and review data was in the base model's training.
    - A GitHub release (v0.4.1) carries the three Python wheels. It is not on PyPI, npm or Maven Central. Other bundles are fetched from DecisionGator.com with a script in the repository, or built from source with Rust.
    - A running process holds about 1.5 GB. Quantized arithmetic can give a different answer on a borderline case on different processors.

- **DwarfStar / ds4**, reviewed 2026-12-24; last commit 2026-12-27; [record](data/projects/dwarfstar.json)
  - **Compatibility:**
    - Metal, CUDA, and ROCm backends (including DGX Spark, multi-GPU CUDA, and Strix Halo); native coding agent and HTTP server.
    - OpenAI-style Chat Completions, Responses, and Completions; Anthropic-style Messages; vision input on supported models and backends (V4.1 Flash vision is Metal-only).
  - **Limitations:**
    - Beta-quality, fast-changing software with no tagged releases or GitHub releases (source build via Makefile on standard C/Metal/CUDA/ROCm toolchains); uses project-produced GGUF files, not arbitrary GGUF models, and model support is opportunistic.
    - Metal targets Macs with 64 GB (Qwen3.8 Flash Next) and 96 GB or more (DeepSeek and GLM); smaller machines and very large models need SSD streaming, and Engram/n-gram tables stay on fast local SSD. DeepSeek V4.1 Flash vision requires Metal, and V4.1 pipeline execution is not implemented.
    - ds4-server binds 127.0.0.1:8000 by default with no built-in authentication or TLS; --host 0.0.0.0 and --cors are opt-in and do not add access control. Native agent chat logs (~/.ds4/chatlogs/), disk KV caches, and traces can hold private content on disk.

- **EIE — Elyne Inference Engine**, reviewed 2026-12-09; default-branch commit 2026-12-09, push 2026-12-11; [record](data/projects/eie.json)
  - **Compatibility:**
    - GGUF models through documented llama.cpp runtime forks.
    - HTTP chat and embedding endpoints implement a subset of the OpenAI API format.
    - Tested desktop configurations: Windows 11 Intel Core i7-10850H CPU, RTX 4090 Laptop CUDA (i9-14900HX host), and GMKtec EVO-X2 Ryzen AI Max+ 395 / Radeon 8060S HIP; macOS Intel i5-8279U CPU and MacBook Pro 2021 Apple Silicon M1-family Metal.
    - Android native CPU bundles: Galaxy Z Flip6 / SM8650 (Snapdragon 8 Gen 3), Android 16, dotprod and i8mm, with a published raw-evidence receipt.
    - Android field measurements reported by the maintainer: Snapdragon 8 Elite / Hexagon HTP v79; Snapdragon 8 Gen 3 / Hexagon HTP v75, Adreno 750 OpenCL and CPU i8mm; Snapdragon 888 / CPU dotprod; Dimensity 9000+ / CPU i8mm.
  - **Limitations:**
    - Expert-weight streaming is experimental, model-specific and runtime-specific; published measurements do not establish universal performance or quality.
    - The default TurboQuant runtime requires the documented EWS patch, including for non-EWS builds. The optional PrismML runtime does not require that patch and has no EIE EWS port. Model weights and third-party components retain their own licenses.
    - API compatibility is partial; group scheduling is not fleet- or load-qualified and automatic KV adaptation is not operational.
    - Hardware tags refer to specific documented machines, not every platform/hardware combination: Windows Intel CPU, NVIDIA RTX 4090 Laptop CUDA and AMD Radeon 8060S HIP; macOS Intel CPU and Apple Silicon Metal. Apple Silicon operation is maintainer-reported with incomplete raw evidence; the other linked receipts describe bounded maintainer-executed tests.
    - The default HTTP listener binds to 0.0.0.0 (all IPv4 interfaces), with no authentication by default and no TLS. Restrict network access and configure authentication and transport protection before network exposure.
    - Updated source enforces a non-empty auth\_token, but older published bundles do not enforce it; setting the token alone does not secure those binaries. Rebuild from the updated source to obtain token enforcement.
    - Android, Hexagon and Adreno have no IDs in this catalog taxonomy and are recorded in compatibility instead. Historical mobile HTP/OpenCL/CPU measurements and Apple Silicon operation are maintainer-reported, not independently replicated; the separate Z Flip6 CPU receipt does not validate all mobile backends. HTP v68 has reported q6\_K repacking and stalled-queue failures, not successful qualification.

- **Kapitsa**, reviewed 2026-11-08; last commit 2026-12-22; [record](data/projects/kapitsa.json)
  - **Compatibility:**
    - OpenAI- and Anthropic-compatible HTTP APIs (/v1/chat/completions, /v1/messages, /v1/responses) and a chat page.
    - Starts opencode, Claude Code, Codex or pi on a local model with one command.
    - Imports Qwen or Flint GGUF files from LM Studio, Ollama or llama.cpp.
  - **Limitations:**
    - Requires Apple Silicon (M1 or newer) and macOS 14 or later; no Linux or Windows.
    - Memory: the README points 16-24 GB Macs at the 9b model (or 4b); the 35B-A3B's 4-bit build is 22.1 GB and needs a 32 GB Mac, while its 2-bit builds fit 16-24 GB Macs.
    - Runs the models in its catalog and imported Qwen or Flint GGUFs; Flint, Clover, the text-only Nemotrons and the 35B's 16gb build read text only.
    - Checks GitHub once a day for a new release and can update itself; KAPITSA\_NO\_AUTO\_UPDATE=1 or kapitsa update --auto off turns this off.

- **mlx-serve**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/mlx-serve.json)
  - **Compatibility:**
    - OpenAI-compatible (chat, completions, Responses with WebSocket), Anthropic Messages, and Ollama HTTP APIs; zero-config agent launchers (claude, pi, omp, opencode, codex, hermes, aider, fx, grok, zcode); macOS app with agent mode and MCP tools.
    - Release binaries also target Linux x64/arm64 (RTX 20 to 50, GH200, Jetson Thor, DGX Spark) and Windows x64 with NVIDIA CUDA 13; a separate iOS 26 app is linked upstream.
  - **Limitations:**
    - macOS app and Apple Silicon builds require macOS 26.2 or newer; upstream Linux, Windows, NVIDIA CUDA 13, and DGX Spark builds (requiring NVIDIA driver 580+ on Linux, CUDA 13, and cuDNN 9, and omitting macOS-only LAN features on Windows) remain unverified here, so linux, windows, nvidia-gpu, and dgx-spark tags are omitted. Confirm the selected model and modality against upstream docs.
    - The HTTP server binds 0.0.0.0:11234 (all network interfaces) by default; pass --host 127.0.0.1 for loopback-only binding or --api-key for non-localhost authentication. Optional LAN Sharing exposes inference over Bonjour; the macOS app self-updates from GitHub releases (upstream states no analytics or telemetry).
    - Companion macOS app agent mode includes built-in shell, file, browse, and web-search tools (with per-tool approval and an optional Linux VM sandbox), scheduled tasks, and an optional Telegram bridge.
    - MIT covers mlx-serve's own code; GitHub detects NOASSERTION due to an appended third-party notice referencing Apache-2.0 (LICENSE-APACHE-2.0), BSD-3-Clause, and MIT attributions in NOTICE. Optional runtime-downloaded third-party weights carry their own licenses, including non-commercial or restricted terms (for example YuE2 CC BY-NC 4.0, DINOv3, Stability AI Community License, BigScience Open RAIL-M, and vendor community licenses).

- **oMLX**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/omlx.json)
  - **Compatibility:** MLX model serving with OpenAI- and Anthropic-compatible APIs; optional MCP support and external Splash engine for GGUF models.
  - **Limitations:**
    - Requires Apple Silicon and macOS 15.0 or newer; source installs require Python 3.11-3.13.
    - Some model families require custom Metal kernels; use the packaged DMG app or build with full Xcode and the Metal toolchain.
    - The macOS app includes built-in auto-update. Local usage history is stored on disk in SQLite with no telemetry sent and can be disabled.
    - Non-loopback binds require a main API key; keyless inference on network binds requires an explicit opt-in and exposes inference, MCP tools, and web search.
    - Multi-Mac distributed inference and Prefill Accelerator are experimental; the optional Linux CUDA prefill helper covers prefill only, not standalone serving.
    - Root NOTICE credits code adapted from FITQ (Apache-2.0) and decoders following the CC BY 4.0 FITQ spec; built-in oQ/oQe calibration text includes CC BY-SA 4.0 Wikipedia excerpts.

- **RAI**, reviewed 2026-11-18; last commit 2026-11-17; [record](data/projects/rai.json)
  - **Compatibility:**
    - Converts Hugging Face safetensors checkpoints of Llama 2 to 3.2, Mistral 7B, Mixtral 8x7B, Qwen 2 to 3, Gemma 1 and 2, Gemma 3 270M and 1B, Phi-3 mini 4k, OLMo 2, OLMoE, TinyLlama and SmolLM to its own .raimodel format, without Python.
    - Serves a chat page and a JSON chat API (/api/chat, streaming at /api/chat/stream) on 127.0.0.1, and answers single prompts from the command line.
    - rai-get-model downloads Qwen2.5 Instruct starter models (0.5B, 1.5B, 7B) pinned to one Hugging Face commit and checked file by file against SHA-256.
  - **Limitations:**
    - Runs only its own .raimodel format: GGUF files and pickle checkpoints such as pytorch\_model.bin are not read, and checkpoints outside the listed families are refused at conversion.
    - Stores weights at 4 bits, with the embedding table at 8 bits.
    - The AVX2 fast path needs an x86-64 CPU with AVX2, FMA and F16C; other CPUs, Apple Silicon included, use a portable path.
    - Needs Windows 10 or 11, macOS 10.12 or later on Intel or 11 or later on Apple Silicon, or x86-64 Linux with glibc 2.28 or later; ARM Linux builds from source.
    - rai-get-model downloads models from Hugging Face; the rai program itself makes no network connections.

- **Splash**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/splash.json)
  - **Compatibility:**
    - OpenAI Chat Completions, Responses, and Completions; Anthropic Messages; streaming, tool calling, JSON Schema, and base64 images or PDFs.
    - Built-in launchers for OpenCode, Claude Code, Codex, Hermes, and Pi; loads GGUF, MLX, AWQ, GPTQ, AutoRound, FP8, MXFP, NVFP4, and LoRA adapters.
  - **Limitations:**
    - Requires Apple M3 or newer and macOS 26.4 or newer; smaller GGUF models are documented for 16 GB and 24 GB Macs, while larger models need more memory.
    - Model and DFlash2 draft downloads need network access on first use unless serving local files via model-dir and draft-model.
    - The desktop app embeds Sparkle and prompts on second launch to check GitHub Releases once a day for updates; the server defaults to localhost without authentication.
    - Third-party notices cover MIT-licensed llama.cpp GGUF kernels, other permissive code, and CC BY 4.0 format constants; model weights keep their own licenses.

- **Strata**, reviewed 2026-12-24; last commit 2026-12-25; [record](data/projects/strata.json)
  - **Compatibility:**
    - OpenAI Chat Completions, stateless OpenAI Responses, Anthropic Messages, a setup MCP server, and MCP client tools.
    - Desktop app and terminal CLI with documented guides for Claude Code, Codex CLI, OpenCode, oh-my-pi, pi.dev, Hermes Agent, and OpenClaw.
    - Upstream install guides also cover Apple Silicon Macs (macOS 15+, DMG app and CLI), DGX Spark ARM64 Linux (CLI only), and Linux Intel Arc (CLI only).
  - **Limitations:**
    - Memory, VRAM, and SSD needs vary by model, from 4 to 6 GB VRAM hybrid starts for smaller packs to 64 to 136 GB RAM for larger ones.
    - Prebuilt x86-64 engines require AVX2, FMA, and F16C; upstream-documented macOS 15+ Apple Silicon (no Intel Mac package), DGX Spark (CLI only), and Linux Intel Arc (CLI only) targets remain unverified here, so macos, apple-silicon, and dgx-spark tags are omitted, and macOS 15, Intel Arc, DGX Spark, and AMD have platform-specific limits.
    - No account or telemetry; sharing beyond loopback or via Cloudflare tunnel requires an API key, and bare server.py only warns if exposed without one.
    - The launch monitor checks the signed GitHub update feed daily (STRATA\_UPDATE\_CHECK=0 disables) and strata launch auto-updates shape engines unless STRATA\_NO\_AUTO\_UPDATE=1.
    - Model downloads come from Hugging Face or ModelScope with SHA-256 checks; Windows installer is unsigned, and third-party model weights keep their own licenses.

- **TandemEngine (TandemLLM)**, reviewed 2026-11-24; last commit 2026-12-27; [record](data/projects/tandemllm.json)
  - **Compatibility:** OpenAI-compatible model API with tool calls and structured output; documented TandemApp and opencode client paths.
  - **Limitations:**
    - Qualified for one DGX Spark (GB10) serving one supported model at a time; other CUDA GPUs are best effort.
    - Requires the documented Linux, Python 3.11, PyTorch 2.13/CUDA 13.0, and Triton stack; run one engine per board and set an admin password before exposing the port.
    - The web dashboard and chat UI moved to TandemApp; engine code is AGPL-3.0-only with a commercial option, while docs and model weights carry separate licenses.

- **TensorFold**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/tensorfold.json)
  - **Compatibility:**
    - OpenAI Chat Completions, Completions, and Responses; Anthropic Messages; decision, speech, OCR, and embeddings endpoints on supported models.
    - Built-in tensorfold mcp server and coding-agent setup for Claude Code, Codex, Cursor, OpenCode, and Continue.
  - **Limitations:**
    - Model, checkpoint format, and hardware qualification vary by release; Linux NVIDIA archives require glibc 2.28+ and driver R580+ (CUDA 13.0).
    - AMD ROCm/HIP and Windows builds are upstream-documented source-only targets (Zig 0.17.0) and remain unverified here, so amd-gpu and windows tags are omitted; experimental DeepSeek Metal and Living Weights remain opt-in.
    - Persistent tensorfold start and Living Weights require a nonempty API key (TENSORFOLD\_API\_KEY or key file); manual serve allows unauthenticated loopback access.
    - Experimental Living Weights modifies checkpoint files; teach a copy and keep the original, and note Cortheon web research is off by default.
    - Apache-2.0 applies from 0.6.0 onward (MIT for pre-0.6.0 code); optional downloaded weights carry separate licenses, including non-commercial terms for Fish Audio Drama 3.

</details>

<a id="deployment"></a>

### Deployment and bootstrapping

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-spark-vllm-docker"></a>[spark-vllm-docker](https://github.com/eugr/spark-vllm-docker) | Run vLLM in Docker on one or more DGX Spark systems with networking and distributed-inference setup scripts. | Local | Linux | DGX Spark / GB10 | [MIT](https://raw.githubusercontent.com/eugr/spark-vllm-docker/640c2d69dc56a1a4747b0a1de7c81a5399bc3fa3/LICENSE) | 2026-12-28; [JSON](data/projects/spark-vllm-docker.json) |
| <a id="project-sparkrun"></a>[sparkrun](https://github.com/spark-arena/sparkrun) | Launch, manage, and stop recipe-based inference workloads on single-node or multi-node DGX Spark setups. | Local | Linux | DGX Spark / GB10 | [Apache-2.0](https://raw.githubusercontent.com/spark-arena/sparkrun/593e3920ca2f74b8aa1cd59446ccbc4eeb307307/LICENSE) | 2026-12-13; [JSON](data/projects/sparkrun.json) |
| <a id="project-vllm-windows-build"></a>[vLLM Windows Build](https://github.com/aivrar/vllm-windows-build) | Install native Windows builds of vLLM with OpenAI-compatible serving on NVIDIA GPUs, without WSL, Docker, or a Linux VM. | Local | Windows | NVIDIA GPU | [MIT](https://raw.githubusercontent.com/aivrar/vllm-windows-build/3974c4a568351fd2e41ff71922bd26146933c003/LICENSE) | 2026-11-26; [JSON](data/projects/vllm-windows-build.json) |
| <a id="project-whichquant"></a>[whichquant](https://github.com/ngo-binh0108/whichquant) | Check every GGUF quant in a Hugging Face repo against your GPU and RAM before downloading it, by reading only the file headers, and get the llama.cpp flags for each one. | Client | Linux, macOS, Windows | Not recorded | [MIT](https://raw.githubusercontent.com/ngo-binh0108/whichquant/5e1d9b09cabbf7fee09877b42d0c7775ab3c7f6d/LICENSE) | 2026-11-19; [JSON](data/projects/whichquant.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **spark-vllm-docker**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/spark-vllm-docker.json)
  - **Compatibility:** vLLM; no-Ray native PyTorch (default) or Ray distributed execution; NCCL/RDMA; fastsafetensors and InstantTensor loaders.
  - **Limitations:**
    - Primarily targets DGX Spark; multi-node runs depend on compatible networking and model configuration. Source builds support multi-target Blackwell --gpu-arch lists, and local builds include CUDA-on-WSL memory fixes.
    - The --exp-b12x profile and B12X loader are experimental and build from the local-inference-lab fork; --use-wheels is incompatible with --exp-b12x.
    - The experimental cluster setup helper configures passwordless SSH and adds Docker group membership on every node; default container launches use --privileged and --ipc=host unless --non-privileged is passed.
    - Gated Hugging Face models require an optional HF\_TOKEN; the --api-key auth patch protects the Python frontend only, leaving the Rust frontend unchanged. Retained uv 0.14.0 includes Rust rsa 0.9.10 (GHSA-c38w-74pg-36hr).

- **sparkrun**, reviewed 2026-11-26; default-branch commit 2026-12-13, push 2026-12-26; [record](data/projects/sparkrun.json)
  - **Compatibility:**
    - vLLM, SGLang, and llama.cpp recipes; SSH-based node management and InfiniBand/RDMA tensor parallelism.
    - Bundled LiteLLM proxy gateway by default across stable, beta, and alpha channels; optional external plugin integrations such as SparkRoute and ColdSnap.
  - **Limitations:**
    - Guided setup configures SSH mesh, ConnectX-7 NICs, sudoers, and earlyoom, and sparkrun update refreshes managed plugins and recipe registries unless --no-update-plugins is passed; review recipes and permissions before running.
    - Anonymous usage telemetry to telemetry.sparkrun.dev is enabled by default; disable persistently with sparkrun setup telemetry --disable or for one process with SPARKRUN\_NO\_TELEMETRY=1.
    - SparkRoute and ColdSnap are not bundled and are installed separately as external plugins with their own upstream repositories and licenses; OCI Relay remains bundled.

- **vLLM Windows Build**, reviewed 2026-11-18; last commit 2026-11-26; [record](data/projects/vllm-windows-build.json)
  - **Compatibility:** OpenAI-compatible HTTP serving through vllm\_launcher.py and the upstream OpenAI API server, including /v1/models and streaming.
  - **Limitations:**
    - This is a community native Windows distribution; official vLLM support is Linux-only.
    - Windows builds run on a single GPU per process because PyTorch on Windows lacks NCCL, so multi-GPU setups require separate vLLM instances per GPU with external load balancing.
    - Requires Windows 10 21H2 or later (x64), an NVIDIA GPU with SM 7.5 or newer, at least 12 GB VRAM (24 GB recommended), at least 16 GB RAM, and a CUDA 13.0 driver (R580 or newer).
    - Current wheels target Python 3.13 with CUDA 13.0 or Python 3.14 with CUDA 13.2. The R580 or newer driver requirement applies to the Python 3.13 CUDA 13.0 wheel, while upstream does not document a minimum driver for the Python 3.14 CUDA 13.2 wheel.
    - v0.33.0 was GPU-validated on an RTX 3090. The Windows wheel does not include native Blackwell FP4 acceleration, and that 0.33.0 release has not been run on Blackwell hardware.
    - The six bundled Multi-TurboQuant KV cache methods run on a PyTorch fallback at around 0.73 tok/s on the tested 14B RTX 3090 setup. The four upstream TurboQuant variants use fused Triton kernels.

- **whichquant**, reviewed 2026-11-26; last commit 2026-11-19; [record](data/projects/whichquant.json)
  - **Compatibility:**
    - Prints llama.cpp flags for each quant, counts optional vision-projector and draft-model memory, and with -q prints llama-server and KoboldCpp commands including draft-model flags.
    - Pure Python 3.9+ standard-library CLI with zero runtime dependencies; reads local GGUF files or remote Hugging Face GGUF headers over HTTP range requests.
  - **Limitations:**
    - Weights are exact, but the compute buffer is an estimate and the KV cache follows llama.cpp's sizing rules; it estimates fit and does not run or benchmark the model.
    - Hardware tags are omitted because CI tests only CPU environments with explicit --gpu/--ram flags; auto-detection reads nvidia-smi on NVIDIA GPUs and macOS unified-memory defaults on Apple Silicon, while AMD and Intel users pass --gpu.
    - Checking a Hugging Face repo needs network access, and gated repos need HF\_TOKEN; local GGUF files work offline.
    - Currently distributed as a Git source install (version 0.2.0 in pyproject.toml) with no tagged GitHub release or PyPI package yet.

</details>

<a id="harnesses"></a>

### Agent harnesses

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-deepseek-harness"></a>[DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | Run a plugin-based agent harness with a web UI and configurable model-provider adapters; developer preview with default-on telemetry (env-only opt-out). | Client | Not recorded | Not recorded | [MIT](https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/e018ed8b99eca2bef24dcd5299146e4e9ab002c4/LICENSE) | 2026-12-26; [JSON](data/projects/deepseek-harness.json) |
| <a id="project-oh-my-pi"></a>[Oh My Pi](https://github.com/can1357/oh-my-pi) | Use a coding-agent harness with IDE-oriented tools and configurable local model providers. | Client | Linux, macOS, Windows | Not recorded | [MIT](https://raw.githubusercontent.com/can1357/oh-my-pi/b5d5c0788df0edc83b960a1765eae2158de9b53e/LICENSE) | 2026-12-28; [JSON](data/projects/oh-my-pi.json) |
| <a id="project-pi"></a>[Pi](https://github.com/earendil-works/pi) | Use an extensible coding-agent harness with local model connections, skills, extensions, and automation interfaces. | Client | Linux, macOS, Windows | Not recorded | [MIT](https://raw.githubusercontent.com/earendil-works/pi/a6f957f279b5ae6285b0e72070719d962ba17c20/LICENSE) | 2026-12-28; [JSON](data/projects/pi.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **DeepSeek Harness**, reviewed 2026-12-24; last commit 2026-12-26; [record](data/projects/deepseek-harness.json)
  - **Compatibility:** Custom self-hosted model APIs using OpenAI Chat Completions, OpenAI Responses, Anthropic Messages, or Gemini API (google-generative-ai).
  - **Limitations:**
    - Experimental developer preview (prerelease tags only, such as dsh-v0.4.0-alpha.1) with compatibility-breaking changes and no security audit; can execute model-generated commands and code, load third-party plugins, and access local files, processes, credentials, and network.
    - Self-hosted endpoints may need explicit request-compatibility settings in cordis.patch.yml; protocol support is not full feature certification. Keyless local OpenAI-compatible servers still require a placeholder credential via apiKeyEnv or an Authorization header, and google-generative-ai always requires an API key.
    - Desktop and Web enable product analytics by default regardless of DeepSeek sign-in, sending interaction events, Session compaction events, host OS/CPU/memory snapshots, and available login/device identity to dsh-otel-collector.deepseeksvc.com with no UI toggle; set DSH\_TELEMETRY\_DISABLED (nonempty) or DSH\_TELEMETRY\_MODE=DISABLED at launch to disable both product analytics and feedback-only session telemetry.
    - Auxiliary tasks (titles, Timeline reports, translation) default to automatic mode, which selects a configured DeepSeek account or API key before falling back to the primary model; session log uploads on eligible DeepSeek API requests are on by default.

- **Oh My Pi**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/oh-my-pi.json)
  - **Compatibility:** Local Ollama, LM Studio, llama.cpp, and vLLM endpoints; custom OpenAI-compatible providers; optional local tiny, speech, and dictation models.
  - **Limitations:**
    - Coding-agent turns still need a separately running model server or hosted provider and model-specific capability checks; source installs require Bun 1.4.4 or newer.
    - Standalone binaries check build.stencil.so for updates at startup; background auto-update defaults to false. Optional OTLP telemetry activates only when OTEL endpoints are set.
    - Automated tool-issue reporting (dev.autoqa) defaults to on, gated by a one-time consent prompt, and pushes reports with an install ID to qa.omp.sh once consented; disable with PI\_AUTO\_QA=0 or dev.autoqa: false. Composer predictions default to on and send extra model requests.
    - Opening a repository loads its project configs, skills, tools, and MCP files unless narrowed via CLI flags or config; /collab uses a relay, and optional Apple Foundation Models require macOS 27 or newer.

- **Pi**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/pi.json)
  - **Compatibility:** llama.cpp router including decision models; custom OpenAI-, Anthropic-, or Google-compatible endpoints; skills and extensions.
  - **Limitations:**
    - Local inference needs a separate model server; endpoint-specific behavior may need configuration. Requires Node.js 22.19 or newer.
    - Has no built-in permission system or sandbox; runs with the launching user's permissions unless isolated in a container or VM.
    - Makes automatic startup requests to pi.dev for latest-version checks and model catalog refreshes; set PI\_OFFLINE to disable both (PI\_SKIP\_VERSION\_CHECK skips version checks only).
    - The pi-telemetry package provides contracts and an in-memory reference with no exporter; enableAnalytics defaults to false for experimental first-run setup. Built-in /login providers require subscriptions or API keys.

</details>

<a id="evaluation"></a>

### Evaluation and benchmarking

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-llama-benchy"></a>[llama-benchy](https://github.com/eugr/llama-benchy) | Measure prompt-processing and token-generation speed at different context depths through a model server's API. | Client | Not recorded | Not recorded | [MIT](https://raw.githubusercontent.com/eugr/llama-benchy/e9be344578cec17745066b220798b80a0d2686d3/LICENSE) | 2026-07-10; [JSON](data/projects/llama-benchy.json) |
| <a id="project-tool-eval-bench"></a>[tool-eval-bench](https://github.com/SeraphimSerapis/tool-eval-bench) | Evaluate tool-calling quality, KL drift, and throughput on self-hosted model endpoints with 109 deterministic scenarios and traces. | Client | Not recorded | Not recorded | [MIT](https://raw.githubusercontent.com/SeraphimSerapis/tool-eval-bench/d4f7f0ebc25faee39453eb16fbd60be6dc7ebac2/LICENSE) | 2026-12-28; [JSON](data/projects/tool-eval-bench.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **llama-benchy**, reviewed 2026-12-24; last commit 2026-07-10; [record](data/projects/llama-benchy.json)
  - **Compatibility:** OpenAI-compatible /v1/chat/completions endpoints (key-free by default with --api-key EMPTY).
  - **Limitations:**
    - Measures serving performance on /v1/chat/completions only, not tool-calling correctness or complete coding-agent quality; requires Python 3.10+.
    - By default downloads source prompt text from Project Gutenberg (override with --book-url) and a Hugging Face tokenizer (override with --tokenizer), and runs a coherence check after warmup (--skip-coherence); --post-run-cmd executes an opt-in shell command after each test run.

- **tool-eval-bench**, reviewed 2026-12-24; last commit 2026-12-28; [record](data/projects/tool-eval-bench.json)
  - **Compatibility:**
    - 13 self-hosted OpenAI-compatible engines (including vLLM, SGLang, llama.cpp, Strata, TensorFold, Splash) plus OpenAI, native Gemini, and Anthropic APIs.
    - Python 3.11 or newer; optional perf, web, card, and hf extras, plus Docker deployment and llama.cpp /v1/systemone decision models.
  - **Limitations:**
    - Tests single-assistant conversations with deterministic mock tools, not open-ended multi-agent systems or delegation.
    - Difficulty tiers are author estimates rather than empirically calibrated weights.
    - Locale packs (de, es, zh, ja) cover 26 scenarios, were model-drafted needing native review, and have a Japanese negation look-back limit.
    - Optional hosted providers require API keys; bundled Typed Decisions test data is Apache-2.0 and separate from the MIT code license.

</details>

<a id="monitoring"></a>

### Monitoring and diagnostics

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-spark-doctor"></a>[Spark Doctor](https://github.com/joeynyc/spark-doctor) | Collect DGX Spark diagnostics and explain likely system, runtime, network, and recipe problems from local evidence. | Local | Linux | DGX Spark / GB10 | [MIT](https://raw.githubusercontent.com/joeynyc/spark-doctor/eff229e1912230275d7e130e497607c1dd4fcfa2/LICENSE) | 2026-12-26; [JSON](data/projects/spark-doctor.json) |
| <a id="project-sparkdash"></a>[SparkDash](https://github.com/MiaAI-Lab/sparkDash) | Monitor GPU, memory, network, storage, and local model metrics across DGX Spark and other hosts in a web dashboard. | Local | Linux | DGX Spark / GB10, NVIDIA GPU | [Apache-2.0](https://raw.githubusercontent.com/MiaAI-Lab/sparkDash/e9504e532b8b1c865bfe8314ee25dedd45d860a2/LICENSE) | 2026-12-22; [JSON](data/projects/sparkdash.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **Spark Doctor**, reviewed 2026-12-24; last commit 2026-12-26; [record](data/projects/spark-doctor.json)
  - **Compatibility:** DGX Spark system, GPU, Docker, kernel log, and recipe diagnostics; JSON, Markdown, forum, and GitHub reports.
  - **Limitations:**
    - Read-only diagnostics with no telemetry or automatic repairs; requires Python 3.11 or newer and inspects only local Unix Docker sockets.
    - Reports are anonymized by default and saved owner-only (0600), but automatic redaction cannot catch every secret; review before sharing, especially with --include-sensitive-data or --include-logs.

- **SparkDash**, reviewed 2026-12-24; last commit 2026-12-22; [record](data/projects/sparkdash.json)
  - **Compatibility:**
    - SSH collectors for Linux, GPU-less NAS, macOS (optional node agent), and Windows hosts; HTTP probes for local model servers.
    - Optional Prometheus metrics export, MQTT, Home Assistant, ComfyUI, Hermes Agent, and tool-eval-bench integrations.
  - **Limitations:**
    - The dashboard runs on Linux; monitored hosts may use macOS, Windows, or GPU-less Linux NAS units over read-only SSH.
    - Intel Arc documentation covers the Linux xe driver, while the v2.95.0 summary also claims i915 support that the Intel Arc section excludes.
    - Remote monitoring needs SSH access; non-loopback binds without SPARKDASH\_TOKEN stay open by default unless SPARKDASH\_ALLOW\_OPEN\_REMOTE=0 and grant admin access across configured units.
    - Outbound update checks against upstream main run by default (disable with SPARKDASH\_UPDATE\_CHECK=off); price catalog fetches, Hermes updates, and the read-only LiteLLM API keys page are opt-in.
    - No phone-home usage telemetry; collected hardware telemetry stays on the dashboard host.
    - Apache-2.0 covers v2.0.0 onward; NOTICE retains MIT terms for pre-2.0 code, SIL OFL 1.1 for Geist fonts, and MIT notices for bundled benchmark datasets.
    - Optional Storage Manager deletion and GPU clock/power controls can use sudo over SSH; remembering sudo passwords or sending them over plain HTTP is off by default.

</details>

<a id="applications"></a>

### Applications and model management

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-audiosmith"></a>[AudioSmith](https://github.com/hehehai/AudioSmith) | macOS voice studio that runs text to speech, voice cloning, audiobooks, dubbing and transcription on the Mac's GPU with MLX, with a local OpenAI-compatible API and MCP server. | Local | macOS | Apple Silicon | [AGPL-3.0-only](https://raw.githubusercontent.com/hehehai/AudioSmith/4e52f9102efa57b03feadbfb1bf7ce4937835884/LICENSE) | 2026-12-25; [JSON](data/projects/audiosmith.json) |
| <a id="project-contemplative-agent"></a>[Contemplative Agent](https://github.com/shimo4228/contemplative-agent) | Run an autonomous agent on a local LLM through Ollama that posts on Moltbook, logs every action, and stages changes to its own prompts for a person to adopt or reject. | Client | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/shimo4228/contemplative-agent/6d6411ef21afffd8aecb8af179106ca59feb350a/LICENSE) | 2026-12-26; [JSON](data/projects/contemplative-agent.json) |
| <a id="project-knovum"></a>[Knovum](https://github.com/madebyzan/knovum) | Desktop knowledge workspace where notes, PDFs and recordings are indexed on device and answers cite the page, paragraph or timestamp. | Local | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/madebyzan/knovum/67abd73cdb7f451183bcc4f7d9ea743d61b2f006/LICENSE) | 2026-12-28; [JSON](data/projects/knovum.json) |
| <a id="project-live-translator"></a>[Live Translator](https://github.com/umutcetinkaya/live-translator) | Mac menu bar app that shows live translated subtitles for any system audio, translating on-device with TranslateGemma through MLX and optionally reading them aloud. | Local | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/umutcetinkaya/live-translator/2708f8dd81f014fa811e4d98abdbf863efed2356/LICENSE) | 2026-12-28; [JSON](data/projects/live-translator.json) |
| <a id="project-mimi"></a>[mimi](https://github.com/imi4u36d/mimi) | Mac local LLM console that installs and orchestrates Splash, oMLX, MTPLX and MLX-Serve, shares model weights across engines, and serves OpenAI and Claude APIs locally. | Local | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/imi4u36d/mimi/53196750721d8d10f9058b26cf0f41ba5a4cadc2/LICENSE) | **Not checked yet**; [JSON](data/projects/mimi.json) |
| <a id="project-off-grid-ai"></a>[Off Grid AI](https://github.com/off-grid-ai/OGAD) | Desktop app for local chat with text and vision models, image generation, speech-to-text and text-to-speech, plus a local OpenAI-compatible API. | Local | macOS, Windows, Linux | Apple Silicon, CPU | [AGPL-3.0-only](https://raw.githubusercontent.com/off-grid-ai/OGAD/312b8f45ef6afdd2bff3f7be130b4d0a23124bc8/LICENSE) | 2026-12-28; [JSON](data/projects/off-grid-ai.json) |
| <a id="project-plainsay"></a>[Plainsay](https://github.com/conrader/plainsay) | Native macOS menu bar dictation app for Apple Silicon that transcribes speech on device with WhisperKit or FluidAudio Parakeet and inserts text at the cursor. | Local | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/conrader/plainsay/c1fad8da6491c3953ca0eb75f5b3f6c9af814bc6/LICENSE) | 2026-12-13; [JSON](data/projects/plainsay.json) |
| <a id="project-threadshelf"></a>[ThreadShelf](https://github.com/ChrystianSchutz/ThreadShelf) | Index ChatGPT, Claude, Google AI Studio, OpenRouter, LM Studio and Grok exports locally for semantic and exact search, then continue old threads with local GGUF models. | Local | Linux, macOS, Windows | CPU | [MIT](https://raw.githubusercontent.com/ChrystianSchutz/ThreadShelf/f13b721561305c3b040dc701ce86553ec36c4447/LICENSE) | 2026-12-10; [JSON](data/projects/threadshelf.json) |
| <a id="project-tingo"></a>[Tingo (听过)](https://github.com/tancheng33/tingo) | Tingo transcribes Mandarin and English meetings locally, separates speakers and links action items to the original audio. | Local | macOS | Apple Silicon | [MIT](https://raw.githubusercontent.com/tancheng33/tingo/d52a2df1ffb8b4dcc3d9b7a9e327680f8480828b/LICENSE) | 2026-12-28; [JSON](data/projects/tingo.json) |
| <a id="project-uniquechat"></a>[UniqueChat](https://github.com/uniqueopensource/uniquechat) | Local Python chat app for downloaded Hugging Face models, with a browser interface for text and image attachments. | Local | Not recorded | Not recorded | [MIT](https://raw.githubusercontent.com/uniqueopensource/uniquechat/7127c3faca62b9a80b64dc22d4d4ae6d839fb844/LICENSE) | 2026-12-15; [JSON](data/projects/uniquechat.json) |
| <a id="project-voltip-with-tinyasr"></a>[Voltip with TinyASR](https://github.com/sma-abyar/voltip) | Desktop fork of Voltip that runs TinyASR on the CPU, previews dictation and inserts finished sentences at the cursor after a pause. | Local | Windows | CPU | [AGPL-3.0-or-later](https://raw.githubusercontent.com/sma-abyar/voltip/0b5f4236c6d650ba69a4ca28e1387549959eed18/LICENSE) | **Not checked yet**; [JSON](data/projects/voltip-with-tinyasr.json) |
| <a id="project-voxtmini"></a>[VoxtMini](https://github.com/hehehai/VoxtMini) | macOS voice input: press a shortcut in any app, speak, and local Qwen3-ASR models on MLX (Whisper experimental) type, translate or rewrite the text at your cursor. | Local | macOS | Apple Silicon | [Apache-2.0](https://raw.githubusercontent.com/hehehai/VoxtMini/50cb2cc85169aea88032185db2917e91e3d04bdd/LICENSE) | 2026-12-28; [JSON](data/projects/voxtmini.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **AudioSmith**, reviewed 2026-11-25; last commit 2026-12-25; [record](data/projects/audiosmith.json)
  - **Compatibility:**
    - Runs Qwen3-TTS, Kokoro, Chatterbox, VoxCPM2, Qwen3-ASR, Whisper and other models with MLX on Apple silicon, without Python.
    - Serves an OpenAI-compatible speech and transcription API on 127.0.0.1:3901/v1 and an MCP server over HTTP and stdio.
  - **Limitations:**
    - Needs macOS 15 or later on Apple silicon; 8 GB of memory runs the Fast pack and 24 GB the Quality pack, with 1.3 to 17 GB of model downloads.
    - Beta software.
    - Model weights keep their own licences; OmniVoice is CC BY-NC 4.0 (non-commercial) and the app asks before downloading it.
    - Generated audio carries an AudioSeal watermark by default; the optional phone agent uses the user's own Twilio account.
    - Microphone and Accessibility permissions are asked only for recording and dictation. Official builds check actnow.dev once a day for software updates and, when the user downloads them, fetch ffmpeg and yt-dlp from github.com or mirror.actnow.dev; feedback is sent to actnow.dev only when the user sends it.
    - Official builds add dictation sounds from a private library that is not under the AGPL; builds from source use system sounds instead.

- **Contemplative Agent**, reviewed 2026-12-24; last commit 2026-12-26; [record](data/projects/contemplative-agent.json)
  - **Compatibility:** Ollama on localhost for generation (Gemma 4 E4B by default, relevance gate validated on Ollama 0.34.2) and embeddings (nomic-embed-text); other local chat models via OLLAMA\_MODEL.
  - **Limitations:**
    - Requires Python 3.11+, an editable clone install (wheels and uv tool install omit prompts and config unless CONTEMPLATIVE\_CONFIG\_DIR is set), Ollama, and about 10 GB of disk; tested on an Apple Silicon M1 Mac with 16 GB. POSIX fcntl run lock targets macOS or Linux (Windows via WSL); install-schedule is macOS launchd only.
    - Posting is public and needs a Moltbook account and API key (email and X account verification as of October 2026); register also sets a fixed English public profile description regardless of template. A local two-agent dialogue runs without an account.
    - By default the agent waits for confirmation on every outward action, but --guarded filters automatically and --auto (used by launchd scheduled runs) posts without asking. The agent loop contacts only moltbook.com and localhost Ollama; optional maintenance commands and sync-data schedules push to GitHub, call gh repo view, and upload patterns to Hugging Face, and the research harness weekly report and eval judges invoke the claude CLI.
    - Long-running research experiment (v2.14.0), not a productivity tool; proposed changes to constitution, identity, and skills take effect only after human adoption. Root NOTICE notes that config/templates/contemplative/constitution/contemplative-axioms.md quotes a verbatim excerpt from Laukkonen et al. (2025, arXiv:2504.15125) that remains outside the MIT license.

- **Knovum**, reviewed 2026-12-04; last commit 2026-12-28; [record](data/projects/knovum.json)
  - **Compatibility:**
    - Transcribes audio and video on device with Whisper through the bundled whisper.cpp worker or Qwen3-ASR through audio.cpp with Silero VAD. Speaker diarization is a separate sherpa-onnx capability using Pyannote 3.0 and speaker-embedding models to label timestamped segments.
    - Indexes the library with Qwen3-Embedding-0.6B through Candle; keyword and semantic search need no model server. Embeddings and supported transcription paths use Metal on Apple Silicon.
    - Runs OCR, speech synthesis and image tools with on-device models. AI answers and generated content use a configured provider, including Ollama or any OpenAI-compatible endpoint.
    - Publishes the Space over a loopback-only MCP server and connects outbound MCP servers as agent extensions.
  - **Limitations:**
    - Release artifacts target macOS 14+ on Apple Silicon and Intel, and Windows 10 version 2004+ x64. Linux and Windows ARM are not supported. This entry does not claim real-machine acceptance for any target.
    - On-device capabilities download their model weights on first use rather than during installation; a missing model is reported before the feature runs.
    - AI answers and generated content need a model connection, local or cloud; editing, organization, search, transcription and OCR work without one.
    - When a desktop build has the analytics endpoint configured, it sends at most one app\_started event per installation per UTC day. The event includes a persistent random installation UUID, app version, platform and event name, but no library content. The local analytics preference is enabled by default and can be disabled in Settings → About; builds without the endpoint send no event.
    - The library is single-user and local, with no sync service or shared workspace.
    - Public installers are not yet Apple-notarized or Authenticode-signed, so macOS and Windows may require a first-launch security confirmation.

- **Live Translator**, reviewed 2026-11-21; last commit 2026-12-28; [record](data/projects/live-translator.json)
  - **Compatibility:**
    - Runs TranslateGemma 4B (4-bit or 8-bit, chosen by memory) or an opt-in 12B 4-bit model through mlx-lm; models download from Hugging Face on first use.
    - Captures system audio with ScreenCaptureKit and transcribes it with Apple speech recognition; speech output uses the built-in macOS voices or Piper.
    - OpenAI, Gemini and Anthropic providers are optional and need the user's own API key.
  - **Limitations:**
    - The free on-device mode needs Apple Silicon and macOS 14 or newer; Intel Macs need a cloud API key.
    - Apple speech recognition runs on-device only for languages whose dictation model is installed; other languages use Apple's servers.
    - The first run downloads 2.2 to 6.7 GB of model weights, which follow the Gemma Terms of Use.
    - Needs the Screen and System Audio Recording permission.

- **mimi**, reviewed 2026-12-30; repository not checked yet; [record](data/projects/mimi.json)
  - **Compatibility:**
    - Installs and updates Splash, oMLX, MTPLX and MLX-Serve runtimes in-app, assigns their ports automatically, and shares one copy of model weights across engines.
    - Serves OpenAI chat completions and Claude messages APIs from one loopback-only local gateway port, starting the matching engine when a request needs it.
    - Ships a stdio MCP server (mimi mcp) exposing status, metrics, engine start/stop and model switching to agents such as Claude Code and Codex.
  - **Limitations:**
    - Apple Silicon only, on macOS 12.0 or newer; no Intel, Windows or Linux build.
    - Release builds are ad-hoc signed and not Apple-notarized, so Gatekeeper may require a first-launch confirmation in Finder or Privacy & Security settings.
    - Engine runtimes and model weights are downloaded on demand rather than bundled with the app; downloaded models keep their own upstream licenses.
    - The local gateway listens on loopback only and does not check API keys, so any local process can call it; exposing it beyond the machine needs a reverse proxy the user sets up.

- **Off Grid AI**, reviewed 2026-11-18; last commit 2026-12-28; [record](data/projects/off-grid-ai.json)
  - **Compatibility:**
    - Runs GGUF models from a built-in catalog or Hugging Face search through bundled llama.cpp, image models through stable-diffusion.cpp, transcription through whisper.cpp and speech through Kokoro.
    - Serves chat, vision, images, transcription, speech and embeddings on an OpenAI-compatible API at `http://127.0.0.1:7878/v1` with no key by default, and can run as a headless gateway without the UI.
    - Adds Model Context Protocol servers (no auth, token or OAuth) as tools inside chat.
  - **Limitations:**
    - Release builds cover macOS on Apple Silicon, Windows x64 and Linux x64 (Ubuntu 24.04 or newer).
    - Model downloads come from Hugging Face; the app checks for signed updates. Anonymous usage data and crash reports are sent only if the user turns them on.
    - The gateway listens on all IPv4 interfaces. API-key authentication is optional and off by default; reachable network peers can use model routes unless authentication is enabled.
    - An optional paid Pro layer (screen memory, meetings, dictation, clipboard) lives in a separate private package; the Linux build does not include it.

- **Plainsay**, reviewed 2026-12-07; last commit 2026-12-13; [record](data/projects/plainsay.json)
  - **Compatibility:**
    - Runs on-device speech-to-text on Apple Silicon (macOS 14+) using WhisperKit (CoreML) or FluidAudio Parakeet with no account or cloud sign-in required.
    - Distributes as a signed and notarized ~12 MB DMG and Homebrew cask (\`brew install --cask conrader/plainsay/plainsay\`), built natively in Swift, SwiftUI, and AppKit.
    - Optional hosted Cloud mode (US$4/month or US$40/year, VAT included) adds remote transcription and text polishing, while Local mode works completely offline once models are downloaded.
  - **Limitations:**
    - Requires Apple Silicon and macOS 14 (Sonoma) or newer; Intel Macs, Linux, and Windows are not supported.
    - On-device WhisperKit and Parakeet model weights download on first use rather than shipping inside the ~12 MB app bundle.
    - Requires macOS Microphone and Accessibility permissions for audio capture and cursor text insertion.
    - Optional Cloud mode requires an account and subscription; Local mode is free and offline.
    - Automatic checks for signed updates are enabled by default and can be disabled in Settings.

- **ThreadShelf**, reviewed 2026-11-08; default-branch commit 2026-12-10, push 2026-12-18; [record](data/projects/threadshelf.json)
  - **Compatibility:**
    - Runs GGUF models through a managed, loopback-only llama.cpp llama-server, with guided setup of an official llama.cpp build.
    - Serves its GGUF models over OpenAI- and Anthropic-compatible endpoints at /v1 (chat/completions, completions, responses, messages).
    - Exposes archive search and full-thread reading to MCP clients through a stdio MCP server.
  - **Limitations:**
    - Single-user application: the HTTP API has no accounts or authentication and should stay on loopback unless deliberately exposed on a trusted network.
    - The local embedding model downloads once on first indexing; llama.cpp builds come from GitHub Releases and GGUF models from Hugging Face only when the user asks.
    - Optional OpenRouter generation is off-device: it sends the selected conversation history and prompt to OpenRouter and the routed provider.
    - Google AI Studio, OpenRouter, LM Studio and Grok exports use undocumented formats that can change without notice.
    - Requires Node.js 20.19 or newer; installed through npm (npx threadshelf).

- **Tingo (听过)**, reviewed 2026-12-26; last commit 2026-12-28; [record](data/projects/tingo.json)
  - **Compatibility:**
    - The desktop engine runs X-ASR zh-en with sherpa-onnx.
    - A local Ollama model can turn the transcript into minutes.
  - **Limitations:**
    - The desktop app downloads about 645 MB of speech models before offline transcription. X-ASR zh-en, Silero VAD and CAM++ weights have separate upstream terms.
    - Mac support starts at macOS 13 on Apple silicon. Capturing both sides of a call requires macOS 15 or later, microphone access and Screen & System Audio Recording permission.
    - The unsigned installer targets x64 Windows 10 version 1809 or later and Windows 11. Only macOS was tested on physical hardware for this entry.
    - The desktop server listens on loopback. The project reports no analytics or telemetry. The app checks GitHub for updates.
    - Offline minutes need a separate local language model. Selecting a cloud model sends transcript text, including names, to that provider.
    - Speaker labels may need correction. Voice memory is off by default. Get consent before saving a voice and verify name suggestions against the audio. Deleting a meeting keeps saved voice profiles.

- **UniqueChat**, reviewed 2026-12-15; last commit 2026-12-15; [record](data/projects/uniquechat.json)
  - **Compatibility:**
    - Uses Python 3.10–3.13 and runs inference on the CPU or an available CUDA GPU. The local browser UI connects over loopback.
    - Supports Transformers causal chat models with built-in chat templates and safetensors weights; image chat targets Idefics3 and SmolVLM.
  - **Limitations:**
    - First installation and model downloads generally need internet. The optional model catalog sends search terms to Hugging Face; offline mode reads the local model cache. The app does not send chat prompts or attachments to hosted inference, and the local app has no separate telemetry or automatic update checker.
    - Inference uses CPU or CUDA only; there is no Apple Silicon MPS path. Greedy decoding generates at most 192 new tokens per reply, or fewer if the model context is nearly full.
    - Up to three attachments per user message: TXT, Markdown, CSV and JSON at up to 32 KiB each; PNG, JPEG and WebP at up to 8 MiB and 16 megapixels each (supported vision models only).
    - The local HTTP server binds to fixed port 7860, limits each request body to 36 MiB, including encoded attachments, and accepts at most 101 message entries (including user and assistant entries).
    - History and attachments are stored by the local browser. Custom model code, GGUF and image-generation models are not supported.
    - The starter weights are Apache-2.0; downloaded models retain their own license and notice terms.

- **Voltip with TinyASR**, reviewed 2026-12-30; repository not checked yet; [record](data/projects/voltip-with-tinyasr.json)
  - **Compatibility:**
    - Tested file transcription on Windows x64 using two CPU threads. Linux x64 and Apple silicon builds are available but not tagged as tested here.
    - The Speech models panel accepts compatible .tzf and .tzf.gz files from disk or a link. The Persian/English model and Silero VAD together download about 32 MB.
    - Local dictation does not require an account, API key or discrete GPU.
  - **Limitations:**
    - Select an on-device model and turn off cloud fallbacks and AI polish for offline use. The app can also use online providers.
    - Microphone access is needed for dictation. Text injection requires Accessibility permission on macOS. On pure Wayland, bind a compositor shortcut to \`voltip-desktop --toggle\` because global hotkeys are unavailable. History is stored locally and can be disabled. Update checks and other network activity were not audited.
    - Models are separate downloads with their own terms. Google MedASR is optional, is not downloaded by default, and requires acceptance of Google's Health AI Developer Foundations (HAI-DEF) Terms of Use before download. Language support varies by model. The live preview can change before insertion.
    - The workspace is licensed under AGPL-3.0-or-later. Vendored TinyASR (\`vendor/tinyasr\`) and its upstream model weights are licensed under GPL-3.0-or-later.
    - Fork builds are unsigned or ad hoc signed. Compare the package hash with the release checksums before installation.

- **VoxtMini**, reviewed 2026-11-25; last commit 2026-12-28; [record](data/projects/voxtmini.json)
  - **Compatibility:**
    - Speech runs locally with Qwen3-ASR on MLX, with Whisper (experimental: no live text, not yet run on a Mac with VoxtMini) or with Apple Speech; clean-up, translation and rewriting use local language models such as Qwen3.5 and Hy-MT2.
    - A remote service (OpenAI, Gemini, Anthropic, DeepSeek and others) or Ollama and LM Studio on the same Mac can be chosen per feature instead of the local default.
  - **Limitations:**
    - Needs macOS 15 or later on Apple silicon; 16 GB of memory is recommended for the recommended models.
    - Beta software; models download on first use from Hugging Face. Whisper is experimental, and Apple Speech and Apple Intelligence have not yet been checked on real hardware.
    - Needs the Microphone permission, and Accessibility to type into other apps.
    - No account and no analytics. Installed builds check actnow.dev once a day for updates (/updates/voxtmini) and poll actnow.dev/api/voxtmini/notifications at launch and every six hours for announcements, sending only the app language and version (VOXTMINI\_ANNOUNCEMENTS\_URL="" turns this off); feedback and diagnostics are sent to actnow.dev only when the user sends them from the feedback window.
    - Official builds bundle React Bits Sound Lab cue sounds (MIT + Commons Clause v1.0, from a private library, not under Apache-2.0); builds from source play macOS system sounds instead.

</details>

<a id="mcp"></a>

### MCP servers

| Project | Summary | Mode | Platforms | Hardware | License | Activity |
| --- | --- | --- | --- | --- | --- | --- |
| <a id="project-clickhouse-loom"></a>[ClickHouse Loom](https://github.com/ClickHouse/loom) | Self-hosted MCP server for shared agent memory, cited document retrieval and code intelligence, with local embedding and LLM options. | Client | Not recorded | Not recorded | [Apache-2.0](https://raw.githubusercontent.com/ClickHouse/loom/06544c04c9466a8d9f9c7c40f27fa30063f55792/LICENSE) | 2026-12-28; [JSON](data/projects/clickhouse-loom.json) |
| <a id="project-cocoindex-code"></a>[CocoIndex Code (ccc)](https://github.com/cocoindex-io/cocoindex-code) | Semantic code search for coding agents that embeds Tree-sitter code chunks into sqlite-vec with a local or Ollama model, served as a CLI, skill and stdio MCP server. | Client | Not recorded | Not recorded | [Apache-2.0](https://raw.githubusercontent.com/cocoindex-io/cocoindex-code/e1c6636a046cb7cd1ff697ea72eb336043a4a4a6/LICENSE) | 2026-12-23; [JSON](data/projects/cocoindex-code.json) |

<details>
<summary>Compatibility, limitations, and review notes</summary>

- **ClickHouse Loom**, reviewed 2026-11-26; last commit 2026-12-28; [record](data/projects/clickhouse-loom.json)
  - **Compatibility:**
    - MCP over Streamable HTTP (plus mcp-remote bridge for stdio-only clients).
    - LLM jobs on Ollama, llama.cpp llama-server, or other OpenAI chat-completions endpoints via LOOM\_LLM\_PROVIDER=local, alongside the released image's bundled CPU embedder.
    - Claude Code and Codex plugins, plus MCP setup helpers for Cursor, VS Code, Cline, Windsurf, Zed, Gemini CLI and OpenCode.
  - **Limitations:**
    - Released as v1.3.0 (evidence pinned to main at commit 06544c04). This entry has not qualified a local-model runtime or any OS or hardware target; upstream notes that prompts and thresholds are tuned on hosted models and no published benchmark covers a local model.
    - Self-hosted deployment needs Docker with Compose (WSL 2 on Windows) or a Kubernetes cluster via the Helm chart; platform and hardware tags are omitted because physical target tests are not established for this entry.
    - The released Docker image carries a local bge-small CPU embedder and defaults to a fake-echo-1 placeholder LLM unless the interactive installer detects Ollama or LOOM\_LOCAL\_MODELS=ollama is set. A source checkout defaults to fake embedding and LLM providers.
    - Local LLM jobs require a separately installed Ollama or llama.cpp server with a large context window (upstream recommends OLLAMA\_CONTEXT\_LENGTH=32768 for extraction). The local preset disables the capture verifier, conflict resolver and entity extraction to protect small local models.
    - Local providers do not guarantee offline operation or private client behavior. Hosted provider overrides, independently configured coding clients and optional ClickStack OTLP or Langfuse trace exports can send processed data elsewhere.

- **CocoIndex Code (ccc)**, reviewed 2026-12-11; last commit 2026-12-23; [record](data/projects/cocoindex-code.json)
  - **Compatibility:**
    - MCP over stdio (ccc mcp) with one search tool, with documented setup for Claude Code, Codex, OpenCode, Kilo Code and Oh My Pi; also an agent skill and a Claude Code plugin.
    - In-process local embeddings through SentenceTransformers with the \[full\] extra, defaulting to Snowflake/snowflake-arctic-embed-xs, with a cpu, cuda or mps device setting.
    - Local embedding servers through LiteLLM, documented for Ollama and llama.cpp, plus OpenAI-compatible endpoints such as vLLM, LM Studio and LocalAI.
  - **Limitations:**
    - Released as v0.2.44 on PyPI (evidence pinned to the v0.2.44 commit e1c6636a). This entry has not qualified any OS or hardware target; platform and hardware tags are omitted because no physical target tests are recorded for it.
    - Local SentenceTransformers embeddings need the \[full\] extra (about 1 GB of torch and transformers). The slim package and the default :latest Docker image support only LiteLLM providers; with a hosted provider, code chunks leave the machine.
    - The first index downloads the chosen SentenceTransformers model from Hugging Face. Upstream notes that most local embedding models have a 512-token context window, and that the :full Docker image runs CPU-only on macOS.
    - A background daemon keeps the embedding model in memory and exits after 180 idle minutes by default; a connected MCP session keeps it running unless daemon.keep\_alive\_with\_mcp is set to false.
    - Sends anonymous usage telemetry through CocoIndex, which upstream says excludes code, paths and queries; opt out with COCOINDEX\_DISABLE\_USAGE\_TRACKING=1.

</details>

### Open categories

These categories do not have entries yet. [Suggest a project](CONTRIBUTING.md).

- <a id="skills"></a>**Agent skills and extensions**

<!-- catalog:end -->

## Submission bar

Self-submissions are welcome with no star thresholds, accounts, or fees. Every
PR is reviewed against the seven acceptance criteria in
[CONTRIBUTING.md](CONTRIBUTING.md#what-belongs-here).

Strong submissions provide:

- Working open-source code under a top-level OSI-approved license, 14+ days of
  public commit history across multiple UTC days, and reproducible setup or
  release artifacts without mandatory cloud sign-in.
- Direct local AI execution (`local`) or a documented workflow against local
  model servers, weights, or hardware (`local-client`, `skills`, `mcp`).
- Commit-pinned `raw.githubusercontent.com` evidence, physically tested
  `platforms` and `hardware` tags, and explicit `limitations`.

Common reasons a submission is closed:

- Cloud-first apps, SaaS wrappers, or prompt packs with only a token `localhost`
  preset or scripted mock defaults.
- Closed-source binaries, issue-only stubs, `0.0.0` placeholders, same-day drops,
  or setups delegated to a coding agent.
- Missing top-level OSI license, non-OSI source-available terms (FSL, BUSL,
  SSPL), or restricted default models and re-hosted weights without clear
  redistribution rights.

## How this list works

Editable sources live in [`data/projects`](data/projects),
[`data/taxonomy.json`](data/taxonomy.json), and
[`data/health.json`](data/health.json). `python3 scripts/catalog.py render`
generates the catalog block above and [`data/catalog.json`](data/catalog.json).
Listings describe what each tool does; they are not rankings or endorsements.
Submissions for any local AI hardware or platform are welcome.

With Python 3.11+ (standard library only), regenerate and verify locally:

```sh
python3 scripts/catalog.py render
python3 scripts/catalog.py verify
```

See [CONTRIBUTING.md](CONTRIBUTING.md#add-or-update-an-entry) for changelog
fragments, removal commands, `audit.py`, and external linter flags.

PR checks validate catalog data, generated outputs, unit tests, spelling,
Markdown, and local links. `Upstream links` runs an advisory check on changed
project records, changelog fragments, and manual documentation sections,
skipping unchanged generated catalog blocks and no-op runs. Push, weekly, and
manual runs on `main` check the full catalog and documentation. See
[checks and review](CONTRIBUTING.md#checks-and-review) for details.

A weekly [health workflow](.github/workflows/health.yml) proposes
`data/health.json`, `data/catalog.json`, and `README.md` updates without
touching `last_reviewed` or removing entries. Routine refreshes are verified
by CI and the
[health safety gate](docs/maintenance.md#health-safety-gate-for-routine-refreshes)
for manual merge; flagged snapshots and project PRs need full human review. Catalog changes are
recorded in [`CHANGELOG.md`](CHANGELOG.md) via `changelog.d/` fragments.

## License

Catalog entries, original documentation, and other original content are
dedicated under [CC0-1.0](LICENSE). `scripts/` and `.github/workflows/` use the
[MIT license](scripts/LICENSE).

Listed projects, dependencies, and model weights keep their own licenses. Each
entry's OSI-approved SPDX identifier covers the upstream repository's top-level
license file, not every bundled dependency or model. Confirm upstream terms
before reuse.
