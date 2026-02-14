"""
YellowStories Video Creator

Creates videos from AI-generated stories using stock footage and text-to-speech.
100% legal and copyright-safe.
"""

import os
import requests
from pathlib import Path
from typing import Dict, List, Optional
from moviepy.editor import (
    VideoFileClip,
    AudioFileClip,
    TextClip,
    CompositeVideoClip,
    concatenate_videoclips,
)
from gtts import gTTS
from loguru import logger
from .config import config


class VideoCreator:
    """Create videos from story data using legal stock footage"""

    def __init__(self):
        """Initialize video creator"""
        self.pexels_api_key = config.pexels_api_key
        self.output_dir = config.output_directory
        self.temp_dir = self.output_dir / "temp"
        self.temp_dir.mkdir(parents=True, exist_ok=True)

    def create_video(self, story_data: Dict, output_filename: Optional[str] = None) -> str:
        """
        Create complete video from story data

        Args:
            story_data: Story dictionary from StoryGenerator
            output_filename: Optional custom output filename

        Returns:
            Path to created video file
        """
        logger.info(f"Creating video for: {story_data['title']}")

        try:
            # Step 1: Generate audio narration
            audio_path = self._generate_audio(story_data)

            # Step 2: Download stock footage for each scene
            video_clips = []
            for scene in story_data["scenes"]:
                clip = self._create_scene_clip(scene)
                if clip:
                    video_clips.append(clip)

            # Step 3: Add text overlays if enabled
            if config.get("video.show_subtitles", True):
                video_clips = self._add_subtitles(video_clips, story_data)

            # Step 4: Concatenate all scenes
            logger.info("Assembling video clips...")
            final_video = concatenate_videoclips(video_clips, method="compose")

            # Step 5: Add audio narration
            audio = AudioFileClip(audio_path)
            final_video = final_video.set_audio(audio)

            # Step 6: Export final video
            if not output_filename:
                output_filename = f"{story_data['title'].replace(' ', '_')}.mp4"

            output_path = self.output_dir / output_filename

            logger.info(f"Exporting video to: {output_path}")
            final_video.write_videofile(
                str(output_path),
                codec=config.get("performance.video_codec", "libx264"),
                audio_codec=config.get("performance.audio_codec", "aac"),
                fps=config.get("video.fps", 30),
                bitrate=config.get("performance.video_bitrate", "5000k"),
            )

            # Cleanup
            final_video.close()
            for clip in video_clips:
                clip.close()

            logger.success(f"Video created successfully: {output_path}")
            return str(output_path)

        except Exception as e:
            logger.error(f"Error creating video: {e}")
            raise

    def _generate_audio(self, story_data: Dict) -> str:
        """Generate text-to-speech audio for narration"""
        logger.info("Generating audio narration...")

        # Combine all narration text
        full_narration = "\n\n".join(
            [scene["narration"] for scene in story_data["scenes"]]
        )

        # Generate audio file
        audio_filename = self.temp_dir / f"narration_{story_data['title'][:30]}.mp3"

        tts = gTTS(text=full_narration, lang="en", slow=False)
        tts.save(str(audio_filename))

        logger.info(f"Audio saved: {audio_filename}")
        return str(audio_filename)

    def _create_scene_clip(self, scene: Dict) -> Optional[VideoFileClip]:
        """
        Create video clip for a scene using stock footage

        Args:
            scene: Scene dictionary with footage keywords

        Returns:
            VideoFileClip or None
        """
        try:
            # Get keywords for footage search
            keywords = scene.get("footage_keywords", [scene.get("heading", "cinematic")])
            query = " ".join(keywords[:3])  # Use top 3 keywords

            logger.info(f"Searching stock footage for: {query}")

            # Download stock footage
            video_path = self._download_pexels_video(query)

            if video_path:
                clip = VideoFileClip(video_path)
                # Resize to standard resolution
                width = config.get("video.width", 1920)
                height = config.get("video.height", 1080)
                clip = clip.resize((width, height))

                return clip
            else:
                logger.warning(f"No footage found for: {query}, using placeholder")
                return self._create_placeholder_clip(scene)

        except Exception as e:
            logger.error(f"Error creating scene clip: {e}")
            return self._create_placeholder_clip(scene)

    def _download_pexels_video(self, query: str) -> Optional[str]:
        """
        Download video from Pexels (free stock footage)

        Args:
            query: Search query

        Returns:
            Path to downloaded video file or None
        """
        if not self.pexels_api_key:
            logger.warning("Pexels API key not set, cannot download footage")
            return None

        try:
            # Search Pexels API
            url = "https://api.pexels.com/videos/search"
            headers = {"Authorization": self.pexels_api_key}
            params = {"query": query, "per_page": 1, "orientation": "landscape"}

            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()

            data = response.json()

            if data.get("videos") and len(data["videos"]) > 0:
                video = data["videos"][0]
                # Get HD video file
                video_files = video.get("video_files", [])

                # Prefer HD quality
                hd_file = next(
                    (f for f in video_files if f.get("quality") == "hd"), video_files[0]
                )

                video_url = hd_file["link"]

                # Download video
                video_filename = self.temp_dir / f"footage_{query.replace(' ', '_')}.mp4"

                logger.info(f"Downloading footage from Pexels...")
                video_response = requests.get(video_url, stream=True)
                video_response.raise_for_status()

                with open(video_filename, "wb") as f:
                    for chunk in video_response.iter_content(chunk_size=8192):
                        f.write(chunk)

                logger.info(f"Footage downloaded: {video_filename}")
                return str(video_filename)

            return None

        except Exception as e:
            logger.error(f"Error downloading Pexels video: {e}")
            return None

    def _create_placeholder_clip(self, scene: Dict) -> VideoFileClip:
        """
        Create a simple text placeholder clip when footage unavailable

        Args:
            scene: Scene dictionary

        Returns:
            VideoFileClip with text
        """
        logger.info("Creating placeholder clip...")

        # Create text clip
        txt_clip = TextClip(
            scene.get("heading", "Scene"),
            fontsize=70,
            color="white",
            size=(1920, 1080),
            bg_color="black",
            method="caption",
        ).set_duration(5)

        return txt_clip

    def _add_subtitles(
        self, clips: List[VideoFileClip], story_data: Dict
    ) -> List[VideoFileClip]:
        """Add subtitle overlays to video clips"""
        # This is a simplified version - you can enhance with word-by-word timing
        logger.info("Adding subtitles...")

        for i, clip in enumerate(clips):
            if i < len(story_data["scenes"]):
                scene = story_data["scenes"][i]
                text = scene["narration"][:100]  # Truncate for subtitle

                txt_clip = TextClip(
                    text,
                    fontsize=config.get("video.subtitle_style.size", 48),
                    color=config.get("video.subtitle_style.color", "white"),
                    font="Arial-Bold",
                    method="caption",
                    size=(clip.w - 200, None),
                ).set_position(("center", "bottom")).set_duration(clip.duration)

                clips[i] = CompositeVideoClip([clip, txt_clip])

        return clips

    def create_thumbnail(self, story_data: Dict, video_path: str) -> str:
        """
        Create YouTube thumbnail from video

        Args:
            story_data: Story data
            video_path: Path to video file

        Returns:
            Path to thumbnail image
        """
        logger.info("Creating thumbnail...")

        try:
            video = VideoFileClip(video_path)
            # Extract frame from middle of video
            frame_time = video.duration / 2
            frame = video.get_frame(frame_time)

            # Save thumbnail
            thumbnail_path = self.output_dir / f"thumbnail_{story_data['title'][:30]}.jpg"

            from PIL import Image
            import numpy as np

            img = Image.fromarray(frame)
            img.save(str(thumbnail_path), quality=95)

            video.close()

            logger.success(f"Thumbnail created: {thumbnail_path}")
            return str(thumbnail_path)

        except Exception as e:
            logger.error(f"Error creating thumbnail: {e}")
            return None


# Example usage
if __name__ == "__main__":
    import json

    # Load a story
    story_file = "path/to/story.json"
    with open(story_file, "r") as f:
        story_data = json.load(f)

    # Create video
    creator = VideoCreator()
    video_path = creator.create_video(story_data)
    print(f"Video created: {video_path}")
