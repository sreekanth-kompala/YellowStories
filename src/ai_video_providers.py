"""
AI Video Generation Providers
Multi-provider support for cinematic 3D video generation
"""

import os
import time
import requests
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from loguru import logger
from pathlib import Path
import replicate


@dataclass
class VideoGenerationResult:
    """Result of video generation"""
    video_url: str
    video_path: Optional[str] = None
    duration: float = 0.0
    provider: str = ""
    cost: float = 0.0
    metadata: Dict = None


class AIVideoProvider(ABC):
    """Base class for AI video generation providers"""

    def __init__(self, api_key: str, config: Dict):
        self.api_key = api_key
        self.config = config
        self.name = self.__class__.__name__.replace('Provider', '')

    @abstractmethod
    def generate_video(
        self,
        prompt: str,
        duration: float = 4.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video from text prompt"""
        pass

    @abstractmethod
    def is_available(self) -> bool:
        """Check if provider is properly configured"""
        pass

    def download_video(self, url: str, output_path: str) -> str:
        """Download video from URL to local path"""
        try:
            response = requests.get(url, stream=True, timeout=300)
            response.raise_for_status()

            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)

            logger.success(f"Downloaded video to {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Error downloading video: {e}")
            raise


class LumaAIProvider(AIVideoProvider):
    """Luma AI Dream Machine Provider (FREE: 30 videos/month)"""

    def __init__(self, api_key: str, config: Dict):
        super().__init__(api_key, config)
        self.base_url = "https://api.lumalabs.ai/dream-machine/v1"

    def is_available(self) -> bool:
        return bool(self.api_key)

    def generate_video(
        self,
        prompt: str,
        duration: float = 5.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video using Luma AI"""
        try:
            logger.info(f"Generating video with Luma AI: {prompt[:100]}...")

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            # Create generation request
            payload = {
                "prompt": prompt,
                "aspect_ratio": "16:9",
                "loop": False
            }

            response = requests.post(
                f"{self.base_url}/generations",
                headers=headers,
                json=payload,
                timeout=60
            )
            response.raise_for_status()

            generation_id = response.json()["id"]
            logger.info(f"Luma generation started: {generation_id}")

            # Poll for completion
            video_url = self._poll_generation(generation_id, headers)

            # Download if output path provided
            local_path = None
            if output_path:
                local_path = self.download_video(video_url, output_path)

            return VideoGenerationResult(
                video_url=video_url,
                video_path=local_path,
                duration=5.0,
                provider="Luma AI",
                cost=0.0,  # Free tier
                metadata={"generation_id": generation_id}
            )

        except Exception as e:
            logger.error(f"Luma AI generation failed: {e}")
            raise

    def _poll_generation(self, generation_id: str, headers: Dict, max_wait: int = 300) -> str:
        """Poll generation status until complete"""
        start_time = time.time()

        while time.time() - start_time < max_wait:
            response = requests.get(
                f"{self.base_url}/generations/{generation_id}",
                headers=headers,
                timeout=30
            )
            response.raise_for_status()

            data = response.json()
            status = data.get("state")

            if status == "completed":
                video_url = data["assets"]["video"]
                logger.success(f"Luma video generation completed!")
                return video_url
            elif status == "failed":
                raise Exception(f"Luma generation failed: {data.get('failure_reason')}")

            logger.info(f"Luma generation status: {status}... waiting")
            time.sleep(10)

        raise TimeoutError("Luma generation timed out")


class ReplicateProvider(AIVideoProvider):
    """Replicate Multi-Model Provider (Pay-per-use, very cheap)"""

    def __init__(self, api_key: str, config: Dict):
        super().__init__(api_key, config)
        self.model = config.get("model", "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816fd4af51f3149fa7a9e0b5ffcf1b8172438")
        os.environ["REPLICATE_API_TOKEN"] = api_key

    def is_available(self) -> bool:
        return bool(self.api_key)

    def generate_video(
        self,
        prompt: str,
        duration: float = 4.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video using Replicate"""
        try:
            logger.info(f"Generating video with Replicate: {prompt[:100]}...")

            # For Stable Video Diffusion, we need an image first
            # We'll use text-to-image then image-to-video

            # Step 1: Generate initial image
            image_model = "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b"
            image_output = replicate.run(
                image_model,
                input={
                    "prompt": prompt,
                    "num_outputs": 1,
                    "width": 1024,
                    "height": 576  # 16:9 aspect ratio
                }
            )

            image_url = image_output[0]
            logger.info("Initial frame generated")

            # Step 2: Animate the image
            output = replicate.run(
                self.model,
                input={
                    "input_image": image_url,
                    "cond_aug": 0.02,
                    "decoding_t": 14,
                    "video_length": "14_frames_with_svd",
                    "sizing_strategy": "maintain_aspect_ratio",
                    "motion_bucket_id": 127,
                    "frames_per_second": 6
                }
            )

            video_url = output
            logger.success("Replicate video generation completed!")

            # Download if output path provided
            local_path = None
            if output_path:
                local_path = self.download_video(video_url, output_path)

            return VideoGenerationResult(
                video_url=video_url,
                video_path=local_path,
                duration=2.3,  # ~14 frames at 6 fps
                provider="Replicate",
                cost=0.05,  # Approximate cost
                metadata={"model": self.model}
            )

        except Exception as e:
            logger.error(f"Replicate generation failed: {e}")
            raise


class HaiperAIProvider(AIVideoProvider):
    """Haiper AI Provider (COMPLETELY FREE, unlimited)"""

    def __init__(self, api_key: str, config: Dict):
        super().__init__(api_key, config)
        # Note: Haiper doesn't have official API yet
        # This is a placeholder for web automation
        self.base_url = "https://haiper.ai"

    def is_available(self) -> bool:
        # Always available (no API key needed for web automation)
        return True

    def generate_video(
        self,
        prompt: str,
        duration: float = 4.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video using Haiper AI (via web automation)"""
        # TODO: Implement web automation or wait for official API
        logger.warning("Haiper AI requires web automation - not yet implemented")
        logger.info("Falling back to alternative provider...")
        raise NotImplementedError("Haiper AI web automation coming soon")


class LeonardoAIProvider(AIVideoProvider):
    """Leonardo.ai Provider (FREE: 150 tokens/day)"""

    def __init__(self, api_key: str, config: Dict):
        super().__init__(api_key, config)
        self.base_url = "https://cloud.leonardo.ai/api/rest/v1"

    def is_available(self) -> bool:
        return bool(self.api_key)

    def generate_video(
        self,
        prompt: str,
        duration: float = 4.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video using Leonardo.ai (image + motion)"""
        try:
            logger.info(f"Generating video with Leonardo.ai: {prompt[:100]}...")

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            # Step 1: Generate image
            image_payload = {
                "prompt": prompt,
                "num_images": 1,
                "width": 1024,
                "height": 576,
                "modelId": "6bef9f1b-29cb-40c7-b9df-32b51c1f67d3",  # Leonardo Diffusion XL
                "presetStyle": "CINEMATIC"
            }

            response = requests.post(
                f"{self.base_url}/generations",
                headers=headers,
                json=image_payload,
                timeout=60
            )
            response.raise_for_status()

            generation_id = response.json()["sdGenerationJob"]["generationId"]

            # Poll for image completion
            image_url = self._poll_image_generation(generation_id, headers)

            # Step 2: Add motion to image
            motion_payload = {
                "imageId": image_url,
                "motionStrength": 5
            }

            motion_response = requests.post(
                f"{self.base_url}/generations-motion-svd",
                headers=headers,
                json=motion_payload,
                timeout=60
            )
            motion_response.raise_for_status()

            motion_id = motion_response.json()["sdGenerationJob"]["generationId"]
            video_url = self._poll_motion_generation(motion_id, headers)

            # Download if output path provided
            local_path = None
            if output_path:
                local_path = self.download_video(video_url, output_path)

            return VideoGenerationResult(
                video_url=video_url,
                video_path=local_path,
                duration=4.0,
                provider="Leonardo.ai",
                cost=0.0,  # Free tier
                metadata={"generation_id": motion_id}
            )

        except Exception as e:
            logger.error(f"Leonardo.ai generation failed: {e}")
            raise

    def _poll_image_generation(self, generation_id: str, headers: Dict) -> str:
        """Poll image generation status"""
        for _ in range(60):  # Max 5 minutes
            response = requests.get(
                f"{self.base_url}/generations/{generation_id}",
                headers=headers,
                timeout=30
            )
            response.raise_for_status()

            data = response.json()
            if data["generations_by_pk"]["status"] == "COMPLETE":
                return data["generations_by_pk"]["generated_images"][0]["id"]

            time.sleep(5)

        raise TimeoutError("Image generation timed out")

    def _poll_motion_generation(self, motion_id: str, headers: Dict) -> str:
        """Poll motion generation status"""
        for _ in range(60):  # Max 5 minutes
            response = requests.get(
                f"{self.base_url}/generations/{motion_id}",
                headers=headers,
                timeout=30
            )
            response.raise_for_status()

            data = response.json()
            if data["generations_by_pk"]["status"] == "COMPLETE":
                return data["generations_by_pk"]["generated_images"][0]["motionMP4URL"]

            time.sleep(5)

        raise TimeoutError("Motion generation timed out")


class HuggingFaceProvider(AIVideoProvider):
    """Hugging Face Open-Source Models Provider (FREE tier available)"""

    def __init__(self, api_key: str, config: Dict):
        super().__init__(api_key, config)
        self.base_url = "https://api-inference.huggingface.co/models"
        self.model = config.get("model", "stabilityai/stable-video-diffusion-img2vid-xt")

    def is_available(self) -> bool:
        return bool(self.api_key)

    def generate_video(
        self,
        prompt: str,
        duration: float = 3.0,
        style: str = "cinematic",
        output_path: Optional[str] = None
    ) -> VideoGenerationResult:
        """Generate video using Hugging Face Inference API"""
        try:
            logger.info(f"Generating video with Hugging Face: {prompt[:100]}...")

            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }

            # For Stable Video Diffusion, we need an initial image
            # First generate image from prompt using SDXL
            image_model = "stabilityai/stable-diffusion-xl-base-1.0"

            # Generate initial frame
            image_response = requests.post(
                f"{self.base_url}/{image_model}",
                headers=headers,
                json={"inputs": prompt},
                timeout=60
            )

            if image_response.status_code != 200:
                raise Exception(f"Image generation failed: {image_response.text}")

            # Save initial frame
            image_bytes = image_response.content
            temp_image = Path(output_path).parent / "temp_frame.png"
            with open(temp_image, "wb") as f:
                f.write(image_bytes)

            logger.info("Initial frame generated, animating...")

            # Animate the image using Stable Video Diffusion
            with open(temp_image, "rb") as f:
                image_data = f.read()

            video_response = requests.post(
                f"{self.base_url}/{self.model}",
                headers=headers,
                data=image_data,
                timeout=120
            )

            if video_response.status_code != 200:
                raise Exception(f"Video generation failed: {video_response.text}")

            # Save video
            with open(output_path, "wb") as f:
                f.write(video_response.content)

            logger.success("Hugging Face video generation completed!")

            # Cleanup
            temp_image.unlink(missing_ok=True)

            return VideoGenerationResult(
                video_url=f"file://{output_path}",
                video_path=output_path,
                duration=3.0,
                provider="Hugging Face",
                cost=0.0,  # Free tier
                metadata={"model": self.model}
            )

        except Exception as e:
            logger.error(f"Hugging Face generation failed: {e}")
            raise


class AIVideoProviderFactory:
    """Factory for creating AI video providers"""

    PROVIDERS = {
        "luma": LumaAIProvider,
        "replicate": ReplicateProvider,
        "huggingface": HuggingFaceProvider,
        "haiper": HaiperAIProvider,
        "leonardo": LeonardoAIProvider
    }

    @classmethod
    def create_provider(cls, provider_name: str, config: Dict) -> AIVideoProvider:
        """Create video provider instance"""
        provider_name = provider_name.lower()

        if provider_name not in cls.PROVIDERS:
            raise ValueError(
                f"Unknown video provider: {provider_name}. "
                f"Available: {', '.join(cls.PROVIDERS.keys())}"
            )

        # Get API key from environment
        api_key_env = config.get("api_key_env", "")
        api_key = os.getenv(api_key_env, "")

        # Haiper doesn't need API key (web automation)
        if provider_name == "haiper":
            api_key = "not_required"

        if not api_key and provider_name != "haiper":
            logger.warning(f"No API key found for {provider_name} in {api_key_env}")

        provider_class = cls.PROVIDERS[provider_name]
        provider = provider_class(api_key, config)

        if not provider.is_available():
            raise ValueError(f"Provider {provider_name} is not properly configured")

        return provider

    @classmethod
    def get_available_providers(cls, config: Dict) -> List[str]:
        """Get list of available configured providers"""
        available = []

        for name in cls.PROVIDERS.keys():
            try:
                provider_config = config.get("video", {}).get("providers", {}).get(name, {})
                api_key_env = provider_config.get("api_key_env", "")
                api_key = os.getenv(api_key_env, "")

                # Haiper is always available
                if name == "haiper" or api_key:
                    available.append(name)
            except:
                continue

        return available
