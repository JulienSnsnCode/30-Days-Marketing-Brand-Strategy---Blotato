"""
Provider registry and routing for image generation.

fal.ai is the default provider. Google AI Studio is available as an alternative.

Usage:
    from tools.providers import get_image_provider, is_sync

    provider, name = get_image_provider("nano-banana-2")  # fal.ai (default)
    provider, name = get_image_provider("nano-banana", "google")  # Google override
"""

from . import google
from . import fal

# --- Image model registry ---
IMAGE_PROVIDERS = {
    "nano-banana-2": {
        "default": "fal",
        "providers": {"fal": fal},
    },
    "nano-banana": {
        "default": "fal",
        "providers": {"google": google, "fal": fal},
    },
    "nano-banana-pro": {
        "default": "fal",
        "providers": {"google": google, "fal": fal},
    },
}

# --- Video model registry ---
VIDEO_PROVIDERS = {}


def get_image_provider(model="nano-banana-2", provider_override=None):
    """
    Get the provider module for an image model.

    Args:
        model: Image model name (e.g., "nano-banana-2")
        provider_override: Force a specific provider (e.g., "google")

    Returns:
        tuple: (provider_module, provider_name)
    """
    model_config = IMAGE_PROVIDERS.get(model)
    if not model_config:
        raise ValueError(f"Unknown image model: '{model}'. Available: {list(IMAGE_PROVIDERS.keys())}")

    provider_name = provider_override or model_config["default"]
    provider = model_config["providers"].get(provider_name)
    if not provider:
        available = list(model_config["providers"].keys())
        raise ValueError(f"Provider '{provider_name}' not available for '{model}'. Available: {available}")

    return provider, provider_name


def get_video_provider(model="veo-3.1", provider_override=None):
    """
    Get the provider module for a video model.
    Video generation requires a video provider to be configured.
    """
    model_config = VIDEO_PROVIDERS.get(model)
    if not model_config:
        raise ValueError(
            f"No video provider configured for model '{model}'. "
            f"Available video models: {list(VIDEO_PROVIDERS.keys()) or 'none'}"
        )

    provider_name = provider_override or model_config["default"]
    provider = model_config["providers"].get(provider_name)
    if not provider:
        available = list(model_config["providers"].keys())
        raise ValueError(f"Provider '{provider_name}' not available for '{model}'. Available: {available}")

    return provider, provider_name


def is_sync(provider_module, generation_type):
    """
    Check if a provider's generation is synchronous (no polling needed).

    Args:
        provider_module: The provider module (e.g., google, fal)
        generation_type: "image" or "video"

    Returns:
        bool: True if synchronous (result returned immediately)
    """
    return getattr(provider_module, f"{generation_type}_IS_SYNC", False)
