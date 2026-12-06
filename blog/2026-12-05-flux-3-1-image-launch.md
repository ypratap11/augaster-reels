---
title: "FLUX 3.1 Image: 3-second AI image generation and editing from $0.015 per image"
date: "2026-12-05"
slug: "flux-3-1-image-launch"
description: "Black Forest Labs (BFL) released FLUX 3.1 Image on December 3, 2026. It is available now in Image Studio and through the BFL API, with a free try option. BFL..."
tags: ["AI", "FLUX", "ImageGeneration", "SmallBusiness", "Marketing", "GenerativeAI"]
series: "Augaster AI Digest"
video: "https://www.instagram.com/reel/Dgly2ONBayZ/"
---
**What happened.** Black Forest Labs (BFL) released FLUX 3.1 Image on December 3, 2026. It is available now in Image Studio and through the BFL API, with a free try option. BFL says the model generates or edits a 1 MP image in 3 seconds, and generates at resolutions up to 16 MP in under 15 seconds.

**How it works.** The model has two modes with the same features. Fast mode is for high-volume generation and editing. Quality mode is for typography, fine detail and multi-reference consistency. In the API, mode defaults to quality. Generation and editing are supported at up to 4K, which is 16 MP, and custom output sizes range from 0.25 to 16.82 MP.

For editing, mask-based editing lets you paint or brush over the area to change. Only the masked pixels can change and the rest of the image stays intact. You can specify hex colour codes and draw bounding boxes to position objects or edits, and the API accepts 1 to 32 boxes per request. The API also accepts up to 10 reference images, each at most 20 MB. BFL says the model keeps people and products consistent across multiple references and edits. It can edit, translate or add text inside images while matching existing lettering. It can also change weather, season, lighting or gaze, and do style transfer from a second reference image.

Other API details: web grounding is optional and off by default. Results come back via a polling_url unless you supply a webhook, and signed result URLs expire after 1 hour. Output is JPEG by default or PNG.

**Availability and price.** Fast mode costs $0.015 per 1 MP image. Quality mode costs $0.030 per 1 MP image, twice the fast-mode price. Input images are included in both prices. Companies can also license FLUX weights, fine-tune them on their own data, IP, products or style with support from BFL's forward-deployed engineers, and run the models on their own infrastructure.

**What it means for small businesses.** BFL pitches the model at advertisers, e-commerce catalogs and virtual try-on, and media concept art and storyboards. For a small business, that could mean cheaper ads, product images and seasonal variations, and the ability to fix just one part of an image with a mask. The catch is cost control. Because the API defaults to quality mode, you pay double unless you choose fast. BFL also says FLUX 3.1 Image moves up 14 places from FLUX 3 Image and scores above Nano Banana 2.1 in third-party Elo rankings, citing Artificial Analysis Elo. That is BFL's claim, so test it against your own images.

**Our take.** Start with the free option and run your real use cases, such as product shots, banners or translated text in images. Then use fast mode for volume and switch to quality mode only where typography or fine detail matters. That keeps costs predictable while you find out whether the results fit your brand.

**Sources**
- Black Forest Labs blog (Introducing FLUX 3.1 Image), December 3, 2026: https://bfl.ai/blog/flux-3-1
- The Decoder (Matthias Bastian), Dec 4, 2026: https://the-decoder.com/black-forest-labs-launches-flux-3-1-image-with-three-second-1-megapixel-edits-starting-at-0-015/
- Unite.AI (AI-generated article, reviewed by editors), December 3, 2026: https://www.unite.ai/black-forest-labs-releases-flux-3-1-image-with-4k-editing/
- BFL API documentation: FLUX 3.1 Image overview: https://docs.bfl.ai/flux_3_1/flux31_image_overview
