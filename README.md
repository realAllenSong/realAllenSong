I work on LLM post-training, and I build products, most of them open source: Mac apps that you and your coding agents can both use. Your voice, files, days and money stay on your own Mac.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/year-dark.svg">
  <img src="assets/year-light.svg" width="100%" alt="The last twelve months of my GitHub activity, drawn as a sound wave. Days with a release are red.">
</picture>

<sub>My last twelve months on GitHub, drawn as a sound wave. On the <!-- days -->68<!-- /days --> red days, something shipped. Most recent: <!-- recent --><a href="https://github.com/realAllenSong/ThunderTalk/releases/tag/v1.32.4">ThunderTalk 1.32.4</a> (Dec 30), <a href="https://github.com/realAllenSong/keel-releases/releases/tag/v1.0.8">Keel 1.0.8</a> (Dec 28), <a href="https://github.com/realAllenSong/wemute/releases/tag/v0.9.9">Wemute 0.9.9</a> (Dec 27)<!-- /recent -->.</sub>

### Apps

<a href="https://thundertalk.entropinia.com/?lang=en"><img src="assets/thundertalk.png" height="46" align="left" alt=""></a> **[ThunderTalk](https://github.com/realAllenSong/ThunderTalk)**<br>Talk, and it types, on a speech model I fine-tuned.

<a href="https://asmo.entropinia.com/?lang=en"><img src="assets/asmo.png" height="46" align="left" alt=""></a> **[ASMO 逐日](https://github.com/realAllenSong/ASMO)**<br>A planner and a notebook in one, synced with Apple Calendar.

<a href="https://wemute.entropinia.com/"><img src="assets/wemute.png" height="46" align="left" alt=""></a> **[Wemute](https://github.com/realAllenSong/wemute)**<br>Converts almost any file, or turns it into text for AI.

<a href="https://keel.entropinia.com/?lang=en"><img src="assets/keel.png" height="46" align="left" alt=""></a> **[Keel 龙骨](https://keel.entropinia.com/?lang=en)**<br>One ledger for money in the US and China. Free, closed source.

Each one comes with a CLI and an MCP server. I also made [mcp-siesta](https://github.com/realAllenSong/mcp-siesta), which took the MCP servers on my Mac from 7.7 GB of memory to 0.1 GB, and [Spill](https://github.com/realAllenSong/Spill), which brings back the menu bar icons a MacBook notch hides.

### Models

- [ThunderTalk ASR 0.6B](https://huggingface.co/Oulasong/ThunderTalk-ASR-0.6B), fine-tuned from Qwen3-ASR: 6.5% errors when Chinese and English mix in one sentence, down from 7.6%.
- [ThunderTalk Own Voice](https://huggingface.co/Oulasong/ThunderTalk-Own-Voice), trained from scratch: 4.7 MB, and it picks your voice out when other people are talking.
- Ports to Apple silicon: [HunyuanVideo-Foley](https://github.com/realAllenSong/hunyuanvideo-foley-mlx) (merged into [mlx-audio](https://github.com/Neywa-Labs/mlx-audio/pull/1261)), [WeMM-Embedding](https://github.com/realAllenSong/wemm-embedding-mlx) and [IndexTTS-2.5](https://github.com/realAllenSong/indextts-mlx).

### Papers

- [Learning When to Think While Listening in Large Audio-Language Models](https://arxiv.org/abs/2605.27190), arXiv 2026 ([code](https://github.com/realAllenSong/Learning-When-to-Think-While-Listening))
- [SL4HOI: Supervised Learning for Predicting Health Opportunity Index across States](https://kdd2024.kdd.org/wp-content/uploads/2024/08/14-KDD-UC-Song.pdf), KDD-UC 2024

[Website](https://www.zhiyuansong.com), [Google Scholar](https://scholar.google.com/citations?user=7y17yFgAAAAJ), [Hugging Face](https://huggingface.co/Oulasong), [LinkedIn](https://www.linkedin.com/in/zhiyuan-song-profile/), [X](https://x.com/realoulasong)
