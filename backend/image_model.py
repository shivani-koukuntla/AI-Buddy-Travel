
import os
import uuid
import base64

import requests
from dotenv import load_dotenv


load_dotenv()

CLOUDFLARE_ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
CLOUDFLARE_API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

MODEL_ID = "@cf/black-forest-labs/flux-1-schnell"

API_URL = (
    "https://api.cloudflare.com/client/v4/accounts/"
    f"{CLOUDFLARE_ACCOUNT_ID}/ai/run/{MODEL_ID}"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")


def generate_image(prompt):
    """
    Generate a travel image using Cloudflare Workers AI.
    Returns the path of the generated JPEG image.
    """

    if not CLOUDFLARE_ACCOUNT_ID or not CLOUDFLARE_API_TOKEN:
        raise RuntimeError(
            "Cloudflare credentials are missing from backend/.env"
        )

    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Image prompt cannot be empty.")

    prompt = prompt.strip()[:2048]

    headers = {
        "Authorization": f"Bearer {CLOUDFLARE_API_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt,
        "steps": 4
    }

    os.makedirs(STATIC_DIR, exist_ok=True)

    filename = f"{uuid.uuid4().hex}.jpg"
    output_path = os.path.join(STATIC_DIR, filename)

    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        if not result.get("success"):
            raise RuntimeError(
                f"Cloudflare image generation failed: {result}"
            )

        image_data = result.get("result", {}).get("image")

        if not image_data:
            raise RuntimeError(
                "Cloudflare did not return image data."
            )

        image_bytes = base64.b64decode(
            image_data,
            validate=True
        )

        with open(output_path, "wb") as image_file:
            image_file.write(image_bytes)

        print(f"Image generated successfully: {filename}")

        return output_path

    except requests.Timeout:
        raise RuntimeError(
            "Cloudflare image generation timed out."
        )

    except requests.RequestException as error:
        status = (
            error.response.status_code
            if error.response is not None
            else "Connection error"
        )

        details = (
            error.response.text
            if error.response is not None
            else str(error)
        )

        raise RuntimeError(
            f"Cloudflare API error ({status}): {details}"
        )

    except (ValueError, base64.binascii.Error) as error:
        raise RuntimeError(
            f"Invalid image response from Cloudflare: {error}"
        )
