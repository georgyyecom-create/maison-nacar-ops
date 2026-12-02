# Official Google prompting guidance: Veo 3.1 and Gemini Omni Flash in Google Flow (as of 2-Dec-2026)

Note on sources: all fetched 2-Dec-2026. Several pages were summarized by the fetch tool (quotes limited to short phrases); quotes below are what the tool returned as verbatim. The core Veo 3.1 "ultimate prompting guide" is from Oct-2025 (still the main official Veo 3.1 prompt doc, but older than the Omni guidance).

## 1. Official prompt structure/formula for Veo 3.1

### Takeaway
Google's official Veo 3.1 formula is **[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]**, with audio described separately (dialogue, SFX, ambient). No official length limit is given; Google says not every element is required and recommends one focused moment per short clip.

### Cited Findings
- Formula, verbatim: "**[Cinematography] + [Subject] + [Action] + [Context] + [Style & Ambiance]**". Cinematography = "Define the camera work and shot composition"; Subject = "Identify the main character or focal point"; Action = "Describe what the subject is doing"; Context = "Detail the environment and background elements"; Style & ambiance = "Specify the overall aesthetic, mood, and lighting." (Khulan Davaajav and Hussain Chinoy, Google Cloud blog, 16-Oct-2025) — [Google Cloud: The ultimate prompting guide for Veo 3.1](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Official example: "Medium shot, a tired corporate worker, rubbing his temples in exhaustion, in front of a bulky 1980s computer in a cluttered office late at night. The scene is lit by the harsh fluorescent overhead lights and the green glow of the monochrome monitor. Retro aesthetic, shot as if on 1980s color film, slightly grainy." — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Prompt enhancement: "use Gemini to analyze and enrich a simple prompt with more descriptive and cinematic language." — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Vertex AI prompt guide lists elements: Subject ("the 'who' or 'what'"), Action ("the 'verb' of your video"), Scene/context ("the 'where' and the 'when'"), Camera angles, Camera movements, Lens and optical effects, Visual style & aesthetics (lighting, mood, artistic style, ambiance), Temporal elements, Audio, Cinematic terms; "You don't need to use all elements in every prompt." No guidance on prompt length. — [Vertex AI: Veo video generation prompt guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)
- Best practices: "Clear and direct prompts that eliminate ambiguity help generate better video output."; short videos: "dedicate each prompt to a single, focused moment." — [Vertex AI: Best practices for Veo](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)
- Flow help: "Be specific about the subject, action, environment, lighting, and style." — [Flow Help: Create videos in Google Flow](https://support.google.com/flow/answer/16353334?hl=en)
- Veo 3.1 specs per the Oct-2025 guide: 720p/1080p, 16:9 or 9:16, clips of 4, 6 or 8 s. — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)

### Inferences
- Practical order for Veo in Flow: shot/camera first, then subject, action, place, style/light; then audio in separate sentences.

### Gaps
- No official max/ideal word count for Veo 3.1 prompts found.

## 2. Flow modes and how prompts should differ (Text, Frames, Ingredients, Extend/Jump to)

### Takeaway
In Flow (Dec-2026) the models are **Omni Flash 1.2** and **Veo 3.1 Lite** (Veo 3.1 Fast, Quality and Omni Flash 1.1 retire on 5-Dec-2026; Veo Extend was retired 5-Nov-2026). Frames prompts should describe the motion/transition between frames, not redescribe the image; Ingredients prompts should reference the supplied images. Extend now exists only on Omni Flash 1.2 (paid). No official page says Frames and Ingredients can be combined in one generation in Flow; "Jump to" is not documented in any current official page I found.

### Cited Findings
- Model/feature matrix in Flow (Flow Help "models" page):
  - Omni Flash 1.2: text-to-video, frames-to-video, ingredients-to-video and video-to-video editing, 3–10 s free, 3–15 s for Google AI Plus/Pro/Ultra; paid tiers also get Extend (3–10 s extensions, "up to 3 images") and upscale 360p→1080p (4K Ultra). Frames to video and Extend "Currently only available at Google Flow on web." Omni 360p costs one-third of 720p credits; custom voices exclusive to Omni.
  - Veo 3.1 Lite / Veo 3.1 Fast: text and frames (first, or first+last) at 4/6/8 s; ingredients 8 s only; no editing or extend.
  - Veo 3.1 Quality: text and frames only (no ingredients, editing, extend).
  - Omni Flash 1.1: text, frames, ingredients 4–10 s; editing up to 10 s; no extend.
  - "On November 5, 2026, Veo Extend was retired." On 5-Dec-2026 Veo 3.1 Fast, Veo 3.1 Quality and Omni Flash 1.1 are retired; recommends Omni Flash 1.2 or Veo 3.1 Lite.
  — [Flow Help: models and supported features](https://support.google.com/flow/answer/16352836?hl=en)
- Default model in Flow is the image model Nano Banana Pro; to pick video model: "click the model name and then Omni Flash. Click Video and then Ingredients." — [Flow Help: Create videos](https://support.google.com/flow/answer/16353334?hl=en)
- General: "Your text prompt should complement, not contradict, your visual inputs." "Make sure your prompt references the frames or ingredients you've provided." — [Flow Help](https://support.google.com/flow/answer/16894016?hl=en)
- Ingredients: "For the best results, provide subject or product references on a plain or segmented background." "Make sure location and style references don't contain extra subjects, unless that is your creative intent." "A consistent look and feel across all your ingredient images helps the model blend them more effectively." Use the same reference images across clips for consistency. Voice references: "You can add voice references only to video generations that use ingredients." — [Flow Help](https://support.google.com/flow/answer/16894016?hl=en)
- Frames: "In your text prompt, describe the action or transition that should happen between the frames." — [Flow Help](https://support.google.com/flow/answer/16894016?hl=en)
- Image-to-video (Veo): "Focus your prompt on the motion you want to see"; redescribing the image is discouraged: "Redundant prompts confuse the model and lead to poor results." Refer to people in the image as "the subject," "the woman," "he," "she"; direct camera motion ("The camera moves, but the scene is static."), subject animation ("Best for subtle, lifelike actions."), or environmental animation. Use "A sharp, clear, and well-composed photograph". — [Vertex AI: Best practices for Veo](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)
- Official Veo 3.1 first+last frame example: "The camera performs a smooth 180-degree arc shot, starting with the front-facing view of the singer and circling around her to seamlessly end on the POV shot from behind her on stage. The singer sings 'when you look me in the eyes, I can see a million stars.'" — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Official Ingredients example: "Using the provided images for the detective, the woman, and the office setting, create a medium shot of the detective behind his desk. He looks up at the woman and says in a weary voice, 'Of all the offices in this town, you had to walk into mine.'" — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Omni API (same model as Flow): up to 6 reference images per request; subject references up to 3 images per character for up to 2 characters; first+last frame interpolation 3–10 s; image-to-video: "use high-resolution images and specific motion descriptions", vague prompts like "make it move" give weaker results. Control tags like `<FIRST_FRAME>`/`<IMAGE_REF_0>` are deprecated: use natural language. — [Google AI Studio docs: Omni](https://aistudio.google.com/docs/omni)
- Extend (Flow, Omni 1.2 paid): select duration and "describe how the action should continue"; "You can add up to 3 image references to guide character and environmental consistency"; "You can't apply other edit modes such as insert, remove, and camera to extended video clips." — [Flow Help: Edit videos & build scenes](https://support.google.com/flow/answer/16935718?hl=en)
- Omni extend prompts: "Extend this video" / "The scene continues"; uses the last 10 s as context; timestamps count from the start of the extension; total up to 30 s (API). — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni); DeepMind's guide says extension in 10 s steps up to 40 s total — [DeepMind: Gemini Omni prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/) (conflict: API 30 s vs DeepMind page 40 s; Flow page gives no total).
- Scenebuilder: arrange clips, trim, "Add to Scene", drag to reorder. — [Flow Help](https://support.google.com/flow/answer/16935718?hl=en)

### Inferences
- Since the Omni API accepts reference images plus a first frame via natural language (task `image_to_video`/`reference_to_video`), combining may work in Omni, but Flow's UI lists Frames and Ingredients as separate options; treat "first frame + ingredients together" as unconfirmed.
- For product consistency in Flow today, the documented route is Ingredients (product on plain background) or Frames (start image containing the product).

### Gaps
- "Jump to" is not mentioned in any current Flow help page fetched; likely tied to the retired Veo Extend (unconfirmed).
- No official statement on combining first frame + ingredients in a single Flow generation.
- Flow "Insert", "Remove" and "Camera" edit modes are named but not documented in the pages fetched.

## 3. Timestamps, camera vocabulary, negatives, dialogue/audio, product consistency

### Takeaway
Veo 3.1 officially supports `[00:00-00:02]` timestamp blocks for multi-shot clips; Omni accepts natural-language timing or `[0-5s]` blocks. For negatives, Veo docs say describe what you want instead of "no/don't", while Omni docs say write plain exclusions ("Do not show X"). Dialogue guidance conflicts across Google docs (quotes vs colon).

### Cited Findings
- Veo 3.1 timestamp prompting: "direct a complete, multi-shot sequence with precise cinematic pacing, all within a single generation", e.g. "[00:00-00:02] Medium shot from behind a young female explorer… [00:02-00:04] Reverse shot of the explorer's freckled face… SFX: The rustle of dense leaves… [00:04-00:06] Tracking shot… Emotion: Wonder and reverence. [00:06-00:08] Wide, high-angle crane shot… SFX: A swelling, gentle orchestral score begins to play." — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Omni timing: describe events in natural language ("After 3 seconds, a woman enters the scene") or timecode blocks like `[0-5s]`. By default Omni may produce several shots; for one scene write "in a single continuous shot" or "no scene cuts." A `duration` parameter overrides any length in the prompt. — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni)
- Veo camera vocabulary: movement "Dolly shot, tracking shot, crane shot, aerial view, slow pan, POV shot"; composition "Wide shot, close-up, extreme close-up, low angle, two-shot"; lens "Shallow depth of field, wide-angle lens, soft focus, macro lens, deep focus." — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Omni camera vocabulary: "one continuous shot"/"oner"; "static," "locked off," "fixed"; "push in," "punch in," "dolly zoom"; "film camera" or "webcam style"; ask whether the camera should "glide gently, or rush suddenly"; camera can be changed conversationally ("Change the camera angle to be over the violinist's shoulder"). — [DeepMind: Gemini Omni prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/); Omni single-scene example uses "handheld shot" — [AI Studio docs](https://aistudio.google.com/docs/omni)
- Negatives (Veo 3.1 blog): "describe what you wish to exclude. For example, specify 'a desolate landscape with no buildings or roads' instead of 'no man-made structures'." — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Negatives (Vertex prompt guide): not recommended "using instructive language or words such as 'no' or 'don't'"; "Describe what you don't want to see", e.g. negative prompt "wall, frame". — [Vertex AI prompt guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)
- Negatives (Omni): negative-prompt field unsupported; "Put negatives in the prompt (for example, 'Do not show X')"; add simple exclusions such as no dialogue, no embellishments, no extra sound effects. — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni)
- Audio (Veo 3.1): "Use quotation marks for specific speech (e.g., A woman says, 'We have to leave now.')"; "SFX: thunder cracks in the distance"; "Ambient noise: the quiet hum of a starship bridge". — [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1); "We recommend that you use separate sentences in your prompt to describe the audio." — [Vertex AI prompt guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)
- CONFLICT: Vertex best practices say "Avoid quotation marks" to keep the model from rendering text, and "use a colon (`:`) after the speaker's action to denote speech." — [Vertex AI: Best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice); contradicts the quotation-mark advice in the [Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1).
- Audio (Omni): soundtrack generated by default; describe it, especially music ("calm background music", "high-energy techno beat", "tinny radio in the background"); specify exact on-screen text and it renders legibly. Only English "fully supported. Other languages are untested." — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni). Omni 1.2: "more natural dialogue, clearer lip-sync, and multi-speaker conditioning." — [blog.google: Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- Character/product consistency (Veo): "Copy and paste the entire, unchanged character description into your prompt for every new scene or action"; use the same seed (API). — [Vertex AI best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice). Ingredients: "Provide reference images of a scene, character, object, or style to maintain a consistent aesthetic across multiple shots." — [Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1)
- Consistency (Omni): "Want to keep a character, object, or environment consistent? Add a reference." — [DeepMind prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/); 1.2 combines "character, product, or style images," short motion clips (≤3 s) and holds them first to last frame with less drift/morphing. — [blog.google Omni 1.2](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)

### Inferences
- For Spanish-language UGC dialogue, Omni is officially "untested" outside English; expect to test.
- Safest dialogue syntax across both models: speaker + action + colon + line, audio in separate sentences.

### Gaps
- No official Google doc found that resolves the quotes-vs-colon dialogue conflict for Veo 3.1 specifically.

## 4. What Gemini Omni / Omni Flash is, version 1.2, prompt guide, differences vs Veo 3.1

### Takeaway
"Gemini Omni Flash" is a real Google video generation + editing model (launched at Google I/O 2026 in Flow and the Gemini app). **Omni Flash 1.2** (`gemini-omni-1.2-flash`, announced 5-Nov-2026) is the current version: native clips up to 15 s, multi-turn conversational editing, better reference following, extend. There is an official prompt guide (DeepMind) and a prompt section in the API docs. Versus Veo 3.1: Omni edits existing video conversationally, takes more references, needs less detail, and is replacing Veo (Veo 3.1 Preview API shut down 22-Oct-2026).

### Cited Findings
- Definition: "Gemini Omni is where Gemini's ability to reason meets the ability to create"; like Nano Banana but for video, editing "through natural, step-by-step conversation." — [DeepMind: Gemini Omni](https://deepmind.google/models/gemini-omni/)
- 1.2 (5-Nov-2026): "native 15-second video creation, multi-turn conversational editing capabilities, and enhanced reference following"; "up to 15 seconds long, up from 10 seconds with Omni 1.1"; price −30 % ($0.07/s at 720p, API); references combine "character, product, or style images," motion clips ≤3 s; better lip-sync, multi-speaker; edits like swapping a product or background, lighting/weather, aspect ratio; draft at 360p/720p then "upscale your best creations to 1080p or 4K". Limits: "fast sports action, rapid script changes and complex physics." — [blog.google: Gemini Omni 1.2 Flash](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)
- `gemini-omni-1.1-flash` routes to 1.2 from 3-Dec-2026. Durations 3–15 s (default 10 s); 9:16 or 16:9; 360p/720p/1080p/4K (upscaled); audio inputs unsupported; uploading images of certain recognizable people unsupported; minors in uploaded images unsupported in EEA/CH/UK; editing uploaded videos unavailable in EEA/CH/UK (editing model-generated video is supported). — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni)
- Veo 3.1 Preview API "shut down on October 22, 2026", migrate to `gemini-omni-1.2-flash`. — [AI Studio docs: video](https://aistudio.google.com/docs/video)
- Official Omni prompt guide: no fixed template; mix shot framing and motion, style, lighting, location, action; "The more detail you add, the more control you'll have"; describe overall intention, Omni fills the rest and "needs less detail than Veo" thanks to world knowledge; "Reference any kind of media" (images, videos, text, audio); storyboard prompting ("Follow the story exactly in order starting top left", "Entire story in 10 seconds"). — [DeepMind: Gemini Omni prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/)
- Editing prompts: keep them simple (over-detailed edits cause unintended changes); add "Keep everything else the same."; examples "Change the butterfly to a bee", "Make the violin invisible", "Change the lighting to a cinematic sunset", "Add a text overlay that says 'Coming Soon'". Meta-prompting: ask to prioritize micro-detail, expression, timing, realistic background detail. — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni); [Flow Help: Edit videos](https://support.google.com/flow/answer/16935718?hl=en)
- Flow editing: set model "Omni Flash 1.2"; upload ≤60 s/1 GB, trimmed to 30 s; select up to 10 s segment (15 s for paid); "up to 3 conversational turns without losing the context"; edits cost same credits per second; "only available in certain countries." — [Flow Help: Edit videos & build scenes](https://support.google.com/flow/answer/16935718?hl=en)
- Omni 1.1 (27-Aug-2026 Flow update) added start and end frames; Omni launched in Flow at I/O. — [blog.google: New creative controls in Flow](https://blog.google/innovation-and-ai/models-and-research/google-labs/new-creative-controls-google-flow/)
- Vertex best practices now recommend using "Gemini Omni" as an expert prompter before Veo generation and as a "second pair of eyes" after. — [Vertex AI best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)

### Inferences
- The user's "Gemini Omni 1.2" = Flow's "Omni Flash 1.2" (verified). After 5-Dec-2026 Flow users effectively choose between Omni Flash 1.2 (editing, 15 s, extend) and Veo 3.1 Lite (8 s, cheaper, no edit/extend).

### Gaps
- Whether Omni in Flow (vs API) honors audio/voice references beyond "voice references with ingredients" is unclear; API says audio inputs unsupported.
- Editing uploaded real footage is unavailable in the EEA per API docs; whether the same applies in Flow for Spain is not stated explicitly (Flow says "certain countries").

## 5. Official guidance on hands, body motion and realism

### Takeaway
Google gives almost no explicit guidance on hands. Realism advice is limited to: style words ("photorealistic", "ultra-realistic rendering", "shot on 8K camera"), subtle lifelike subject motion in image-to-video, specific motion descriptions, meta-prompting for micro-detail/expression, and acknowledged limits on fast action and complex physics.

### Cited Findings
- Photorealistic style examples: "ultra-realistic rendering", "shot on 8K camera"; body motion examples "walking, running, jumping, flying". — [Vertex AI prompt guide](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/video-gen-prompt-guide)
- Subject animation in image-to-video is "Best for subtle, lifelike actions." — [Vertex AI best practices](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/video/best-practice)
- Omni: describe "what happens and how subjects move and interact" — [DeepMind prompt guide](https://deepmind.google/models/gemini-omni/prompt-guide/); meta-prompting to prioritize micro-detail, expression and timing and add realistic background detail; "webcam style"/"handheld shot" camera terms — [AI Studio docs: Omni](https://aistudio.google.com/docs/omni)
- Omni 1.2 still struggles with "fast sports action, rapid script changes and complex physics." — [blog.google Omni 1.2](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/)

### Inferences
- For UGC with hands holding a product: keep actions slow and simple, one action per clip, single continuous handheld/webcam-style shot, product reference on plain background.

### Gaps
- No official Google page found with specific guidance on hands/fingers or anatomical artifacts.
