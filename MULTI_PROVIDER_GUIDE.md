# 🤖 Multi-Provider AI Setup Guide

YellowStories now supports **multiple AI providers** so you can choose between free and paid options!

---

## 🎯 Available Providers

### **🆓 FREE Providers** (Recommended to Start)

| Provider | Quality | Speed | Free Limits | Best For |
|----------|---------|-------|-------------|----------|
| **Gemini** | ⭐⭐⭐⭐ | Fast | 1M tokens/day | Daily automation |
| **Groq** | ⭐⭐⭐⭐ | Very Fast | 30 req/min | Rapid testing |

### **💰 PAID Provider** (Best Quality)

| Provider | Quality | Speed | Cost | Best For |
|----------|---------|-------|------|----------|
| **Claude** | ⭐⭐⭐⭐⭐ | Fast | ~$3-10/month | Premium content |

---

## 🚀 Quick Setup

### Step 1: Get API Keys

#### **Option A: Google Gemini** (Easiest - FREE)

```bash
# 1. Go to: https://aistudio.google.com/app/apikey
# 2. Click "Create API key"
# 3. Copy the key (starts with AIzaSy...)
```

Add to `.env`:
```bash
GEMINI_API_KEY=AIzaSy-xxxxxxxxxxxxxxxxxxxxx
```

#### **Option B: Groq** (Fastest - FREE)

```bash
# 1. Go to: https://console.groq.com/keys
# 2. Sign up (free)
# 3. Create API key
# 4. Copy the key (starts with gsk_...)
```

Add to `.env`:
```bash
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxx
```

#### **Option C: Claude** (Best Quality - PAID)

```bash
# 1. Go to: https://console.anthropic.com/
# 2. Sign up ($5 free credit)
# 3. Create API key
# 4. Copy the key (starts with sk-ant-...)
```

Add to `.env`:
```bash
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxx
```

---

### Step 2: Choose Your Provider

Edit `config.yaml`:

```yaml
story:
  # Change this to: "gemini", "groq", or "claude"
  provider: "gemini"  # ← Start with Gemini (free)
```

---

### Step 3: Test Your Setup

```bash
# Test all configured providers
python test_providers.py

# Or test story generation
python -m src.main generate --genre scifi
```

---

## ⚙️ Provider Configuration

### **Full Configuration** (`config.yaml`)

```yaml
story:
  # Select active provider
  provider: "gemini"  # Options: "gemini", "groq", "claude"

  # Common settings
  max_tokens: 4000
  temperature: 0.9

  # Provider-specific settings
  providers:
    # Google Gemini (FREE)
    gemini:
      model: "gemini-1.5-flash"  # or "gemini-1.5-pro" for better quality
      api_key_env: "GEMINI_API_KEY"
      tier: "free"

    # Groq (FREE - Fastest)
    groq:
      model: "llama-3.1-70b-versatile"  # Best quality
      # or "llama-3.1-8b-instant" for speed
      api_key_env: "GROQ_API_KEY"
      tier: "free"

    # Claude (PAID - Best quality)
    claude:
      model: "claude-sonnet-4-5-20250929"
      api_key_env: "ANTHROPIC_API_KEY"
      tier: "paid"
```

---

## 🎨 Switching Between Providers

### **Method 1: Edit Config File** (Permanent)

```bash
# Edit config.yaml
nano config.yaml

# Change the provider line:
story:
  provider: "groq"  # ← Switch to Groq
```

### **Method 2: Environment Variable** (Temporary)

```bash
# Override for one command
STORY_PROVIDER=gemini python -m src.main generate
```

### **Method 3: Programmatically** (In Code)

```python
from src.story_generator import StoryGenerator

# Use specific provider
generator = StoryGenerator(provider_override="groq")
story = generator.generate_story(genre="scifi")
```

---

## 📊 Provider Comparison

### **Quality Comparison**

Test with same prompt across providers:

```bash
python test_providers.py
```

**Expected results:**
- **Claude**: Most creative, best story structure ⭐⭐⭐⭐⭐
- **Gemini**: Good quality, natural language ⭐⭐⭐⭐
- **Groq**: Fast, good quality ⭐⭐⭐⭐

### **Speed Comparison**

| Provider | Typical Speed | Use Case |
|----------|--------------|----------|
| **Groq** | 2-5 seconds | Rapid testing, high volume |
| **Gemini** | 3-8 seconds | Daily automation |
| **Claude** | 5-10 seconds | Premium quality content |

### **Cost Comparison**

| Provider | Monthly Cost | Stories/Day | Annual Cost |
|----------|-------------|-------------|-------------|
| **Gemini** | FREE | 100+ | $0 |
| **Groq** | FREE | 200+ | $0 |
| **Claude** | $3-10 | 10-30 | $36-120 |

---

## 🔧 Advanced Usage

### **Use Different Providers for Different Genres**

```python
from src.story_generator import StoryGenerator

# Use Claude for premium sci-fi
scifi_generator = StoryGenerator(provider_override="claude")
scifi_story = scifi_generator.generate_story(genre="scifi")

# Use Groq for quick thrillers
thriller_generator = StoryGenerator(provider_override="groq")
thriller_story = thriller_generator.generate_story(genre="thriller")
```

### **Fallback System**

```python
def generate_with_fallback(genre):
    """Try multiple providers if one fails"""
    providers = ["groq", "gemini", "claude"]

    for provider in providers:
        try:
            generator = StoryGenerator(provider_override=provider)
            return generator.generate_story(genre=genre)
        except Exception as e:
            print(f"{provider} failed: {e}")
            continue

    raise Exception("All providers failed")
```

---

## 💡 Best Practices

### **For Development/Testing:**
```yaml
provider: "groq"  # Fastest, perfect for testing
```

### **For Daily Automation:**
```yaml
provider: "gemini"  # Free, reliable, good quality
```

### **For Premium Content:**
```yaml
provider: "claude"  # Best quality, worth the cost
```

### **Cost Optimization:**

```python
# Use free providers for 90% of content
# Use Claude for 10% premium content

import random

def choose_provider():
    # 90% free, 10% premium
    return "gemini" if random.random() < 0.9 else "claude"

generator = StoryGenerator(provider_override=choose_provider())
```

---

## 🐛 Troubleshooting

### **"API key not set" Error**

```bash
# Check your .env file
cat .env

# Should contain (for Gemini):
GEMINI_API_KEY=AIzaSy-xxxxxxxxxxxxxxxxxxxxx

# Make sure no spaces or quotes
```

### **"Provider not configured" Error**

```bash
# Check config.yaml has provider section
cat config.yaml | grep -A 10 "providers:"

# Should show:
#   providers:
#     gemini:
#       model: "gemini-1.5-flash"
#       ...
```

### **Rate Limit Errors**

**Gemini:** 15 requests/minute limit
```python
# Add delay between requests
import time
time.sleep(5)  # Wait 5 seconds between stories
```

**Groq:** 30 requests/minute limit
```python
# Groq is fast, rarely hits limits
# If you do, wait 60 seconds
```

### **Low Quality Output**

Try different models:

```yaml
# Gemini - better model
gemini:
  model: "gemini-1.5-pro"  # Better than flash

# Groq - larger model
groq:
  model: "llama-3.1-70b-versatile"  # Better than 8b
```

---

## 📈 Cost Calculator

### **Gemini (Free)**
- **Cost per story:** $0.00
- **Daily automation:** 100 stories = $0
- **Monthly:** $0
- **Annual:** $0

### **Groq (Free)**
- **Cost per story:** $0.00
- **Daily automation:** 200 stories = $0
- **Monthly:** $0
- **Annual:** $0

### **Claude (Paid)**
- **Cost per story:** ~$0.02-0.05
- **1 story/day:** $0.60-1.50/month
- **2 stories/day:** $1.20-3.00/month
- **10 stories/day:** $6.00-15.00/month

---

## ✅ Recommended Setup

### **For Beginners:**
```yaml
provider: "gemini"
```
✅ Free forever
✅ Easy setup
✅ Good quality
✅ No rate limit worries

### **For Power Users:**
```yaml
provider: "groq"
```
✅ Fastest generation
✅ Free
✅ High volume support
✅ Excellent for testing

### **For Premium Content:**
```yaml
provider: "claude"
```
✅ Best story quality
✅ Most creative
✅ Professional results
⚠️ Costs $3-10/month

---

## 🎯 Quick Commands

```bash
# Test all providers
python test_providers.py

# Generate with default provider (from config)
python -m src.main generate --genre scifi

# Test specific provider
STORY_PROVIDER=groq python -m src.main generate

# Compare providers (generate 3 stories)
for provider in gemini groq claude; do
  STORY_PROVIDER=$provider python -m src.main generate --genre scifi
done
```

---

## 📚 Additional Resources

- **Gemini Docs:** https://ai.google.dev/docs
- **Groq Docs:** https://console.groq.com/docs
- **Claude Docs:** https://docs.anthropic.com/

---

## 🆘 Get Help

If you encounter issues:

1. Run provider test: `python test_providers.py`
2. Check API keys in `.env`
3. Verify `config.yaml` settings
4. Review error logs in `logs/yellowstories.log`

---

**🎉 You now have access to free, high-quality AI story generation!**

Start with Gemini (free), test with Groq (fastest), upgrade to Claude when you need premium quality.
