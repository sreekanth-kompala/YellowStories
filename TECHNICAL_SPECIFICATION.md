# 🔧 YellowStories - Technical Specification

## Document Information

**Product**: YellowStories v2.0
**Document Type**: Technical Specification
**Last Updated**: February 15, 2026
**Authors**: Engineering Team
**Status**: Living Document

---

## 1. System Architecture

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Layer                           │
│  ┌──────────────────┐         ┌──────────────────┐    │
│  │   CLI Interface  │         │  Web Application │    │
│  │   (argparse)     │         │   (Streamlit)    │    │
│  └──────────────────┘         └──────────────────┘    │
└─────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────┐
│                 Application Layer                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │  Story   │  │ Cinematic│  │ YouTube  │           │
│  │Generator │  │  Video   │  │ Uploader │           │
│  │          │  │ Creator  │  │          │           │
│  └──────────┘  └──────────┘  └──────────┘           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │Scheduler │  │ Database │  │  Config  │           │
│  │  Engine  │  │ Manager  │  │ Manager  │           │
│  └──────────┘  └──────────┘  └──────────┘           │
└─────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────┐
│              AI Provider Layer                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │   Groq   │  │Replicate │  │  gTTS    │           │
│  │  (Llama) │  │(StableVD)│  │(Voice)   │           │
│  └──────────┘  └──────────┘  └──────────┘           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │  Gemini  │  │ Hugging  │  │ElevenLabs│           │
│  │  (Free)  │  │   Face   │  │ (Premium)│           │
│  └──────────┘  └──────────┘  └──────────┘           │
└─────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────┐
│             External Services Layer                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │ YouTube  │  │  Pexels  │  │ Pixabay  │           │
│  │Data API  │  │  (Stock) │  │ (Stock)  │           │
│  └──────────┘  └──────────┘  └──────────┘           │
└─────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────┐
│                Data Storage Layer                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐           │
│  │  SQLite  │  │   File   │  │   Logs   │           │
│  │ Database │  │  System  │  │ (loguru) │           │
│  └──────────┘  └──────────┘  └──────────┘           │
└─────────────────────────────────────────────────────────┘
```

### 1.2 Component Diagram

```
┌─────────────────────────────────────────┐
│        YellowStories Application        │
│                                         │
│  ├─ src/                               │
│  │   ├─ main.py                        │
│  │   ├─ config.py                      │
│  │   ├─ story_generator.py             │
│  │   ├─ ai_providers.py                │
│  │   ├─ ai_video_providers.py          │
│  │   ├─ cinematic_video_creator.py     │
│  │   ├─ video_creator.py (legacy)      │
│  │   ├─ youtube_uploader.py            │
│  │   ├─ scheduler.py                   │
│  │   └─ database.py                    │
│  │                                      │
│  ├─ app.py (Streamlit)                 │
│  ├─ config.yaml                        │
│  ├─ .env                               │
│  └─ requirements.txt                   │
└─────────────────────────────────────────┘
```

---

## 2. Technology Stack

### 2.1 Core Technologies

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Language** | Python | 3.10+ | Primary development language |
| **Web Framework** | Streamlit | 1.31+ | Web application UI |
| **Video Processing** | MoviePy | 1.0.3 | Video editing and assembly |
| **Video Codec** | FFmpeg | 4.x+ | Video encoding/decoding |
| **Database** | SQLite | 3.x | Local data storage |
| **Configuration** | PyYAML | 6.0+ | Config file parsing |
| **Logging** | Loguru | 0.7+ | Structured logging |
| **CLI** | argparse | built-in | Command-line interface |

### 2.2 AI Services

| Service | Provider | Model | Purpose | Cost |
|---------|----------|-------|---------|------|
| **Story** | Groq | Llama 3.3 70B | Text generation | Free |
| **Video** | Replicate | Stable Video Diffusion | Video generation | $0.03/video |
| **Video (Alt)** | Hugging Face | SVD-img2vid-xt | Video generation | Free (limited) |
| **Voice** | gTTS | Google TTS | Voice synthesis | Free |
| **Voice (Premium)** | ElevenLabs | Multilingual v1 | Voice synthesis | $0 (10K chars/mo) |

### 2.3 External APIs

| API | Purpose | Rate Limit | Authentication |
|-----|---------|------------|---------------|
| YouTube Data API v3 | Video upload | 10,000 units/day | OAuth 2.0 |
| Pexels API | Stock footage | 200 requests/hour | API Key |
| Pixabay API | Stock footage | 5,000 requests/day | API Key |
| Replicate API | AI video | Unlimited (paid) | API Token |
| Hugging Face API | AI video | Rate-limited (free) | API Key |
| Groq API | Story generation | 30/min, 14.4K/day | API Key |

---

## 3. Data Models

### 3.1 Story Data Model

```python
{
  "title": str,                    # Story title (<50 chars)
  "logline": str,                  # One-line synopsis
  "genre": str,                    # Genre (scifi, fantasy, etc.)
  "mood": str,                     # Atmospheric description
  "visual_style": str,             # Cinematic style (Pixar, neo-noir, etc.)
  "scenes": [
    {
      "scene_number": int,         # Scene index (1-based)
      "heading": str,              # Scene heading
      "duration": float,           # Seconds (4-5)
      "visuals": str,              # Visual description
      "narration": str,            # Voice-over text
      "video_prompt": str,         # AI video generation prompt
      "camera_movement": str,      # Camera direction
      "lighting": str,             # Lighting description
      "footage_keywords": [str]    # Stock footage keywords
    }
  ],
  "themes": [str],                 # Story themes
  "generated_at": str,             # ISO timestamp
  "ai_provider": str,              # Provider name (groq, claude, etc.)
  "ai_model": str,                 # Model name
  "provider_info": dict            # Provider metadata
}
```

### 3.2 Video Generation Result Model

```python
@dataclass
class VideoGenerationResult:
    video_url: str                 # URL to generated video
    video_path: Optional[str]      # Local file path
    duration: float                # Video duration in seconds
    provider: str                  # Provider name
    cost: float                    # Generation cost ($)
    metadata: Dict                 # Additional metadata
```

### 3.3 Database Schema

```sql
CREATE TABLE content_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    ai_provider TEXT NOT NULL,
    ai_model TEXT NOT NULL,
    story_json TEXT NOT NULL,      -- JSON serialized story data
    story_file TEXT,               -- Path to story JSON file
    video_file TEXT,               -- Path to video file
    audio_file TEXT,               -- Path to audio file
    youtube_url TEXT,              -- YouTube video URL
    youtube_id TEXT,               -- YouTube video ID
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_genre ON content_history(genre);
CREATE INDEX idx_created_at ON content_history(created_at);
CREATE INDEX idx_provider ON content_history(ai_provider);
```

---

## 4. API Specifications

### 4.1 Story Generator API

```python
class StoryGenerator:
    """AI-powered story generator"""

    def __init__(self, provider_override: Optional[str] = None):
        """Initialize with optional provider override"""
        pass

    def generate_story(
        self,
        genre: Optional[str] = None,
        duration: int = 60,
        custom_prompt: Optional[str] = None
    ) -> Dict[str, any]:
        """
        Generate original story

        Args:
            genre: Story genre (optional, random if not provided)
            duration: Target video duration in seconds
            custom_prompt: Custom instructions

        Returns:
            Story data dictionary

        Raises:
            ValueError: Invalid configuration
            ConnectionError: API connection failed
        """
        pass

    def save_story(
        self,
        story_data: Dict[str, any],
        output_dir: str = None
    ) -> str:
        """
        Save story to JSON file

        Returns:
            Path to saved file
        """
        pass
```

### 4.2 Cinematic Video Creator API

```python
class CinematicVideoCreator:
    """Create cinematic videos using AI"""

    def __init__(self, video_provider: Optional[str] = None):
        """Initialize with optional video provider override"""
        pass

    def create_cinematic_video(
        self,
        story_data: Dict,
        output_path: str,
        progress_callback: Optional[callable] = None
    ) -> str:
        """
        Create cinematic video from story

        Args:
            story_data: Story data dictionary
            output_path: Output video file path
            progress_callback: Optional progress callback(message, progress)

        Returns:
            Path to created video

        Raises:
            ValueError: Invalid story data
            RuntimeError: Video generation failed
        """
        pass
```

### 4.3 AI Video Provider Interface

```python
class AIVideoProvider(ABC):
    """Base class for AI video providers"""

    @abstractmethod
    def generate_video(
        self,
        prompt: str,
        duration: float = 4.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video from text prompt"""
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """Check if provider is configured"""
        pass
```

---

## 5. Configuration Specification

### 5.1 config.yaml Structure

```yaml
# Story Generation
story:
  provider: "groq"                 # AI provider selection
  max_tokens: 4000                 # Max response tokens
  temperature: 0.9                 # Creativity (0.0-1.0)
  length: "medium"                 # Video length
  genres: [...]                    # Available genres
  scenes: 3                        # Number of scenes

  providers:
    groq:
      model: "llama-3.3-70b-versatile"
      api_key_env: "GROQ_API_KEY"
    claude:
      model: "claude-sonnet-4-5-20250929"
      api_key_env: "ANTHROPIC_API_KEY"

# Video Creation
video:
  mode: "ai_video"                 # or "stock_footage"
  ai_provider: "replicate"         # Video provider
  width: 1920
  height: 1080
  fps: 30
  transition_duration: 0.5

  ai_providers:
    replicate:
      model: "stability-ai/stable-video-diffusion:..."
      api_key_env: "REPLICATE_API_TOKEN"
    huggingface:
      model: "stabilityai/stable-video-diffusion-img2vid-xt"
      api_key_env: "HUGGINGFACE_API_KEY"

# Audio
audio:
  voice_provider: "gtts"           # or "elevenlabs"
  voice_settings:
    gtts:
      language: "en"
    elevenlabs:
      voice_id: "21m00Tcm4TlvDq8ikWAM"
      api_key_env: "ELEVENLABS_API_KEY"

# YouTube
youtube:
  auto_publish: false
  title_template: "[AI Story] {title} | YellowStories"
  category_id: 24                  # Entertainment
  privacy: "public"

# Performance
performance:
  max_workers: 2
  video_codec: "libx264"
  video_bitrate: "5000k"
  use_gpu: false

# Logging
logging:
  level: "INFO"
  log_to_file: true
  log_file: "logs/yellowstories.log"
```

### 5.2 Environment Variables (.env)

```bash
# Story Generation
GROQ_API_KEY=gsk_...
GEMINI_API_KEY=AIzaSy...
ANTHROPIC_API_KEY=sk-ant-...

# Video Generation
REPLICATE_API_TOKEN=r8_...
HUGGINGFACE_API_KEY=hf_...
LUMA_API_KEY=luma_...
LEONARDO_API_KEY=...

# Voice Narration
ELEVENLABS_API_KEY=sk_...

# YouTube
YOUTUBE_CLIENT_ID=....apps.googleusercontent.com
YOUTUBE_CLIENT_SECRET=...
YOUTUBE_CHANNEL_ID=UC...

# Stock Footage (optional)
PEXELS_API_KEY=...
PIXABAY_API_KEY=...
```

---

## 6. Error Handling

### 6.1 Error Hierarchy

```python
class YellowStoriesError(Exception):
    """Base exception for YellowStories"""
    pass

class ConfigurationError(YellowStoriesError):
    """Configuration invalid or missing"""
    pass

class APIError(YellowStoriesError):
    """External API call failed"""
    pass

class GenerationError(YellowStoriesError):
    """Content generation failed"""
    pass

class ValidationError(YellowStoriesError):
    """Data validation failed"""
    pass
```

### 6.2 Error Handling Strategy

```python
def generate_video_with_retry(story_data, max_retries=3):
    """Generate video with automatic retry"""
    for attempt in range(max_retries):
        try:
            return video_creator.create_video(story_data)
        except APIError as e:
            if attempt < max_retries - 1:
                logger.warning(f"Attempt {attempt + 1} failed: {e}")
                time.sleep(2 ** attempt)  # Exponential backoff
                continue
            else:
                logger.error(f"All {max_retries} attempts failed")
                raise
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise GenerationError(f"Video generation failed: {e}")
```

---

## 7. Performance Specifications

### 7.1 Timing Requirements

| Operation | Target | Max Acceptable |
|-----------|--------|----------------|
| Story generation | 10s | 30s |
| Single scene video | 90s | 180s |
| Video assembly | 30s | 60s |
| Total pipeline | 10min | 15min |

### 7.2 Resource Limits

| Resource | Limit | Notes |
|----------|-------|-------|
| Memory per process | 4GB | Peak during video encoding |
| Disk per video | 500MB | Includes all intermediate files |
| CPU utilization | 80% | Average during generation |
| Network bandwidth | 10 Mbps | For API calls and uploads |

### 7.3 Concurrency

```python
# Maximum parallel video generations
MAX_CONCURRENT_GENERATIONS = 2

# Thread pool for API calls
from concurrent.futures import ThreadPoolExecutor
executor = ThreadPoolExecutor(max_workers=4)

# Process pool for CPU-intensive tasks
from multiprocessing import Pool
process_pool = Pool(processes=2)
```

---

## 8. Security Specifications

### 8.1 API Key Management

```python
# Never hardcode API keys
❌ api_key = "sk-ant-12345..."

# Use environment variables
✅ api_key = os.getenv("ANTHROPIC_API_KEY")

# Validate before use
if not api_key or api_key.startswith("xxxxx"):
    raise ConfigurationError("API key not set")
```

### 8.2 Input Validation

```python
def validate_genre(genre: str) -> str:
    """Validate and sanitize genre input"""
    allowed = ["scifi", "fantasy", "thriller", "mystery", "adventure"]
    if genre not in allowed:
        raise ValidationError(f"Invalid genre: {genre}")
    return genre

def validate_file_path(path: str) -> Path:
    """Validate and sanitize file paths"""
    path = Path(path).resolve()
    # Prevent directory traversal
    if ".." in str(path):
        raise ValidationError("Invalid path")
    return path
```

### 8.3 Secure File Operations

```python
# Use context managers for file operations
with open(output_path, 'wb') as f:
    f.write(video_data)

# Set appropriate file permissions
os.chmod(output_path, 0o644)

# Clean up temporary files
try:
    process_video(temp_file)
finally:
    if temp_file.exists():
        temp_file.unlink()
```

---

## 9. Testing Strategy

### 9.1 Unit Tests

```python
# tests/test_story_generator.py
def test_story_generation():
    generator = StoryGenerator(provider_override="mock")
    story = generator.generate_story(genre="scifi", duration=60)

    assert story["genre"] == "scifi"
    assert len(story["scenes"]) >= 3
    assert all("video_prompt" in scene for scene in story["scenes"])

def test_story_validation():
    with pytest.raises(ValidationError):
        generator.generate_story(genre="invalid")
```

### 9.2 Integration Tests

```python
# tests/test_integration.py
def test_full_pipeline():
    """Test complete story to video pipeline"""
    # Generate story
    story = story_generator.generate_story(genre="scifi")

    # Create video
    video_path = video_creator.create_cinematic_video(
        story, "output/test.mp4"
    )

    # Verify output
    assert Path(video_path).exists()
    assert Path(video_path).stat().st_size > 1_000_000  # > 1MB
```

### 9.3 Performance Tests

```python
# tests/test_performance.py
def test_generation_speed():
    """Ensure generation completes within time limit"""
    import time

    start = time.time()
    story = story_generator.generate_story()
    duration = time.time() - start

    assert duration < 30, f"Story generation took {duration}s (max 30s)"
```

---

## 10. Deployment

### 10.1 Local Installation

```bash
# Clone repository
git clone git@github.com:grtechlearn/YellowStories.git
cd YellowStories

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your API keys

# Test installation
python -m src.main test
```

### 10.2 Docker Deployment

```dockerfile
# Dockerfile
FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    ffmpeg \
    imagemagick \
    ghostscript \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "src.main"]
```

### 10.3 Cloud Deployment

```yaml
# docker-compose.yml
version: '3.8'

services:
  yellowstories:
    build: .
    environment:
      - GROQ_API_KEY=${GROQ_API_KEY}
      - REPLICATE_API_TOKEN=${REPLICATE_API_TOKEN}
    volumes:
      - ./output:/app/output
      - ./config.yaml:/app/config.yaml
    restart: unless-stopped
```

---

## 11. Monitoring & Observability

### 11.1 Logging

```python
from loguru import logger

# Structured logging
logger.add(
    "logs/yellowstories.log",
    rotation="10 MB",
    retention="5 files",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{function}:{line} | {message}"
)

# Log levels
logger.debug("Detailed debugging information")
logger.info("General information")
logger.warning("Warning message")
logger.error("Error occurred")
logger.success("Operation successful")
```

### 11.2 Metrics

```python
# Track key metrics
metrics = {
    "videos_generated": 0,
    "total_cost": 0.0,
    "average_generation_time": 0.0,
    "success_rate": 0.0
}

def record_generation(success: bool, duration: float, cost: float):
    """Record generation metrics"""
    metrics["videos_generated"] += 1
    metrics["total_cost"] += cost
    # Update average and success rate
```

---

## Appendix

### A. Dependencies

See `requirements.txt` for complete list. Key dependencies:

```
groq>=0.4.1
replicate>=0.20.0
huggingface-hub>=0.20.0
moviepy==1.0.3
streamlit>=1.31.0
loguru>=0.7.2
```

### B. API Documentation Links

- **Replicate**: https://replicate.com/docs
- **Hugging Face**: https://huggingface.co/docs/api-inference
- **Groq**: https://console.groq.com/docs
- **YouTube**: https://developers.google.com/youtube/v3

### C. Version History

- **v2.0.0** (Feb 2026): Cinematic AI video generation
- **v1.0.0** (Jan 2026): Initial release with stock footage

---

*Document maintained by Engineering Team*
*Last technical review: February 15, 2026*
