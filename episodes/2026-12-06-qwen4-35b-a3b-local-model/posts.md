# Augaster AI Digest — 6 Dec 2026: Alibaba releases Qwen4-35B-A3B, a free Apache 2.0 open-weights model that runs on a 24 GB laptop

## Instagram / YouTube Shorts caption

Alibaba just released an open-weights AI model you can use commercially.
✅ Apache 2.0 license: commercial use, modification and redistribution allowed
✅ Takes text, image and video, outputs text, with a 1M-token context window
⚠️ Alibaba's cloud API costs $0.06 per million input tokens and $0.36 per million output tokens, so check what self-hosting would need
Our take: pilot it on one task and compare it with your current tool before switching.
Full breakdown + sources: augaster.com (link in bio)
#AugasterAIDigest #AI #SmallBusiness #OpenSource #Qwen #Alibaba #GenerativeAI

---

## LinkedIn post

Alibaba's Qwen team just released Qwen4-35B-A3B on Hugging Face, and it's worth a look if you run a small business.

The key points:
- It's licensed under Apache 2.0, which permits commercial use, modification and redistribution.
- It's the first open-weight model in the Qwen4 family. The closed Qwen4-Max flagship launched in mid-November.
- It takes text, image and video inputs, produces text output, and has a 1M-token context window.
- Alibaba's cloud API is priced at $0.06 per million input tokens and $0.36 per million output tokens.
- Day-0 tooling support includes Ollama, llama.cpp, vLLM, SGLang and MLX.

What it means for a small business

The license means you can fine-tune the model, distill it and deploy it in your own products without a separate agreement. That is a real option if you want more control than a closed API gives you.

The catch: a model with about 35B main parameters still needs proper hardware planning, and it trails a larger Qwen model on some tests, such as coding. Test it on your own work before you commit.

My take: pick one repeatable task, run this model next to the tool you use today, and compare quality and cost before switching anything.

Sources: Hugging Face, VentureBeat, TechEBlog

#AI #SmallBusiness #OpenSource

---

## Website article (augaster.com/digest)

### Alibaba's Qwen4-35B-A3B: an Apache 2.0 open-weights model small businesses can use commercially

**What happened.** Alibaba's Qwen team has released Qwen4-35B-A3B on Hugging Face. It is the first open-weight model in the Qwen4 family. The closed Qwen4-Max flagship launched in mid-November. The new model is licensed under Apache 2.0, which permits commercial use, modification and redistribution, including fine-tuning, distilling and deploying in proprietary products.

**How it works.** Qwen4-35B-A3B is a Mixture-of-Experts model with about 35B main parameters. VentureBeat and TechEBlog print about 3 billion active parameters per token. It has 256 experts, with eight routed experts plus one shared expert active for each token. Total parameters, including the n-gram embedding table, come to about 56-57B. That table is about 20-20.5B and sits at layer two. The model takes text, image and video inputs and produces text output. Its context window is 1M tokens, exactly 1,048,576 tokens natively. A reasoning effort setting offers the levels xhigh, high, low and off. On the Artificial Analysis Intelligence Index it scores 25 at maximum reasoning effort, the highest among open-weight models under 150B total parameters. It beats the dense Qwen3.8-27B on 10 of 12 published benchmarks. Against the larger Qwen3.8-Flash-Next it wins some tests and trails on others, such as coding and GPQA.

**Availability and price.** The weights are on Hugging Face and ModelScope. Day-0 tooling support includes Ollama, llama.cpp, vLLM, SGLang and MLX. AMD announced day-zero support for Ryzen AI Max PCs and Radeon GPUs. Alibaba's cloud API costs $0.06 per million input tokens and $0.36 per million output tokens.

**What it means for small businesses.** The Apache 2.0 license gives you room to build. You can fine-tune the model on your own material and put it inside your own products without a separate agreement. Broad tooling support means you do not have to wait for the ecosystem to catch up. The catch is that a model of this size needs hardware planning if you host it yourself, and the benchmark results are mixed against a larger sibling, especially on coding. The API price is the simpler route if you would rather not host anything.

**Our take.** Treat this as a strong option to test, not a reason to rip out what already works. Pick one repeatable task, run Qwen4-35B-A3B next to your current tool, and compare quality, speed and cost before you switch.

**Sources**
- Hugging Face blog (Welcome Qwen 4), December 4, 2026: https://huggingface.co/blog/qwen4
- VentureBeat (Carl Franzen), 11:44 am, PT, December 4, 2026: https://venturebeat.com/technology/qwen4-35b-a3b-stuns-a-small-fast-cheap-apache-2-0-open-weights-model-that-can-run-locally-on-standard-laptops
- TechEBlog (Jackson Chung), December 4, 2026: https://www.techeblog.com/alibaba-qwen4-35b-a3b-open-weight-model-release-demo/
