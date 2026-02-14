"""
YellowStories AI Story Generator

Generates original stories using Claude AI with complete copyright safety.
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Optional
from anthropic import Anthropic
from loguru import logger
from .config import config


class StoryGenerator:
    """AI-powered story generator using Claude"""

    def __init__(self):
        """Initialize the story generator"""
        self.client = Anthropic(api_key=config.anthropic_api_key)
        self.model = config.get("story.model", "claude-sonnet-4-5-20250929")
        self.max_tokens = config.get("story.max_tokens", 4000)
        self.temperature = config.get("story.temperature", 0.9)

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

        # Generate story using Claude
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
                messages=[{"role": "user", "content": prompt}],
            )

            # Parse the response
            story_text = message.content[0].text
            story_data = self._parse_story(story_text, genre)

            logger.success(f"Generated story: {story_data['title']}")
            return story_data

        except Exception as e:
            logger.error(f"Error generating story: {e}")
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
   - Suggested footage keywords (for finding stock footage)

OUTPUT FORMAT (JSON):
{{
  "title": "Story Title",
  "logline": "One sentence story summary",
  "genre": "{genre}",
  "mood": "atmospheric description",
  "scenes": [
    {{
      "scene_number": 1,
      "heading": "Scene description",
      "visuals": "Detailed visual description",
      "narration": "Voiceover script text",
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
            story_data["model"] = self.model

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
                "model": self.model,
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
