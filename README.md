# 🎬 YellowStories

**Automated AI-Powered Content Creation for YouTube**

Generate original stories, create professional videos, and publish to YouTube automatically using Claude AI and legal stock footage.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

---

## ✨ Features

- **🤖 AI Story Generation**: Create original stories using Claude AI
- **🎥 Automated Video Creation**: Generate videos with stock footage and AI narration
- **📺 YouTube Integration**: Upload directly to YouTube with metadata
- **⏰ Smart Scheduling**: Automate publishing on your schedule
- **⚖️ 100% Legal**: Uses only public domain content and licensed stock footage
- **🔒 Safe & Compliant**: Built-in content moderation and approval workflows

---

## 📋 Requirements

### System Requirements
- **Python**: 3.10 or higher
- **OS**: Linux, macOS, or Windows (with WSL2)
- **RAM**: 8GB minimum (16GB recommended)
- **Storage**: 10GB+ for video files

### API Keys Required
1. **Anthropic Claude API** (Required) - [Get here](https://console.anthropic.com/)
2. **Pexels API** (Recommended) - [Get here](https://www.pexels.com/api/)
3. **YouTube Data API** (For uploading) - [Get here](https://console.cloud.google.com/)

---

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone https://github.com/grtechlearn/YellowStories.git
cd YellowStories
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure

```bash
cp .env.example .env
# Edit .env and add your API keys
```

### 4. Test

```bash
python -m src.main test
```

### 5. Run Pipeline

```bash
python -m src.main run --genre scifi
```

---

## 📖 Usage

```bash
# Generate story
python -m src.main generate --genre fantasy

# Create video
python -m src.main create-video --story-file output/story.json

# Upload to YouTube
python -m src.main upload output/video.mp4

# Start scheduler
python -m src.main schedule
```

---

## 📁 Project Structure

```
YellowStories/
├── src/                 # Source code
├── output/              # Generated content
├── config.yaml          # Configuration
├── .env.example         # Environment template
└── requirements.txt     # Dependencies
```

---

## ⚖️ Legal & Copyright

This system creates **100% original content** using:
- ✅ Licensed stock footage (Pexels, Pixabay)
- ✅ AI-generated stories (completely original)
- ✅ Legal text-to-speech
- ✅ YouTube Terms of Service compliant

**DO NOT** use copyrighted movie scenes or scripts.

---

## 📄 License

MIT License - See [LICENSE](LICENSE) for details.

---

**Built with ❤️ for ethical AI content creation**