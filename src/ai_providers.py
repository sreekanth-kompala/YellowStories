"""
YellowStories AI Provider Adapters

Unified interface for multiple AI providers (Claude, Gemini, Groq).
Automatically handles provider-specific API differences.
"""

from abc import ABC, abstractmethod
from typing import Dict, Optional
from loguru import logger


class AIProvider(ABC):
    """Base class for AI providers"""

    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    @abstractmethod
    def generate(self, prompt: str, max_tokens: int, temperature: float) -> str:
        """Generate text from prompt"""
        pass

    @abstractmethod
    def get_provider_name(self) -> str:
        """Get provider name"""
        pass


class ClaudeProvider(AIProvider):
    """Anthropic Claude API provider"""

    def __init__(self, api_key: str, model: str = "claude-sonnet-4-5-20250929"):
        super().__init__(api_key, model)
        try:
            from anthropic import Anthropic
            self.client = Anthropic(api_key=api_key)
        except ImportError:
            raise ImportError(
                "anthropic package not installed. Run: pip install anthropic"
            )

    def generate(self, prompt: str, max_tokens: int = 4000, temperature: float = 0.9) -> str:
        """Generate text using Claude"""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                temperature=temperature,
                messages=[{"role": "user", "content": prompt}],
            )
            return message.content[0].text
        except Exception as e:
            logger.error(f"Claude API error: {e}")
            raise

    def get_provider_name(self) -> str:
        return "Claude (Anthropic)"


class GeminiProvider(AIProvider):
    """Google Gemini API provider"""

    def __init__(self, api_key: str, model: str = "gemini-1.5-flash"):
        super().__init__(api_key, model)
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            self.client = genai.GenerativeModel(model)
        except ImportError:
            raise ImportError(
                "google-generativeai package not installed. "
                "Run: pip install google-generativeai"
            )

    def generate(self, prompt: str, max_tokens: int = 4000, temperature: float = 0.9) -> str:
        """Generate text using Gemini"""
        try:
            # Gemini uses different parameter names
            generation_config = {
                "max_output_tokens": max_tokens,
                "temperature": temperature,
            }

            response = self.client.generate_content(
                prompt,
                generation_config=generation_config
            )

            return response.text
        except Exception as e:
            logger.error(f"Gemini API error: {e}")
            raise

    def get_provider_name(self) -> str:
        return "Gemini (Google)"


class GroqProvider(AIProvider):
    """Groq API provider"""

    def __init__(self, api_key: str, model: str = "llama-3.1-70b-versatile"):
        super().__init__(api_key, model)
        try:
            from groq import Groq
            self.client = Groq(api_key=api_key)
        except ImportError:
            raise ImportError(
                "groq package not installed. Run: pip install groq"
            )

    def generate(self, prompt: str, max_tokens: int = 4000, temperature: float = 0.9) -> str:
        """Generate text using Groq"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Groq API error: {e}")
            raise

    def get_provider_name(self) -> str:
        return "Groq (Free & Fast)"


class AIProviderFactory:
    """Factory to create AI providers"""

    @staticmethod
    def create_provider(
        provider_name: str,
        api_key: str,
        model: str,
        config: Optional[Dict] = None
    ) -> AIProvider:
        """
        Create AI provider instance

        Args:
            provider_name: "claude", "gemini", or "groq"
            api_key: API key for the provider
            model: Model name
            config: Additional configuration

        Returns:
            AIProvider instance
        """
        provider_name = provider_name.lower()

        if provider_name == "claude":
            return ClaudeProvider(api_key, model)
        elif provider_name == "gemini":
            return GeminiProvider(api_key, model)
        elif provider_name == "groq":
            return GroqProvider(api_key, model)
        else:
            raise ValueError(
                f"Unknown provider: {provider_name}. "
                f"Supported: claude, gemini, groq"
            )


# Provider information for user display
PROVIDER_INFO = {
    "claude": {
        "name": "Claude (Anthropic)",
        "tier": "paid",
        "cost": "$0.01-0.10 per story",
        "quality": "⭐⭐⭐⭐⭐",
        "speed": "Fast",
        "signup": "https://console.anthropic.com/",
    },
    "gemini": {
        "name": "Gemini (Google)",
        "tier": "free",
        "cost": "FREE (1M tokens/day)",
        "quality": "⭐⭐⭐⭐",
        "speed": "Fast",
        "signup": "https://aistudio.google.com/app/apikey",
    },
    "groq": {
        "name": "Groq",
        "tier": "free",
        "cost": "FREE (30 req/min)",
        "quality": "⭐⭐⭐⭐",
        "speed": "Very Fast",
        "signup": "https://console.groq.com/keys",
    },
}


def get_provider_info(provider_name: str) -> Dict:
    """Get information about a provider"""
    return PROVIDER_INFO.get(provider_name.lower(), {})


def list_available_providers() -> Dict[str, Dict]:
    """List all available providers"""
    return PROVIDER_INFO
