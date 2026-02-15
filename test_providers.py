#!/usr/bin/env python3
"""
Test and Compare AI Providers

Tests all configured AI providers and compares their output quality, speed, and cost.
"""

import time
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.story_generator import StoryGenerator
from src.ai_providers import list_available_providers
from src.config import config
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from loguru import logger

console = Console()


def test_provider(provider_name: str, test_genre: str = "scifi") -> dict:
    """
    Test a single AI provider

    Args:
        provider_name: Provider to test (claude, gemini, groq)
        test_genre: Genre for test story

    Returns:
        Test results dictionary
    """
    try:
        console.print(f"\n[cyan]Testing {provider_name.upper()}...[/cyan]")

        # Initialize generator with this provider
        generator = StoryGenerator(provider_override=provider_name)

        # Time the generation
        start_time = time.time()

        # Generate short story for testing
        story = generator.generate_story(genre=test_genre, duration=30)

        elapsed_time = time.time() - start_time

        # Calculate metrics
        word_count = len(story.get("logline", "").split())
        scene_count = len(story.get("scenes", []))

        return {
            "success": True,
            "provider": provider_name,
            "time": elapsed_time,
            "title": story.get("title", "N/A"),
            "word_count": word_count,
            "scene_count": scene_count,
            "error": None,
        }

    except Exception as e:
        logger.error(f"Error testing {provider_name}: {e}")
        return {
            "success": False,
            "provider": provider_name,
            "time": 0,
            "title": "N/A",
            "word_count": 0,
            "scene_count": 0,
            "error": str(e),
        }


def display_results(results: list):
    """Display test results in a table"""
    console.print("\n")
    table = Table(title="🤖 AI Provider Comparison Results")

    table.add_column("Provider", style="cyan", no_wrap=True)
    table.add_column("Status", style="green")
    table.add_column("Speed", style="yellow")
    table.add_column("Title Sample", style="white")
    table.add_column("Scenes", justify="center")

    for result in results:
        if result["success"]:
            status = "✅ Success"
            speed = f"{result['time']:.1f}s"
            title = result["title"][:40]
            scenes = str(result["scene_count"])
        else:
            status = "❌ Failed"
            speed = "N/A"
            title = f"Error: {result['error'][:30]}"
            scenes = "N/A"

        table.add_row(
            result["provider"].upper(),
            status,
            speed,
            title,
            scenes
        )

    console.print(table)


def display_provider_info():
    """Display available providers and their info"""
    console.print("\n")
    table = Table(title="📋 Available AI Providers")

    table.add_column("Provider", style="cyan")
    table.add_column("Tier", style="yellow")
    table.add_column("Cost", style="green")
    table.add_column("Quality", style="magenta")
    table.add_column("Speed", style="blue")

    providers = list_available_providers()
    for name, info in providers.items():
        table.add_row(
            info["name"],
            info["tier"].upper(),
            info["cost"],
            info["quality"],
            info["speed"]
        )

    console.print(table)


def check_api_keys():
    """Check which API keys are configured"""
    console.print("\n[bold cyan]Checking API Keys...[/bold cyan]\n")

    keys_status = {}

    # Check each provider
    providers = ["claude", "gemini", "groq"]
    for provider in providers:
        provider_config = config.get(f"story.providers.{provider}", {})
        api_key_env = provider_config.get("api_key_env")

        if api_key_env:
            api_key = config.get_env(api_key_env)
            if api_key and not api_key.startswith("xxxxx") and not api_key.startswith("sk-ant-xxxxx"):
                keys_status[provider] = "✅ Configured"
            else:
                keys_status[provider] = "❌ Not set"
        else:
            keys_status[provider] = "⚠️  Not configured"

    # Display status
    for provider, status in keys_status.items():
        console.print(f"  {provider.upper()}: {status}")

    return keys_status


def main():
    """Main test function"""
    console.print(Panel.fit(
        "[bold yellow]🤖 AI Provider Testing Tool[/bold yellow]\n"
        "Tests all configured providers and compares performance",
        border_style="yellow"
    ))

    # Show available providers
    display_provider_info()

    # Check API keys
    keys_status = check_api_keys()

    # Determine which providers to test
    providers_to_test = [
        provider for provider, status in keys_status.items()
        if status == "✅ Configured"
    ]

    if not providers_to_test:
        console.print("\n[red]❌ No API keys configured! Please set up at least one provider.[/red]")
        console.print("\n[yellow]Setup instructions:[/yellow]")
        console.print("1. Copy .env.example to .env")
        console.print("2. Add API keys for providers you want to use")
        console.print("3. Run this script again")
        return

    console.print(f"\n[green]Testing {len(providers_to_test)} provider(s)...[/green]")

    # Test each provider
    results = []
    for provider in providers_to_test:
        result = test_provider(provider, test_genre="scifi")
        results.append(result)

    # Display results
    display_results(results)

    # Recommendations
    console.print("\n[bold cyan]💡 Recommendations:[/bold cyan]")

    successful = [r for r in results if r["success"]]
    if successful:
        # Fastest provider
        fastest = min(successful, key=lambda x: x["time"])
        console.print(f"  ⚡ Fastest: {fastest['provider'].upper()} ({fastest['time']:.1f}s)")

        # Recommend free providers
        free_providers = [r for r in successful if r["provider"] in ["gemini", "groq"]]
        if free_providers:
            console.print(f"  🆓 Free options available: {', '.join([p['provider'].upper() for p in free_providers])}")

    console.print("\n[yellow]To switch providers:[/yellow]")
    console.print("  Edit config.yaml and change 'story.provider' to your preferred provider")

    console.print("\n✅ Testing complete!\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Testing cancelled.[/yellow]\n")
    except Exception as e:
        console.print(f"\n[red]Error: {e}[/red]\n")
        logger.exception("Test failed")
