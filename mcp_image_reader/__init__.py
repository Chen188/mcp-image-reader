import mimetypes
import os

from mcp.server.fastmcp import FastMCP, Image

mcp = FastMCP("image-reader")

SUPPORTED = {"image/jpeg", "image/png", "image/gif", "image/webp"}


@mcp.tool()
def read_image(path: str) -> Image:
    """Read an image file and return it as base64-encoded content for visual analysis.

    Args:
        path: Absolute path to the image file.
    """
    if not os.path.isabs(path):
        raise ValueError(f"Path must be absolute: {path}")

    if not os.path.exists(path):
        raise FileNotFoundError(f"Image not found: {path}")

    mime, _ = mimetypes.guess_type(path)
    if mime not in SUPPORTED:
        raise ValueError(f"Unsupported format: {mime or 'unknown'}. Supported: JPEG, PNG, GIF, WebP.")

    return Image(path=path)


def main():
    mcp.run()
