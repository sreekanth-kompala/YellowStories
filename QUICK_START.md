# 🚀 YellowStories Quick Start

Get started in 5 minutes with either CLI or Web App mode!

---

## ⚡ Super Quick Start

### **Option 1: Web Application (Easiest)** 🌐

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Get FREE API key from Gemini
# Visit: https://aistudio.google.com/app/apikey

# 3. Add to .env file
cp .env.example .env
nano .env
# Add: GEMINI_API_KEY=your_key_here

# 4. Launch web app
./start_webapp.sh

# Opens at: http://localhost:8501
```

**Then in browser:**
1. Click "✨ Generate Content"
2. Select "Complete Pipeline" tab
3. Click "🚀 Run Complete Pipeline"
4. Watch progress bar
5. View story + video!

---

### **Option 2: Command Line (For Automation)** 💻

```bash
# 1. Setup (same as above)
pip install -r requirements.txt
cp .env.example .env
# Add GEMINI_API_KEY to .env

# 2. Test provider
python test_providers.py

# 3. Generate story
python -m src.main generate --genre scifi

# 4. Create video
python -m src.main create-video --genre scifi

# 5. Or run complete pipeline
python -m src.main run --genre fantasy
```

---

## 🎯 Two Modes Explained

### **🌐 Web Application Mode**

**What you get:**
- ✅ Beautiful browser interface
- ✅ Point-and-click controls
- ✅ Video preview player
- ✅ Real-time progress
- ✅ Content history database
- ✅ Easy configuration

**Best for:**
- 👤 First-time users
- 🎨 Content creators
- 🧪 Testing different settings
- 👁️ Previewing before upload

**How to use:**
```bash
./start_webapp.sh
# Opens browser at localhost:8501
```

---

### **💻 CLI Mode**

**What you get:**
- ✅ Terminal commands
- ✅ Full automation
- ✅ Scheduled publishing
- ✅ Batch processing
- ✅ Server deployment
- ✅ Scripting integration

**Best for:**
- ⚙️ Automation
- 📅 Scheduled content
- 🖥️ Server deployments
- 🔄 Batch processing

**How to use:**
```bash
python -m src.main [command]
```

---

## 📊 Feature Comparison

| Feature | Web App | CLI |
|---------|---------|-----|
| **Ease of Use** | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **Automation** | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Preview** | ✅ Yes | ❌ No |
| **History** | ✅ Database | ❌ Files only |
| **Scheduling** | ❌ Manual | ✅ Automatic |
| **Speed** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 🎬 Complete Workflows

### **Web App Workflow**

```
1. Start App
   └─ ./start_webapp.sh

2. Configure (⚙️ Page)
   ├─ Select AI provider
   └─ Check API keys

3. Generate (✨ Page)
   ├─ Choose genre
   ├─ Click "Generate Story"
   ├─ Preview story
   ├─ Click "Create Video"
   └─ Watch in player

4. Upload (📺 Page)
   ├─ Set privacy
   ├─ Edit title
   └─ Upload to YouTube

5. History (📊 Page)
   └─ View all content
```

### **CLI Workflow**

```
1. Setup
   ├─ pip install -r requirements.txt
   └─ Edit .env with API keys

2. Test
   └─ python test_providers.py

3. Generate
   ├─ python -m src.main generate
   └─ Creates story.json

4. Video
   ├─ python -m src.main create-video
   └─ Creates video.mp4

5. Upload
   └─ python -m src.main upload video.mp4

OR: Complete Pipeline
   └─ python -m src.main run --genre scifi
```

---

## 🆓 Free vs Paid Providers

### **FREE Options (Recommended to Start)**

**Gemini (Google)**
```yaml
# In config.yaml
provider: "gemini"
```
- ✅ Completely free
- ✅ 1M tokens/day
- ✅ Good quality
- 🔗 Get key: https://aistudio.google.com/app/apikey

**Groq (Fast!)**
```yaml
# In config.yaml
provider: "groq"
```
- ✅ Completely free
- ✅ Very fast (2-5s)
- ✅ 30 requests/minute
- 🔗 Get key: https://console.groq.com/keys

### **PAID Option (Best Quality)**

**Claude (Anthropic)**
```yaml
# In config.yaml
provider: "claude"
```
- 💰 ~$3-10/month
- ⭐ Best quality
- ⭐⭐⭐⭐⭐ Professional
- 🔗 Get key: https://console.anthropic.com/

---

## 🎮 Quick Commands Reference

### **Web App**
```bash
# Start
./start_webapp.sh

# Start on different port
streamlit run app.py --server.port 8080

# Stop
Ctrl+C
```

### **CLI**
```bash
# Generate story
python -m src.main generate --genre [genre]

# Create video
python -m src.main create-video --genre [genre]

# Upload
python -m src.main upload [video-file]

# Complete pipeline
python -m src.main run --genre [genre]

# Start scheduler
python -m src.main schedule

# Test system
python -m src.main test

# Test providers
python test_providers.py

# Channel info
python -m src.main channel-info
```

---

## 🔑 API Key Setup

### **1. Get Free Gemini Key** (2 minutes)

1. Visit: https://aistudio.google.com/app/apikey
2. Click "Create API key"
3. Copy the key (starts with `AIzaSy...`)

### **2. Add to .env File**

```bash
# Copy template
cp .env.example .env

# Edit file
nano .env

# Add your key
GEMINI_API_KEY=AIzaSy-xxxxxxxxxxxxxxxxxxxxx
```

### **3. Test It**

```bash
# Web app
./start_webapp.sh
# Check ⚙️ Configuration page for green ✅

# Or CLI
python test_providers.py
```

---

## ✅ Checklist

Before you start:

- [ ] Python 3.10+ installed
- [ ] Cloned/downloaded YellowStories
- [ ] Ran `pip install -r requirements.txt`
- [ ] Got FREE Gemini API key
- [ ] Created `.env` file with API key
- [ ] Tested with `python test_providers.py`

**All checked? You're ready!** 🎉

---

## 🆘 Troubleshooting

### **Web app won't start**
```bash
pip install streamlit
./start_webapp.sh
```

### **"API key not set" error**
```bash
# Check .env file exists
ls -la .env

# Verify key is set (no xxxxx)
cat .env | grep GEMINI
```

### **No video generated**
```bash
# Install FFmpeg
# Mac: brew install ffmpeg
# Ubuntu: sudo apt-get install ffmpeg

# Get Pexels key (free)
# https://www.pexels.com/api/
# Add to .env: PEXELS_API_KEY=xxxxx
```

---

## 📚 Learn More

- **Full Usage Guide:** `USAGE_GUIDE.md`
- **Multi-Provider Setup:** `MULTI_PROVIDER_GUIDE.md`
- **VSCode Setup:** `VSCODE_GUIDE.md`
- **Main Documentation:** `README.md`

---

## 🎯 Recommended Path

**Day 1:** Web App
```
1. ./start_webapp.sh
2. Generate your first story
3. Create and preview video
4. Learn the interface
```

**Day 2:** CLI Testing
```
1. python test_providers.py
2. python -m src.main run
3. Compare providers
4. Test automation
```

**Day 3:** Automation
```
1. Edit config.yaml schedule
2. python -m src.main schedule
3. Let it run automatically
```

---

**🚀 Ready? Start with:** `./start_webapp.sh`

**Have fun creating! 🎬**
