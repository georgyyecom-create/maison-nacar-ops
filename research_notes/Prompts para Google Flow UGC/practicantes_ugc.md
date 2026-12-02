# How practitioners prompt Veo 3 / 3.1 and Gemini Omni (Flash) in Google Flow for realistic UGC product demos

Research date: 2-Dec-2026. Almost every source is a vendor blog or a creator tutorial. The official sources are Google Cloud, Google Flow Help and DeepMind. I found no Reddit threads: two searches limited to reddit.com, r/VEO3 and r/aivideo returned no results. Each source's date is given; anything from before 2026 is marked **[2025]**. "Evidence" means the source shows its outputs or reports test counts. "Opinion" means it gives advice without showing results.

## 1. Prompt templates for UGC realism (phone or selfie look, handheld, natural light, imperfections)

### Takeaway
Creators open with the format ("selfie vlog style", "iPhone UGC") and then pile on cues of imperfection: handheld shake, available light, a messy real room, visible skin texture, 9:16. They also ban the polished studio look in words. The official Google formula is Cinematography + Subject + Action + Context + Style. UGC creators fill those slots with phone-camera language.

### Cited Findings
- Official formula (Google Cloud, Oct 2025 **[2025]**): **[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]**. Verbatim example: *"Medium shot, a tired corporate worker, rubbing his temples in exhaustion, in front of a bulky 1980s computer in a cluttered office late at night. The scene is lit by the harsh fluorescent overhead lights and the green glow of the monochrome monitor. Retro aesthetic, shot as if on 1980s color film, slightly grainy."* Audio syntax: dialogue in quotes (`A woman says, "We have to leave now."`), plus `SFX: …` and `Ambient noise: …`. Durations of 4, 6 or 8 s; 720p or 1080p; 16:9 or 9:16. — [Google Cloud: Ultimate prompting guide for Veo 3.1](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- "Lead with a style": open with the format, e.g. *"selfie vlog style video of…"*; verbatim example *"Selfie-style vertical phone footage, POV of an explorer wearing the iconic bright-yellow hazmat suit…"*. Reusing the exact same character description gave consistent characters, and adding one small detail such as "wearing glasses" broke them. The author needed "several generations" per usable clip (evidence: the author spent about $200–400 testing). — [Alejandro Dinsmore, Substack, Jul 2025 [2025]](https://alejandrodinsmore.substack.com/p/deep-dive-veo-3-i-spent-400-testing)
- Luma's authenticity cues: *"shot on iPhone," "slight handheld shake," "available light only," "natural imperfections," "9:16 format"*. Negative cues such as "studio lighting" and "perfect composition" in the avoid list push the result away from the polished ad look (opinion, Aug 2026). — [Luma: UGC-style AI video prompts](https://lumalabs.ai/news/ugc-style-ai-video-prompts)
- Atlabs' realism cues (Jan 2026):
  - Imperfect settings: rumpled bedding, cluttered shelves.
  - *"iPhone UGC style photo"*, with a low angle as if the phone were propped on a desk.
  - Natural light, not studio light.
  - Visible skin texture: freckles, blemishes, pores.
  - Wrinkled clothes.
  - Dialogue with filler words and gestures.
  - A film-stock cue such as *"Kodak Portra 400"*.
  - Video dialogue prompt that begins: *"The girl is filming a UGC style TikTok, talking naturally as if she is speaking to her close friends."*
  — [Atlabs: How to create realistic AI UGC videos](https://www.atlabs.ai/blog/create-realistic-ai-ugc-videos-complete-guide)
- Camera line in a selfie JSON template: *"natural handheld motion with slight shake, occasional small re-framing and subtle push-in to face typical of TikTok"*. The style is "TikTok realism", with soft diffused light and ambient SFX. The JSON keys are subject, context, camera, ambiance, action, audio, visual_style and elements. The article shows one first-try generation per method (thin evidence). — [Sabrina.dev, Sep 2025 [2025]](https://www.sabrina.dev/p/ai-selfie-videos-with-veo3)
- UGC framing advice: handheld phone framing, front-facing camera, real everyday places (kitchen counter, bathroom mirror, car interior), natural light, slight handheld motion, "no glossy commercial lighting". A vague "product ad" prompt gives polished studio output. — [veo3ai.io: Veo 3 UGC ad generator 2026](https://veo3ai.io/blog/veo-3-ugc-ad-generator-2026); a selfie-mode opener, *"selfie-mode. A young blonde woman films herself with her phone…"*, appears in [Dupple tutorial](https://www.dupple.com/tutorial/produce-ugc-style-marketing-videos-with-realistic-camera-angles-using-veo-3-1)
- Omni Flash UGC template (Revid, 2026), in four lines:
  1. Format: *"an honest review: the creator holds the product up to the lens, turns it once, and talks like a friend who is sure."*
  2. Voice: *"Soft, calm feminine voice, like telling a friend a secret." "The same voice in every shot."*
  3. Look: realistic phone-camera UGC at arm's length, 9:16, natural skin, real lip sync, natural pauses.
  4. Avoid: robotic voice, plastic skin, exaggerated gestures, cuts, zooms and background music.
  Captions run *"2 to 4 words at a time, lower third."* — [Revid: Omni Flash UGC](https://www.revid.ai/omni-flash-ugc)
- Gemini Omni's official prompting tips: describe a trigger and its result (*"When the hand opens, reveal…"*); state continuity (*"One continuous shot, no jump cuts"*); set the audio (*"No music, just realistic real world sound"*); add explicit constraints (*"Don't add text."*). Inputs can be tagged with `<image>`, `<video>` and `<object>`. Edits are conversational, turn by turn. — [DeepMind: Gemini Omni](https://deepmind.google/models/gemini-omni/)

### Inferences
- For a neck massager aimed at people aged 40–65, a workable skeleton is:
  - Opening: "Vertical 9:16 selfie-style phone video, shot on iPhone, handheld with slight shake".
  - Subject: a woman around 50 on the sofa or in the kitchen, in natural window light, with visible skin texture.
  - Action: one action only.
  - Line: one line of dialogue in quotes.
  - Closing: "Ambient noise: quiet living room", "One continuous shot, no cuts, no text, no music".
- Opening with the format plus a real room seems to carry more weight than any single magic phrase. Sources agree on the cues; none of them A/B tests one cue against another.

### Gaps
- No controlled tests comparing "shot on iPhone" with other realism phrases; all such claims are opinion.
- No Reddit, X or YouTube transcript material was found in these searches.

## 2. Believable hand–object interaction and preventing product morphing

### Takeaway
The consistent fix is to put the exact product **already in the hand** in a clean start frame made in Nano Banana or Gemini. After that, ask for one simple, slow motion. Describe the grip precisely (fingers, thumb, wrist). Give product references on a plain background and name each reference's role. Keep clips short, since drift appears within seconds. Nobody claims a complete fix: Google's own forum has unresolved reports of objects being invented or reshaped even with reference images and first/last frames.

### Cited Findings
- Precise grip language: vague phrasing like "holding a cup" gives inconsistent results. The reliable example is *"Right hand with four fingers wrapped around cup mid-body, thumb on side, wrist rotated slightly inward."* The hands-only demo template, verbatim in parts: *"Hands-only video demonstrating [product feature]." "Clean background, good lighting on the product, clear view of the action." "Right hand with fingers wrapped around [product], deliberate movements showing [specific use case]." "Close-up framing, 9:16 vertical." "Avoid: cluttered background, shaky movements that obscure product."* Opinion, Aug 2026. — [Luma](https://lumalabs.ai/news/ugc-style-ai-video-prompts)
- Product in hand in the start still: the creator, product and room are merged into one frame so the product is already in hand before animating, rather than relying on the prompt to place it. Expect several tries per clip. — [Revid](https://www.revid.ai/omni-flash-ugc)
- Image edit to put the product in hand: *"Keep [image1] the same, but get rid of the coffee in her hand, and have her holding [image2] in her left hand."* Use a clean product photo on a white or transparent background, at least 1024×1024, with several angles and the real packaging. If the product looks generic, upload the actual packaging image. — [Atlabs, Jan 2026](https://www.atlabs.ai/blog/create-realistic-ai-ugc-videos-complete-guide)
- Official Flow tips: give subject or product references on a plain or segmented background, keep extra subjects out of location and style references, keep the text prompt consistent with the frames or ingredients, and use a consistent look across ingredient images. — [Google Flow Help: Create videos in Flow](https://support.google.com/flow/answer/16353334?hl=en)
- Google (Jan 2026) says Ingredients to Video improves consistency, with native vertical output and 1080p/4K in Flow. — [Google blog: Veo 3.1 Ingredients to Video](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
- Name each reference's role (character, product, environment) to improve object consistency. — [Pixeldojo](https://pixeldojo.ai/guides/veo-3-1-prompting-guide). Media.io: if the product shape comes out wrong, regenerate with better references or simpler motion, because higher resolution does not fix a reference mistake. — [Media.io](https://www.media.io/video-tips/veo-3-1-ingredients-to-video.html). Invideo: put the subject at the very start of the prompt. — [Invideo](https://info.invideo.io/how-to-prompt-veo-3-1-invideo)
- Composite the product into the hands with Nano Banana, keeping the grip natural, then check that lighting and scale match before animating with Veo or Kling. This is an X post, around Feb 2026, from a search snippet only. — [Adrian Solarz on X](https://x.com/adriansolarzz/status/2026111098252939420)
- Leonardo's guide: Veo 3.1 is best for clean actions inside one scene. Avoid start and end frames that differ a lot, and use Kling for heavy transformations. — [Leonardo help](https://intercom.help/leonardo-ai/en/articles/11507621-veo-3-veo-3-1-by-google). Another creator guide: if hands or cloth look wrong, simplify the action or keep the hand mostly out of frame (search snippet).
- Drift is the main failure and can start "by second three". Clips of about 5 s are often more coherent than 10 s ones. If a prompt gets flagged, turn off "Enhanced Prompt" and use a raw, simple prompt. — [Chase Jarvis, ~Dec 2025–Feb 2026](https://chasejarvis.com/blog/how-to-animate-a-photo-with-veo-3-1/)
- **Counter-evidence:** a professional dental workflow reported that Veo 3.1 invents tools and changes tooth geometry during camera moves even with reference images and first/last frames. The poster used short motion-only image-to-video prompts. There was no Google fix as of Dec 2025, and other models behaved the same. — [Google AI dev forum, Dec 2025 [2025]](https://discuss.ai.google.dev/t/veo-3-1-consistency-help-preventing-hallucinations-in-professional-dental-workflow-gemini-2-5-veo-pipeline/111898)
- Vendor claims that Ingredients "prevents morphing" are unverified marketing. — [Atlas Cloud](https://www.atlascloud.ai/blog/guides/how-to-use-veo-3-1-ingredients-to-video-transforming-static-photos-into-cinematic-ai-clips); [ImagineArt](https://www.imagine.art/features/veo-3-1-ai-video-generator)

### Inferences
- For the neck massager, the riskiest moment is the product moving from hand to neck: it changes position, it is partly hidden behind the head and hair, and the hands also move. The sources suggest splitting it:
  - **Clip A:** a start frame where she is already holding it in front of her chest, then one action: lifting it and settling it around the back of her neck.
  - **Clip B:** a start frame with it already on her neck, then one action: she relaxes, closes her eyes and says one line.
- Camera moves seem to trigger object reshaping (the dental thread), so a static or barely handheld camera is probably safer than pushes or arcs.
- Describing the device concretely helps, e.g. "white U-shaped neck massager with two handles, about the size of a travel pillow". Repeat that exact wording in every prompt, following Dinsmore's finding about identical descriptions.

### Gaps
- No source measures hand-artifact rates or how often a product changes size; it is all anecdote.
- No source covers wearable devices around the neck specifically.

## 3. Structuring multi-step actions (timestamps vs one action per clip) and first/last frames

### Takeaway
There are two schools. Google officially shows **timestamp prompting** (`[00:00-00:02] …`) for several beats inside one 8 s clip. Ad creators favour **one action per shot or clip** and stitch the clips. First/last frames set where a clip must end, and creators chain them by using each clip's last frame as the next clip's first. Both sources warn against first and last frames that differ too much.

### Cited Findings
- Official timestamp example, verbatim in parts:
  - *"[00:00-00:02] Medium shot from behind a young female explorer … as she pushes aside a large jungle vine…"*
  - *"[00:02-00:04] Reverse shot … SFX: …"*
  - *"[00:04-00:06] Tracking shot … runs her hand over the intricate carvings…"*
  - *"[00:06-00:08] Wide, high-angle crane shot…"*
  First/last-frame workflow: make the start and end frames with Gemini Flash Image, then prompt the transition. — [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- A hands demo with timed beats inside one clip: *"Overhead 50mm: female hand (medium skin tone) opens jar (0-1s), scoops product (1-3s), macro of product melting on palm (3-5s), gentle wipe showing finish (5-6s)."* — [Blendnow: 30 Veo 3 product prompts](https://www.blendnow.com/blog/veo-3-ai-video-prompts-product-video-ideas)
- Ad prompt pack (Apr 2026):
  - "One action per shot". The demo shot is *"Action: creator uses {product} (single clear step). Camera: close-up of hands/product, slow pan."*
  - 20–30 s ads built from 3–6 shots.
  - Failure "Product barely appears" is fixed by requiring the product in shots 1, 3 and the final CTA shot, plus a hero close-up.
  - On-screen text of 3–5 words per line.
  — [Imaginary (ex-veo3gen) Ad-Read Prompt Pack 2026](https://www.imaginary.app/blog/veo-31-ad-read-prompt-pack-2026-12-creator-ready-templates-for-ugc-product-demos)
- Chaining: extract the exact last frame as the next start frame, and make a new end frame with an edit such as *"Keep the character from [image1] the same, but now she is applying the cream to her cheek."* Don't change lighting or camera angle mid-sequence. Always define an end frame to avoid a random ending. The 60 s example uses six 8 s clips. — [Atlabs](https://www.atlabs.ai/blog/create-realistic-ai-ugc-videos-complete-guide)
- A target last frame "tells the AI exactly where to land", which bookends the action. — [Chase Jarvis](https://chasejarvis.com/blog/how-to-animate-a-photo-with-veo-3-1/)
- Avoid start and end frames that are extremely different. — [Leonardo help](https://intercom.help/leonardo-ai/en/articles/11507621-veo-3-veo-3-1-by-google)
- Omni Flash clips are at most 10 s, so 20–30 s ads need stitching, and that is where face and voice drift. There is no voice reference in the Revid workflow, so write the voice description identically in every prompt. — [Revid](https://www.revid.ai/omni-flash-ugc). Flow now has named voices for Omni Flash (`@Voice: [name]`), but only with Ingredients generations. — [Flow Help](https://support.google.com/flow/answer/16353334?hl=en)

### Inferences
- For product-handling beats, one action per clip with first/last frames is the more conservative choice. Timestamp prompting suits cutaways that don't involve fine hand–object contact, e.g. a reaction then a wide shot.
- For a seamless loop, which no source shows for product UGC, the same image as first and last frame is the logical use of the feature. This is untested.

### Gaps
- No source compares timestamp prompting with stitched single-action clips on product fidelity.
- No practitioner evidence on first = last frame loops.

## 4. Common mistakes and fixes

### Takeaway
The recurring mistakes are:
- vague prompts, which give a generic or studio look;
- vague hand descriptions;
- too many actions or very different frames;
- camera moves on fragile objects;
- negations, where Google says to describe what you want instead;
- letting the prompt enhancer rewrite the prompt;
- scripted, enthusiastic dialogue;
- burned-in subtitles.

How long a prompt should be is disputed.

### Cited Findings
- Negatives: Google advises describing what you want rather than negating it, e.g. "a desolate landscape with no buildings or roads" rather than "no man-made structures". — [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1). **Conflict:** practitioners report short exclusion lists working: *"no subtitles," "no slow motion," "no camera movement"* — [Dinsmore [2025]](https://alejandrodinsmore.substack.com/p/deep-dive-veo-3-i-spent-400-testing); an "Avoid:" line — [Luma](https://lumalabs.ai/news/ugc-style-ai-video-prompts); "no subtitles, no text overlay" at the end — [Superprompt](https://superprompt.com/blog/veo3-prompting-best-practices); Omni's own *"Don't add text."* — [DeepMind](https://deepmind.google/models/gemini-omni/)
- Prompt length disagreement: one guide says 80–120 words for product videos, another says 400–900 words (search snippets from [DreamHost](https://www.dreamhost.com/blog/veo-3-1-prompt-guide/) / [LTX](https://ltx.studio/blog/veo-prompt-guide)). Revid says keep Omni prompts short: one line each for format, voice and avoid, then the dialogue. — [Revid](https://www.revid.ai/omni-flash-ugc). In image-to-video, the dental-workflow poster used short motion-only prompts that do not re-describe the scene — [Google AI forum](https://discuss.ai.google.dev/t/veo-3-1-consistency-help-preventing-hallucinations-in-professional-dental-workflow-gemini-2-5-veo-pipeline/111898)
- Prompt enhancer: if a prompt is flagged or drifts, turn off Enhanced Prompt and use the raw prompt — [Chase Jarvis](https://chasejarvis.com/blog/how-to-animate-a-photo-with-veo-3-1/). The dental poster suspected the built-in enhancer — [forum](https://discuss.ai.google.dev/t/veo-3-1-consistency-help-preventing-hallucinations-in-professional-dental-workflow-gemini-2-5-veo-pipeline/111898)
- Words such as "shoot", "explosive" or "running" can trip content filters. — [Chase Jarvis](https://chasejarvis.com/blog/how-to-animate-a-photo-with-veo-3-1/)
- Scripted speech and stiff bodies: write the dialogue like a friend talking, with filler words, and specify gestures and reactions. Over-polished look: use a "bedroom with natural light" kind of setting. Unwanted AI audio: mute it and record a voiceover. — [Atlabs](https://www.atlabs.ai/blog/create-realistic-ai-ugc-videos-complete-guide)
- Inconsistent actor: give detailed appearance and action per shot. Generic scene: specify time of day and materials. — [Imaginary 2026](https://www.imaginary.app/blog/veo-31-ad-read-prompt-pack-2026-12-creator-ready-templates-for-ugc-product-demos)
- Changing one character detail between prompts breaks consistency. — [Dinsmore [2025]](https://alejandrodinsmore.substack.com/p/deep-dive-veo-3-i-spent-400-testing)
- Review every clip in full for identity drift, extra hands and background changes (search snippet, vendor guide). — [Magic Hour](https://magichour.ai/blog/how-to-prompt-veo-3-for-the-best-results)
- Omni Flash censors swearing. — [Revid](https://www.revid.ai/omni-flash-ugc)

### Inferences
- A practical middle ground across the conflicts:
  - Use a text-to-video prompt of about 60–150 words that states the format, the subject (identical every time), one action, the setting, light and audio.
  - In image-to-video, keep the prompt to motion and audio only.
  - Keep one short "no subtitles, no text, no music" line, since practitioners report that Veo burns in subtitles when there is dialogue.

### Gaps
- No quantitative comparison of positive vs negative phrasing in Veo 3.1.

## 5. Workflow: image first (Nano Banana / Gemini) then video; generation counts; 720p vs 1080p

### Takeaway
The dominant 2026 pipeline:
1. Build a photorealistic 9:16 start frame in Nano Banana (Pro or 2), with the real product composited into the hand.
2. Animate it in Veo 3.1 (Frames or Ingredients) or Omni Flash, one short clip per beat.
3. Iterate in the cheap or fast tier or at 720p/360p.
4. Upscale the stitched final once.

Expect several tries per usable clip. One documented Omni case needed 16 versions.

### Cited Findings
- Google's official workflow is the same: make start and end frames with Gemini Flash Image, then Veo frames-to-video. — [Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1). Novoads reports Google's guide includes a recipe of a Nano Banana 2 still passed to Veo 3.1 as the starting frame (not verified directly). — [Novoads](https://novoads.ai/en/blog/veo-vs-nano-banana)
- Atlabs' counts:
  - 3–4 character variations, keeping the most natural expression.
  - 9:16, "High" image quality for skin detail.
  - Clips of 5–8 s (3 s minimum, 10 s maximum).
  - About 15–30 min and about $8 per 60 s sequence.
  — [Atlabs](https://www.atlabs.ai/blog/create-realistic-ai-ugc-videos-complete-guide)
- Revid (evidence from creators' own numbers): one creator needed **16 versions**, with about $13 on failed attempts and $1.40 for the final two clips. Upscale the stitched video once, not each clip. — [Revid](https://www.revid.ai/omni-flash-ugc)
- Dinsmore: about $1 per 8 s clip on the top model, and "several generations" per usable clip; output is random enough that rerunning the same prompt can fix it. — [Dinsmore [2025]](https://alejandrodinsmore.substack.com/p/deep-dive-veo-3-i-spent-400-testing)
- Resolution:
  - Use 720p for experiments and 1080p for finals. — [Chase Jarvis](https://chasejarvis.com/blog/how-to-animate-a-photo-with-veo-3-1/)
  - Flow has offered 1080p and 4K options since Jan 2026. — [Google blog](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-ingredients-to-video/)
  - Omni lets you draft at 360p (cheaper than 720p) and upscale to 1080p or 4K. It is available in Flow, the Gemini app, Vids and AI Studio (`gemini-omni-1.2-flash`). — [DeepMind](https://deepmind.google/models/gemini-omni/)
  - Test hooks on Veo 3.1 Fast, then render the winner on full Veo 3.1 (vendor snippet). — [ezugc](https://www.ezugc.ai/prompts/veo-3-1)
  - Veo 3 Fast for rapid prototyping. — [Sabrina.dev [2025]](https://www.sabrina.dev/p/ai-selfie-videos-with-veo3)
- Flow settings: the number of outputs per prompt can be set. Agent mode can ask for several variations in one request. Frames take a start frame, an end frame or both. Ingredients take `@` references. — [Flow Help](https://support.google.com/flow/answer/16353334?hl=en)
- Audio: treat Veo's audio as a rough draft and replace it (ElevenLabs/Suno) — [Chase Jarvis](https://chasejarvis.com/blog/how-to-animate-a-photo-with-veo-3-1/); mute the AI audio and record a voiceover — [Atlabs](https://www.atlabs.ai/blog/create-realistic-ai-ugc-videos-complete-guide)

### Inferences
- Budget roughly 4–8 generations per clip involving the hand and the product, and 16 or more in bad cases. Draft at 720p (or 360p in Omni) with 2–4 outputs per prompt, then re-render or upscale only the keeper.
- Because the final ad is assembled in post, with its own voice, music and captions, Veo/Omni audio only needs ambient room sound. This matches the project's own montage rules (clips without audio except the voice).

### Gaps
- No official per-clip success rate exists.
- Flow credit costs per model/resolution were not captured; the Flow help page only links to a credits article.
- No practitioner comparison between Veo 3.1 and Omni Flash specifically on hand–product fidelity.
