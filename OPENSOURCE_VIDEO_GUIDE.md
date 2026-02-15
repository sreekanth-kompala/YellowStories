# 🔓 Open-Source AI Video Generation Guide

## Overview

YellowStories now uses **open-source AI video models** by default! You have full control over the technology stack with no vendor lock-in.

---

## 🎯 Philosophy: Open-Source First

### Why Open-Source?

✅ **No vendor lock-in** - Use any hosting platform
✅ **Transparent** - See exactly what models you're using
✅ **Cost-effective** - Pay-per-use or self-host
✅ **Community-driven** - Benefit from community improvements
✅ **Private** - Can run locally if needed

### Models We Use:

- **Stable Video Diffusion** (Stability AI) - Industry-leading open-source video model
- **AnimateDiff** - Character animation
- **Text-to-Video models** - Various community models

---

## 🚀 Quick Setup (Open-Source Default)

### Option 1: Replicate (Recommended for Most Users) ⭐

**Best for:** Production use, pay-per-use, no subscription

1. Sign up at https://replicate.com (free account)
2. Add credit card (only charged when you use it)
3. Get API token from: https://replicate.com/account/api-tokens
4. Add to `.env`:
   ```bash
   REPLICATE_API_TOKEN=r8_your_token_here
   ```
5. Cost: ~$0.01-0.05 per video (3-5 cents each)

**Why Replicate:**
- Hosts open-source models (Stable Video Diffusion, AnimateDiff, etc.)
- Very cheap pay-per-use (~$5 for 100 videos)
- No monthly subscription
- Fast and reliable
- Unlimited videos (just pay as you go)

### Option 2: Hugging Face (Free Tier Available)

**Best for:** Testing, development, learning

1. Sign up at https://huggingface.co (free account)
2. Get token from: https://huggingface.co/settings/tokens
3. Add to `.env`:
   ```bash
   HUGGINGFACE_API_KEY=hf_your_token_here
   ```
4. Update `config.yaml`:
   ```yaml
   video:
     ai_provider: "huggingface"
   ```
5. Cost: FREE tier with rate limits

**Why Hugging Face:**
- Completely free tier available
- Access to hundreds of open-source models
- Great for testing and development
- Rate-limited on free tier (suitable for personal use)

---

## 🔄 Provider Selection Guide

### Choose Your Provider:

Edit `config.yaml`:

```yaml
video:
  mode: "ai_video"

  # Choose your provider:
  ai_provider: "replicate"     # Open-source, pay-per-use (recommended)
  # ai_provider: "huggingface"  # Open-source, free tier
  # ai_provider: "luma"          # Proprietary, free limited (30/month)
  # ai_provider: "leonardo"      # Proprietary, free limited (150 tokens/day)
```

### Comparison Table:

| Provider | Type | Cost | Quality | Best For |
|----------|------|------|---------|----------|
| **Replicate** ⭐ | Open-source | $0.03/video | Excellent | Production, unlimited videos |
| **Hugging Face** | Open-source | FREE (rate-limited) | Good | Development, testing |
| Luma AI | Proprietary | FREE (30/month) | Excellent | High quality, limited use |
| Leonardo.ai | Proprietary | FREE (daily tokens) | Good | Character animation |

### Decision Matrix:

**Choose Replicate if:**
- ✅ You want unlimited videos
- ✅ You're okay with ~3 cents per video
- ✅ You want production reliability
- ✅ You prefer open-source with managed hosting

**Choose Hugging Face if:**
- ✅ You want completely free
- ✅ You're testing or learning
- ✅ You don't need many videos per day
- ✅ You want maximum openness

**Choose Luma/Leonardo if:**
- ✅ You want highest quality proprietary models
- ✅ You're okay with monthly limits
- ✅ You don't mind vendor lock-in
- ✅ Free tier is sufficient for your needs

---

## 💰 Cost Examples

### Replicate (Open-Source, Pay-Per-Use):
- **1 video:** ~$0.03 (3 cents)
- **10 videos:** ~$0.30 (30 cents)
- **100 videos:** ~$3.00
- **1000 videos:** ~$30.00

**No monthly subscription, only pay for what you use**

### Hugging Face (Open-Source, Free):
- **FREE tier:** Unlimited (with rate limits)
- **Rate limits:** ~10-20 videos per hour on free tier
- **Monthly capacity:** ~200-300 videos (free)

### Luma (Proprietary, Limited Free):
- **FREE tier:** 30 videos/month
- **Paid tier:** $29.99/month unlimited

### Leonardo (Proprietary, Daily Tokens):
- **FREE tier:** 150 tokens/day (~15 videos/day = 450/month)
- **Paid tier:** $10-$120/month

---

## 🎬 Usage Examples

### Using Replicate (Open-Source Default):

```bash
# Already configured by default!
python -m src.main generate --genre scifi --create-video
```

### Switch to Hugging Face:

```yaml
# Edit config.yaml
video:
  ai_provider: "huggingface"
```

```bash
python -m src.main generate --genre fantasy --create-video
```

### Mix and Match:

You can switch providers anytime by editing `config.yaml`:

```yaml
video:
  ai_provider: "replicate"  # Use Replicate normally

  # But keep other keys configured as backup:
  ai_providers:
    replicate:
      api_key_env: "REPLICATE_API_TOKEN"
    huggingface:
      api_key_env: "HUGGINGFACE_API_KEY"
    luma:
      api_key_env: "LUMA_API_KEY"
```

---

## 🔧 Technical Details

### Open-Source Models Used:

#### Stable Video Diffusion (Primary)
- **Creator:** Stability AI
- **License:** Open-source
- **Quality:** Excellent
- **Duration:** 2-3 seconds per clip
- **Use case:** Cinematic scenes, smooth motion

#### AnimateDiff (Alternative)
- **Creator:** Community
- **License:** Open-source
- **Quality:** Good
- **Duration:** 3-4 seconds per clip
- **Use case:** Character animation

#### Text-to-Video Models (Various)
- **Creators:** Various (Hugging Face community)
- **License:** Open-source
- **Quality:** Varies
- **Use case:** Direct text-to-video

### How It Works:

1. **Story Generation** → Groq (open-source Llama model)
2. **Video Prompts** → Enhanced by YellowStories
3. **Video Generation** → Stable Video Diffusion (open-source)
4. **Video Assembly** → MoviePy (open-source)
5. **Narration** → gTTS (open-source) or ElevenLabs

**Open-source throughout!**

---

## 🆚 Open-Source vs Proprietary

### Open-Source Advantages:
✅ No vendor lock-in
✅ Can self-host if needed
✅ Transparent about what's happening
✅ Community improvements
✅ Typically cheaper at scale
✅ Privacy control

### Proprietary Advantages:
✅ Often higher quality (for now)
✅ Easier setup (managed service)
✅ Better customer support
✅ Free tiers for limited use

### Our Approach:
**Default to open-source, offer proprietary as options**

You get the best of both worlds - use open-source by default, but can switch to proprietary when you need that extra quality boost.

---

## 🔐 Privacy & Control

### With Open-Source (Replicate/Hugging Face):
- ✅ Know exactly which models are running
- ✅ Can switch to self-hosting anytime
- ✅ No mysterious "black box" APIs
- ✅ Community audited code

### Self-Hosting (Advanced):
If you want maximum control, you can self-host Stable Video Diffusion:

```bash
# Clone the model
git clone https://github.com/Stability-AI/generative-models

# Run locally (requires GPU)
# See repository for full instructions
```

Then update YellowStories to use your local endpoint instead of Replicate/Hugging Face.

---

## 📊 Real-World Usage

### Example Monthly Usage:

**Small Creator (5 videos/week):**
- Videos per month: ~20
- Replicate cost: $0.60/month
- Hugging Face: FREE

**Regular Creator (2 videos/day):**
- Videos per month: ~60
- Replicate cost: $1.80/month
- Hugging Face: FREE (within rate limits)

**Heavy Creator (5 videos/day):**
- Videos per month: ~150
- Replicate cost: $4.50/month
- Hugging Face: May hit rate limits (upgrade or use Replicate)

**Content Farm (20 videos/day):**
- Videos per month: ~600
- Replicate cost: $18/month
- Luma equivalent: $29.99/month (unlimited)
- **Replicate is cheaper even at scale!**

---

## 🚀 Getting Started

### 5-Minute Setup (Replicate - Recommended):

1. **Sign up:** https://replicate.com
2. **Get token:** https://replicate.com/account/api-tokens
3. **Add to .env:**
   ```bash
   echo "REPLICATE_API_TOKEN=r8_your_token" >> .env
   ```
4. **Add small amount to account** (like $5 for 100+ videos)
5. **Generate your first video:**
   ```bash
   python -m src.main generate --genre scifi --create-video
   ```

### Alternative: Free Hugging Face:

1. **Sign up:** https://huggingface.co
2. **Get token:** https://huggingface.co/settings/tokens
3. **Add to .env:**
   ```bash
   echo "HUGGINGFACE_API_KEY=hf_your_token" >> .env
   ```
4. **Update config.yaml:**
   ```yaml
   video:
     ai_provider: "huggingface"
   ```
5. **Generate:**
   ```bash
   python -m src.main generate --genre fantasy --create-video
   ```

---

## 🎓 Advanced: Model Selection

### Available Open-Source Models on Replicate:

Edit `config.yaml` to try different models:

```yaml
video:
  ai_providers:
    replicate:
      # Stable Video Diffusion (Default - Best quality)
      model: "stability-ai/stable-video-diffusion:3f0457e4..."

      # Alternative models:
      # AnimateDiff (Character animation)
      # model: "lucataco/animate-diff:..."

      # Deforum (Artistic animations)
      # model: "deforum/deforum_stable_diffusion:..."
```

### Model Trade-offs:

- **Stable Video Diffusion:** Best overall quality, cinematic
- **AnimateDiff:** Best for character animation
- **Deforum:** Best for artistic/creative effects
- **Text-to-Video models:** Direct text, but lower quality

---

## 📈 Scaling Guide

### Personal Use (Free):
→ Use **Hugging Face** free tier

### Small Business (<100 videos/month):
→ Use **Replicate** (~$3/month)

### Medium Business (100-500 videos/month):
→ Use **Replicate** (~$15-30/month)

### Large Scale (1000+ videos/month):
→ Consider **self-hosting** Stable Video Diffusion
→ Or use **Replicate** (still cheaper than alternatives)

---

## 🎉 Summary

**Default Setup:**
- ✅ Open-source models (Stable Video Diffusion)
- ✅ Hosted on Replicate (or Hugging Face)
- ✅ Pay-per-use (~3 cents per video)
- ✅ No vendor lock-in
- ✅ Can self-host later if needed

**You're now using cutting-edge open-source AI video generation!**

Start creating:
```bash
python -m src.main generate --genre scifi --create-video
```

Or use the web interface:
```bash
./start_webapp.sh
```

🚀 Happy creating with open-source AI! 🔓
