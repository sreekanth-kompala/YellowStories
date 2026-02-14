"""
YellowStories YouTube Uploader

Handles uploading videos to YouTube with proper metadata and safety checks.
"""

import os
import pickle
from pathlib import Path
from typing import Dict, Optional
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from loguru import logger
from .config import config


class YouTubeUploader:
    """Upload videos to YouTube with metadata"""

    SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

    def __init__(self):
        """Initialize YouTube uploader"""
        self.credentials = None
        self.youtube = None
        self.credentials_file = Path("credentials/youtube_credentials.json")
        self.token_file = Path("credentials/token.pickle")

    def authenticate(self):
        """
        Authenticate with YouTube API

        This requires:
        1. Google Cloud project with YouTube Data API enabled
        2. OAuth 2.0 credentials downloaded as youtube_credentials.json
        """
        logger.info("Authenticating with YouTube API...")

        # Check for existing token
        if self.token_file.exists():
            with open(self.token_file, "rb") as token:
                self.credentials = pickle.load(token)

        # If no valid credentials, authenticate
        if not self.credentials or not self.credentials.valid:
            if self.credentials and self.credentials.expired and self.credentials.refresh_token:
                logger.info("Refreshing expired credentials...")
                self.credentials.refresh(Request())
            else:
                if not self.credentials_file.exists():
                    raise FileNotFoundError(
                        f"YouTube credentials not found at {self.credentials_file}. "
                        "Please download OAuth 2.0 credentials from Google Cloud Console."
                    )

                logger.info("Starting OAuth flow...")
                flow = InstalledAppFlow.from_client_secrets_file(
                    str(self.credentials_file), self.SCOPES
                )
                self.credentials = flow.run_local_server(port=8080)

            # Save credentials for future use
            self.token_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.token_file, "wb") as token:
                pickle.dump(self.credentials, token)

        # Build YouTube API client
        self.youtube = build("youtube", "v3", credentials=self.credentials)
        logger.success("YouTube authentication successful")

    def upload_video(
        self,
        video_path: str,
        story_data: Dict,
        thumbnail_path: Optional[str] = None,
        require_approval: bool = None,
    ) -> Dict:
        """
        Upload video to YouTube

        Args:
            video_path: Path to video file
            story_data: Story metadata
            thumbnail_path: Optional thumbnail image
            require_approval: Override auto-publish setting

        Returns:
            Upload result with video ID and URL
        """
        if not self.youtube:
            self.authenticate()

        if require_approval is None:
            require_approval = config.get("safety.require_approval", True)

        if require_approval:
            logger.warning("Manual approval required before upload")
            response = input(
                f"\nReady to upload: {story_data['title']}\n"
                f"Video: {video_path}\n"
                f"Proceed? (yes/no): "
            )
            if response.lower() not in ["yes", "y"]:
                logger.info("Upload cancelled by user")
                return {"status": "cancelled"}

        logger.info(f"Uploading video: {story_data['title']}")

        # Prepare video metadata
        title = self._format_title(story_data)
        description = self._format_description(story_data)
        tags = self._get_tags(story_data)

        body = {
            "snippet": {
                "title": title,
                "description": description,
                "tags": tags,
                "categoryId": str(config.get("youtube.category_id", 24)),  # Entertainment
            },
            "status": {
                "privacyStatus": config.get("youtube.privacy", "public"),
                "selfDeclaredMadeForKids": False,
            },
        }

        # Upload video
        try:
            media = MediaFileUpload(video_path, chunksize=-1, resumable=True)

            request = self.youtube.videos().insert(
                part=",".join(body.keys()), body=body, media_body=media
            )

            logger.info("Uploading video to YouTube...")
            response = self._resumable_upload(request)

            video_id = response["id"]
            video_url = f"https://www.youtube.com/watch?v={video_id}"

            logger.success(f"Video uploaded successfully!")
            logger.info(f"Video ID: {video_id}")
            logger.info(f"Video URL: {video_url}")

            # Upload thumbnail if provided
            if thumbnail_path and os.path.exists(thumbnail_path):
                self._upload_thumbnail(video_id, thumbnail_path)

            return {
                "status": "success",
                "video_id": video_id,
                "video_url": video_url,
                "title": title,
            }

        except Exception as e:
            logger.error(f"Error uploading video: {e}")
            return {"status": "error", "error": str(e)}

    def _resumable_upload(self, request):
        """Handle resumable upload with progress"""
        response = None
        error = None
        retry = 0

        while response is None:
            try:
                status, response = request.next_chunk()
                if status:
                    progress = int(status.progress() * 100)
                    logger.info(f"Upload progress: {progress}%")
            except Exception as e:
                error = e
                if retry < 3:
                    retry += 1
                    logger.warning(f"Upload error, retrying ({retry}/3): {e}")
                else:
                    raise

        return response

    def _upload_thumbnail(self, video_id: str, thumbnail_path: str):
        """Upload custom thumbnail"""
        try:
            logger.info("Uploading thumbnail...")
            self.youtube.thumbnails().set(
                videoId=video_id, media_body=MediaFileUpload(thumbnail_path)
            ).execute()
            logger.success("Thumbnail uploaded successfully")
        except Exception as e:
            logger.error(f"Error uploading thumbnail: {e}")

    def _format_title(self, story_data: Dict) -> str:
        """Format video title"""
        template = config.get("youtube.title_template", "{title} | YellowStories")
        title = template.format(title=story_data["title"])
        # YouTube title limit is 100 characters
        return title[:100]

    def _format_description(self, story_data: Dict) -> str:
        """Format video description"""
        template = config.get(
            "youtube.description_template",
            "An original AI-generated story.\n\n{synopsis}",
        )

        description = template.format(
            title=story_data["title"],
            synopsis=story_data.get("logline", ""),
            genre=story_data.get("genre", ""),
        )

        # Add disclaimer
        description += "\n\n⚠️ This content is 100% AI-generated."
        description += "\n🤖 Created using Claude AI and legal stock footage."

        return description

    def _get_tags(self, story_data: Dict) -> list:
        """Get video tags"""
        tags = config.get("youtube.tags", [])

        # Add genre-specific tags
        if "genre" in story_data:
            tags.append(story_data["genre"])

        # Add theme tags
        if "themes" in story_data:
            tags.extend(story_data["themes"])

        # YouTube limit is 500 characters total for tags
        return tags[:15]  # Limit number of tags

    def get_channel_info(self) -> Dict:
        """Get channel information"""
        if not self.youtube:
            self.authenticate()

        try:
            request = self.youtube.channels().list(part="snippet,statistics", mine=True)
            response = request.execute()

            if response.get("items"):
                channel = response["items"][0]
                return {
                    "title": channel["snippet"]["title"],
                    "subscribers": channel["statistics"]["subscriberCount"],
                    "videos": channel["statistics"]["videoCount"],
                    "views": channel["statistics"]["viewCount"],
                }
        except Exception as e:
            logger.error(f"Error getting channel info: {e}")
            return {}


# Example usage
if __name__ == "__main__":
    uploader = YouTubeUploader()
    uploader.authenticate()

    # Get channel info
    info = uploader.get_channel_info()
    print(f"Channel: {info.get('title')}")
    print(f"Subscribers: {info.get('subscribers')}")
