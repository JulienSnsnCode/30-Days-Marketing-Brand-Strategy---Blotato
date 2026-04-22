"""
Shared utilities for Creative Content Engine.
File downloads and status printing.
"""

import requests
from pathlib import Path


def print_status(message, symbol="->"):
    """Print a formatted status message."""
    print(f"  {symbol} {message}")


def download_file(url, output_path):
    """
    Download a file from URL to local path.

    Args:
        url: Source URL
        output_path: Local file path to save to

    Returns:
        Path object of the saved file
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print_status(f"Downloading to: {output_path.name}")

    response = requests.get(url, stream=True)
    response.raise_for_status()

    with open(output_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

    print_status(f"Download complete: {output_path}", "OK")
    return output_path
