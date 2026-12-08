---
title: "Cohere's Transcribe 2 and Nano: free speech-to-text models for dictation and meeting notes"
date: "2026-12-07"
slug: "cohere-transcribe-2-nano"
description: "Cohere has released Transcribe 2 and Transcribe 2 Nano, free open-source speech-to-text models for dictation and meeting notes. They update the first Cohere ..."
tags: ["AI", "SmallBusiness", "SpeechToText", "OpenSource", "Productivity", "MeetingNotes"]
series: "Augaster AI Digest"
video: "https://www.instagram.com/reel/DgrFKNNsbyR/"
---
**What happened.** Cohere has released Transcribe 2 and Transcribe 2 Nano, free open-source speech-to-text models for dictation and meeting notes. They update the first Cohere Transcribe model, which came out in March 2026 (cohere-transcribe-03-2026). An Arabic version followed in July 2026.

**How it works.** The models support 14 languages and add word-level timestamps and automatic language detection. They offer two modes. Verbatim mode keeps everything that was said. Clean mode drops fillers such as 'uh' and repeated words, which suits dictation. Nano is a 450-million-parameter model designed to run on consumer or everyday devices, so it suits on-device use. Cohere says Transcribe 2 was trained to handle background noise, far-field speech and echo, and the model card says it leads the Far-field ASR Leaderboard.

On accuracy, Cohere reports that Transcribe 2 scored a 4.39% word error rate on the Open ASR Leaderboard's seven public English sets. That is an average over seven test datasets, not a general accuracy figure. Transcribe 2 has a lower word error rate than the previous version, and Cohere says it is the highest-ranked open model on the Hugging Face Open ASR leaderboard. The sources disagree on how it compares with closed models. TechCrunch says Cohere claimed it beats closed models such as ElevenLabs Scribe v3, while the model card says it ranks third overall behind two commercial APIs.

**Availability and price.** The models are released under the Apache 2.0 license as downloadable open-weight models.

**What it means for small businesses.** Free, downloadable models could lower the cost of transcribing meetings, calls and dictated notes. A model that runs on everyday devices may also appeal if you would rather keep recordings on your own hardware. The catch is that the benchmark figures come from Cohere's reporting and are measured on English test sets. Setup may also need technical help, and the sources disagree on how it ranks against paid tools.

**Our take.** Treat the benchmarks as a starting point. Test the models on your own recordings, with your accents, background noise and industry terms, before you replace any tool you rely on.

**Sources**
- TechCrunch (Ivan Mehta), 2026-12-07: https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/
- The Neuron daily digest, 2026-12-07 (page titled Tuesday, December 8): https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-8-2026/
- Cohere Labs Hugging Face model card (Transcribe 2 Nano): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
