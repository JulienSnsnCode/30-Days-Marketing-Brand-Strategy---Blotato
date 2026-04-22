"""
Configuration loader for Creative Content Engine.
Loads API keys from references/.env and provides centralized constants.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from references/.env
PROJECT_ROOT = Path(__file__).parent.parent
ENV_PATH = PROJECT_ROOT / "references" / ".env"
load_dotenv(ENV_PATH)

# --- API Keys ---
FAL_KEY = os.getenv("FAL_KEY")
AIRTABLE_API_KEY = os.getenv("AIRTABLE_API_KEY")
AIRTABLE_BASE_ID = os.getenv("AIRTABLE_BASE_ID")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# --- Airtable ---
AIRTABLE_API_URL = "https://api.airtable.com/v0"
AIRTABLE_TABLE_NAME = "Content"

# --- Per-model per-provider costs ---
COSTS = {
    # Image models — fal.ai
    ("nano-banana-2", "fal"): 0.08,       # Nano Banana 2 (1K resolution)
    ("nano-banana", "fal"): 0.003,         # FLUX.1 Schnell
    ("nano-banana-pro", "fal"): 0.025,     # FLUX.1 Dev
    # Image models — Google AI Studio
    ("nano-banana", "google"): 0.04,
    ("nano-banana-pro", "google"): 0.13,
    # Video models
    ("veo-3.1", "google"): 0.50,
}

# --- Default Models ---
DEFAULT_IMAGE_MODEL = "nano-banana-2"
DEFAULT_VIDEO_MODEL = "veo-3.1"

# --- Directories ---
INPUTS_DIR = PROJECT_ROOT / "references" / "inputs"


def get_cost(model, provider=None):
    """
    Get the cost per generation for a model+provider combination.

    Args:
        model: Model name (e.g., "nano-banana-2", "veo-3.1")
        provider: Provider name (e.g., "fal", "google"). If None, uses default.

    Returns:
        float: Cost per unit
    """
    if provider is None:
        from .providers import IMAGE_PROVIDERS, VIDEO_PROVIDERS
        if model in IMAGE_PROVIDERS:
            provider = IMAGE_PROVIDERS[model]["default"]
        elif model in VIDEO_PROVIDERS:
            provider = VIDEO_PROVIDERS[model]["default"]
        else:
            return 0.0
    return COSTS.get((model, provider), 0.0)


def check_credentials():
    """Verify required API keys are set. Returns list of missing keys."""
    required = {
        "AIRTABLE_API_KEY": AIRTABLE_API_KEY,
        "AIRTABLE_BASE_ID": AIRTABLE_BASE_ID,
    }
    missing = [name for name, value in required.items() if not value]

    if not FAL_KEY and not GOOGLE_API_KEY:
        missing.append("FAL_KEY or GOOGLE_API_KEY (at least one required)")

    if missing:
        print("Missing API keys:")
        for key in missing:
            print(f"  - {key}")
        print(f"\nAdd them to: {ENV_PATH}")
    return missing
