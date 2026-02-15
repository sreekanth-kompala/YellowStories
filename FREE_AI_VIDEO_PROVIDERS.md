# Free AI Video Generation Providers

## Overview
This document lists FREE AI video generation platforms that can create cinematic 3D animated content for YellowStories.

---

## 1. Haiper AI ⭐ RECOMMENDED
**Website:** https://haiper.ai
**Cost:** Completely FREE
**Features:**
- Text-to-video generation
- Image-to-video animation
- Video repainting
- 2-4 second clips (can chain together)
- HD quality output
- No watermark

**API:**
- Status: Limited/Beta API access
- Alternative: Web automation possible

**Pros:**
- ✅ Completely free
- ✅ No credit card required
- ✅ Good quality for short clips
- ✅ Fast generation (1-2 minutes)

**Cons:**
- ❌ Short clips (need to chain multiple)
- ❌ Limited API access

---

## 2. Luma AI (Dream Machine)
**Website:** https://lumalabs.ai
**Cost:** FREE tier - 30 generations/month
**Features:**
- Text-to-video (5 seconds)
- Image-to-video
- Cinematic quality
- Smooth motion
- Good at understanding complex prompts

**API:**
- ✅ Official API available
- Free tier: 30 videos/month
- Paid: $29.99/month (unlimited)

**Pros:**
- ✅ Official API with good documentation
- ✅ High quality cinematic output
- ✅ Good prompt understanding
- ✅ Reliable and fast

**Cons:**
- ⚠️ Limited to 30 videos/month on free tier
- ⚠️ Requires API key signup

---

## 3. Leonardo.ai
**Website:** https://leonardo.ai
**Cost:** FREE tier - 150 tokens/day
**Features:**
- Image generation + Motion (Image-to-video)
- 4-second video clips
- Multiple animation styles
- Good for character animation

**API:**
- ✅ Official API available
- Free tier: 150 tokens/day (~15 videos)
- Video generation: ~10 tokens per video

**Pros:**
- ✅ Daily free credits refresh
- ✅ Good for consistent characters
- ✅ API documentation available
- ✅ Image + motion pipeline

**Cons:**
- ⚠️ Requires image generation first
- ⚠️ Limited daily quota

---

## 4. Pika Labs
**Website:** https://pika.art
**Cost:** FREE tier - Limited generations
**Features:**
- Text-to-video
- Image-to-video
- Video editing and effects
- 3-second clips

**API:**
- ⚠️ No official public API yet
- Discord bot available
- Web automation possible

**Pros:**
- ✅ High quality output
- ✅ Good motion understanding
- ✅ Active development

**Cons:**
- ❌ No official API (yet)
- ⚠️ Free tier limited
- ⚠️ Requires Discord integration

---

## 5. Genmo (Mochi-1) ⭐ OPEN SOURCE
**Website:** https://www.genmo.ai
**GitHub:** https://github.com/genmoai/mochi
**Cost:** FREE (open source model)
**Features:**
- Open source text-to-video model
- Can run locally or via Replicate
- Good for custom deployments

**API:**
- ✅ Can use via Replicate API
- ✅ Free credits on Replicate
- ✅ Can self-host for unlimited use

**Pros:**
- ✅ Completely open source
- ✅ No API limits if self-hosted
- ✅ Active community
- ✅ Can be fine-tuned

**Cons:**
- ⚠️ Requires GPU for local hosting
- ⚠️ More technical setup
- ⚠️ Quality varies

---

## 6. Stability AI (Stable Video Diffusion)
**Website:** https://stability.ai
**Cost:** FREE (open source)
**Features:**
- Image-to-video model
- Open source and free
- Can run locally

**API:**
- ✅ Available via Replicate
- ✅ Stability AI API (paid but cheap)
- ✅ Can self-host

**Pros:**
- ✅ Open source
- ✅ Good quality
- ✅ Flexible deployment

**Cons:**
- ⚠️ Image-to-video only (need image first)
- ⚠️ Requires GPU for local hosting

---

## 7. Replicate (Multiple Models)
**Website:** https://replicate.com
**Cost:** FREE credits + pay-per-use (very cheap)
**Features:**
- Hosts multiple video AI models
- Pay-as-you-go pricing
- API access to many models

**Available Models:**
- Zeroscope v2 (text-to-video)
- Stable Video Diffusion
- AnimateDiff
- Hotshot-XL

**API:**
- ✅ Official API
- ✅ Free credits for new users
- ✅ Very cheap pay-per-use
- ✅ No subscription required

**Pros:**
- ✅ Multiple models in one platform
- ✅ Simple API
- ✅ Very affordable (~$0.01-0.10 per video)
- ✅ No subscription needed

**Cons:**
- ⚠️ Not completely free (but very cheap)
- ⚠️ Requires credit card after free credits

---

## Recommended Architecture for YellowStories

### Default Free Stack:
1. **Primary:** Haiper AI (unlimited free)
2. **Backup:** Luma AI (30 videos/month free)
3. **Tertiary:** Leonardo.ai (150 tokens/day free)
4. **Advanced:** Replicate (pay-per-use, very cheap)

### Implementation Plan:
- Use Haiper AI for unlimited free generation
- Fall back to Luma AI if Haiper is slow
- Use Leonardo.ai for character-focused scenes
- Replicate as premium option (cents per video)

### Scene Assembly Strategy:
1. Generate 3-4 short clips (4-5 seconds each)
2. Stitch together with transitions
3. Add voice narration overlay
4. Add background music
5. Add text overlays/subtitles
6. Export final 30-60 second video

---

## Next Steps:
1. Implement Haiper AI integration (free, unlimited)
2. Add Luma AI as backup (free tier)
3. Add Leonardo.ai for variety (free tier)
4. Optional: Replicate integration (very cheap)
5. Build scene-to-video pipeline
6. Create video stitching module
