# Creative Content Engine + Blotato

A ready-to-use AI agent template for creating visual ad content at scale. Generate images, build campaigns, and schedule social media posts — all from a single AI conversation.

**Powered by:** [Claude Code](https://claude.ai/claude-code) + [Blotato](https://blotato.com)

---

## What's Inside

| Folder | What It Does |
|--------|-------------|
| `.claude/` | Agent brain — the instructions, references, and workflows that make your AI assistant smart |
| `references/` | Your config, docs, and media files (product images go in `inputs/`) |
| `tools/` | Python scripts that handle image generation, Airtable, and file hosting |

### References (`.claude/references/`)
- **Blotato Best Practices** — How to upload media, generate captions, schedule posts, and handle platform-specific requirements
- **30-Day Campaign** — Create a full 30-day marketing campaign: brand discovery → content calendar → AI image generation → auto-scheduling
- **Modal Deployment** — Deploy automated pipelines to the cloud with [Modal.com](https://modal.com) (serverless, pay-per-use)

### Tools (`tools/`)
- **Image Generation** — Generate images with Nano Banana 2 via fal.ai (default) or Google AI Studio
- **Airtable Integration** — Use Airtable as your content review hub
- **Provider System** — Extensible architecture for adding new AI providers

---

## Quick Start

### 1. Open this folder in Claude Code

Open this folder as a workspace in [Claude Code](https://claude.ai/claude-code).

### 2. Blotato MCP Server

The Blotato MCP server is pre-configured in `.claude/settings.json`. Just make sure your `BLOTATO_API_KEY` environment variable is set (see step 3).

### 3. Set Up API Keys

1. Copy `references/.env.example` to `references/.env`
2. Fill in your API keys:
   - **`FAL_KEY`** — From [fal.ai/dashboard/keys](https://fal.ai/dashboard/keys) (for image generation + file hosting)
   - **`GOOGLE_API_KEY`** — Free from [aistudio.google.com/apikey](https://aistudio.google.com/apikey) (alternative provider)
   - **`AIRTABLE_API_KEY`** — From [airtable.com/create/tokens](https://airtable.com/create/tokens) (for content management)
   - **`AIRTABLE_BASE_ID`** — From your Airtable base URL
   - **`BLOTATO_API_KEY`** — From [my.blotato.com](https://my.blotato.com) → API settings

### 4. Install Python Dependencies

```
pip install -r tools/requirements.txt
```

### 5. Create Your Airtable Table

Create a table called **Content** in your Airtable base. The full schema is listed in `.claude/CLAUDE.md`.

### 6. Connect Your Social Accounts in Blotato

Head to [my.blotato.com](https://my.blotato.com) and connect the social media accounts you want to post to (Instagram, TikTok, YouTube, LinkedIn, etc.).

### 7. Start Creating!

Open Claude Code and try:

- **Quick post:** *"Hey, post this image to Instagram and TikTok"* (drop an image in `references/inputs/`)
- **Schedule posts:** *"Schedule these 3 images across the week — one today, one tomorrow, one in two days"*
- **Full campaign:** *"Let's create a 30-day marketing campaign for my product"*

---

## What You Can Do

| Level | Demo | What It Does |
|-------|------|-------------|
| **1** | Multi-platform post | Post a single piece of media to multiple platforms in one command |
| **1** | Scheduled posting | Stagger posts across days/weeks with automatic scheduling |
| **2** | 30-day campaign | Full brand discovery → image generation → auto-scheduling pipeline |
