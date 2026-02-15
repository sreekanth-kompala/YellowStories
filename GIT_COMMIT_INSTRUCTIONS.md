# 🎬 Git Commit Instructions - Cinematic AI Video Upgrade

## Quick Commit (One Command)

Open your Mac terminal and run:

```bash
cd /Users/rameshgr/PROJECTS/AntigravityProjects/YellowStories
./git-commit-cinematic.sh
```

This will:
1. ✅ Remove git lock file (if exists)
2. ✅ Create `develop` branch
3. ✅ Create `feature/cinematic-ai-video` branch
4. ✅ Stage all cinematic AI video files
5. ✅ Create detailed commit with all changes
6. ✅ Push feature branch to origin
7. ✅ Merge to develop branch
8. ✅ Push develop branch to origin

---

## What's Being Committed

### 🆕 New Features:
- **Cinematic 3D AI video generation** (vs static stock footage)
- **Open-source AI models by default** (Replicate, Hugging Face)
- **Multi-provider architecture** (switch providers anytime)
- **Professional video effects** (transitions, lighting, camera work)
- **Emotional AI narration** (ElevenLabs optional)
- **Complete documentation suite** (6 comprehensive guides)

### 📁 New Files (14):
1. `src/ai_video_providers.py` (473 lines) - Multi-provider video generation
2. `src/cinematic_video_creator.py` (361 lines) - Professional video assembly
3. `src/database.py` - Content history tracking
4. `app.py` - Streamlit web application
5. `start_webapp.sh` - Web app launcher
6. `CINEMATIC_VIDEO_GUIDE.md` - Complete usage guide
7. `FREE_AI_VIDEO_PROVIDERS.md` - Provider comparison
8. `OPENSOURCE_VIDEO_GUIDE.md` - Open-source setup guide
9. `UPGRADE_TO_CINEMATIC.md` - Migration instructions
10. `QUICK_START.md` - Quick reference
11. `USAGE_GUIDE.md` - General usage guide
12. `git-commit-cinematic.sh` - This commit script
13. `GIT_COMMIT_INSTRUCTIONS.md` - This file
14. `data/` directory - Database storage

### 📝 Updated Files (4):
1. `config.yaml` - AI video provider configuration
2. `requirements.txt` - Added replicate, huggingface-hub, elevenlabs
3. `src/story_generator.py` - Enhanced with video prompts
4. `.env.example` - Updated with AI video API keys

---

## Branch Structure

```
main (production)
  └── develop (development)
        └── feature/cinematic-ai-video (this upgrade)
```

After running the script:
- `feature/cinematic-ai-video` - Contains all cinematic video changes
- `develop` - Has feature merged in
- Both branches pushed to `origin`
- Ready to create PR to `main` when you want

---

## Manual Step-by-Step (If Script Doesn't Work)

If the script has issues, run these commands manually:

```bash
cd /Users/rameshgr/PROJECTS/AntigravityProjects/YellowStories

# Remove lock file
rm -f .git/index.lock

# Create and switch to develop
git checkout -b develop

# Create feature branch
git checkout -b feature/cinematic-ai-video

# Stage files
git add .env.example config.yaml requirements.txt \
  src/story_generator.py src/ai_video_providers.py \
  src/cinematic_video_creator.py src/database.py \
  app.py start_webapp.sh \
  CINEMATIC_VIDEO_GUIDE.md FREE_AI_VIDEO_PROVIDERS.md \
  OPENSOURCE_VIDEO_GUIDE.md UPGRADE_TO_CINEMATIC.md \
  QUICK_START.md USAGE_GUIDE.md data/

# Check status
git status

# Commit
git commit -m "feat: Add cinematic AI video generation with open-source models

Major upgrade from static stock footage to professional 3D cinematic AI-generated videos.

Features:
- Multi-provider AI video architecture (Replicate, Hugging Face, Luma, Leonardo)
- Open-source models as default (Stable Video Diffusion)
- Scene-by-scene cinematic video generation
- Enhanced story prompts with camera/lighting specs
- Professional video assembly with transitions
- ElevenLabs emotional narration (optional)
- Free tiers: Replicate (~\$0.03/video), Hugging Face (FREE)

New files: 14 files (src/ai_video_providers.py, src/cinematic_video_creator.py, docs, etc.)
Updated: config.yaml, requirements.txt, src/story_generator.py, .env.example

Technology: Replicate (open-source), Stable Video Diffusion, MoviePy, gTTS/ElevenLabs
Cost: \$0-3/month for 100 professional cinematic videos

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"

# Push feature branch
git push -u origin feature/cinematic-ai-video

# Merge to develop
git checkout develop
git merge feature/cinematic-ai-video

# Push develop
git push -u origin develop
```

---

## Verify Success

After running, check:

```bash
# Check current branch
git branch

# Check commit history
git log --oneline -5

# Check remote branches
git branch -r

# View commit details
git show HEAD
```

You should see:
- ✓ Both `develop` and `feature/cinematic-ai-video` branches
- ✓ Recent commit with cinematic AI video message
- ✓ Remote branches on origin

---

## Next Steps After Committing

### 1. View on GitHub
```bash
# Open GitHub in browser
open https://github.com/YOUR_USERNAME/YellowStories
```

### 2. Create Pull Request (When Ready)
- Go to GitHub repository
- Click "Compare & pull request" for `develop` → `main`
- Review changes
- Merge when satisfied

### 3. Setup API Keys
```bash
# Add Replicate API key (open-source, pay-per-use)
echo "REPLICATE_API_TOKEN=r8_your_token" >> .env

# Or Hugging Face (free tier)
echo "HUGGINGFACE_API_KEY=hf_your_token" >> .env
```

### 4. Install New Dependencies
```bash
pip install replicate huggingface-hub elevenlabs --break-system-packages
```

### 5. Generate Your First Cinematic Video!
```bash
python -m src.main generate --genre scifi --create-video
```

---

## Troubleshooting

### "fatal: Unable to create index.lock"
```bash
rm -f .git/index.lock
```

### "Branch already exists"
```bash
# Use existing branch
git checkout feature/cinematic-ai-video
```

### "Nothing to commit"
```bash
# Check status
git status

# View changes
git diff
```

### "Permission denied"
```bash
# Make script executable
chmod +x git-commit-cinematic.sh
```

---

## Summary

**What You're Committing:**
- Complete cinematic AI video generation system
- Open-source models (Stable Video Diffusion)
- Multi-provider support (Replicate, Hugging Face, Luma, Leonardo)
- Professional 3D animated video creation
- 14 new files, 4 updated files
- 6 comprehensive documentation guides
- $0-3/month for 100 professional videos

**Branches Created:**
- `feature/cinematic-ai-video` - Feature work
- `develop` - Development branch
- Both pushed to `origin`

**Ready to Use:**
- Run setup (5 minutes)
- Generate cinematic videos immediately
- No vendor lock-in (open-source models)

---

🎬 Run the script now:
```bash
./git-commit-cinematic.sh
```
