<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/board-dark.svg">
  <img src="assets/board-light.svg" width="840" alt="Zhiyuan (Allen) Song: LLM post-training researcher and AI engineer. M.S. at Penn, AI Engineer Intern at Millennium. Shipping ThunderTalk, Wemute, ASMO and Keel. First-author papers under review at ICLR 2027 and at KDD-UC 2024. Live board of releases, contributions and stack.">
</picture>

#### `$ ls ~/shipping`

Local-first and agent-first. What you say, your files, your days and your money stay on your own Mac, and every app comes with a CLI and an MCP server so your agents can use it too.

- **[ThunderTalk](https://github.com/realAllenSong/ThunderTalk)**: anything to do with sound, on your Mac. Dictation and transcription on a speech-recognition model I fine-tuned, speaker labels, text-to-speech with voice cloning, music and sound effects.
- **[Wemute](https://github.com/realAllenSong/wemute)**: converts nearly any file on your Mac, with OCR, background removal and vocal separation built in, and a CLI that turns any file into text for AI.
- **[ASMO · 逐日](https://github.com/realAllenSong/ASMO)**: a planner written like a document. Notes, an Obsidian vault and Apple Calendar sync, plus a tab for everything your coding agents leave you.
- **[Keel · 龙骨](https://keel.entropinia.com/?lang=en)**: a double-entry ledger for your money, with no bank login. Statements from US banks and brokers, Alipay and WeChat Pay. Free to download; the source is not public.

#### `$ ls ~/tools`

- **[mcp-siesta](https://github.com/realAllenSong/mcp-siesta)**: every new Claude Code or Codex window starts its own copy of every MCP server. mcp-siesta keeps one sleeping copy of each for all of them; on my Mac, 7.7 GB became 0.10 GB.
- **[Spill](https://github.com/realAllenSong/Spill)**: every menu bar item on a notched MacBook, one click away. A panel grows out of the notch with the icons it hides.
- **Neovis** (in development): a voice butler for the Mac. I talk, it hands the real work to Claude Code and Codex, and it asks before it acts.

#### `$ ls ~/models`

- **[ThunderTalk ASR 0.6B](https://huggingface.co/Oulasong/ThunderTalk-ASR-0.6B)**: my own speech-recognition model, ThunderTalk's default. Fine-tuned from Qwen3-ASR-0.6B for Chinese, English and mixed dictation: token errors 8.7% → 7.7%, developer names like Claude Code written right 86% of the time, about 3× faster than the base model on MLX. Free for personal use and inside ThunderTalk.
- **[HunyuanVideo-Foley on MLX](https://github.com/realAllenSong/hunyuanvideo-foley-mlx)**: Tencent's model that adds sound to silent video, ported to Apple Silicon, 2.6× faster than PyTorch. [Merged into mlx-audio](https://github.com/Neywa-Labs/mlx-audio/pull/1261) as video-to-audio.
- **[IndexTTS-2.5 on MLX](https://github.com/realAllenSong/indextts-mlx)**: voice cloning on Apple Silicon with one 2.4 GB download and no PyTorch at run time. Listed in [awesome-mlx](https://github.com/antranapp/awesome-mlx).
- **[VoxCPM 1.5B on ONNX](https://github.com/realAllenSong/VoxCPM_1.5_ONNX)**: text-to-speech with voice cloning on a CPU.
- **[MossFormer2 speech enhancement, ONNX](https://huggingface.co/Oulasong/MossFormer2_SE_48K-ONNX)**: 48 kHz noise removal without PyTorch, behind Wemute's Denoise voice.
- **[Fun-ASR Nano, ONNX](https://huggingface.co/Oulasong/Funasr_Nano_MLT_ONNX)** and **[MOSS Audio Tokenizer, float16](https://huggingface.co/Oulasong/MOSS-Audio-Tokenizer-fp16)** (3.3 GB instead of 7.1 GB).

#### `$ ls ~/research`

- *Learning When to Think While Listening in Large Audio-Language Models*, under review at ICLR 2027 · [arXiv](https://arxiv.org/abs/2605.27190) · [code](https://github.com/realAllenSong/Learning-When-to-Think-While-Listening)
- *SL4HOI: Supervised Learning for Predicting Health Opportunity Index across States*, KDD-UC 2024 · [paper](https://kdd2024.kdd.org/wp-content/uploads/2024/08/14-KDD-UC-Song.pdf) · [code](https://github.com/LiranLizqj6pe/SL4HOI-Supervised-Learning-for-Predicting-Health-Opportunity-Index-across-States)

#### `$ tail ~/blog`

- [What 25 weeks of shipping an AI tool at work taught me](https://www.zhiyuansong.com/blog/shipping-an-ai-tool-at-work)
- [Routing 260 agent skills with 1.2k tokens: what I measured](https://www.zhiyuansong.com/blog/routing-agent-skills)
- [What I'm building, and the thread through it](https://www.zhiyuansong.com/blog/what-i-am-building)

#### `$ cat ~/.links`

[zhiyuansong.com](https://www.zhiyuansong.com)

<sub>The board above is redrawn every day from live GitHub data by <a href="build.py"><code>build.py</code></a>.</sub>
