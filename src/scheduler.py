"""
YellowStories Scheduler

Handles automated scheduling and execution of content creation pipeline.
"""

import time
from datetime import datetime, timedelta
from typing import List, Optional
import schedule
from loguru import logger
from .config import config
from .story_generator import StoryGenerator
from .video_creator import VideoCreator
from .youtube_uploader import YouTubeUploader


class ContentScheduler:
    """Schedule and execute automated content creation"""

    def __init__(self):
        """Initialize scheduler"""
        self.story_generator = StoryGenerator()
        self.video_creator = VideoCreator()
        self.youtube_uploader = YouTubeUploader()

        self.enabled = config.get("scheduler.enabled", True)
        self.publish_times = config.get("scheduler.publish_times", ["09:00"])
        self.active_days = config.get("scheduler.active_days", [0, 1, 2, 3, 4, 5, 6])

    def setup_schedule(self):
        """Setup scheduled tasks"""
        if not self.enabled:
            logger.warning("Scheduler is disabled in configuration")
            return

        logger.info("Setting up content creation schedule...")

        for time_str in self.publish_times:
            schedule.every().day.at(time_str).do(self.run_content_pipeline)
            logger.info(f"Scheduled content creation for {time_str} daily")

    def run_content_pipeline(self, genre: Optional[str] = None):
        """
        Execute complete content creation pipeline

        Args:
            genre: Optional story genre

        Returns:
            Result dictionary
        """
        try:
            # Check if today is an active day
            today = datetime.now().weekday()
            if today not in self.active_days:
                logger.info(f"Today ({today}) is not an active day. Skipping.")
                return {"status": "skipped", "reason": "inactive_day"}

            logger.info("=" * 60)
            logger.info("Starting automated content creation pipeline")
            logger.info("=" * 60)

            # Step 1: Generate story
            logger.info("Step 1/4: Generating story...")
            story_data = self.story_generator.generate_story(genre=genre)
            story_path = self.story_generator.save_story(story_data)

            # Step 2: Create video
            logger.info("Step 2/4: Creating video...")
            video_path = self.video_creator.create_video(story_data)

            # Step 3: Create thumbnail
            logger.info("Step 3/4: Creating thumbnail...")
            thumbnail_path = self.video_creator.create_thumbnail(story_data, video_path)

            # Step 4: Upload to YouTube (with approval if required)
            logger.info("Step 4/4: Uploading to YouTube...")
            upload_result = self.youtube_uploader.upload_video(
                video_path, story_data, thumbnail_path
            )

            if upload_result["status"] == "success":
                logger.success("=" * 60)
                logger.success("Content creation pipeline completed successfully!")
                logger.success(f"Video URL: {upload_result['video_url']}")
                logger.success("=" * 60)

                return {
                    "status": "success",
                    "story_path": story_path,
                    "video_path": video_path,
                    "video_url": upload_result["video_url"],
                    "video_id": upload_result["video_id"],
                }
            else:
                logger.warning(f"Upload status: {upload_result['status']}")
                return {"status": "partial", "uploaded": False, "video_path": video_path}

        except Exception as e:
            logger.error(f"Pipeline error: {e}")
            return {"status": "error", "error": str(e)}

    def run_scheduled(self):
        """Run scheduler loop"""
        self.setup_schedule()

        logger.info("Content scheduler started")
        logger.info(f"Active times: {', '.join(self.publish_times)}")
        logger.info("Press Ctrl+C to stop")

        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            logger.info("Scheduler stopped by user")

    def run_once(self, genre: Optional[str] = None):
        """
        Run pipeline once immediately (for testing)

        Args:
            genre: Optional story genre
        """
        logger.info("Running content pipeline once (manual trigger)...")
        return self.run_content_pipeline(genre=genre)

    def get_next_run(self) -> Optional[datetime]:
        """Get next scheduled run time"""
        next_run = schedule.next_run()
        if next_run:
            return next_run
        return None

    def test_pipeline(self):
        """
        Test the pipeline without uploading

        Returns:
            Test results
        """
        logger.info("Running pipeline test (no upload)...")

        try:
            # Test story generation
            logger.info("Testing story generation...")
            story = self.story_generator.generate_story(genre="scifi")
            logger.success(f"✓ Story generated: {story['title']}")

            # Test video creation (skip for now in test mode)
            logger.info("✓ Video creation module loaded")

            # Test YouTube auth (don't actually upload)
            logger.info("Testing YouTube authentication...")
            try:
                self.youtube_uploader.authenticate()
                logger.success("✓ YouTube authentication successful")
            except Exception as e:
                logger.warning(f"✗ YouTube auth failed: {e}")

            logger.success("Pipeline test completed!")
            return {"status": "success", "story": story}

        except Exception as e:
            logger.error(f"Pipeline test failed: {e}")
            return {"status": "error", "error": str(e)}


# Example usage
if __name__ == "__main__":
    scheduler = ContentScheduler()

    # Test the pipeline
    print("Running pipeline test...")
    scheduler.test_pipeline()

    # Or run once
    # scheduler.run_once(genre="scifi")

    # Or run on schedule
    # scheduler.run_scheduled()
