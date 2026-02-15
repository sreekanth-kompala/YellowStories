#!/usr/bin/env python3
"""
YellowStories Web Application

A web interface for the YellowStories automated content creation system.
Provides easy configuration, story generation, video creation, and YouTube upload.
"""

import streamlit as st
import sys
from pathlib import Path
import json
import time
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.story_generator import StoryGenerator
from src.video_creator import VideoCreator
from src.youtube_uploader import YouTubeUploader
from src.ai_providers import list_available_providers, get_provider_info
from src.config import config
from src.database import Database, ContentHistory
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(
    page_title="YellowStories - AI Content Creator",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database
db = Database()

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FFD700;
        text-align: center;
        padding: 1rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #FFD700;
        color: black;
        font-weight: bold;
    }
    .success-box {
        padding: 1rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🎬 YellowStories</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; color: #666;">AI-Powered Automated Content Creation</p>', unsafe_allow_html=True)

# Sidebar - Navigation
st.sidebar.title("📋 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🏠 Home", "✨ Generate Content", "⚙️ Configuration", "📊 History", "📺 YouTube Upload"]
)

st.sidebar.markdown("---")

# Provider status in sidebar
st.sidebar.subheader("🤖 AI Provider Status")
current_provider = config.get("story.provider", "gemini")
provider_info = get_provider_info(current_provider)
st.sidebar.info(f"**Active:** {provider_info.get('name', current_provider.upper())}")
st.sidebar.caption(f"Tier: {provider_info.get('tier', 'N/A').upper()}")
st.sidebar.caption(f"Quality: {provider_info.get('quality', 'N/A')}")

st.sidebar.markdown("---")
st.sidebar.caption("YellowStories v1.0")

# ============================================================================
# PAGE: HOME
# ============================================================================
if page == "🏠 Home":
    st.header("Welcome to YellowStories! 👋")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("AI Providers", "3", "Free & Paid")

    with col2:
        total_content = db.get_content_count()
        st.metric("Content Created", total_content)

    with col3:
        uploaded_count = db.get_uploaded_count()
        st.metric("YouTube Uploads", uploaded_count)

    st.markdown("---")

    st.subheader("🚀 Quick Start")
    st.write("""
    1. **Configure** your AI provider in the Configuration tab
    2. **Generate** original stories with AI
    3. **Create** videos with stock footage
    4. **Upload** to YouTube automatically
    """)

    st.subheader("🤖 Available AI Providers")

    providers = list_available_providers()
    for name, info in providers.items():
        with st.expander(f"{info['name']} - {info['tier'].upper()}"):
            st.write(f"**Cost:** {info['cost']}")
            st.write(f"**Quality:** {info['quality']}")
            st.write(f"**Speed:** {info['speed']}")
            st.write(f"**Sign up:** {info['signup']}")

    st.subheader("📈 Recent Activity")
    recent = db.get_recent_content(limit=5)

    if recent:
        for item in recent:
            with st.container():
                col1, col2, col3 = st.columns([3, 2, 1])
                with col1:
                    st.write(f"**{item.title}**")
                    st.caption(f"Genre: {item.genre}")
                with col2:
                    st.caption(f"Provider: {item.ai_provider.upper()}")
                    st.caption(f"Created: {item.created_at[:10]}")
                with col3:
                    if item.youtube_url:
                        st.success("✅ Uploaded")
                    else:
                        st.warning("⏳ Pending")
                st.markdown("---")
    else:
        st.info("No content created yet. Start by generating your first story!")

# ============================================================================
# PAGE: GENERATE CONTENT
# ============================================================================
elif page == "✨ Generate Content":
    st.header("Generate New Content")

    tab1, tab2, tab3 = st.tabs(["📝 Story", "🎥 Video", "🔄 Complete Pipeline"])

    # TAB 1: Story Generation
    with tab1:
        st.subheader("AI Story Generation")

        col1, col2 = st.columns(2)

        with col1:
            # Provider selection
            providers = list(list_available_providers().keys())
            selected_provider = st.selectbox(
                "🤖 AI Provider",
                providers,
                index=providers.index(current_provider) if current_provider in providers else 0,
                help="Choose which AI to use for story generation"
            )

            provider_info = get_provider_info(selected_provider)
            st.info(f"💰 **Cost:** {provider_info.get('cost')}  \n⭐ **Quality:** {provider_info.get('quality')}")

            # Genre selection
            genres = config.get("story.genres", ["scifi", "fantasy", "thriller", "mystery", "adventure"])
            selected_genre = st.selectbox(
                "🎭 Genre",
                genres,
                help="Choose the story genre"
            )

        with col2:
            # Duration
            duration = st.slider(
                "⏱️ Video Duration (seconds)",
                min_value=30,
                max_value=180,
                value=60,
                step=15,
                help="Target video duration"
            )

            # Number of scenes
            num_scenes = st.slider(
                "🎬 Number of Scenes",
                min_value=1,
                max_value=5,
                value=3,
                help="How many scenes in the story"
            )

        # Custom prompt (optional)
        with st.expander("🔧 Advanced: Custom Prompt (Optional)"):
            custom_prompt = st.text_area(
                "Add custom instructions",
                height=100,
                placeholder="E.g., 'Make it mysterious with a twist ending' or 'Focus on space exploration themes'"
            )

        # Generate button
        if st.button("✨ Generate Story", key="generate_story"):
            with st.spinner(f"Generating {selected_genre} story with {selected_provider.upper()}..."):
                try:
                    # Generate story
                    generator = StoryGenerator(provider_override=selected_provider)
                    story = generator.generate_story(
                        genre=selected_genre,
                        duration=duration,
                        custom_prompt=custom_prompt if custom_prompt else None
                    )

                    # Save to database
                    story_id = db.save_content(
                        title=story.get("title"),
                        genre=selected_genre,
                        ai_provider=selected_provider,
                        ai_model=story.get("ai_model"),
                        story_json=json.dumps(story),
                        story_file=generator.save_story(story)
                    )

                    # Store in session state
                    st.session_state.current_story = story
                    st.session_state.current_story_id = story_id

                    st.success(f"✅ Story generated successfully with {selected_provider.upper()}!")

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

        # Display generated story
        if "current_story" in st.session_state:
            st.markdown("---")
            st.subheader("📖 Generated Story")

            story = st.session_state.current_story

            # Title and metadata
            st.markdown(f"### {story.get('title', 'Untitled')}")

            col1, col2, col3 = st.columns(3)
            with col1:
                st.caption(f"**Genre:** {story.get('genre', 'N/A')}")
            with col2:
                st.caption(f"**Provider:** {story.get('ai_provider', 'N/A').upper()}")
            with col3:
                st.caption(f"**Scenes:** {len(story.get('scenes', []))}")

            # Logline
            st.write(f"**Logline:** {story.get('logline', 'N/A')}")

            # Scenes
            st.markdown("#### 🎬 Scenes")
            for scene in story.get("scenes", []):
                with st.expander(f"Scene {scene.get('scene_number')}: {scene.get('heading', 'Untitled')}"):
                    st.write(f"**Visuals:** {scene.get('visuals', 'N/A')}")
                    st.write(f"**Narration:** {scene.get('narration', 'N/A')}")
                    st.write(f"**Keywords:** {', '.join(scene.get('footage_keywords', []))}")

            # Download button
            story_json = json.dumps(story, indent=2)
            st.download_button(
                "💾 Download Story JSON",
                story_json,
                file_name=f"{story.get('title', 'story')}.json",
                mime="application/json"
            )

    # TAB 2: Video Creation
    with tab2:
        st.subheader("🎥 Video Creation")

        if "current_story" not in st.session_state:
            st.warning("⚠️ Please generate a story first in the 'Story' tab")
        else:
            story = st.session_state.current_story

            st.info(f"**Story:** {story.get('title')}")

            col1, col2 = st.columns(2)

            with col1:
                st.write("**Video Settings**")
                resolution = st.selectbox(
                    "Resolution",
                    ["1080p (1920x1080)", "720p (1280x720)", "4K (3840x2160)"],
                    index=0
                )

                fps = st.selectbox(
                    "Frame Rate",
                    [24, 30, 60],
                    index=1
                )

            with col2:
                st.write("**Stock Footage**")
                use_stock = st.checkbox("Use stock footage", value=True)
                show_subtitles = st.checkbox("Show subtitles", value=True)

            if st.button("🎬 Create Video", key="create_video"):
                with st.spinner("Creating video... This may take a few minutes"):
                    try:
                        creator = VideoCreator()
                        video_path = creator.create_video(story)
                        thumbnail_path = creator.create_thumbnail(story, video_path)

                        # Update database
                        db.update_content(
                            st.session_state.current_story_id,
                            video_file=video_path,
                            thumbnail_file=thumbnail_path
                        )

                        st.session_state.current_video = video_path
                        st.session_state.current_thumbnail = thumbnail_path

                        st.success("✅ Video created successfully!")

                    except Exception as e:
                        st.error(f"❌ Error creating video: {str(e)}")

            # Display video
            if "current_video" in st.session_state:
                st.markdown("---")
                st.subheader("🎬 Video Preview")

                video_path = st.session_state.current_video
                if Path(video_path).exists():
                    with open(video_path, 'rb') as video_file:
                        video_bytes = video_file.read()
                        st.video(video_bytes)

                    # Download button
                    st.download_button(
                        "💾 Download Video",
                        video_bytes,
                        file_name=Path(video_path).name,
                        mime="video/mp4"
                    )

    # TAB 3: Complete Pipeline
    with tab3:
        st.subheader("🔄 Complete Pipeline")
        st.write("Generate story → Create video → All in one click!")

        col1, col2 = st.columns(2)

        with col1:
            providers = list(list_available_providers().keys())
            pipeline_provider = st.selectbox(
                "🤖 AI Provider",
                providers,
                key="pipeline_provider"
            )

            genres = config.get("story.genres", ["scifi", "fantasy", "thriller"])
            pipeline_genre = st.selectbox(
                "🎭 Genre",
                genres,
                key="pipeline_genre"
            )

        with col2:
            pipeline_duration = st.slider(
                "⏱️ Duration (seconds)",
                30, 180, 60, 15,
                key="pipeline_duration"
            )

        if st.button("🚀 Run Complete Pipeline", key="run_pipeline"):
            progress_bar = st.progress(0)
            status_text = st.empty()

            try:
                # Step 1: Generate Story
                status_text.text("Step 1/3: Generating story...")
                progress_bar.progress(10)

                generator = StoryGenerator(provider_override=pipeline_provider)
                story = generator.generate_story(
                    genre=pipeline_genre,
                    duration=pipeline_duration
                )

                story_id = db.save_content(
                    title=story.get("title"),
                    genre=pipeline_genre,
                    ai_provider=pipeline_provider,
                    ai_model=story.get("ai_model"),
                    story_json=json.dumps(story),
                    story_file=generator.save_story(story)
                )

                progress_bar.progress(40)
                status_text.text("✅ Story generated!")
                time.sleep(0.5)

                # Step 2: Create Video
                status_text.text("Step 2/3: Creating video...")
                progress_bar.progress(50)

                creator = VideoCreator()
                video_path = creator.create_video(story)
                thumbnail_path = creator.create_thumbnail(story, video_path)

                db.update_content(
                    story_id,
                    video_file=video_path,
                    thumbnail_file=thumbnail_path
                )

                progress_bar.progress(90)
                status_text.text("✅ Video created!")
                time.sleep(0.5)

                # Complete
                progress_bar.progress(100)
                status_text.text("✅ Pipeline complete!")

                st.session_state.current_story = story
                st.session_state.current_story_id = story_id
                st.session_state.current_video = video_path
                st.session_state.current_thumbnail = thumbnail_path

                st.success("🎉 Content creation complete!")

                # Show results
                st.markdown("---")
                col1, col2 = st.columns(2)

                with col1:
                    st.subheader("📖 Story")
                    st.write(f"**{story.get('title')}**")
                    st.caption(story.get('logline'))

                with col2:
                    st.subheader("🎬 Video")
                    if Path(video_path).exists():
                        with open(video_path, 'rb') as f:
                            st.video(f.read())

            except Exception as e:
                progress_bar.progress(0)
                status_text.text("")
                st.error(f"❌ Pipeline failed: {str(e)}")

# ============================================================================
# PAGE: CONFIGURATION
# ============================================================================
elif page == "⚙️ Configuration":
    st.header("Configuration")

    tab1, tab2, tab3 = st.tabs(["🤖 AI Providers", "🎥 Video Settings", "📺 YouTube"])

    with tab1:
        st.subheader("AI Provider Configuration")

        # Current provider
        providers = list(list_available_providers().keys())
        current_idx = providers.index(current_provider) if current_provider in providers else 0

        new_provider = st.selectbox(
            "Default AI Provider",
            providers,
            index=current_idx,
            help="This will be used by default for story generation"
        )

        # Show provider info
        info = get_provider_info(new_provider)
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Tier", info.get('tier', 'N/A').upper())
        with col2:
            st.metric("Quality", info.get('quality', 'N/A'))
        with col3:
            st.metric("Cost", info.get('cost', 'N/A'))

        st.info(f"📝 **Setup:** Get your API key from {info.get('signup', 'N/A')}")

        # API Key status
        st.markdown("### API Key Status")
        for provider_name in providers:
            provider_config = config.get(f"story.providers.{provider_name}", {})
            api_key_env = provider_config.get("api_key_env")
            api_key = config.get_env(api_key_env)

            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"**{provider_name.upper()}** ({api_key_env})")
            with col2:
                if api_key and not api_key.startswith("xxxxx"):
                    st.success("✅ Set")
                else:
                    st.error("❌ Not set")

        st.markdown("---")
        st.caption("💡 **Tip:** Edit `.env` file to add your API keys")

    with tab2:
        st.subheader("Video Settings")

        col1, col2 = st.columns(2)

        with col1:
            st.number_input("Width", value=1920, step=1)
            st.number_input("Height", value=1080, step=1)
            st.number_input("FPS", value=30, step=1)

        with col2:
            st.checkbox("Use stock footage", value=True)
            st.checkbox("Show subtitles", value=True)
            st.selectbox("Transition type", ["crossfade", "fade", "cut"])

    with tab3:
        st.subheader("YouTube Settings")

        st.text_input("Channel ID", value=config.get_env("YOUTUBE_CHANNEL_ID"))
        st.selectbox("Default Privacy", ["public", "unlisted", "private"])
        st.checkbox("Require manual approval", value=True)

        st.markdown("---")
        st.info("📝 Configure YouTube OAuth credentials in `.env` file")

# ============================================================================
# PAGE: HISTORY
# ============================================================================
elif page == "📊 History":
    st.header("Content History")

    # Filters
    col1, col2, col3 = st.columns(3)

    with col1:
        filter_genre = st.selectbox("Filter by Genre", ["All"] + config.get("story.genres", []))

    with col2:
        filter_provider = st.selectbox("Filter by Provider", ["All"] + list(list_available_providers().keys()))

    with col3:
        sort_by = st.selectbox("Sort by", ["Newest", "Oldest", "Title"])

    # Get history
    history = db.get_all_content()

    if history:
        st.write(f"**Total:** {len(history)} items")

        for item in history:
            with st.container():
                col1, col2, col3, col4 = st.columns([3, 2, 2, 1])

                with col1:
                    st.write(f"**{item.title}**")
                    st.caption(f"Genre: {item.genre}")

                with col2:
                    st.caption(f"Provider: {item.ai_provider.upper()}")
                    st.caption(f"Model: {item.ai_model}")

                with col3:
                    st.caption(f"Created: {item.created_at[:10]}")
                    if item.youtube_url:
                        st.link_button("📺 View on YouTube", item.youtube_url)

                with col4:
                    if item.video_file and Path(item.video_file).exists():
                        with st.popover("👁️ Preview"):
                            with open(item.video_file, 'rb') as f:
                                st.video(f.read())

                st.markdown("---")
    else:
        st.info("No content history yet. Start creating!")

# ============================================================================
# PAGE: YOUTUBE UPLOAD
# ============================================================================
elif page == "📺 YouTube Upload":
    st.header("YouTube Upload")

    if "current_video" not in st.session_state:
        st.warning("⚠️ No video to upload. Please create a video first.")
    else:
        st.info(f"**Video:** {st.session_state.current_story.get('title')}")

        # Upload settings
        col1, col2 = st.columns(2)

        with col1:
            privacy = st.selectbox(
                "Privacy",
                ["public", "unlisted", "private"],
                index=0
            )

            category = st.selectbox(
                "Category",
                ["Entertainment (24)", "Education (27)", "People & Blogs (22)"],
                index=0
            )

        with col2:
            require_approval = st.checkbox("Require manual approval", value=True)

        # Custom title/description
        with st.expander("✏️ Edit Title & Description"):
            custom_title = st.text_input(
                "Title",
                value=st.session_state.current_story.get('title')
            )

            custom_description = st.text_area(
                "Description",
                value=f"An AI-generated {st.session_state.current_story.get('genre')} story.\n\n{st.session_state.current_story.get('logline')}"
            )

        if st.button("📤 Upload to YouTube"):
            with st.spinner("Uploading to YouTube..."):
                try:
                    uploader = YouTubeUploader()
                    result = uploader.upload_video(
                        st.session_state.current_video,
                        st.session_state.current_story,
                        thumbnail_path=st.session_state.get("current_thumbnail"),
                        require_approval=require_approval
                    )

                    if result.get("status") == "success":
                        # Update database
                        db.update_content(
                            st.session_state.current_story_id,
                            youtube_url=result.get("video_url"),
                            youtube_id=result.get("video_id")
                        )

                        st.success("✅ Video uploaded successfully!")
                        st.write(f"**URL:** {result.get('video_url')}")
                        st.link_button("📺 View on YouTube", result.get("video_url"))
                    else:
                        st.error(f"❌ Upload failed: {result.get('error', 'Unknown error')}")

                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #666;">YellowStories - AI-Powered Content Creation System</p>',
    unsafe_allow_html=True
)
