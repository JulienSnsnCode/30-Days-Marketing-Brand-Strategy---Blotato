# Prompt Best Practices — Image Generation for Clothing Brands

This guide is built for the **Creative Content Engine** (Nano Banana 2 via fal.ai). It covers two image types every clothing brand needs:

1. **UGC Images** — authentic, iPhone-style, feels like a real customer post.
2. **Ad Shots** — polished, directed campaign imagery for paid media and e-commerce.

Both rely on the same foundations, but pull different levers. Master both and you can produce an entire content calendar from one product photo.

---

## TL;DR — Quick Tips

- **Always start with aspect ratio** — prefix your prompt: `9:16.` (Stories/Reels/TikTok), `4:5.` (Instagram feed), `1:1.` (grid), `16:9.` (web banner).
- **Describe realistic scenes** — authentic settings and natural light beat polished studio.
- **Reference your input images explicitly** — `"Using input image 1 for product identity."`
- **Imperfection is a feature for UGC** — grain, off-center framing, motion blur.
- **Be specific about the person** — age, vibe, styling, body language, camera angle.
- **Describe the energy** — "quiet confidence", "bored main-character", "candid laughter" beats generic adjectives.
- **Don't keyword-spam** — Nano Banana 2 understands natural language. Skip `4k, trending, masterpiece`.

### Example — minimum viable prompt
```
9:16. A Gen-Z girl in a black hoodie, selfie-style angle, warm natural
lighting, authentic bedroom-mirror UGC aesthetic. Using input image 1
for product identity.
```

---

## 1. The Five Foundations

Every good prompt — UGC or ad — is built on these five layers. Miss one and the output drifts.

| # | Layer | What it answers | Example |
|---|-------|-----------------|---------|
| 1 | **Format** | Aspect ratio + output intent | `9:16. Vertical social reel.` |
| 2 | **Subject** | Who and what is in the frame | `A 20-year-old Gen-Z girl wearing a black hoodie with silver sparkle wings on the back` |
| 3 | **Action / Pose** | What they're doing | `Taking a mirror selfie, slightly side-on, phone half covering her face` |
| 4 | **Scene** | Where, props, atmosphere | `In a dimly lit Parisian bedroom, clothes on the chair, warm bedside lamp` |
| 5 | **Camera / Light** | How it's shot | `Shot on iPhone, soft window light from camera right, slight grain, no flash` |

**Mental model:** you're briefing a photographer, not describing keywords. If your prompt doesn't read like a shot-list instruction, it's probably underspecified.

---

## 2. The Universal Prompt Formula

A reliable skeleton you can copy for any clothing brief:

```
[ASPECT RATIO]. [SHOT TYPE] of [SUBJECT DESCRIPTION] wearing [GARMENT — match input image],
[POSE / ACTION], [SETTING & PROPS], [LIGHTING], [CAMERA / LENS],
[MOOD + STYLE CUES]. [REFERENCE INSTRUCTION].
```

Filled in:

```
9:16. Medium shot of a 22-year-old girl with wet-look hair wearing a black
oversized hoodie with silver sparkle wings on the back, turned away to show
the wings while glancing over her shoulder, standing on a cobblestone Parisian
street at night, soft backlight from a shop window, shot on iPhone 15 Pro,
24mm equivalent, moody mysterious vibe, cool streetwear energy.
Using input image 1 for hoodie identity and wing detail.
```

---

## 3. Camera & Lighting Vocabulary (Cheat Sheet)

Directive language the model actually respects. Use these terms verbatim.

### Shot types
- `Full body shot` — head to toe.
- `Medium shot` — knees up (best for outfit visibility).
- `Medium close-up` — waist up.
- `Close-up` — face / detail.
- `Back shot` / `over-the-shoulder shot` — essential for any piece with back graphics.
- `Wide establishing shot` — full scene, subject in context.
- `Detail / macro shot` — fabric, sparkle, stitching, logo.

### Angles
- `Eye-level`, `low-angle` (heroic), `high-angle` (vulnerability / selfie from above), `Dutch tilt` (edgy).
- `Extended-arm selfie angle` — the UGC default.
- `Mirror selfie` — phone visible, gesture visible.

### Lens & format terms
- `Shot on iPhone` / `Shot on iPhone 15 Pro` — triggers UGC texture.
- `35mm film`, `Portra 400`, `Cinestill 800T` — for grainy, filmic ad shots.
- `85mm portrait lens, shallow depth of field` — for catalog quality.
- `24mm wide` — for full-scene UGC or architectural settings.

### Lighting setups
- **Natural:** `soft window light`, `golden hour backlight`, `overcast daylight`, `blue-hour dusk`.
- **UGC:** `warm bedside lamp`, `mixed ambient indoor light`, `neon shop glow`, `flash-on-camera nighttime`.
- **Studio / editorial:** `three-point softbox setup`, `Chiaroscuro high-contrast lighting`, `butterfly lighting`, `Rembrandt lighting`, `rim light separation`.

### Texture / vibe modifiers
- `Slight film grain`, `mild motion blur`, `shallow depth of field`, `lens bloom`, `visible skin texture`, `natural pores`.
- **Avoid:** `ultra-realistic`, `8k`, `masterpiece`, `trending on artstation`. These are noise on modern models.

---

## 4. Using Reference Images (input images)

Nano Banana 2 can mix up to **14 reference images** in a single prompt. Use them for anything you need to stay faithful: garments, faces, props, mood.

### Golden rules
1. **Always reference your inputs by number** in the prompt.
   `"Using input image 1 for the hoodie (keep sparkle wings identical). Using input image 2 as the model's face."`
2. **Describe what to keep vs. what to change.**
   `"Keep the garment's wing pattern, silver sparkle, and cut identical. Change the environment and model."`
3. **Describe the garment in words even if it's in the reference** — belt-and-suspenders. The model grounds better.
4. **For character consistency**, build a reference sheet: same model front / side / back / 3⁄4 → feed all four as inputs when you need a campaign series.

### Clothing-specific reference template
```
Using input image 1 as the garment reference. Keep the garment's cut, color,
fabric texture, and graphic details identical. The garment must look naturally
fitted on the model, with consistent lighting and shadow. Do not alter the
garment's design. Only change the model, pose, and environment.
```

---

## 5. UGC Image Prompts — Deep Dive

### What makes UGC work

The #1 mistake is treating UGC like product photography. UGC converts because it feels *real*, *casual*, and *unpolished*. Your prompt has to actively fight the model's tendency to produce "perfect" images.

**UGC is a look, not a quality level.** You're engineering specific imperfections.

### The UGC checklist — always include
- [ ] `Shot on iPhone` (or equivalent phone camera language)
- [ ] A realistic reason the photo was taken (mirror selfie, getting ready, on the way out, trying on)
- [ ] Natural, imperfect framing (off-center, cropped hand, slight tilt)
- [ ] Authentic environment (bedroom, street, car, café) with lived-in props
- [ ] Natural light source (window, lamp, streetlight) — not studio
- [ ] One "tell" of phone authenticity: visible thumb, phone reflection in mirror, lens flare, slight grain

### UGC angle catalog (pick one per shot)

| Angle | When to use | Prompt snippet |
|-------|-------------|----------------|
| **Mirror selfie** | Show outfit head-to-toe, classic Gen-Z proof of fit | `Full body mirror selfie, phone partially covering face, slight flash reflection in the mirror` |
| **Extended arm selfie** | Face + upper outfit, high intimacy | `Extended-arm selfie, slight high angle, thumb visible in lower-left corner of frame` |
| **Over-the-shoulder back shot** | Hero shot for anything with a back graphic (critical for wing-hoodies) | `Friend-shot from behind as she walks ahead, showing the back of the hoodie, candid pace` |
| **Getting-ready bathroom shot** | Intimate, relatable | `Bathroom mirror selfie, morning light, hair half-done, phone at chest level` |
| **Car rearview / passenger seat** | Day-in-the-life | `Seated in a car passenger seat, belt diagonal across frame, golden afternoon sun through the windshield` |
| **Dressing room** | Try-on haul vibe | `Dressing room mirror, fluorescent overhead light, slight tilt, hand tugging the hoodie` |
| **Outdoor candid** | Friend caught the shot | `Candid street shot, slightly blurred motion, she's mid-walk, looking off-camera` |

### UGC settings catalog

- **Bedroom** — unmade bed, fairy lights, clothes on a chair, posters, laptop on bed.
- **Bathroom** — steam on mirror, skincare on counter, soft overhead light.
- **Urban street** — cobblestone, graffiti wall, crosswalk, neon signage, wet pavement at night.
- **Parisian apartment** — tall windows, parquet floor, molding, café curtains.
- **Metro / public transport** — seated, window reflection, fluorescent light.
- **Café / bar** — condensation on a glass, low warm light, bokeh of other patrons.
- **Rooftop** — skyline background, golden hour, messy hair in wind.

### UGC mood modifiers
`Casual`, `bored main-character`, `quiet confidence`, `candid laughter`, `mysterious stare`, `half-smile`, `looking off-camera`, `caught mid-movement`, `unposed`, `zero-effort cool`.

### UGC lighting bank
- `Warm bedside lamp + blue screen glow from phone`
- `Soft window light from camera right, overcast afternoon`
- `Golden hour backlight through blinds`
- `Neon red shop signage bouncing on her face, night`
- `Car headlight flare, street at night`
- `Flash-on-camera, high contrast, party aesthetic`
- `Fluorescent mall lighting, slight green cast`

### UGC anti-patterns — NEVER include
- Studio lighting, seamless backdrops, ring light halos in eyes.
- Perfect symmetrical composition.
- Over-retouched skin. Keep pores, texture, tiny blemishes.
- Catalog poses (hand on hip, full smile to camera).
- "Influencer holding product at eye level" cliché — unless that's the exact brief.

### UGC prompt — full example

```
9:16. Full-body mirror selfie of a 20-year-old Parisian girl with wet-look
dark hair, wearing a black oversized hoodie with silver sparkle wings on
the back (visible because she's twisting slightly sideways to catch the
reflection). She's holding an iPhone at chest level, flash on, the flash
reflection visible in the mirror. Messy bedroom behind her: unmade bed with
grey sheets, a pile of clothes on a chair, fairy lights on the wall, one
open Diptyque candle on the nightstand. Warm bedside lamp + cool flash mix.
Shot on iPhone, slight grain, natural framing slightly off-center, phone
partially covering her face. Mood: quiet confidence, zero-effort cool.
Using input image 1 for the hoodie — keep the sparkle wings identical.
```

---

## 6. Ad Shot Prompts — Deep Dive

### What makes an ad shot work

Ad shots swap authenticity for **direction**. You're now the creative director, not the customer. Every element is chosen on purpose: lighting setup, pose, wardrobe, set design, color grade.

Ad shots need to communicate **one idea clearly** — a hero product, a mood, a season — in a single glance.

### The ad shot checklist — always include
- [ ] Explicit **shot type** (full body / three-quarter / detail)
- [ ] Explicit **lighting setup** (named like a DP would)
- [ ] Explicit **lens language** (portrait 85mm / cinematic 35mm / wide 24mm)
- [ ] Explicit **composition rule** (centered, rule-of-thirds, negative space left)
- [ ] Color palette or grade (`cool cyan grade`, `warm Kodak Portra palette`)
- [ ] Background / set design (editorial, minimal, location, studio)
- [ ] Wardrobe styling beyond the hero piece (shoes, jewelry, hair, makeup)

### Ad shot types (pick one)

| Type | Purpose | Example direction |
|------|---------|-------------------|
| **Editorial hero** | Magazine-style campaign image | `Editorial hero, full body, model against a raw concrete wall, 35mm, cool grade, negative space right for copy` |
| **E-commerce on-model** | Clean product visibility for PDP | `Three-quarter studio shot, model front-facing, soft seamless grey backdrop, diffused key light, 85mm, even exposure, no deep shadow` |
| **Detail / macro** | Fabric, sparkle, embellishment | `Macro detail of the silver sparkle wing embroidery, raking side light to reveal texture, shallow depth of field` |
| **Lifestyle campaign** | Mood + location, story-driven | `Cinematic wide shot, model walking across empty cobblestone street at dawn, backlit mist, 35mm film grain` |
| **Flat lay** | Collection grid, Pinterest | `Flat lay, black hoodie folded center, silver chain, perfume bottle, dried flowers, overhead shot, soft single key light` |

### Ad lighting setups (name them explicitly)

- `Three-point softbox setup — key light 45° camera right, fill left, rim light behind` — clean catalog.
- `Chiaroscuro high-contrast lighting, single hard key, deep falloff` — dramatic editorial.
- `Butterfly lighting, overhead diffused` — beauty/close-up.
- `Rim-light only with cool blue background bounce` — night editorial.
- `Golden hour backlight with lens flare` — campaign lifestyle.
- `Blue hour ambient + single warm practical light` — mood / mystery.
- `Ring-light flat frontal lighting` — pop / hyper-clean, ecom feel.

### Composition vocabulary
- `Negative space on the left for copy overlay`
- `Centered symmetrical composition`
- `Rule-of-thirds, subject on right third`
- `Low-angle heroic framing`
- `Tight crop on the shoulder and neckline`
- `Full-frame back shot, wings dead-center`

### Color grade language
- `Cool desaturated grade, teal shadows, neutral highlights`
- `Warm filmic grade, amber highlights, green shadows (Portra 400 look)`
- `High-contrast black & white, grain visible`
- `Monochrome silver/grey palette, cold blue undertones`

### Ad shot prompt — full example

```
4:5. Editorial hero shot of a Gen-Z girl with slicked-back wet-look hair
wearing a black oversized hoodie with silver sparkle wings on the back.
She stands with her back to camera, looking slightly over her right shoulder,
wings fully visible and catching the light. Background: raw concrete wall,
Parisian underground parking, minimal props. Lighting: single hard key
light from camera right at 60°, cool rim light separating her silhouette
from the wall, Chiaroscuro contrast. Shot on 85mm lens, shallow depth of
field, cool desaturated grade with silver sparkle highlights picking up
the light. Negative space on the left third for campaign copy. Mood:
mysterious, rebellious, high-fashion streetwear campaign.
Using input image 1 for hoodie identity — keep the wing pattern and
sparkle texture identical.
```

---

## 7. Character & Model Consistency

For a campaign series where the same model appears across multiple shots:

1. **Generate a reference sheet once** — same model, same styling, 4 views: front, three-quarter, side, back. Save these images.
2. **Feed 2–4 of those images as inputs** in every subsequent prompt.
3. **Lock the description** — keep a single text block and paste it verbatim in every prompt:
   ```
   Model: 22-year-old Parisian Gen-Z girl, slicked-back wet-look dark brown
   hair, pale skin with natural freckles, small silver hoop earrings, thin
   silver chain, minimal makeup with cool-toned lip. Height 1.72m, slender build.
   ```
4. **Change only scene, pose, and light** — never re-describe the model.

---

## 8. Garment Fidelity (critical for clothing)

Clothing brands live or die on the garment looking correct. Extra care:

- **Describe the garment in words** even if you provide a reference image.
- **Call out every signature detail** — graphic placement, color, fabric, cut, hood shape, sleeve length.
- **Specify placement of back graphics explicitly** — `"wings dead-centered between shoulder blades, extending from shoulder to mid-back"`.
- **Use back shots and ¾ back angles** to feature back graphics. A front-only shot wastes the hero detail.
- **Lock materials** — `brushed cotton fleece`, `heavyweight 400gsm`, `structured cotton twill`, `silver metallic embroidery thread`.
- **If the garment is oversized** — say so, describe how it fits (`hem at mid-thigh`, `sleeves covering half the hand`).

---

## 9. Common Mistakes — Anti-Patterns

| Mistake | Why it fails | Fix |
|---------|--------------|-----|
| Keyword spam (`4k, 8k, masterpiece, trending`) | Noise on modern models | Delete. Use plain description. |
| Vague subject (`a girl`) | Model outputs generic stock-photo default | Specify age, styling, vibe, features |
| No lighting direction | Model defaults to bland even light | Always name the lighting source / setup |
| No shot type | Model defaults to centered waist-up | Always specify shot type and angle |
| UGC prompt that reads like a Vogue shoot | Feels fake | Inject imperfection language |
| Ad prompt that reads like UGC | Feels cheap | Use director vocabulary |
| No reference call-out | Product drift | Always include `"Using input image 1 for [X]"` |
| Too many subjects / props | Cluttered frame | Max 1 model + 2–3 props |
| Overly long paragraphs | Model loses the thread | Stay under ~120 words; front-load priorities |

---

## 10. Ready-to-Use Templates

### Template A — UGC mirror selfie
```
9:16. Full-body mirror selfie of [SUBJECT — age, vibe, hair, skin],
wearing [GARMENT — name, color, signature detail]. [POSE — how they
twist to show the garment]. [PROP — phone held at X level, flash on/off].
Background: [ENVIRONMENT — bedroom / bathroom / dressing room with
2–3 specific lived-in props]. Lighting: [natural light source + one
secondary source]. Shot on iPhone, slight grain, framing slightly
off-center, [one "tell" of authenticity]. Mood: [2–3 mood words].
Using input image 1 for [GARMENT], keep details identical.
```

### Template B — UGC candid outdoor
```
9:16. [SHOT TYPE] of [SUBJECT], wearing [GARMENT]. [CANDID ACTION —
walking, turning, looking away]. Setting: [LOCATION with atmosphere
and 2 specific details]. [NATURAL LIGHT DESCRIPTION]. Shot on iPhone,
mild motion blur, natural imperfections, [lens flare / grain / phone
tell]. Mood: [caught-in-the-moment descriptor].
Using input image 1 for [GARMENT].
```

### Template C — Editorial ad hero
```
[4:5 or 9:16]. Editorial hero shot of [MODEL DESCRIPTION] wearing
[GARMENT — spell out every signature detail]. [POSE — specific,
direction-led]. Background: [SET DESIGN — location or studio with
materials named]. Lighting: [NAMED SETUP — e.g., single hard key
camera right, Chiaroscuro contrast]. Shot on [LENS]. [COLOR GRADE].
[COMPOSITION — e.g., negative space on left]. Mood: [campaign
adjectives]. Using input image 1 for [GARMENT], keep [specific
signature details] identical.
```

### Template D — E-commerce on-model (PDP-ready)
```
4:5. Three-quarter studio shot of [MODEL] wearing [GARMENT], front-
facing, neutral pose, arms relaxed. Background: seamless [COLOR]
backdrop. Lighting: three-point softbox setup, soft diffused, even
exposure, no deep shadow. Shot on 85mm portrait lens, medium depth
of field. Garment clearly visible, cut and fabric accurate. Color
grade: neutral, true-to-color. Using input image 1 for [GARMENT]
identity.
```

### Template E — Back-graphic hero (for wing-hoodies, etc.)
```
4:5. [SHOT TYPE — medium or full body] back shot of [MODEL] wearing
[GARMENT]. She stands with her back to camera, [HEAD DIRECTION —
looking over shoulder / forward / up]. The [BACK GRAPHIC] is dead-
centered between the shoulder blades and fully visible. Setting:
[ENVIRONMENT]. Lighting: [setup that highlights the back graphic —
e.g., raking side light picks up sparkle]. Shot on [LENS].
Mood: [adjectives]. Using input image 1 — keep the [back graphic
details] identical.
```

### Template F — Detail / macro shot
```
1:1. Extreme close-up / macro detail shot of the [SIGNATURE DETAIL —
sparkle wing embroidery, logo, stitch]. Shallow depth of field,
[raking side light / overhead soft light] revealing fabric texture
and material depth. Shot on [macro lens / 100mm]. Background fully
out of focus. Using input image 1 for reference — keep texture,
color, and detail identical.
```

---

## 11. Prompt QA Checklist — before you generate

Run this mental pass on every prompt before hitting generate:

- [ ] Aspect ratio at the start?
- [ ] Subject described with age / vibe / styling (not just "a girl")?
- [ ] Garment described in words AND referenced via input image?
- [ ] Specific pose / action (not "posing")?
- [ ] Specific environment with 2–3 named props?
- [ ] Lighting source named (not just "lit")?
- [ ] Shot type + angle specified?
- [ ] Lens / camera language?
- [ ] Mood words (2–3 max)?
- [ ] For UGC: at least one imperfection tell?
- [ ] For ads: at least one director-vocabulary element (lighting setup, color grade, composition rule)?
- [ ] Under ~120 words?
- [ ] No keyword spam (`4k`, `8k`, `masterpiece`)?

If all checked — generate. If not — the fix takes 30 seconds and saves 10 generations.

---

## Sources

- [Ultimate prompting guide for Nano Banana — Google Cloud](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)
- [Nano Banana Pro prompting tips — Google Blog](https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/)
- [Ultimate Nano Banana Pro Prompting Guide — Atlabs AI](https://www.atlabs.ai/blog/the-ultimate-nano-banana-pro-prompting-guide-mastering-gemini-3-pro-image)
- [Best Nano Banana 2 Prompts — eWeek](https://www.eweek.com/news/best-nano-banana-2-prompts-gemini-3-1-flash-image/)
- [AI Prompting Guide for UGC Content Creators — AdLibrary](https://adlibrary.com/guides/ai-prompting-guide-ugc-content-creators)
- [UGC Ad Examples for Apparel — EzUGC](https://www.ezugc.ai/ugc-ad-library/apparel-ugc-video-ads)
- [Nano Banana Pro Character Consistency Guide — prompting.systems](https://prompting.systems/blog/nano-banana-pro-character-consistency-guide)
- [Fashion Product Photography Prompts — Banana Batch](https://bananabatch.com/blogposts/fashion-product-photography-prompts.html)
