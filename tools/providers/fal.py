"""
fal.ai provider — image generation via fal.ai's API.

Supports:
- Nano Banana 2 (fal-ai/nano-banana-2) — default, reasoning-guided generation
- FLUX.1 Schnell (fal-ai/flux/schnell) — fast and affordable
- FLUX.1 Dev (fal-ai/flux/dev) — higher quality

All models are synchronous via fal_client.subscribe() (handles polling internally).
Generated images are returned with CDN URLs directly — no separate upload needed.
"""

import fal_client
from ..utils import print_status

# Provider sync flags
image_IS_SYNC = True    # fal_client.subscribe() returns result directly
video_IS_SYNC = True    # same pattern for video if supported

# --- fal.ai model IDs ---
_IMAGE_MODELS = {
    "nano-banana-2": "fal-ai/nano-banana-2",
    "nano-banana": "fal-ai/flux/schnell",
    "nano-banana-pro": "fal-ai/flux/dev",
}

# Aspect ratio to pixel dimensions (for FLUX models that require width/height)
_ASPECT_RATIO_MAP = {
    "1:1": (1024, 1024),
    "9:16": (576, 1024),
    "16:9": (1024, 576),
    "4:5": (832, 1024),
    "5:4": (1024, 832),
    "3:4": (768, 1024),
    "4:3": (1024, 768),
    "2:3": (680, 1024),
    "3:2": (1024, 680),
}


def _is_nano_banana(model):
    """Check if model is nano-banana-2 (uses aspect_ratio string, not width/height)."""
    return model == "nano-banana-2"


def submit_image(prompt, reference_paths=None, aspect_ratio="9:16",
                 resolution="1K", model="nano-banana-2", **kwargs):
    """
    Generate an image synchronously via fal.ai.

    Returns the final result directly (no task_id, no polling needed).

    Args:
        prompt: Image generation prompt
        reference_paths: List of LOCAL file paths (uploaded to fal.ai CDN first)
        aspect_ratio: Standard ratio string (e.g., "9:16")
        resolution: "0.5K", "1K", "2K", or "4K"
        model: "nano-banana-2", "nano-banana", or "nano-banana-pro"

    Returns:
        dict: GenerationResult with status, result_url, task_id=None
    """
    fal_model = _IMAGE_MODELS.get(model)
    if not fal_model:
        raise ValueError(f"fal.ai doesn't support image model: '{model}'. Available: {list(_IMAGE_MODELS.keys())}")

    # Build arguments based on model type
    if _is_nano_banana(model):
        # Nano Banana 2 accepts aspect_ratio as string directly
        arguments = {
            "prompt": prompt,
            "num_images": 1,
            "aspect_ratio": aspect_ratio,
            "resolution": resolution,
            "output_format": "jpeg",
        }
    else:
        # FLUX models require width/height
        dims = _ASPECT_RATIO_MAP.get(aspect_ratio, (576, 1024))
        arguments = {
            "prompt": prompt,
            "num_images": 1,
            "image_size": {"width": dims[0], "height": dims[1]},
            "output_format": "jpeg",
        }

    # Upload reference images if provided
    if reference_paths:
        from ..fal_upload import upload_references
        ref_urls = upload_references(reference_paths)
        if _is_nano_banana(model):
            arguments["reference_images"] = ref_urls
        else:
            # FLUX image-to-image uses image_url
            arguments["image_url"] = ref_urls[0]

    result = fal_client.subscribe(fal_model, arguments=arguments)

    # Extract image URL from result
    images = result.get("images", [])
    if not images:
        raise Exception(f"No images in fal.ai response: {result}")

    image_url = images[0].get("url")
    if not image_url:
        raise Exception(f"No URL in fal.ai image response: {images[0]}")

    return {
        "status": "success",
        "result_url": image_url,
        "task_id": None,
    }


def poll_image(task_id, **kwargs):
    """No-op — fal.ai image generation is synchronous via subscribe()."""
    raise NotImplementedError("fal.ai image generation is synchronous, no polling needed")


def poll_tasks_parallel(task_ids, **kwargs):
    """No-op — fal.ai generation is synchronous."""
    raise NotImplementedError("fal.ai generation is synchronous, no polling needed")
