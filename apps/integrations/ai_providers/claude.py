import logging
from typing import List, Dict, Any, Optional
from django.conf import settings
from .base import BaseAIProvider

logger = logging.getLogger(__name__)


class ClaudeProvider(BaseAIProvider):
    """Claude AI API wrapper using Anthropic SDK."""

    def __init__(self):
        self.api_key = settings.ANTHROPIC_API_KEY
        self.model = settings.CLAUDE_MODEL
        self.max_tokens = settings.CLAUDE_MAX_TOKENS
        self._client = None

    @property
    def client(self):
        """Lazy load Anthropic client."""
        if self._client is None:
            try:
                import anthropic
                self._client = anthropic.Anthropic(api_key=self.api_key)
            except ImportError:
                raise ImportError("anthropic package not installed. Run: pip install anthropic")
        return self._client

    def is_configured(self) -> bool:
        """Check if Claude API is configured."""
        return bool(self.api_key)

    def generate_response(
        self,
        messages: List[Dict[str, str]],
        system_prompt: str,
        model: Optional[str] = None,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> str:
        """
        Generate a response from Claude.

        Args:
            messages: List of message dicts with 'role' and 'content'
            system_prompt: System prompt for Claude
            model: Override default model
            max_tokens: Override default max tokens

        Returns:
            Generated response text
        """
        if not self.is_configured():
            logger.error("Claude API not configured")
            raise ValueError("Claude API key not configured")

        try:
            response = self.client.messages.create(
                model=model or self.model,
                max_tokens=max_tokens or self.max_tokens,
                system=system_prompt,
                messages=messages
            )
            return response.content[0].text
        except Exception as e:
            logger.error(f"Claude API error: {e}")
            raise
