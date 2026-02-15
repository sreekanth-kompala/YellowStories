"""
YellowStories AI Story Generator

Multi-provider AI story generation supporting Claude, Gemini, and Groq.
Generates original stories with complete copyright safety.
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Optional
from loguru import logger
from .config import config
from .ai_providers import AIProviderFactory, get_provider_info


class StoryGenerator:
    """AI-powered story generator with multi-provider support"""

    def __init__(self, provider_override: Optional[str] = None):
        """
        Initialize the story generator

        Args:
            provider_override: Override provider from config (optional)
        """
        # Get provider from config or override
        self.provider_name = provider_override or config.get("story.provider", "gemini")

        # Get provider configuration
        provider_config = config.get(f"story.providers.{self.provider_name}", {})

        if not provider_config:
            raise ValueError(
                f"Provider '{self.provider_name}' not configured in config.yaml. "
                f"Available: claude, gemini, groq"
            )

        # Get API key
        api_key_env = provider_config.get("api_key_env")
        api_key = config.get_env(api_key_env)

        if not api_key or api_key.startswith("xxxxx") or api_key.startswith("sk-ant-xxxxx"):
            raise ValueError(
                f"API key for {self.provider_name} not set. "
                f"Please set {api_key_env} in your .env file. "
                f"Get it from: {get_provider_info(self.provider_name).get('signup')}"
            )

        # Get model name
        model = provider_config.get("model")

        # Create AI provider
        self.ai_provider = AIProviderFactory.create_provider(
            self.provider_name,
            api_key,
            model
        )

        # Get generation settings
        self.max_tokens = config.get("story.max_tokens", 4000)
        self.temperature = config.get("story.temperature", 0.9)

        # Log provider info
        info = get_provider_info(self.provider_name)
        logger.info(f"Story generator initialized with {info.get('name')} "
                   f"({info.get('tier')}, {info.get('quality')} quality)")

    def generate_story(
        self,
        genre: Optional[str] = None,
        duration: int = 60,
        custom_prompt: Optional[str] = None,
    ) -> Dict[str, any]:
        """
        Generate an original story

        Args:
            genre: Story genre (scifi, fantasy, thriller, etc.)
            duration: Target video duration in seconds
            custom_prompt: Optional custom prompt for specific story requirements

        Returns:
            Dictionary containing story data
        """
        if not genre:
            genres = config.get("story.genres", ["scifi", "fantasy", "thriller"])
            genre = random.choice(genres)

        logger.info(f"Generating {genre} story for {duration}s video...")

        # Calculate approximate word count based on duration
        # Average speaking rate: 150 words per minute
        target_words = int((duration / 60) * 150)
        num_scenes = config.get("story.scenes", 3)

        # Build the prompt
        prompt = self._build_story_prompt(genre, target_words, num_scenes, custom_prompt)

        # Generate story using configured AI provider
        try:
            story_text = self.ai_provider.generate(
                prompt=prompt,
                max_tokens=self.max_tokens,
                temperature=self.temperature
            )

            # Parse the response
            story_data = self._parse_story(story_text, genre)

            logger.success(f"Generated story: {story_data['title']} using {self.ai_provider.get_provider_name()}")
            return story_data

        except Exception as e:
            logger.error(f"Error generating story with {self.provider_name}: {e}")
            raise

    def _build_story_prompt(
        self, genre: str, target_words: int, num_scenes: int, custom_prompt: Optional[str]
    ) -> str:
        """Build the Claude prompt for story generation"""

        base_prompt = f"""You are a creative storytelling AI for YellowStories, a YouTube channel that publishes original short films.

Generate a COMPLETELY ORIGINAL {genre} story for a {target_words}-word short film ({num_scenes} scenes).

CRITICAL REQUIREMENTS:
- Create 100% original characters, plot, and dialogue
- DO NOT reference existing movies, books, or copyrighted works
- Make it cinematic and visually descriptive
- Include scene descriptions suitable for stock footage selection
- Keep it engaging and suitable for YouTube audience
- Each scene should be visually distinct

STORY STRUCTURE:
1. Title (catchy, under 8 words)
2. Logline (one-sentence synopsis)
3. {num_scenes} scenes with:
   - Scene number and heading
   - Visual description (what we'll see)
   - Narrative text (voiceover script)
   - AI Video Generation Prompt (for Runway/Luma/Pika - ultra-detailed, cinematic)
   - Camera movements and lighting
   - Suggested footage keywords (for stock footage fallback)

OUTPUT FORMAT (JSON):
{{
  "title": "Story Title",
  "logline": "One sentence story summary",
  "genre": "{genre}",
  "mood": "atmospheric description",
  "visual_style": "cinematic style description (e.g., Pixar-style realism, neo-noir, dreamlike)",
  "scenes": [
    {{
      "scene_number": 1,
      "heading": "Scene description",
      "duration": 4-5,
      "visuals": "Detailed visual description",
      "narration": "Voiceover script text",
      "video_prompt": "Ultra-detailed cinematic prompt for AI video generation. Include: characters, actions, environment, lighting, mood, camera movement, effects, style. Example: 'Ultra-realistic 3D cinematic animation of a lonely small dog standing in heavy rain at night under flickering streetlights. Wet fur, dramatic thunder, realistic rain particles, emotional atmosphere. Cinematic camera slow zoom, depth of field, 4K detail, Pixar-style realism.'",
      "camera_movement": "Camera direction (pan, zoom, dolly, static, etc.)",
      "lighting": "Lighting description (golden hour, dramatic shadows, soft glow, etc.)",
      "footage_keywords": ["keyword1", "keyword2", "keyword3"]
    }}
  ],
  "themes": ["theme1", "theme2"]
}}

{custom_prompt if custom_prompt else ""}

Generate the story now in valid JSON format:"""

        return base_prompt

    def _parse_story(self, story_text: str, genre: str) -> Dict[str, any]:
        """Parse the Claude response into structured story data"""
        try:
            # Try to extract JSON from the response
            # Claude might wrap it in markdown code blocks
            if "```json" in story_text:
                json_start = story_text.find("```json") + 7
                json_end = story_text.find("```", json_start)
                story_text = story_text[json_start:json_end].strip()
            elif "```" in story_text:
                json_start = story_text.find("```") + 3
                json_end = story_text.find("```", json_start)
                story_text = story_text[json_start:json_end].strip()

            story_data = json.loads(story_text)

            # Add metadata
            story_data["generated_at"] = datetime.now().isoformat()
            story_data["genre"] = genre
            story_data["ai_provider"] = self.provider_name
            story_data["ai_model"] = self.ai_provider.model
            story_data["provider_info"] = get_provider_info(self.provider_name)

            return story_data

        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse story JSON: {e}")
            logger.debug(f"Raw response: {story_text[:500]}")

            # Fallback: create structured data from text
            return {
                "title": "Untitled Story",
                "logline": "An AI-generated story",
                "genre": genre,
                "scenes": [
                    {
                        "scene_number": 1,
                        "heading": "Generated Scene",
                        "visuals": "Visual content",
                        "narration": story_text[:500],
                        "footage_keywords": [genre, "cinematic", "dramatic"],
                    }
                ],
                "generated_at": datetime.now().isoformat(),
                "ai_provider": self.provider_name,
                "ai_model": self.ai_provider.model,
            }

    def save_story(self, story_data: Dict[str, any], output_dir: str = None) -> str:
        """
        Save story to JSON file

        Args:
            story_data: Story data dictionary
            output_dir: Output directory path

        Returns:
            Path to saved file
        """
        if not output_dir:
            output_dir = config.output_directory

        # Create filename
        title_slug = story_data["title"].lower().replace(" ", "_")[:50]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{timestamp}_{title_slug}.json"
        filepath = output_dir / filename

        # Save to file
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(story_data, f, indent=2, ensure_ascii=False)

        logger.info(f"Story saved to: {filepath}")
        return str(filepath)

    def generate_trending_story(self, trend: str) -> Dict[str, any]:
        """
        Generate a story inspired by a current trend (without copying)

        Args:
            trend: Trend description or keyword

        Returns:
            Story data dictionary
        """
        custom_prompt = f"""
TREND INSPIRATION: {trend}

Create an ORIGINAL story that captures the essence/theme of this trend
WITHOUT copying any specific content. Focus on the underlying themes,
emotions, or concepts that make this trend interesting.
"""
        return self.generate_story(custom_prompt=custom_prompt)


# Example usage
if __name__ == "__main__":
    generator = StoryGenerator()

    # Generate a random story
    story = generator.generate_story()
    print(f"Generated: {story['title']}")
    print(f"Logline: {story['logline']}")

    # Save to file
    generator.save_story(story)
