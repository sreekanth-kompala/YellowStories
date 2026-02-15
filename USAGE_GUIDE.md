# 🎬 YellowStories Usage Guide

Complete guide for using YellowStories in **CLI Mode** and **Web Application Mode**.

---

## 📚 Table of Contents

1. [CLI Mode](#cli-mode)
2. [Web Application Mode](#web-application-mode)
3. [Comparison](#comparison)
4. [Examples](#examples)

---

## 🖥️ CLI Mode

### **What is CLI Mode?**

Command-line interface for automation, scheduling, and advanced control. Perfect for:
- Automated content creation
- Scheduled publishing
- Server deployments
- Batch processing
- Scripting and integration

### **Basic Commands**

```bash
# Generate story
python -m src.main generate --genre scifi

# Create video from story
python -m src.main create-video --story-file output/story.json

# Upload to YouTube
python -m src.main upload output/video.mp4

# Run complete pipeline
python -m src.main run --genre fantasy

# Start automated scheduler
python -m src.main schedule

# Test system
python -m src.main test

# Get YouTube channel info
python -m src.main channel-info
```

### **Advanced CLI Usage**

#### **1. Generate with Specific Provider**

```bash
# Use Gemini (free)
python -m src.main generate --genre thriller

# Change provider in config first, or:
STORY_PROVIDER=groq python -m src.main generate --genre scifi
```

#### **2. Batch Generation**

```bash
# Generate 5 stories
for i in {1..5}; do
  python -m src.main generate --genre scifi
done
```

#### **3. Automated Daily Publishing**

```bash
# Edit config.yaml to set schedule:
# scheduler:
#   publish_times: ["09:00", "18:00"]

python -m src.main schedule
```

#### **4. Custom Story Parameters**

```bash
# Generate with custom duration
python -m src.main generate --genre fantasy --duration 120
```

### **CLI Workflow**

```
1. Configure (once)
   ├─ Edit config.yaml
   ├─ Set up .env with API keys
   └─ Configure YouTube credentials

2. Generate Content
   ├─ python -m src.main generate
   └─ Creates story JSON file

3. Create Video
   ├─ python -m src.main create-video
   └─ Creates MP4 file

4. Upload
   ├─ python -m src.main upload video.mp4
   └─ Publishes to YouTube

Or use pipeline:
   └─ python -m src.main run
      (Does all steps automatically)
```

### **CLI Help**

```bash
# Get help
python -m src.main --help

# Help for specific command
python -m src.main generate --help
```

---

## 🌐 Web Application Mode

### **What is Web App Mode?**

Browser-based interface with visual controls. Perfect for:
- Interactive content creation
- Visual workflow management
- Testing and previewing
- Configuration management
- Content history tracking

### **Starting the Web App**

```bash
# Option 1: Using launch script
./start_webapp.sh

# Option 2: Direct command
streamlit run app.py

# Option 3: With custom port
streamlit run app.py --server.port 8080
```

The app will open at: **http://localhost:8501**

### **Web App Features**

#### **📄 Pages Overview**

1. **🏠 Home**
   - Dashboard with metrics
   - Recent activity
   - Provider status
   - Quick statistics

2. **✨ Generate Content**
   - Story generation with live preview
   - Video creation with preview player
   - Complete pipeline execution
   - Real-time progress tracking

3. **⚙️ Configuration**
   - AI provider selection
   - Video settings
   - YouTube configuration
   - API key status

4. **📊 History**
   - All generated content
   - Filter by genre/provider
   - Preview videos
   - YouTube links

5. **📺 YouTube Upload**
   - Upload interface
   - Privacy settings
   - Custom titles/descriptions
   - Channel selection

### **Web App Workflow**

```
1. Open Web App
   └─ http://localhost:8501

2. Configure Settings (⚙️ Configuration)
   ├─ Select AI Provider (Gemini/Groq/Claude)
   ├─ Check API key status
   └─ Configure video settings

3. Generate Content (✨ Generate Content)

   Tab 1: Story Generation
   ├─ Select provider
   ├─ Choose genre
   ├─ Set duration
   ├─ Click "Generate Story"
   └─ View generated story

   Tab 2: Video Creation
   ├─ Configure video settings
   ├─ Click "Create Video"
   └─ Preview in player

   Tab 3: Complete Pipeline
   ├─ Select all settings
   ├─ Click "Run Pipeline"
   └─ Watch progress bar

4. Upload to YouTube (📺 YouTube Upload)
   ├─ Set privacy level
   ├─ Edit title/description
   ├─ Click "Upload"
   └─ Get YouTube link

5. View History (📊 History)
   ├─ Browse all content
   ├─ Filter by genre
   └─ Access YouTube links
```

### **Web App Screenshots**

#### **Story Generation Tab**
```
┌────────────────────────────────────────────┐
│ AI Provider:  [Gemini ▼]                   │
│ Genre:        [Sci-Fi ▼]                   │
│ Duration:     [━━━━━●━━━━] 60s             │
│                                             │
│ [✨ Generate Story]                         │
│                                             │
│ 📖 Generated Story                          │
│ ────────────────────────────────────────   │
│ Title: The Last Signal                     │
│ Logline: A lone astronaut receives...     │
│                                             │
│ 🎬 Scene 1: The Discovery                  │
│ Visual: Spaceship floating in void...     │
│ Narration: In the silence of space...     │
└────────────────────────────────────────────┘
```

#### **Video Preview**
```
┌────────────────────────────────────────────┐
│ 🎬 Video Preview                            │
│ ────────────────────────────────────────   │
│ ┌──────────────────────────────────────┐  │
│ │                                       │  │
│ │         ▶️  VIDEO PLAYER              │  │
│ │                                       │  │
│ │    [━━━━━━━●━━━━━] 0:45 / 1:30       │  │
│ └──────────────────────────────────────┘  │
│                                             │
│ [💾 Download Video]                         │
└────────────────────────────────────────────┘
```

---

## 🔄 Comparison: CLI vs Web App

| Feature | CLI Mode | Web App Mode |
|---------|----------|--------------|
| **Interface** | Terminal commands | Browser UI |
| **Best For** | Automation, scripting | Interactive use, testing |
| **Speed** | Fastest | Visual, slower |
| **Configuration** | Edit files | UI dropdowns |
| **Preview** | No preview | Video player, story display |
| **History** | File system | Database with UI |
| **YouTube Upload** | Command-based | Visual with preview |
| **Multi-tasking** | Sequential | Tabs for different tasks |
| **Scheduling** | Full support | Manual execution |
| **Learning Curve** | Steeper | Easier |
| **Automation** | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **User-Friendly** | ⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 📝 Examples

### **Example 1: Quick Test (Web App)**

```
1. Open web app: ./start_webapp.sh
2. Go to "Generate Content" → "Complete Pipeline"
3. Select:
   - Provider: Gemini (free)
   - Genre: Sci-Fi
   - Duration: 60s
4. Click "Run Complete Pipeline"
5. Wait 2-5 minutes
6. View story + video preview
```

### **Example 2: Daily Automation (CLI)**

```bash
# 1. Configure schedule in config.yaml
story:
  provider: "gemini"

scheduler:
  publish_times: ["09:00", "18:00"]
  active_days: [0, 1, 2, 3, 4]  # Mon-Fri

# 2. Run scheduler (keeps running)
python -m src.main schedule

# Creates and uploads 2 videos per day automatically
```

### **Example 3: Test All Providers (CLI)**

```bash
# Test which provider works best
python test_providers.py

# Output shows:
# - Which keys are configured
# - Speed comparison
# - Quality samples
```

### **Example 4: Batch Content Creation (CLI)**

```bash
# Generate 10 sci-fi stories
for i in {1..10}; do
  python -m src.main generate --genre scifi
  sleep 5  # Rate limit buffer
done

# Then create videos from all
for story in output/*.json; do
  python -m src.main create-video --story-file "$story"
done
```

### **Example 5: Interactive Testing (Web App)**

```
1. Generate story with Gemini
2. Don't like it? Try Groq
3. Compare quality in UI
4. Create video from best one
5. Preview before uploading
6. Upload to YouTube
```

---

## 🎯 Best Practices

### **For Development/Testing:**
```
✅ Use Web App for interactive testing
✅ Preview videos before uploading
✅ Test different providers
✅ Use Gemini (free) for testing
```

### **For Production:**
```
✅ Use CLI for automation
✅ Set up scheduler for daily publishing
✅ Monitor logs for errors
✅ Use manual approval for first week
```

### **For Content Quality:**
```
✅ Test multiple providers
✅ Review stories before video creation
✅ Preview videos before upload
✅ A/B test with different genres
```

---

## 🔧 Troubleshooting

### **Web App Won't Start**

```bash
# Check if Streamlit is installed
pip install streamlit

# Try different port
streamlit run app.py --server.port 8080

# Check if port is already in use
lsof -i :8501  # Mac/Linux
netstat -ano | findstr :8501  # Windows
```

### **CLI Commands Not Working**

```bash
# Make sure you're in project directory
cd /path/to/YellowStories

# Check Python path
python -m src.main --help

# Verify dependencies
pip install -r requirements.txt
```

### **Database Errors (Web App)**

```bash
# Reset database
rm -f data/yellowstories.db

# Restart web app
streamlit run app.py
```

---

## 📚 Additional Resources

- **CLI Reference:** Run `python -m src.main --help`
- **Provider Setup:** See `MULTI_PROVIDER_GUIDE.md`
- **Configuration:** See `config.yaml` comments
- **API Keys:** See `.env.example`

---

## 🎉 Summary

**Use CLI Mode when:**
- Automating content creation
- Setting up scheduled publishing
- Running on servers
- Batch processing
- Integrating with other systems

**Use Web App Mode when:**
- Learning the system
- Testing configurations
- Previewing content
- Interactive content creation
- Managing content history

**Best Approach:**
- **Learn with Web App** (easier, visual)
- **Automate with CLI** (powerful, flexible)
- **Use both together** for best results!

---

**Ready to create content? Start with:** `./start_webapp.sh` 🚀
