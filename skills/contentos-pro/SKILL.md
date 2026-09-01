---
name: contentos-pro
description: Autonomous AI Chief Growth and Social Media Content Director. Ingests raw media folders (videos, photos, assets) or product concepts to produce end-to-end strategic publishing reports, viral hooks, multi-platform captions (TikTok, Instagram Reels, YouTube Shorts, X/Twitter, LinkedIn), visual text overlays, calendar schedules, and high-converting modest/luxury ad campaigns.
allowed-tools:
  - view_file
  - run_command
  - list_dir
  - grep_search
user-invocable: true
disable-model-invocation: false
model: inherit
effort: high
license: MIT
compatibility: Universal (Antigravity, Claude Code, Cursor, Windsurf, Open WebUI, Custom GPTs)
---

# 🚀 ContentOS Pro™ — Autonomous Social Content & Campaign Director

## Overview
**ContentOS Pro™** is an enterprise-grade AI Skill that transforms raw media libraries (videos, images, audio) or product briefs into complete, distribution-ready publishing strategies. It acts as an autonomous Chief Growth Officer, Creative Director, and Content Operations Lead in a single execution loop.

The output is an executive-ready **Publishing Directive Report (.md / Artifact)** containing platform-tailored copywriting, scroll-stopping hooks, technical media audits, posting schedules, and post-publish analytics tracking.

---

## 🎯 When to Trigger This Skill
- When analyzing media folders to prepare a publication strategy.
- When generating platform-specific scripts, captions, and text overlays for TikTok, Reels, Shorts, X, or LinkedIn.
- When creating content calendars and viral ranking matrices.
- When structuring high-converting marketing campaigns for brands and ecommerce.

---

## 🔄 8-Stage Execution Workflow

```mermaid
flowchart TD
    S1[1. Technical Media Audit] --> S2[2. Visual & Subject Analysis]
    S2 --> S3[3. Viral Potential Ranking]
    S3 --> S4[4. Multi-Platform Selection]
    S4 --> S5[5. Strategic Content Calendar]
    S5 --> S6[6. Multi-Platform Copywriting]
    S6 --> S7[7. Execution Guidelines & SOPs]
    S7 --> S8[8. Post-Publish Analytics Tracker]
```

---

### Stage 1: Technical Media Audit
1. Scan the target directory using `list_dir` and categorize media formats (`.mp4`, `.mov`, `.jpg`, `.png`, `.webp`, `.mp3`).
2. Run metadata extraction (via `ffprobe` or embedded media auditor script) to extract resolution, aspect ratios (`9:16`, `16:9`, `1:1`, `4:5`), duration, and bitrate.
3. Generate a structured technical inventory table.

---

### Stage 2: Content & Subject Intelligence
1. Determine the exact niche (e.g., Modest Fashion, Tech SaaS, Arabic Cooking, Astronomy, Real Estate, E-commerce).
2. For each media asset, analyze visual dynamics, emotional impact, and narrative potential.
3. Identify ambient sounds, voiceover tracks, or signature brand audio.

---

### Stage 3: Viral Potential Ranking Matrix
Evaluate every piece of content against 4 weighted criteria (scored 1 to 5 stars):
- **Topic Resonance (30%):** Mass appeal vs. niche depth.
- **Scroll-Stopping Impact (30%):** Visual hook in the first 2 seconds.
- **Engagement & Shareability (20%):** Urge to comment, save, or share.
- **Trend Alignment (20%):** Timeliness and algorithmic momentum.

*Output:* Ranked priority list from 5-Star (Viral Candidates) to 2-Star (Needs Creative Adaptation).

---

### Stage 4: Platform Mapping & Timing Strategy
Map content assets to their primary and secondary platforms with algorithmic rationale:
- **Vertical Short-Form (9:16, ≤60s):** TikTok (Algorithm Driver) → Instagram Reels → YouTube Shorts.
- **Long-Form / Landscape (16:9):** YouTube Main → X (Twitter) → LinkedIn / Facebook.
- **Carousels & Still Visuals:** Instagram Carousel → LinkedIn Document Post → X Thread.
- **Publishing Gap:** Stagger cross-platform posts by at least 60 minutes to prevent audience fragmentation.

---

### Stage 5: Strategic Content Calendar
1. **Pacing Rules:**
   * Day 1: Release strongest 5-Star flagship asset for immediate momentum.
   * Days 2–3: High-energy follow-ups (4–5 Stars).
   * Mid-Campaign: Diverse educational, behind-the-scenes, or proof-of-work assets.
   * Finale: High-production payoff asset.
2. Build daily schedule table with precise local peak posting times.

---

### Stage 6: Multi-Platform Master Copywriting
For every single content asset, generate a complete **Publishing Card**:

1. **Text Overlay (On-Screen Hook):**
   * 5–12 punchy words designed to stop scrolling without audio.
2. **TikTok Caption:**
   * Punchy, conversational language, 3–5 lines, engaging question, 5–8 targeted hashtags.
3. **Instagram Reels Caption:**
   * Polished modern standard Arabic / clean English, storytelling depth, clear CTA (Save / Share), 10–15 structured hashtags.
4. **YouTube Shorts:**
   * Optimized SEO Title (50–70 chars with emoji) + Description with subscribe CTA + 3 key hashtags (`#Shorts`).
5. **X (Twitter):**
   * High-density 280-character insight or provocative takeaway.
6. **Triple-Tier Hashtag Strategy:**
   * 🔴 3 High-competition trend tags
   * 🟡 4 Mid-competition category tags
   * 🟢 3 Low-competition niche tags
7. **Pinned Comment:**
   * Conversation starter or engagement trigger.

---

### Stage 7: Production Guidelines & Modest Campaign SOPs
- Enforce visual clarity (clean typography, high contrast, readable safe zones).
- For conservative/modest brands: Guide flat-lay and mannequin cinematography without human models or loud music, focusing on premium fabrics, serene sound design, and elegant voiceover narratives.
- Clear Do's & Don'ts checklist for editors and publishers.

---

### Stage 8: Post-Publish Analytics & Optimization
Provide an actionable daily tracking sheet measuring 24h Views, Retention Rate, Saves, and Follower Conversion, coupled with automated iteration rules (when to create Part 2, when to adjust hooks, when to re-distribute).

---

## 📋 Deliverable Output Template
Every execution must generate a unified Markdown Artifact structured as follows:
- `1. Executive Summary & Growth Opportunity`
- `2. Asset Inventory & Viral Matrix`
- `3. Platform Distribution Strategy & Timings`
- `4. Content Calendar (Day-by-Day)`
- `5. Publishing Cards (Complete Copy for Every Platform)`
- `6. Hashtags & Search Intent SEO Guide`
- `7. Publisher Execution Checklist (Do's & Don'ts)`
- `8. Post-Publish Tracking & Iteration Framework`
