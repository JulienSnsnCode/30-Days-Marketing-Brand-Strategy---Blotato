# 30-Day Marketing Campaign Workflow

This workflow creates a complete 30-day content calendar with unique AI-generated images and brand-voice captions, then schedules them one-per-day on autopilot via Blotato.

---

## Prerequisites

- Blotato account connected with at least one social media platform
- `BLOTATO_API_KEY` set in `.env`
- Airtable configured (API key, base ID, Content table created)
- A `references/[brandname]_BRAND.md` file (created in Phase 1 if it doesn't exist)

---

## Phase 1: Brand Discovery

**Goal:** Create a `references/[brandname]_BRAND.md` file that captures the brand's voice, values, audience, and visual identity.

### Option A: Interview Method

If no brand.md exists yet, conduct a deep-dive interview. Ask the user these questions one at a time:

**Round 1 — Identity**
1. "What does your brand actually DO — in one sentence, like you're telling a stranger at a bar?"
2. "Who is the ONE person you're really talking to? Not a demographic — give me a real person."
3. "If your brand were a person at a dinner party, how would they talk?"

**Round 2 — Values & Differentiation**
4. "What do you believe that most people in your industry would disagree with?"
5. "What's the FEELING you want someone to have after consuming your content?"
6. "Name 3 brands or creators whose style you admire — and tell me WHY."

**Round 3 — Visual & Content Identity**
7. "Describe your ideal aesthetic in 3 words."
8. "What content pillars do you keep coming back to? The 3-5 topics you could talk about forever?"
9. "What does your brand NEVER do?"

**Round 4 — Goals & Platform**
10. "What platforms are you focusing on, and what does success look like in 30 days?"

After the interview, write `references/[brandname]_BRAND.md`.

### Option B: Content Analysis Method

If the user provides existing content (posts, videos, images, website):
1. Analyze the content for voice, themes, patterns
2. Study visual patterns (color palette, photography style, typography)
3. Synthesize into brand.md

### Brand.md Template

```markdown
# [Brand Name] — Brand Voice & Style Guide

## Who We Are
- One-sentence mission
- Core product/service

## Target Audience
- **The Person:** [specific archetype]
- **Their Pain:** What keeps them up at night
- **Their Desire:** What transformation they want

## Tone & Voice
| Attribute | Description |
|-----------|-------------|
| Formality | [e.g., Professional-casual] |
| Energy    | [e.g., High-energy, calm authority] |
| Humor     | [e.g., Witty one-liners, no humor] |

### What We NEVER Do
- [Off-limits tones, topics, styles]

## Visual Identity
- **Aesthetic:** [3 words]
- **Photography Style:** [e.g., lifestyle, studio, UGC-style]

## Content Pillars
1. [Pillar 1]
2. [Pillar 2]
3. [Pillar 3]

## Inspirations
- [Brand/Creator 1] — what we take from them
```

---

## Phase 2: Create the 30-Day Content Calendar in Airtable

**Goal:** Create 30 records in Airtable — each with a unique Image Prompt, Caption, and Scheduled Date. The user reviews everything BEFORE any images are generated.

### Step 2.1: Read the Brand File

Read `references/[brandname]_BRAND.md` to understand the brand's voice, audience, pillars, and visual style.

### Step 2.2: Upload Reference Images

Upload the product reference image(s) to fal.ai so they can be attached to every Airtable record:

```python
python -c "
import sys; sys.path.insert(0, '.')
from dotenv import load_dotenv; load_dotenv('references/.env')
from tools.fal_upload import upload_references
ref_urls = upload_references(['references/inputs/product.jpg'])
print('Reference URLs:', ref_urls)
"
```

### Step 2.3: Plan the 30 Posts

Design 30 unique posts that:
1. **Rotate through content pillars** — don't stack the same topic multiple days in a row
2. **Mix image types** across the 30 days:
   - UGC / Selfie (~8 posts)
   - Studio Hero Shot (~7 posts)
   - Close-up Detail (~5 posts)
   - Urban Lifestyle (~5 posts)
   - CGI/World-Building (~3 posts)
   - Flat Lay / Product (~2 posts)
3. **Follow a weekly rhythm**
4. **Write brand-voice captions** with emojis, hashtags, and CTAs

### Step 2.4: Create 30 Airtable Records

Use `create_records_batch` to create all 30 records. Each record gets:

```python
{
    "Index": start_index + i,
    "Ad Name": "Brand - Day 1 - UGC Selfie",
    "Product": "Product Name",
    "Reference Images": [{"url": ref_url}],
    "Image Prompt": "9:16. A young man in a dark bedroom mirror selfie...",
    "Image Model": "Nano Banana 2",
    "Image Status": "Pending",
    "Caption": "Full tactical. Zero compromises\n\n#darkwear #techwearfit",
    "Scheduled Date": "2026-02-25T10:00:00+01:00",
}
```

**IMPORTANT:** Increment `Scheduled Date` by 1 day for each record.

### Step 2.5: Review Checkpoint

**STOP and tell the user to review everything in Airtable.**

Show a summary of image type distribution, sample captions, and the date range. **Do NOT proceed to image generation until the user approves.**

---

## Phase 3: Generate All 30 Images

**Goal:** Generate unique images for each of the 30 Airtable records using Nano Banana 2 via fal.ai.

### Step 3.1: Cost Estimate

Before generating, show the cost:
- **30 images x $0.08 each = ~$2.40 total** (Nano Banana 2 via fal.ai, 1K)
- **2 variations per record = 60 images total = ~$4.80** (if doing 2 variations)

Ask the user which option they prefer.

### Step 3.2: Generate Images

```python
import sys; sys.path.insert(0, '.')
from dotenv import load_dotenv; load_dotenv('references/.env')
from tools.airtable import get_pending_images
from tools.image_gen import generate_batch

records = get_pending_images()
results = generate_batch(
    records,
    reference_paths=["references/inputs/product_image.jpg"],
    model="nano-banana-2",
    provider="fal",
    num_variations=1,
)
```

This will:
1. Read all records with `Image Status = "Pending"` from Airtable
2. Generate an image for each record using its `Image Prompt`
3. Generated images are returned with CDN URLs directly from fal.ai
4. Attach the image URL back to the Airtable record
5. Update `Image Status` to `"Generated"`

### Step 3.3: Review Checkpoint

After generation, tell the user to check Airtable. They should mark images as 'Approved' or 'Rejected'. **Do NOT proceed to scheduling until confirmed.**

---

## Phase 4: Schedule All 30 Posts via Blotato

**Goal:** Take approved images and captions from Airtable and schedule one post per day via Blotato.

### Step 4.1: Confirm Schedule Settings

Ask the user which platform and post time to use. Show connected accounts from `mcp_blotato_blotato_list_accounts`.

### Step 4.2: Read Approved Records

```python
from tools.airtable import get_records
records = get_records("{Image Status} = 'Approved'")
```

### Step 4.3: Schedule Posts

For each record, get the image URL and schedule via Blotato:

```
mcp_blotato_blotato_create_post(
    accountId: "...",
    platform: "instagram",
    text: record["Caption"],
    mediaUrls: [image_url],
    scheduledTime: record["Scheduled Date"]
)
```

Follow the polling procedure from `.claude/references/blotato-best-practices.md`.

### Step 4.4: Log Results

Save to `references/outputs/schedule_log.md`:

```markdown
| Day | Date | Platform | Status |
|-----|------|----------|--------|
| 1   | Feb 25 | instagram | Scheduled |
| ... | ...  | ...      | ...    |
```

### Step 4.5: Final Summary

Present: total posts scheduled, date range, post time, platform, images generated.

---

## Key Rules

1. **Brand.md is mandatory** — never generate content without understanding the brand first
2. **Airtable is the review hub** — all prompts, captions, and images live in Airtable for review
3. **User approves at every checkpoint** — Airtable review, image review, schedule confirmation
4. **Cost transparency** — show estimated costs before any generation
5. **Use Nano Banana 2 via fal.ai** — the default image model for campaigns
6. **Track everything** — schedule log saved to `references/outputs/schedule_log.md`
7. **Platform-specific adjustments** — see `.claude/references/blotato-best-practices.md`
8. **Caption quality** — every caption must match the brand voice, include emojis, hashtags, and a CTA
9. **Image variety** — rotate through image styles so the feed doesn't look repetitive
10. **Scheduling timezone** — always use the user's timezone. Convert using the offset from their metadata.
11. **Airtable batch limits** — records are created in batches of 10 (handled automatically)
