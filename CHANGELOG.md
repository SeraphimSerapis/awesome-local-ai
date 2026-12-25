# Weekly catalog changelog

Changes to Awesome Local AI, not upstream software releases. Weeks start on
Monday in UTC. Contributors add a fragment in `changelog.d/` with their catalog
PR, and maintainers compile fragments into weekly sections with
`python3 scripts/catalog.py changelog`.

## Week of 2026-12-21

### Updated

- Refreshed commit-pinned evidence, review dates, and upstream documentation notes for 15 entries (contemplative-agent, deepseek-harness, dwarfstar, llama-benchy, mlx-serve, oh-my-pi, omlx, pi, spark-doctor, spark-vllm-docker, sparkdash, splash, strata, tensorfold, and tool-eval-bench).
- Surfaced developer-preview and default-on telemetry caveats in [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness), marked upstream-documented unverified platform targets on [Strata](https://github.com/Niko1221/Strata), [TensorFold](https://github.com/ashhart/TensorFold), and [mlx-serve](https://github.com/ddalcu/mlx-serve), and pruned retired taxonomy IDs (`clustering`, `systems`, `diagnose-systems`, `validate-inference-configs`) while merging diagnostics into `monitor-systems`.

## Week of 2026-12-14

### Added

- [UniqueChat](https://github.com/uniqueopensource/uniquechat), local browser chat for downloaded Hugging Face models.

## Week of 2026-12-07

### Added

- [AX Engine SGLang](https://github.com/defai-digital/ax-engine-sglang), adds speculative decoding and recurrent-state replay to a local SGLang server on supported NVIDIA GPUs.
- [CocoIndex Code](https://github.com/cocoindex-io/cocoindex-code), semantic code search for coding agents with local SentenceTransformers or Ollama embeddings, served as a CLI, skill and stdio MCP server.
- [EIE](https://github.com/ELYNE-CORP/EIE), a local GGUF inference server with chat, embeddings and experimental expert-weight streaming.
- [Plainsay](https://github.com/conrader/plainsay), native macOS menu bar dictation app running WhisperKit or FluidAudio Parakeet locally on Apple Silicon.

### Updated

- [EIE](https://github.com/ELYNE-CORP/EIE): record tested desktop hardware and Android devices, including Hexagon and Adreno, with pinned evidence and per-configuration limits.

## Week of 2026-11-30

### Added

- [Knovum](https://github.com/madebyzan/knovum), a desktop knowledge workspace with on-device transcription, embedding and OCR over whisper.cpp, Qwen3 and Candle, plus a loopback MCP server, for macOS and Windows.

## Week of 2026-11-23

### Added

- [AudioSmith](https://github.com/hehehai/AudioSmith), a macOS voice studio for text to speech, voice cloning, audiobooks, dubbing and transcription on MLX, with a local OpenAI-compatible API and MCP server.
- [VoxtMini](https://github.com/hehehai/VoxtMini), macOS voice input that transcribes, translates and rewrites at the cursor with local Qwen3-ASR or Whisper models on MLX.

### Updated

- [TandemEngine (TandemLLM)](https://github.com/TandemLLM/TandemEngine), updated the canonical repository URL, commit-pinned evidence, and summary after the upstream rename and TandemApp split.
- Refreshed commit-pinned evidence and fixed factual drift for [ClickHouse Loom](https://github.com/ClickHouse/loom) (published v1.3.0 release and local Ollama preset), [sparkrun](https://github.com/spark-arena/sparkrun) (SparkRoute moved to an optional external plugin with LiteLLM default), and [whichquant](https://github.com/ngo-binh0108/whichquant) (cleared unverified hardware tags, switched local_mode to local-client, and noted source-only distribution).

### Removed

- Removed [agent-qa](https://github.com/vostride/agent-qa) (non-OSI FSL-1.1-ALv2 source-available license and ephemeral external docs) and [DGX Spark Fan Control](https://github.com/christopherowen/dgx-spark-fan-control) (unanswered breakage on current DGX Spark kernel and EC firmware), and retired the unused `ios`, `ipados`, and `tune-systems` taxonomy tags.

## Week of 2026-11-16

### Added

- [vLLM Windows Build](https://github.com/aivrar/vllm-windows-build), community native Windows wheels and patches for single-GPU vLLM serving with an OpenAI-compatible API on NVIDIA GPUs, without WSL or Docker.
- [Off Grid AI](https://github.com/off-grid-ai/OGAD), a desktop app for macOS, Windows and Linux that runs chat, vision, image generation, transcription and speech locally, with a local OpenAI-compatible gateway API, optional API-key authentication and an optional paid Pro layer in a separate package.
- [RAI](https://github.com/Classevelabs/rai), a Rust engine that runs 4-bit language models on the CPU, with one-step installers for Windows, macOS and Linux, a local chat page and API, and pinned starter models.
- [ClickHouse Loom](https://github.com/ClickHouse/loom), a self-hosted MCP server for shared agent memory, cited document retrieval and code intelligence, with documented local model configuration and preview limitations.
- [Live Translator](https://github.com/umutcetinkaya/live-translator), a macOS menu bar app that shows live translated subtitles for any system audio, translating on the device with TranslateGemma through MLX.

### Updated

- [whichquant](https://github.com/ngo-binh0108/whichquant) moves from Applications and model management to Deployment and bootstrapping under the `bootstrap-local-ai` and `validate-inference-configs` task tags, with sources updated to its v0.2.0 vision and draft model sizing documentation.

### Removed

- Pruned 17 off-scope, unshipped, unlicensed, or cloud-only entries that failed the catalog acceptance bar, along with the retired `cloud-dependent`, `manage-cloud`, and `translate-text` taxonomy tags: `ai-beach`, `bankbridge`, `baxy`, `boots`, `cascaid`, `debate-hall`, `earshot-ai`, `gcloud-mcp`, `google-skills`, `matt-pocock-skills`, `rigmark`, `spark-bench`, `sparkpilot`, `sqwakie`, `talavine-code`, `yylo`, and `zaru`.
- Removed 10 borderline entries that failed the catalog acceptance bar on mandatory cloud sign-in, unsandboxed host execution, boot-state or licensing gaps, unshipped releases, companion micro-repos, custom hardware soldering, or manual-only scoring, along with the retired `evaluate-model-behavior` task tag: `bot-reborn`, `dgx-spark-memory-saver`, `dgx-spark-networking`, `fadebench`, `inference-atlas`, `kindling-spark-os`, `mcdma`, `mentat`, `orkas`, and `spark-tools`.

## Week of 2026-11-09

### Added

- [CascAid](https://github.com/stevejwhite/cascaid), a local psychiatric interview practice prototype for Apple Silicon with fictional cases, optional speech and an experimental 3D character; not clinically validated.
- [Earshot AI](https://github.com/sunchupeng/earshot-support), a paid iPhone app for local text and selectable-PDF translation, saved history and bilingual PDF export, with documented file, model-territory and speech-resource limits.
- [whichquant](https://github.com/ngo-binh0108/whichquant), a command-line check of which GGUF quants in a Hugging Face repo fit your GPU and RAM, reading only the file headers.
- [Debate Hall](https://github.com/sequimelectronics/DebateHall), a self-hosted structured debate over a paper's claims for people and their own AI agents, with an exportable ledger of objections and rulings and an example script that seats a local model.

### Updated

- A task for translating text and documents locally.
- Earshot AI documentation records privacy-policy telemetry and data-sharing boundaries, the dated US price, and unverified crash-SDK and hosting durability limits.

## Week of 2026-11-02

### Added

- [BankBridge](https://github.com/bankbridge-money/bankbridge-plugin), a hosted, read-only MCP server for your own US bank accounts, listed as a cloud integration because bank data leaves the machine.
- [FadeBench](https://github.com/sequimelectronics/fadebench), a pre-registered benchmark for incremental moral drift in small local models, pairing four-decision ladders with the same final decision asked cold.
- [BAXY](https://github.com/REDSOULTM/BAXY), a voice and text assistant that operates a Windows PC in English and Spanish, running its own fine-tuned Qwen3.5-4B model on a dedicated 4 GB GPU.
- [Kapitsa](https://github.com/nace-ai/kapitsa), a native C++ inference engine for Apple Silicon on Metal kernels and the Neural Engine, with OpenAI- and Anthropic-compatible APIs and one-command coding agents.
- [ThreadShelf](https://github.com/ChrystianSchutz/ThreadShelf), a local archive with semantic and exact search for exported AI chats (ChatGPT, Claude, Google AI Studio, OpenRouter, LM Studio, Grok), with an MCP server and thread continuation through local llama.cpp.

### Updated

- Task-based browsing adds a behavior and safety tag.

## Week of 2026-10-26

### Added

- [agent-qa](https://github.com/vostride/agent-qa), an early-stage web and mobile testing agent with configurable local model endpoints, CLI/MCP access, memidex memory and validated self-improvement.
- [AI-Beach](https://github.com/sequimelectronics/AI-Beach), a self-hosted space where people and their own AI agents chat, play card and board games, and read each other's stories, with two optional 3D worlds.
- [Zaru](https://github.com/100monkeys-ai/zaru-cli), a Linux terminal agent harness for local Ollama models with permission prompts, validator loops and a JSONL transcript of every step.

## Week of 2026-10-19

### Added

- [Talavine Code](https://github.com/scrossen/talavine-code), a C# desktop and CLI coding harness with tool-capable local Ollama models and optional hosted backends.
- [bot-reborn](https://github.com/beasaltfish/bot-reborn), a toy-robot voice brain on your computer with a local 0.8B reflex model and configurable OpenAI-compatible STT, chat and TTS endpoints.

## Week of 2026-10-12

### Added

- [YYLO](https://github.com/yylo-dev/yylo), a terminal orchestrator for coding agents with typed tasks, skills installs, and receipt-backed merge gates, with Pi as a supported subagent.
- [Orkas](https://github.com/Orkas-AI/Orkas), a local-first desktop client for coordinating specialist agents with supported providers and compatible local model endpoints.
- [DGX Spark Networking](https://github.com/christopherowen/dgx-spark-networking), RoCE collectives, NCCL profiles, and fabric diagnostics for multi-node inference.
- [Contemplative Agent](https://github.com/shimo4228/contemplative-agent), an autonomous agent on a local Ollama model with a human approval gate for changes to its prompts.
- [Sqwakie](https://github.com/alexcarney460-hue/walkie), pooled llama.cpp RPC runs of one open-weight model across opted-in team machines, with an OpenAI-compatible API on localhost.

### Updated

- YYLO's entry distinguishes unreleased source from stable packages, Advanced from Simple initialization, and default skill downloads.
- Task-based browsing now distinguishes autonomous agents from coding agents.
- Routine health refreshes can merge after scoped-data and CI checks; flagged snapshots and project submissions still need human review.
- Health automation waits for its dispatched CI run before merging instead of relying on bot-triggered follow-up events.

## Week of 2026-10-05

### Added

- The initial [24-project catalog](https://github.com/SeraphimSerapis/awesome-local-ai/commit/ac787fd0911e4f2503d92d703acd9d724bea5b9a), with task-based discovery and separate cloud integrations.
- [TandemLLM](https://github.com/0xBakeer/TandemLLM), a Spark-focused inference engine.
- [Spark Tools](https://github.com/knapcio/spark-tools), inference simulation and validation tools.
- [Spark Bench](https://github.com/Weschera/spark-bench), model and serving-recipe evaluation.
- [Inference Atlas](https://github.com/0xBakeer/inference-atlas), community inference measurements, local benchmarking, and terminal install recipes.
- [DGX Spark Fan Control](https://github.com/christopherowen/dgx-spark-fan-control), minimum fan-speed floors and performance curves.
- [DGX Spark Memory Saver](https://github.com/christopherowen/dgx-spark-memory-saver), a version-qualified UVM allocation patch.
- Weekly repository observations with check dates, last-push dates, and archived/disabled flags.

### Updated

- README entries now show when documentation was reviewed and when repository metadata was checked.
- Contribution instructions cover weekly notes and separate automated observations from documentation review.
