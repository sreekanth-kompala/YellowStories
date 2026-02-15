"""
Cinematic Video Creator
Creates professional 3D animated videos using AI video generation
"""

import os
import time
from pathlib import Path
from typing import Dict, List, Optional
from loguru import logger
from moviepy.editor import (
    VideoFileClip, AudioFileClip, concatenate_videoclips,
    CompositeVideoClip, TextClip, CompositeAudioClip
)
from gtts import gTTS

from .config import config
from .ai_video_providers import AIVideoProviderFactory, VideoGenerationResult


class CinematicVideoCreator:
    """Create cinematic videos using AI video generation"""

    def __init__(self, video_provider: Optional[str] = None):
        """
        Initialize cinematic video creator

        Args:
            video_provider: Override video provider from config
        """
        # Get video provider configuration
        self.provider_name = video_provider or config.get("video.ai_provider", "luma")
        provider_config = config.get(f"video.ai_providers.{self.provider_name}", {})

        if not provider_config:
            raise ValueError(
                f"Video provider '{self.provider_name}' not configured. "
                f"Available: luma, leonardo, replicate"
            )

        # Create video provider
        self.video_provider = AIVideoProviderFactory.create_provider(
            self.provider_name,
            provider_config
        )

        # Get voice settings
        self.voice_provider = config.get("audio.voice_provider", "gtts")
        self.voice_config = config.get(f"audio.voice_settings.{self.voice_provider}", {})

        logger.info(f"Cinematic video creator initialized with {self.provider_name}")

    def create_cinematic_video(
        self,
        story_data: Dict,
        output_path: str,
        progress_callback: Optional[callable] = None
    ) -> str:
        """
        Create cinematic video from story data

        Args:
            story_data: Story data with scenes and video prompts
            output_path: Output video file path
            progress_callback: Optional callback for progress updates

        Returns:
            Path to created video
        """
        try:
            logger.info(f"Creating cinematic video: {story_data['title']}")
            output_path = Path(output_path)
            temp_dir = output_path.parent / "temp"
            temp_dir.mkdir(exist_ok=True)

            # Step 1: Generate narration audio
            if progress_callback:
                progress_callback("Generating narration audio...", 0.1)

            audio_path = self._generate_narration(story_data, temp_dir)

            # Step 2: Generate video clips for each scene
            if progress_callback:
                progress_callback("Generating AI video clips...", 0.2)

            video_clips = self._generate_scene_videos(
                story_data["scenes"],
                temp_dir,
                progress_callback
            )

            # Step 3: Assemble final video
            if progress_callback:
                progress_callback("Assembling final video...", 0.8)

            final_video = self._assemble_video(
                video_clips,
                audio_path,
                story_data,
                output_path
            )

            if progress_callback:
                progress_callback("Video creation complete!", 1.0)

            logger.success(f"Cinematic video created: {output_path}")
            return str(output_path)

        except Exception as e:
            logger.error(f"Error creating cinematic video: {e}")
            raise

    def _generate_narration(self, story_data: Dict, temp_dir: Path) -> str:
        """Generate voice narration from story scenes"""
        logger.info("Generating narration audio...")

        # Combine all scene narrations
        full_narration = " ".join([
            scene["narration"]
            for scene in story_data["scenes"]
        ])

        # Generate audio based on provider
        audio_path = temp_dir / "narration.mp3"

        if self.voice_provider == "gtts":
            # Use Google Text-to-Speech (FREE)
            tts = gTTS(
                text=full_narration,
                lang=self.voice_config.get("language", "en"),
                slow=False
            )
            tts.save(str(audio_path))

        elif self.voice_provider == "elevenlabs":
            # Use ElevenLabs for emotional narration
            audio_path = self._generate_elevenlabs_audio(full_narration, audio_path)

        logger.success(f"Narration audio generated: {audio_path}")
        return str(audio_path)

    def _generate_elevenlabs_audio(self, text: str, output_path: Path) -> str:
        """Generate audio using ElevenLabs API"""
        try:
            from elevenlabs import generate, save, Voice

            api_key = config.get_env("ELEVENLABS_API_KEY")
            if not api_key:
                logger.warning("ElevenLabs API key not found, falling back to gTTS")
                return self._generate_gtts_audio(text, output_path)

            # Generate audio with ElevenLabs
            voice_id = self.voice_config.get("voice_id", "21m00Tcm4TlvDq8ikWAM")  # Rachel voice
            audio = generate(
                text=text,
                voice=Voice(voice_id=voice_id),
                model="eleven_monolingual_v1"
            )

            save(audio, str(output_path))
            logger.success("ElevenLabs audio generated")
            return str(output_path)

        except Exception as e:
            logger.warning(f"ElevenLabs generation failed: {e}, falling back to gTTS")
            return self._generate_gtts_audio(text, output_path)

    def _generate_gtts_audio(self, text: str, output_path: Path) -> str:
        """Fallback to gTTS"""
        tts = gTTS(text=text, lang="en", slow=False)
        tts.save(str(output_path))
        return str(output_path)

    def _generate_scene_videos(
        self,
        scenes: List[Dict],
        temp_dir: Path,
        progress_callback: Optional[callable] = None
    ) -> List[str]:
        """Generate AI video for each scene"""
        video_clips = []

        total_scenes = len(scenes)
        for idx, scene in enumerate(scenes):
            scene_num = scene["scene_number"]
            logger.info(f"Generating video for scene {scene_num}/{total_scenes}")

            if progress_callback:
                progress = 0.2 + (0.6 * (idx / total_scenes))
                progress_callback(
                    f"Generating scene {scene_num}/{total_scenes}...",
                    progress
                )

            # Get video prompt from scene
            video_prompt = scene.get("video_prompt", scene.get("visuals", ""))

            # Add cinematic enhancements to prompt
            enhanced_prompt = self._enhance_video_prompt(scene, video_prompt)

            # Generate video clip
            output_path = temp_dir / f"scene_{scene_num}.mp4"

            try:
                result = self.video_provider.generate_video(
                    prompt=enhanced_prompt,
                    duration=scene.get("duration", 4.0),
                    style="cinematic",
                    output_path=str(output_path)
                )

                video_clips.append(result.video_path)
                logger.success(f"Scene {scene_num} video generated")

            except Exception as e:
                logger.error(f"Failed to generate scene {scene_num}: {e}")
                # Create placeholder or use stock footage fallback
                video_clips.append(self._create_fallback_clip(scene, output_path))

            # Add delay between requests to respect rate limits
            time.sleep(2)

        return video_clips

    def _enhance_video_prompt(self, scene: Dict, base_prompt: str) -> str:
        """Enhance video prompt with cinematic details"""
        enhancements = []

        # Add camera movement
        if "camera_movement" in scene:
            enhancements.append(f"Camera: {scene['camera_movement']}")

        # Add lighting
        if "lighting" in scene:
            enhancements.append(f"Lighting: {scene['lighting']}")

        # Add quality descriptors
        enhancements.extend([
            "cinematic composition",
            "4K detail",
            "depth of field",
            "professional color grading"
        ])

        enhanced = base_prompt
        if enhancements:
            enhanced += ". " + ", ".join(enhancements)

        return enhanced

    def _create_fallback_clip(self, scene: Dict, output_path: Path) -> str:
        """Create fallback clip if AI generation fails"""
        logger.warning(f"Creating fallback clip for scene {scene['scene_number']}")

        # Option 1: Try to get stock footage
        # TODO: Implement stock footage fallback

        # Option 2: Create text-based clip
        from moviepy.editor import ColorClip, TextClip, CompositeVideoClip

        # Create background
        bg = ColorClip(
            size=(1920, 1080),
            color=(20, 20, 40),
            duration=4
        )

        # Create text overlay
        text = TextClip(
            scene.get("heading", "Scene"),
            fontsize=70,
            color='white',
            font='Arial-Bold',
            size=(1600, None),
            method='caption'
        ).set_position('center').set_duration(4)

        # Composite
        video = CompositeVideoClip([bg, text])
        video.write_videofile(
            str(output_path),
            fps=30,
            codec='libx264',
            audio=False,
            logger=None
        )

        return str(output_path)

    def _assemble_video(
        self,
        video_clips: List[str],
        audio_path: str,
        story_data: Dict,
        output_path: Path
    ) -> str:
        """Assemble final video with clips, audio, and effects"""
        logger.info("Assembling final video...")

        # Load video clips
        clips = [VideoFileClip(clip) for clip in video_clips]

        # Add crossfade transitions
        transition_duration = config.get("video.transition_duration", 0.5)
        final_clips = []

        for i, clip in enumerate(clips):
            if i > 0:
                # Add crossfade from previous clip
                clip = clip.crossfadein(transition_duration)
            final_clips.append(clip)

        # Concatenate all clips
        video = concatenate_videoclips(final_clips, method="compose")

        # Load and add narration
        audio = AudioFileClip(audio_path)

        # Adjust video duration to match audio if needed
        if video.duration < audio.duration:
            # Slow down video slightly or loop last frame
            video = video.fx(lambda clip: clip.set_duration(audio.duration))
        elif video.duration > audio.duration:
            # Trim video to audio length
            video = video.subclip(0, audio.duration)

        # Add audio to video
        video = video.set_audio(audio)

        # Add title overlay (first 3 seconds)
        if config.get("video.show_title", True):
            video = self._add_title_overlay(video, story_data["title"])

        # Write final video
        video.write_videofile(
            str(output_path),
            fps=config.get("video.fps", 30),
            codec=config.get("performance.video_codec", "libx264"),
            audio_codec=config.get("performance.audio_codec", "aac"),
            bitrate=config.get("performance.video_bitrate", "5000k"),
            logger=None
        )

        # Cleanup clips
        for clip in clips:
            clip.close()
        audio.close()
        video.close()

        logger.success(f"Final video assembled: {output_path}")
        return str(output_path)

    def _add_title_overlay(self, video: VideoFileClip, title: str) -> VideoFileClip:
        """Add title overlay to video"""
        try:
            title_clip = TextClip(
                title,
                fontsize=80,
                color='white',
                font='Arial-Bold',
                stroke_color='black',
                stroke_width=2,
                size=(1600, None),
                method='caption'
            ).set_position('center').set_duration(3).fadein(0.5).fadeout(0.5)

            return CompositeVideoClip([video, title_clip])
        except Exception as e:
            logger.warning(f"Could not add title overlay: {e}")
            return video


# Example usage
if __name__ == "__main__":
    from .story_generator import StoryGenerator

    # Generate story
    story_gen = StoryGenerator()
    story = story_gen.generate_story(genre="scifi", duration=30)

    # Create cinematic video
    video_creator = CinematicVideoCreator(video_provider="luma")

    def progress(message, value):
        print(f"[{int(value*100)}%] {message}")

    output = "output/cinematic_test.mp4"
    video_creator.create_cinematic_video(story, output, progress)
    print(f"Video created: {output}")
