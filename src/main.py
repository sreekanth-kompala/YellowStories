"""
YellowStories Main Application

Automated AI-powered content creation for YouTube.
100% legal, copyright-safe video generation using Claude AI and stock footage.
"""

import sys
import argparse
from pathlib import Path
from loguru import logger
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from .config import config
from .story_generator import StoryGenerator
from .video_creator import VideoCreator
from .youtube_uploader import YouTubeUploader
from .scheduler import ContentScheduler


console = Console()


def print_banner():
    """Print application banner"""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🎬 YELLOW STORIES 🎬                        ║
║                                                           ║
║     AI-Powered Automated Content Creation System          ║
║                                                           ║
║  Generate ➜ Create ➜ Publish                             ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """
    console.print(banner, style="bold yellow")


def cmd_generate_story(args):
    """Generate a story"""
    console.print("\n[bold cyan]Generating Story...[/bold cyan]\n")

    generator = StoryGenerator()
    story = generator.generate_story(genre=args.genre, duration=args.duration)

    # Save story
    story_path = generator.save_story(story)

    # Display story info
    table = Table(title="Generated Story")
    table.add_column("Field", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Title", story["title"])
    table.add_row("Genre", story["genre"])
    table.add_row("Logline", story["logline"])
    table.add_row("Scenes", str(len(story["scenes"])))
    table.add_row("Saved to", story_path)

    console.print(table)
    console.print(f"\n✅ Story generated successfully!\n")

    return story


def cmd_create_video(args):
    """Create video from story"""
    import json

    console.print("\n[bold cyan]Creating Video...[/bold cyan]\n")

    # Load story
    if args.story_file:
        with open(args.story_file, "r") as f:
            story = json.load(f)
    else:
        # Generate new story
        generator = StoryGenerator()
        story = generator.generate_story(genre=args.genre)

    # Create video
    creator = VideoCreator()
    video_path = creator.create_video(story)

    # Create thumbnail
    thumbnail_path = creator.create_thumbnail(story, video_path)

    console.print(f"\n✅ Video created: [green]{video_path}[/green]")
    console.print(f"✅ Thumbnail created: [green]{thumbnail_path}[/green]\n")

    return video_path


def cmd_upload_video(args):
    """Upload video to YouTube"""
    console.print("\n[bold cyan]Uploading to YouTube...[/bold cyan]\n")

    uploader = YouTubeUploader()

    # Load story metadata if provided
    story_data = {"title": "AI Generated Story", "logline": "An original AI story"}

    if args.story_file:
        import json

        with open(args.story_file, "r") as f:
            story_data = json.load(f)

    # Upload
    result = uploader.upload_video(
        args.video_file, story_data, thumbnail_path=args.thumbnail, require_approval=True
    )

    if result["status"] == "success":
        console.print(f"\n✅ Video uploaded successfully!")
        console.print(f"🔗 URL: [blue]{result['video_url']}[/blue]\n")
    else:
        console.print(f"\n❌ Upload failed: {result.get('error', 'Unknown error')}\n")


def cmd_run_pipeline(args):
    """Run complete content creation pipeline"""
    console.print("\n[bold cyan]Running Complete Pipeline...[/bold cyan]\n")

    scheduler = ContentScheduler()
    result = scheduler.run_once(genre=args.genre)

    if result["status"] == "success":
        console.print("\n✅ Pipeline completed successfully!")
        console.print(f"🔗 Video URL: [blue]{result['video_url']}[/blue]\n")
    else:
        console.print(f"\n⚠️ Pipeline status: {result['status']}\n")


def cmd_schedule(args):
    """Start scheduler"""
    console.print("\n[bold cyan]Starting Content Scheduler...[/bold cyan]\n")

    scheduler = ContentScheduler()

    # Show schedule info
    table = Table(title="Schedule Configuration")
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="green")

    publish_times = config.get("scheduler.publish_times", [])
    table.add_row("Publish Times", ", ".join(publish_times))
    table.add_row("Auto Publish", str(config.get("youtube.auto_publish", False)))
    table.add_row("Require Approval", str(config.get("safety.require_approval", True)))

    console.print(table)

    # Start scheduler
    scheduler.run_scheduled()


def cmd_test(args):
    """Test pipeline"""
    console.print("\n[bold cyan]Testing Pipeline...[/bold cyan]\n")

    scheduler = ContentScheduler()
    result = scheduler.test_pipeline()

    if result["status"] == "success":
        console.print("\n✅ All tests passed!\n")
    else:
        console.print(f"\n❌ Tests failed: {result.get('error')}\n")


def cmd_channel_info(args):
    """Get YouTube channel info"""
    console.print("\n[bold cyan]Fetching Channel Info...[/bold cyan]\n")

    uploader = YouTubeUploader()
    info = uploader.get_channel_info()

    if info:
        table = Table(title="YouTube Channel")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Channel", info.get("title", "N/A"))
        table.add_row("Subscribers", info.get("subscribers", "N/A"))
        table.add_row("Total Videos", info.get("videos", "N/A"))
        table.add_row("Total Views", info.get("views", "N/A"))

        console.print(table)
    else:
        console.print("❌ Could not fetch channel info\n")


def main():
    """Main CLI entry point"""
    print_banner()

    parser = argparse.ArgumentParser(
        description="YellowStories - Automated AI Content Creation"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Generate story command
    gen_parser = subparsers.add_parser("generate", help="Generate a story")
    gen_parser.add_argument("--genre", type=str, help="Story genre")
    gen_parser.add_argument("--duration", type=int, default=60, help="Video duration (seconds)")

    # Create video command
    video_parser = subparsers.add_parser("create-video", help="Create video from story")
    video_parser.add_argument("--story-file", type=str, help="Path to story JSON file")
    video_parser.add_argument("--genre", type=str, help="Genre if generating new story")

    # Upload command
    upload_parser = subparsers.add_parser("upload", help="Upload video to YouTube")
    upload_parser.add_argument("video_file", type=str, help="Path to video file")
    upload_parser.add_argument("--story-file", type=str, help="Path to story JSON file")
    upload_parser.add_argument("--thumbnail", type=str, help="Path to thumbnail image")

    # Run pipeline command
    run_parser = subparsers.add_parser("run", help="Run complete pipeline once")
    run_parser.add_argument("--genre", type=str, help="Story genre")

    # Schedule command
    schedule_parser = subparsers.add_parser("schedule", help="Start scheduler")

    # Test command
    test_parser = subparsers.add_parser("test", help="Test pipeline")

    # Channel info command
    info_parser = subparsers.add_parser("channel-info", help="Get YouTube channel info")

    args = parser.parse_args()

    # Validate configuration
    if not config.validate():
        console.print("\n❌ Configuration validation failed. Check .env file.\n", style="red")
        sys.exit(1)

    # Execute command
    commands = {
        "generate": cmd_generate_story,
        "create-video": cmd_create_video,
        "upload": cmd_upload_video,
        "run": cmd_run_pipeline,
        "schedule": cmd_schedule,
        "test": cmd_test,
        "channel-info": cmd_channel_info,
    }

    if args.command in commands:
        try:
            commands[args.command](args)
        except KeyboardInterrupt:
            console.print("\n\n⚠️ Operation cancelled by user\n")
        except Exception as e:
            logger.exception("Error executing command")
            console.print(f"\n❌ Error: {e}\n", style="red")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
