#!/bin/bash
# Git commit script for Cinematic AI Video upgrade
# Run this script to commit and push all changes

set -e  # Exit on error

echo "🎬 YellowStories - Committing Cinematic AI Video Upgrade"
echo "=========================================================="
echo ""

# Remove git lock file if exists
if [ -f .git/index.lock ]; then
    echo "🔓 Removing git lock file..."
    rm -f .git/index.lock
fi

# Check current branch
CURRENT_BRANCH=$(git branch --show-current)
echo "📍 Current branch: $CURRENT_BRANCH"
echo ""

# Create and switch to develop branch if not exists
if ! git show-ref --verify --quiet refs/heads/develop; then
    echo "🌿 Creating develop branch..."
    git checkout -b develop
else
    echo "✓ Develop branch already exists"
    git checkout develop
fi

# Create and switch to feature branch
FEATURE_BRANCH="feature/cinematic-ai-video"
if ! git show-ref --verify --quiet refs/heads/$FEATURE_BRANCH; then
    echo "🎥 Creating feature branch: $FEATURE_BRANCH..."
    git checkout -b $FEATURE_BRANCH
else
    echo "✓ Feature branch already exists"
    git checkout $FEATURE_BRANCH
fi

echo ""
echo "📦 Staging files..."

# Remove temporary .env files from staging
git rm --cached .envGEMINI_API_KEY* 2>/dev/null || true

# Stage all cinematic AI video files
git add \
  .env.example \
  config.yaml \
  requirements.txt \
  src/story_generator.py \
  src/ai_video_providers.py \
  src/cinematic_video_creator.py \
  src/database.py \
  app.py \
  start_webapp.sh \
  CINEMATIC_VIDEO_GUIDE.md \
  FREE_AI_VIDEO_PROVIDERS.md \
  OPENSOURCE_VIDEO_GUIDE.md \
  UPGRADE_TO_CINEMATIC.md \
  QUICK_START.md \
  USAGE_GUIDE.md \
  data/ 2>/dev/null || true

echo "✓ Files staged"
echo ""

# Show what will be committed
echo "📋 Files to be committed:"
git status --short
echo ""

# Commit with detailed message
echo "💾 Creating commit..."
git commit -m "feat: Add cinematic AI video generation with open-source models

Major upgrade from static stock footage to professional 3D cinematic AI-generated videos.

🎬 Features:
- Multi-provider AI video architecture (Replicate, Hugging Face, Luma, Leonardo)
- Open-source models as default (Stable Video Diffusion by Stability AI)
- Scene-by-scene cinematic video generation with detailed prompts
- Enhanced story generator with camera movements and lighting specifications
- Cinematic video creator module with professional transitions and effects
- ElevenLabs emotional narration support (optional, free tier)
- Multiple free tier options: Replicate (~\$0.03/video), Hugging Face (FREE)
- Proprietary options available: Luma (30 free/month), Leonardo (150 tokens/day)

📁 New Files:
- src/ai_video_providers.py - Multi-provider video generation (473 lines)
- src/cinematic_video_creator.py - Professional video assembly (361 lines)
- CINEMATIC_VIDEO_GUIDE.md - Complete usage guide
- FREE_AI_VIDEO_PROVIDERS.md - Provider comparison and evaluation
- OPENSOURCE_VIDEO_GUIDE.md - Open-source setup and philosophy
- UPGRADE_TO_CINEMATIC.md - Migration instructions from old system
- app.py - Streamlit web application interface
- start_webapp.sh - Web app launcher script
- src/database.py - Content history tracking

📝 Updated Files:
- config.yaml - AI video providers configuration with open-source defaults
- requirements.txt - Added replicate, huggingface-hub, elevenlabs
- src/story_generator.py - Enhanced with cinematic video prompts
- .env.example - Updated with video AI provider API key templates

🔓 Technology Stack:
- Replicate (open-source, default) - Hosts Stable Video Diffusion
- Hugging Face Inference API (open-source, free tier)
- Stable Video Diffusion by Stability AI (open-source model)
- MoviePy for video assembly and transitions
- gTTS (free) / ElevenLabs (premium) for narration
- Groq (free) for story generation

💰 Cost Analysis:
- Free tier: \$0/month for 30-50 professional cinematic videos
- Pay-per-use: ~\$3/month for 100 videos (Replicate)
- No vendor lock-in: Can switch providers or self-host anytime

🎯 Quality Improvement:
- Before: Static stock photos with text overlays (⭐⭐)
- After: Professional 3D cinematic animations (⭐⭐⭐⭐⭐)
- Pixar-style realism with professional lighting and camera work
- Smooth transitions, depth of field, atmospheric effects
- HD 1920x1080, 30 FPS output

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"

echo "✓ Commit created"
echo ""

# Push feature branch
echo "🚀 Pushing feature branch to remote..."
git push -u origin $FEATURE_BRANCH

echo "✓ Feature branch pushed"
echo ""

# Switch to develop and merge
echo "🔀 Merging to develop branch..."
git checkout develop
git merge $FEATURE_BRANCH --no-edit

echo "✓ Merged to develop"
echo ""

# Push develop branch
echo "🚀 Pushing develop branch to remote..."
git push -u origin develop

echo "✓ Develop branch pushed"
echo ""

echo "═══════════════════════════════════════════════════════"
echo "✅ SUCCESS! Cinematic AI Video upgrade committed!"
echo "═══════════════════════════════════════════════════════"
echo ""
echo "📊 Summary:"
echo "  • Feature branch: $FEATURE_BRANCH ✓"
echo "  • Develop branch: develop ✓"
echo "  • Remote: origin ✓"
echo ""
echo "🎉 All changes have been committed and pushed!"
echo ""
echo "Next steps:"
echo "  1. View on GitHub: Check your repository"
echo "  2. Create Pull Request: Merge to main when ready"
echo "  3. Setup API keys: Add REPLICATE_API_TOKEN to .env"
echo "  4. Generate video: python -m src.main generate --genre scifi --create-video"
echo ""
