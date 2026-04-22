"""
fal.ai file upload module.
Uploads reference product images to fal.ai's CDN hosting.
"""

import fal_client
from pathlib import Path
from .utils import print_status


def upload_reference(file_path, api_key=None):
    """
    Upload a file to fal.ai's CDN hosting and return the public URL.
    Uses FAL_KEY from environment (set automatically by fal_client).

    Args:
        file_path: Path to the local file
        api_key: Optional API key override (defaults to env FAL_KEY)

    Returns:
        str: The hosted CDN URL

    Raises:
        FileNotFoundError: If file doesn't exist
        Exception: If upload fails
    """
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if api_key:
        import os
        os.environ["FAL_KEY"] = api_key

    print_status(f"Uploading to fal.ai: {file_path.name}")

    try:
        url = fal_client.upload_file(str(file_path))
        print_status(f"Upload successful: {url}", "OK")
        return url
    except Exception as e:
        raise Exception(f"fal.ai upload failed: {e}")


def upload_references(file_paths, api_key=None):
    """
    Upload multiple reference files and return their hosted URLs.

    Args:
        file_paths: List of local file paths
        api_key: Optional API key override

    Returns:
        list[str]: List of hosted URLs
    """
    urls = []
    for path in file_paths:
        url = upload_reference(path, api_key)
        urls.append(url)
    return urls
