# Blotato Best Practices

When tasked with posting via Blotato, adhere to these best practices for high-quality, directly hosted content.

---

## 1. Contextual Caption Generation

Never post a generic, default caption. How you generate the caption depends on the media type.

### For Images
1. Use the Read tool on the image path to view it.
2. Analyze the aesthetics, tone, setting, and subjects of the image.
3. Write a high-quality, engaging caption tailored to the specific content, including relevant emojis, hashtags, and a clear call-to-action.

### For Videos
You cannot visually analyze video files — the Read tool does not support `.mp4` and similar video formats.

Instead, follow this fallback flow:
1. **Check for a brand file first.** Look for any `*_BRAND.md` file in the `references/` folder. If one exists, read it and use the brand voice, tone, and audience to craft the caption.
2. **If no brand file exists, ask the user.** Prompt them for a quick description of what's in the video.
3. **Use whatever context is available.** The filename, the user's request, any accompanying notes, and the target platforms all provide clues.
4. **Tailor to each platform:**
   - **Instagram Reels**: Emoji-rich, hook-first, 3-5 hashtags, call-to-action
   - **TikTok**: Casual, trend-aware, shorter, 2-3 hashtags max
   - **YouTube Shorts**: Descriptive title (via `title` field), minimal caption, keyword-focused

---

## 2. Getting Media Into Blotato

Blotato needs a **URL** for any media you want to post. How you get that URL depends on where the media currently lives.

### Decision Logic (FOLLOW THIS ORDER)

```
Does the media already have a public URL?
  (e.g., Airtable attachment, fal.ai CDN, any web URL)
  -> YES: Pass the URL directly to mediaUrls (Method 0)
  -> NO (it's a local file only):
      -> Upload via fal.ai (Method A)
      -> Or use Blotato base64 upload (Method B) as fallback
```

---

### Method 0: Direct URL Passthrough (PREFERRED)

Blotato's `mediaUrls` parameter accepts any publicly accessible URL. Blotato fetches the image/video immediately when the post is submitted, then stores it on their own servers. This means even temporary URLs work — including Airtable CDN links and fal.ai CDN URLs.

**When to use:**
- Images from Airtable's `Generated Image 1` attachment field
- fal.ai CDN URLs
- Any other public image/video URL from the web

**Example (Airtable -> Blotato, no upload):**
```python
record = get_records("AND({Index}=59)")[0]
img_url = record['fields']['Generated Image 1'][0]['url']
caption = record['fields']['Caption']

mcp_blotato_blotato_create_post(
    accountId="...",
    platform="instagram",
    text=caption,
    mediaUrls=[img_url],
    scheduledTime="2026-03-01T23:00:00Z"
)
```

**Why temporary URLs are fine:** Blotato grabs the image the moment you submit. Even if the URL expires later, Blotato already has the image stored. So scheduling a post for next week with a temporary URL works perfectly.

**The only risk:** If the URL is already expired or invalid at the time of submission, the post will fail. Always use fresh URLs — don't cache Airtable URLs across sessions.

---

### Method A: fal.ai Upload (for Local Files)

Use when you have a local file with no existing public URL.

```python
python -c "
import sys; sys.path.insert(0, '.')
from dotenv import load_dotenv; load_dotenv('references/.env')
from tools.fal_upload import upload_reference
url = upload_reference('references/inputs/video.mp4')
print(f'URL: {url}')
"
```

For multiple files:
```python
python -c "
import sys; sys.path.insert(0, '.')
from dotenv import load_dotenv; load_dotenv('references/.env')
from tools.fal_upload import upload_references
urls = upload_references(['references/inputs/v1.mp4', 'references/inputs/v2.mp4'])
for u in urls: print(u)
"
```

---

### Method B: Blotato Base64 Upload (Fallback)

Only use when fal.ai is unavailable. Uploads the file to Blotato's `https://backend.blotato.com/v2/media` endpoint using base64 encoding.

**Downsides:** Base64 increases file size by ~33% and can struggle with large files (50MB+).

**Steps:**
1. Read the local file and encode it in base64
2. Format the `url` body field with the correct data URI scheme
3. POST to `https://backend.blotato.com/v2/media` with the API key in the `blotato-api-key` header
4. Extract the public URL from the JSON response
5. Pass that URL to `mediaUrls` in `mcp_blotato_blotato_create_post`

### MIME Types
| Extension | Data URI Prefix |
|-----------|----------------|
| `.jpg`/`.jpeg` | `data:image/jpeg;base64,` |
| `.png` | `data:image/png;base64,` |
| `.gif` | `data:image/gif;base64,` |
| `.mp4` | `data:video/mp4;base64,` |
| `.mov` | `data:video/quicktime;base64,` |
| `.webm` | `data:video/webm;base64,` |

**CRITICAL:** Using the wrong MIME type will cause silent failures or corrupt uploads.

```python
python -c "
import sys, base64, requests, os
sys.path.insert(0, '.')
from dotenv import load_dotenv; load_dotenv('references/.env')

path = 'references/inputs/image.jpg'
mime = 'image/jpeg'
with open(path, 'rb') as f:
    b64 = base64.b64encode(f.read()).decode()
data_uri = f'data:{mime};base64,{b64}'
resp = requests.post('https://backend.blotato.com/v2/media',
    headers={'blotato-api-key': os.getenv('BLOTATO_API_KEY')},
    json={'url': data_uri})
print(resp.json()['url'])
"
```

---

### Known Gotchas

1. **Always try URL passthrough first (Method 0).** Don't download-and-reupload media that already has a public URL.
2. **Airtable URLs are temporary but that's OK.** They expire after a few hours, but Blotato grabs them instantly. Just don't cache them across sessions.
3. **File size limit.** Base64 encoding increases file size by ~33%. Files under ~10 MB work fine. For very large videos (50MB+), use fal.ai upload instead.
4. **Batch uploads can be slow.** Each upload takes 30-90 seconds depending on file size. For 3+ files, expect several minutes.

---

## 3. Platform-Specific Posting Requirements

When posting the same media to multiple platforms, each platform has different required fields. Always call `mcp_blotato_blotato_list_accounts` first.

| Platform | Key Required Fields |
|----------|-------------------|
| **Instagram** | `mediaType` must be `"reel"` for videos |
| **TikTok** | `privacyLevel`, `disabledComments`, `disabledDuet`, `disabledStitch`, `isBrandedContent`, `isYourBrand`, `isAiGenerated` — all required |
| **YouTube** | `title` (required), `privacyStatus`, `shouldNotifySubscribers` |
| **Twitter** | No extra fields needed |
| **LinkedIn** | Optional `pageId` for company pages |

### TikTok Defaults (for non-branded, AI-generated content)
```
privacyLevel: "PUBLIC_TO_EVERYONE"
disabledComments: false
disabledDuet: false
disabledStitch: false
isBrandedContent: false
isYourBrand: false
isAiGenerated: true
```

---

## 4. Scheduling Timezone Quick Reference

Blotato's `scheduledTime` field requires **ISO 8601 UTC** format (e.g., `2026-02-24T01:00:00Z`). When a user asks to schedule at a local time, convert to UTC:

| City / Zone | UTC Offset | 12:00 PM local -> UTC |
|-------------|-----------|---------------------|
| **Paris (CET)** | UTC+1 | `11:00:00Z` |
| **Paris (CEST)** | UTC+2 | `10:00:00Z` |
| **London (GMT)** | UTC+0 | `12:00:00Z` |
| **New York (EST)** | UTC-5 | `17:00:00Z` |
| **Los Angeles (PST)** | UTC-8 | `20:00:00Z` |

**Tip:** The user's current local time offset tells you how to convert directly.

---

## 5. Post Status Polling (MANDATORY)

**HARD RULE: After submitting a post via `mcp_blotato_blotato_create_post`, you MUST poll until every post reaches a terminal state (`published`, `scheduled`, or `failed`). NEVER stop while a post is still `in-progress`.**

### Polling Procedure

1. After submitting posts, immediately call `mcp_blotato_blotato_get_post_status` for each post.
2. If any post is still `in-progress`, wait ~30 seconds, then poll again.
3. Repeat until every post has reached a terminal state.
4. Report the final results:
   - `published` -> report public URL
   - `scheduled` -> report scheduled time
   - `failed` -> report error message

### Timing Guide
- **Images** typically resolve in 10-20 seconds.
- **Videos** can take 1-5 minutes due to platform transcoding.
- Maximum polling duration: **10 minutes**. If still `in-progress` after that, inform the user with submission IDs.

**The user should NEVER have to ask "is it done yet?" — you proactively track it and tell them.**
