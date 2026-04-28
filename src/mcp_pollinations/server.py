from __future__ import annotations

import random
from pathlib import Path
from urllib.parse import quote

import httpx
from mcp.server.fastmcp import FastMCP


server = FastMCP("pollinations")

IMAGE_BASE = "https://image.pollinations.ai/prompt"
TEXT_BASE = "https://text.pollinations.ai"
MODELS_ENDPOINT = "https://image.pollinations.ai/models"


@server.tool()
async def generate_image(
    prompt: str,
    output_path: str,
    model: str = "flux",
    width: int = 1024,
    height: int = 1024,
    seed: int | None = None,
    enhance: bool = True,
    nologo: bool = False,
) -> str:
    """Generate an image from a text prompt using pollinations.ai and save it to output_path.

    Args:
        prompt: Text description of the image to generate.
        output_path: Absolute path where the image file will be saved.
        model: Image model to use. Common: "flux", "turbo", "flux-realism".
        width: Output width in pixels.
        height: Output height in pixels.
        seed: Random seed for reproducibility. None = random.
        enhance: Whether the API should auto-enhance the prompt.
        nologo: Hide the pollinations logo watermark.

    Returns:
        The absolute path to the saved image file.
    """
    if seed is None:
        seed = random.randint(0, 2**31 - 1)

    url = f"{IMAGE_BASE}/{quote(prompt)}"
    params: dict[str, str | int] = {
        "model": model,
        "width": width,
        "height": height,
        "seed": seed,
    }
    if enhance:
        params["enhance"] = "true"
    if nologo:
        params["nologo"] = "true"

    async with httpx.AsyncClient(timeout=180.0, follow_redirects=True) as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        data = r.content

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    return str(out.resolve())


@server.tool()
async def generate_text(prompt: str, model: str = "openai") -> str:
    """Call the pollinations text endpoint (LLM completion).

    Args:
        prompt: Text prompt for the LLM.
        model: Text model to use. Common: "openai", "mistral", "llama".

    Returns:
        The generated text.
    """
    url = f"{TEXT_BASE}/{quote(prompt)}"
    async with httpx.AsyncClient(timeout=60.0) as client:
        r = await client.get(url, params={"model": model})
        r.raise_for_status()
        return r.text


@server.tool()
async def list_models() -> list[str]:
    """List the image models available on pollinations.ai."""
    async with httpx.AsyncClient(timeout=30.0) as client:
        r = await client.get(MODELS_ENDPOINT)
        r.raise_for_status()
        data = r.json()
    if isinstance(data, list):
        return [str(x) for x in data]
    return list(data.keys()) if isinstance(data, dict) else []
