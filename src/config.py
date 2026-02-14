"""
YellowStories Configuration Manager

Handles loading and managing configuration from environment variables and config files.
"""

import os
from pathlib import Path
from typing import Any, Dict
import yaml
from dotenv import load_dotenv
from loguru import logger


class Config:
    """Configuration manager for YellowStories"""

    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize configuration manager

        Args:
            config_path: Path to YAML configuration file
        """
        self.project_root = Path(__file__).parent.parent
        self.config_path = self.project_root / config_path

        # Load environment variables
        env_path = self.project_root / ".env"
        load_dotenv(env_path)

        # Load YAML configuration
        self.config_data = self._load_yaml_config()

        # Initialize logging
        self._setup_logging()

    def _load_yaml_config(self) -> Dict[str, Any]:
        """Load YAML configuration file"""
        try:
            with open(self.config_path, "r") as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            logger.warning(f"Config file not found: {self.config_path}. Using defaults.")
            return {}

    def _setup_logging(self):
        """Setup logging configuration"""
        log_level = self.get("logging.level", "INFO")
        log_to_file = self.get("logging.log_to_file", True)

        if log_to_file:
            log_file = self.project_root / self.get("logging.log_file", "logs/yellowstories.log")
            log_file.parent.mkdir(parents=True, exist_ok=True)

            logger.add(
                log_file,
                rotation=f"{self.get('logging.max_file_size_mb', 10)} MB",
                retention=self.get("logging.backup_count", 5),
                level=log_level,
            )

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation

        Args:
            key: Configuration key (e.g., 'story.model')
            default: Default value if key not found

        Returns:
            Configuration value
        """
        keys = key.split(".")
        value = self.config_data

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default

        return value

    def get_env(self, key: str, default: str = "") -> str:
        """
        Get environment variable

        Args:
            key: Environment variable name
            default: Default value if not found

        Returns:
            Environment variable value
        """
        return os.getenv(key, default)

    @property
    def anthropic_api_key(self) -> str:
        """Get Anthropic API key"""
        key = self.get_env("ANTHROPIC_API_KEY")
        if not key:
            raise ValueError("ANTHROPIC_API_KEY not set in .env file")
        return key

    @property
    def pexels_api_key(self) -> str:
        """Get Pexels API key"""
        return self.get_env("PEXELS_API_KEY")

    @property
    def youtube_credentials(self) -> Dict[str, str]:
        """Get YouTube API credentials"""
        return {
            "client_id": self.get_env("YOUTUBE_CLIENT_ID"),
            "client_secret": self.get_env("YOUTUBE_CLIENT_SECRET"),
            "channel_id": self.get_env("YOUTUBE_CHANNEL_ID"),
        }

    @property
    def output_directory(self) -> Path:
        """Get output directory path"""
        output_dir = self.project_root / self.get("output.directory", "./output")
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir

    @property
    def auto_publish(self) -> bool:
        """Check if auto-publishing is enabled"""
        return self.get("youtube.auto_publish", False)

    def validate(self) -> bool:
        """
        Validate configuration

        Returns:
            True if configuration is valid
        """
        errors = []

        # Check required API keys
        if not self.get_env("ANTHROPIC_API_KEY"):
            errors.append("ANTHROPIC_API_KEY is required")

        # Check output directory
        try:
            self.output_directory
        except Exception as e:
            errors.append(f"Cannot create output directory: {e}")

        if errors:
            for error in errors:
                logger.error(f"Configuration error: {error}")
            return False

        logger.info("Configuration validated successfully")
        return True


# Global configuration instance
config = Config()
