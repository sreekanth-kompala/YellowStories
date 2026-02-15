# 🎬 Cinematic AI Video Generation Guide

## Overview

YellowStories now supports **3D cinematic AI video generation** using free AI video platforms! Instead of static stock footage with text overlays, you can now create professional animated story videos like Pixar/Dreamworks quality.

---

## 🆓 Free AI Video Providers (Default)

### 1. Luma AI Dream Machine ⭐ RECOMMENDED
- **Cost:** FREE (30 videos/month)
- **Quality:** Excellent cinematic quality
- **Duration:** 5 seconds per clip
- **Best for:** Main video provider

**Setup:**
1. Sign up at https://lumalabs.ai
2. Get API key from dashboard
3. Add to `.env`:
```bash
LUMA_API_KEY=your_luma_api_key_here
```

### 2. Leonardo.ai
- **Cost:** FREE (150 tokens/day, ~15 videos)
- **Quality:** Good quality, great for characters
- **Duration:** 4 seconds per clip
- **Best for:** Backup provider or character-focused scenes

**Setup:**
1. Sign up at https://leonardo.ai
2. Get API key from dashboard
3. Add to `.env`:
```bash
LEONARDO_API_KEY=your_leonardo_api_key_here
```

### 3. Replicate (Optional - Very Cheap)
- **Cost:** Pay-per-use (~$0.01-0.10 per video)
- **Quality:** Good quality
- **Duration:** 2-3 seconds per clip
- **Best for:** Unlimited usage when free tiers exhausted

**Setup:**
1. Sign up at https://replicate.com
2. Add credit card (charged per use)
3. Get API token
4. Add to `.env`:
```bash
REPLICATE_API_TOKEN=your_replicate_token_here
```

---

## 🎙️ Voice Narration Options

### Google Text-to-Speech (Default - FREE)
- **Cost:** FREE, unlimited
- **Quality:** Robotic but clear
- **Setup:** No setup needed, works out of the box

### ElevenLabs (Optional - Better Quality)
- **Cost:** FREE (10,000 chars/month, ~10 videos)
- **Quality:** Excellent, emotional, natural
- **Best for:** Professional narration

**Setup:**
1. Sign up at https://elevenlabs.io
2. Get API key from profile
3. Add to `.env`:
```bash
ELEVENLABS_API_KEY=your_elevenlabs_key_here
```
4. Update `config.yaml`:
```yaml
audio:
  voice_provider: "elevenlabs"  # Change from "gtts"
```

---

## 📝 Configuration

### Enable Cinematic AI Video Mode

Edit `config.yaml`:

```yaml
video:
  # Switch to AI video generation mode
  mode: "ai_video"  # Changed from "stock_footage"

  # Choose your provider
  ai_provider: "luma"  # Options: luma, leonardo, replicate

  # Turn off stock footage mode
  use_stock_footage: false
```

### Provider Selection

**For best results (FREE):**
```yaml
video:
  ai_provider: "luma"  # Primary (30 videos/month)

audio:
  voice_provider: "gtts"  # Free narration
```

**For professional quality:**
```yaml
video:
  ai_provider: "luma"  # Cinematic video

audio:
  voice_provider: "elevenlabs"  # Emotional narration
```

---

## 🚀 Usage

### CLI Mode

Generate cinematic video:
```bash
python -m src.main generate --genre fantasy --length medium --create-video
```

Test the pipeline:
```bash
python -m src.main test
```

### Web Application Mode

Start the web app:
```bash
./start_webapp.sh
```

Then:
1. Navigate to **Generate Content** page
2. Select genre and options
3. Click **Generate Story**
4. Click **Create Cinematic Video**
5. Watch progress as AI generates each scene
6. Preview final video in browser

---

## 🎥 How It Works

### Video Generation Pipeline:

1. **Story Generation** (Groq AI)
   - Creates scene-by-scene script
   - Generates detailed video prompts for each scene
   - Specifies camera movements, lighting, effects

2. **Voice Narration** (gTTS or ElevenLabs)
   - Converts script to speech
   - Emotional tone matching story mood

3. **AI Video Generation** (Luma/Leonardo)
   - Generates 3D animated video for each scene
   - 4-5 second clips per scene
   - Cinematic quality with depth, lighting, motion

4. **Video Assembly** (MoviePy)
   - Stitches scenes with crossfade transitions
   - Syncs narration audio
   - Adds title overlay
   - Exports final HD video

### Example Scene Generation:

**Story Prompt:**
```
"A lonely robot sits in an abandoned factory at sunset"
```

**AI Video Prompt (Auto-generated):**
```
Ultra-realistic 3D cinematic animation of a weathered robot sitting alone
in a vast abandoned factory. Warm golden sunset light streams through
broken windows, creating dramatic shadows. Dust particles float in the
air. Camera slowly dollies toward robot, depth of field, melancholic
atmosphere, Pixar-style detail, 4K quality
```

**Result:** Professional 3D animated clip with realistic lighting, atmosphere, and emotion

---

## 💰 Cost Breakdown (FREE Usage)

### Monthly Free Limits:

| Provider | Free Quota | Videos Possible |
|----------|-----------|----------------|
| **Luma AI** | 30 generations | 6-10 videos (3-5 scenes each) |
| **Leonardo.ai** | 150 tokens/day | 15 videos per day |
| **Groq (Stories)** | 14,400 req/day | Unlimited stories |
| **gTTS (Voice)** | Unlimited | Unlimited |
| **ElevenLabs** | 10,000 chars | ~10 videos |

**Total FREE capacity:**
- 30-40 cinematic videos per month (using Luma primary, Leonardo backup)
- Unlimited story generation
- Unlimited voice narration (gTTS)

---

## 🎨 Video Quality Examples

### Cinematic Styles Supported:

- **Pixar-style realism**: Animated characters with realistic lighting
- **Neo-noir**: Dark, moody, high contrast
- **Dreamlike**: Surreal, ethereal atmospheres
- **Epic fantasy**: Grand landscapes, magic effects
- **Sci-fi**: Futuristic environments, tech effects

### Technical Quality:

- **Resolution:** 1920x1080 (Full HD)
- **Frame Rate:** 30 FPS
- **Duration:** 30-60 seconds final video
- **Scenes:** 3-5 scenes per video
- **Transitions:** Professional crossfades

---

## 🐛 Troubleshooting

### "Luma API key not found"
- Check `.env` file has `LUMA_API_KEY=...`
- Verify API key from https://lumalabs.ai/dashboard

### "Monthly quota exceeded"
- Switch to Leonardo: Update `config.yaml` → `ai_provider: "leonardo"`
- Or wait for next month's quota reset

### "Video generation failed"
- Check internet connection
- Verify API keys are valid
- Try alternative provider
- System will auto-create fallback clip

### "ElevenLabs voice generation failed"
- System automatically falls back to free gTTS
- Check `ELEVENLABS_API_KEY` in `.env`
- Verify monthly character limit not exceeded

---

## 📊 Quality Comparison

| Mode | Quality | Setup | Cost | Time |
|------|---------|-------|------|------|
| **Stock Footage + Text** | ⭐⭐ | Easy | Free | Fast |
| **AI Generated Video** | ⭐⭐⭐⭐⭐ | Medium | Free* | Medium |
| **AI Video + ElevenLabs** | ⭐⭐⭐⭐⭐⭐ | Medium | Free* | Medium |

*Within free tier limits

---

## 🚀 Next Steps

1. **Sign up for Luma AI** (5 minutes)
2. **Add API key to `.env`**
3. **Update config.yaml** to `mode: "ai_video"`
4. **Generate your first cinematic video!**

```bash
python -m src.main generate --genre scifi --create-video
```

---

## 💡 Tips for Best Results

### Story Prompts:
- Use descriptive, visual language
- Specify lighting and mood
- Include camera movements
- Be specific about characters and setting

### Video Generation:
- Start with Luma AI (best quality)
- Keep scenes 4-5 seconds each
- Use 3-5 scenes per video (optimal)
- Let AI handle camera work and effects

### Narration:
- Write concise, impactful dialogue
- Match tone to visual mood
- Use ElevenLabs for emotional moments
- gTTS works fine for informational content

---

## 🆘 Support

- **Documentation:** See other guides in project root
- **Issues:** Check logs in `logs/yellowstories.log`
- **Community:** (Add your Discord/forum here)

---

## 🎯 Example Workflow

**Goal:** Create a 60-second sci-fi cinematic video

**Steps:**
1. Run: `python -m src.main generate --genre scifi --length medium --create-video`
2. System generates story with 4 scenes
3. Each scene gets AI video generation prompt
4. Luma AI creates 4x 5-second video clips (~2-3 min each)
5. gTTS generates narration audio
6. MoviePy assembles final video with transitions
7. Result: Professional 60-second cinematic video!

**Total Time:** 10-15 minutes
**Total Cost:** $0.00 (within free tiers)

---

## 🎬 You're Ready!

You now have a professional AI-powered cinematic video creation system using **100% free tools**. Start creating amazing content!

```bash
# Generate your first cinematic masterpiece
python -m src.main generate --genre fantasy --create-video

# Or use the web interface
./start_webapp.sh
```

Happy creating! 🚀✨
