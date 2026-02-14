"""
YellowStories - Automated AI Content Creation System

A complete pipeline for generating, creating, and publishing original video content
to YouTube using AI and legal stock footage.
"""

__version__ = "1.0.0"
__author__ = "YellowStories Team"

from .config import config
from .story_generator import StoryGenerator
from .video_creator import VideoCreator
from .youtube_uploader import YouTubeUploader
from .scheduler import ContentScheduler

__all__ = [
    "config",
    "StoryGenerator",
    "VideoCreator",
    "YouTubeUploader",
    "ContentScheduler",
]
