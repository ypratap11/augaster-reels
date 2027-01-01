---
title: "MiniCPM-o 5.5: a free-to-download voice and video AI that OpenBMB says runs on an iPad"
date: "2027-01-01"
slug: "minicpm-o-5-5-open"
description: "OpenBMB has released MiniCPM-o 5.5, which it describes as the world's first native full-duplex omni-modal agent model. That is the vendor's own claim. It is ..."
tags: ["AI", "OpenSource", "SmallBusiness", "MiniCPM", "LocalAI", "VoiceAI"]
series: "Augaster AI Digest"
video: "https://www.instagram.com/reel/DhqzEhKp9yC/"
---
**What happened.** OpenBMB has released MiniCPM-o 5.5, which it describes as the world's first native full-duplex omni-modal agent model. That is the vendor's own claim. It is built on a 35B-A3B mixture-of-experts architecture, meaning 35B total parameters with 3B activated. Other sources round the total differently: MLQ cites about 35.9 billion, and AI Weekly says 36B. The code and model weights are released under the Apache License 2.0.

**How it works.** The model listens, watches and speaks while it thinks and calls tools. Its OmniAgent-Flow uses time-division multiplexing so live video, audio, speech output, reasoning and tool calls share one timeline. OpenBMB says Lookahead Expert Scheduling 2.0 (LES 2.0) extends lookahead expert scheduling from decoding to prefill, cutting on-device memory by 82% (42.4 to 7.58 GiB) and P95 frame-level decision latency from 2.28 s to 0.88 s. It also says this enables real-time local full-duplex interaction on an M4 iPad. Those are vendor-reported figures, and no independent test is cited. Developers can use DuFlex to define what the agent watches, when it speaks or acts silently, which tools it calls, and whether results come back as speech or UI. CPM-o Desktop pairs live interaction with background tasks and can drive external coding agents such as Codex and Claude Code.

OpenBMB reports scores of 76.6 on Omni-StreamingEval, 86.4 on FDB v1.5 and 60.0 on FDB v3. It compares these with Doubao-Seed-Realtime-1.0 (61.5), GPT-Live-1 (80.1) and Gemini 4 Live (59.0), and calls the model state of the art among omni-modal models under 100B parameters. These are OpenBMB's own tests, and MLQ says they have not been independently reproduced. The later MLQ and AI Weekly articles restate the Hugging Face model card, so they are not independent confirmation of those claims.

**Availability and price.** Official weights are available in BF16, GGUF, AWQ and GPTQ formats. Identical checkpoints are hosted on Hugging Face and ModelScope. Deployment is supported through Transformers, vLLM and vLLM-Omni, SGLang-Omni and llama.cpp-omni, and the docs also list llama.cpp. Local GGUF inference runs on Apple Silicon Macs via llama.cpp-omni. Day-0 hardware support covers Huawei Ascend, Intel, MetaX and Houmo AI. An optional vision-only DSpark draft model is available for speculative decoding, but it supports text and vision only and does not support duplex mode. A live demo and an official platform API are also available. The sources state no price. The weights are free to download under Apache 2.0, but pricing for the hosted platform API is not given.

**What it means for small businesses.** A voice and video assistant that can run on hardware you control is appealing if privacy or ongoing cloud costs worry you. The Apache 2.0 licence is a clear point in its favour. The catch is that the headline claims, including the benchmark scores, the memory and latency savings and the iPad result, come from OpenBMB itself. Setting it up also needs technical skill, since it is distributed as model weights and developer tooling rather than a finished product.

**Our take.** Treat MiniCPM-o 5.5 as one to pilot, not to bet on. Ask a developer to test it on one small, low-risk task, check the results against your own needs, and only then consider wider use.

**Sources**
- OpenBMB Docs: MiniCPM-o 5.5 overview: https://openbmb.cn/docs/en/models/minicpm-o/minicpm-o-5.5
- MLQ.ai, Dec 29, 2026: https://mlq.ai/news/openbmb-open-sources-minicpm-o-55-a-full-duplex-model-that-runs-on-ipad/
- AI Weekly, December 30, 2026: https://aiweekly.co/alerts/openbmb-ships-minicpm-o-55-35b-omni-agent-on-an-m4-ipad
- OpenBMB MiniCPM-o 5.5 model card (Hugging Face): https://huggingface.co/openbmb/MiniCPM-o-5_5
