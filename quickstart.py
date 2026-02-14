#!/usr/bin/env python3
"""
YellowStories Quick Start Script

Test the system and generate your first video!
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.config import config
from src.story_generator import StoryGenerator
from src.video_creator import VideoCreator
from loguru import logger
from rich.console import Console
from rich.prompt import Prompt, Confirm

console = Console()


def print_welcome():
    """Print welcome message"""
    console.print("\n" + "=" * 60, style="bold yellow")
    console.print("        🎬 YELLOW STORIES QUICK START 🎬        ", style="bold yellow")
    console.print("=" * 60 + "\n", style="bold yellow")


def check_configuration():
    """Check if configuration is valid"""
    console.print("[bold cyan]Checking configuration...[/bold cyan]\n")

    # Check for .env file
    env_file = Path(".env")
    if not env_file.exists():
        console.print("❌ .env file not found", style="red")
        console.print("\n[yellow]Please create .env file:[/yellow]")
        console.print("  1. Copy .env.example to .env")
        console.print("  2. Add your ANTHROPIC_API_KEY")
        console.print("  3. Add your PEXELS_API_KEY (optional)")
        return False

    # Check API key
    try:
        api_key = config.anthropic_api_key
        if not api_key or api_key == "sk-ant-xxxxxxxxxxxxxxxxxxxxx":
            console.print("❌ ANTHROPIC_API_KEY not configured", style="red")
            return False
    except ValueError:
        console.print("❌ ANTHROPIC_API_KEY not set", style="red")
        return False

    console.print("✅ Configuration looks good!\n", style="green")
    return True


def generate_first_story():
    """Generate your first story"""
    console.print("[bold cyan]Step 1: Generating Story[/bold cyan]\n")

    # Ask for genre
    genres = ["scifi", "fantasy", "thriller", "mystery", "adventure"]
    console.print("Available genres:", ", ".join(genres))
    genre = Prompt.ask("Choose a genre", choices=genres, default="scifi")

    console.print(f"\n[yellow]Generating {genre} story...[/yellow]\n")

    try:
        generator = StoryGenerator()
        story = generator.generate_story(genre=genre, duration=60)

        console.print(f"✅ Story generated: [green]{story['title']}[/green]")
        console.print(f"   Logline: {story['logline']}\n")

        # Save story
        story_path = generator.save_story(story)
        console.print(f"💾 Saved to: [blue]{story_path}[/blue]\n")

        return story, story_path

    except Exception as e:
        console.print(f"❌ Error generating story: {e}", style="red")
        logger.exception("Story generation failed")
        return None, None


def create_first_video(story):
    """Create your first video"""
    console.print("[bold cyan]Step 2: Creating Video[/bold cyan]\n")

    create_video = Confirm.ask("Create video from this story?", default=True)

    if not create_video:
        console.print("Skipping video creation\n")
        return None

    console.print("[yellow]Creating video (this may take a few minutes)...[/yellow]\n")
    console.print("ℹ️  Note: Video creation requires Pexels API key for stock footage")
    console.print("   If not set, placeholder clips will be used.\n")

    try:
        creator = VideoCreator()
        video_path = creator.create_video(story)

        console.print(f"✅ Video created: [green]{video_path}[/green]\n")
        return video_path

    except Exception as e:
        console.print(f"❌ Error creating video: {e}", style="red")
        logger.exception("Video creation failed")
        return None


def show_next_steps(story_path, video_path):
    """Show what to do next"""
    console.print("\n" + "=" * 60, style="bold green")
    console.print("        🎉 QUICK START COMPLETE! 🎉        ", style="bold green")
    console.print("=" * 60 + "\n", style="bold green")

    console.print("[bold]What you created:[/bold]")
    if story_path:
        console.print(f"  📝 Story: {story_path}")
    if video_path:
        console.print(f"  🎥 Video: {video_path}")

    console.print("\n[bold]Next steps:[/bold]")
    console.print("  1. View your video file")
    console.print("  2. Configure YouTube API (see README)")
    console.print("  3. Upload to YouTube:")
    console.print(f"     [cyan]python -m src.main upload {video_path}[/cyan]")
    console.print("  4. Set up automation:")
    console.print("     [cyan]python -m src.main schedule[/cyan]")

    console.print("\n[bold]Learn more:[/bold]")
    console.print("  • Read README.md for full documentation")
    console.print("  • Edit config.yaml to customize settings")
    console.print("  • Run 'python -m src.main --help' for all commands")

    console.print("\n[green]Happy content creating! 🚀[/green]\n")


def main():
    """Main quick start flow"""
    print_welcome()

    # Check configuration
    if not check_configuration():
        console.print("\n[red]Please fix configuration issues and try again.[/red]\n")
        sys.exit(1)

    # Generate story
    story, story_path = generate_first_story()
    if not story:
        console.print("\n[red]Quick start failed. Check logs for details.[/red]\n")
        sys.exit(1)

    # Create video (optional)
    video_path = create_first_video(story)

    # Show next steps
    show_next_steps(story_path, video_path)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Quick start cancelled.[/yellow]\n")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]Unexpected error: {e}[/red]\n", style="red")
        logger.exception("Quick start failed")
        sys.exit(1)
