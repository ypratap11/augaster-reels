---
title: "Mistral's Clipstral makes photo and video libraries searchable with an open-weight model"
date: "2026-11-30"
slug: "mistral-clipstral-open-embed"
description: "On November 30, 2026, Mistral released Mistral Multimodal Embed, also called Clipstral. It is an open-weight model that embeds images, videos and multilingua..."
tags: ["AI", "Mistral", "OpenSource", "SmallBusiness", "VisualSearch", "MachineLearning"]
series: "Augaster AI Digest"
video: "https://www.instagram.com/reel/DgZLPAAxh9x/"
---
**What happened.** On November 30, 2026, Mistral released Mistral Multimodal Embed, also called Clipstral. It is an open-weight model that embeds images, videos and multilingual text into one shared embedding space. Mistral describes it as a 1.2B-parameter model. The exact count is 1.24B, made up of a 409M vision transformer, a 50M spatio-temporal encoder for video and a 783M text encoder.

**How it works.** Because images, video and text share one space, a media collection becomes searchable. A query can be a sentence, a photo or a video clip, and search, classification and deduplication reduce to a nearest-neighbour lookup. Listed uses include text-to-image and text-to-video search, visual search with a photo of an object, zero-shot classification with categories written as text, and dataset curation such as finding near-duplicates and mismatched captions.

The model reads images and video clips at native resolution and aspect ratio, and its performance stays consistent from 224 to 1036 pixels. Video clips use 16 frames. Text can be any length with no fixed limit, using a multilingual tokenizer with 131k entries. Mistral says most existing encoders cap text at 32 to 77 tokens and support only English, and many don't handle video. Embeddings are 1024-dimensional, and the model is an image-video-text dual encoder.

Mistral compared Clipstral with 14 open-weight encoders on 37 benchmarks covering image retrieval, image classification, video retrieval and video classification. Its headline figures are 80.2 mean R@1 for image retrieval, 71.2 R@1 for long-text retrieval and 59.7 R@1 on the multilingual XM3600 benchmark across 36 languages. R@1 is recall@1, meaning how often the first result is correct. Mistral says these are the best among models up to 4B parameters. These are Mistral's own claims. Among larger models, only Qwen3-VL-Embedding and PE-Core-G score higher, and only in specific categories.

**Availability and price.** The weights and inference code are available on Hugging Face under the Apache 2.0 licence, and a technical report is published. Neither source states a price, and no hosted-API pricing is given. Clipstral runs on a single NVIDIA H100 or H200 GPU, so it can be deployed on-premise or in a company's VPC. Mistral says it is already fine-tuning the model through Mistral Forge for domain-specific retrieval and classification, and customers who want to adapt it are asked to contact Mistral.

**What it means for small businesses.** If you have a large library of product photos, marketing videos or customer images, a model like this could let your team find assets by describing them instead of digging through folders. It could also help clean up duplicate or mislabelled media. Multilingual support may matter if your customers or content span several languages. The catch is that it is a model, not a ready-made app. You need GPU hardware and someone technical to set it up, and the performance figures come from Mistral itself.

**Our take.** Treat this as a promising building block rather than a product you can switch on. If media search is a real pain point for your business, ask a developer to try it on a sample of your own photos and clips and see how well it finds what you need. Check whether the results hold up on your content before you invest in hardware or a bigger project.

**Sources**
- Mistral blog (Introducing Mistral Multimodal Embed), November 30, 2026: https://mistral.ai/news/mistral-multimodal-embed/
- TestingCatalog, 30 Nov 2026: https://www.testingcatalog.com/mistral-releases-clipstral-open-multimodal-embedding-model/
