
import os
import json
import re
import requests

from dotenv import load_dotenv

load_dotenv()

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL_NAME = os.getenv(
    "OPENROUTER_MODEL",
    "mistralai/ministral-3-8b-2512"
)




def extract_json(response_text):
    """
    Extract the first valid JSON object from an LLM response.
    Handles Markdown code blocks and trailing text.
    """

    cleaned = response_text.strip()

    cleaned = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        cleaned,
        flags=re.IGNORECASE
    ).strip()

    start = cleaned.find("{")

    if start == -1:
        raise ValueError("No JSON object found in AI response.")

    json_text = cleaned[start:]

    try:
        decoder = json.JSONDecoder(strict=False)
        result, end_index = decoder.raw_decode(json_text)

        if not isinstance(result, dict):
            raise ValueError("AI response must contain a JSON object.")

        trailing_content = json_text[end_index:].strip()

        if trailing_content:
            print(
                "Warning: Ignoring extra content after JSON response."
            )

        return result

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Could not parse AI-generated JSON: {error}"
        )



def generate_itinerary(destination, days, budget):
    """
    Generate a structured travel itinerary using Mistral
    through the OpenRouter API.
    """

    if not API_KEY:
        raise RuntimeError(
            "OPENROUTER_API_KEY is not configured."
        )

    prompt = f"""
You are an intelligent travel planning assistant.

Create a {days}-day travel itinerary for {destination}.

The user's total budget is INR {budget}.

Return ONLY valid JSON in the following structure:

{{
    "destination": "{destination}",
    "days": [
        {{
            "day": 1,
            "title": "Day title",
            "activities": [
                {{
                    "time": "Morning",
                    "place": "Place name",
                    "description": "Activity description"
                }}
            ],
            "food": "Local food recommendation",
            "estimated_cost": 1000,
            "image_prompt": "Detailed image generation prompt"
        }}
    ],
    "total_estimated_cost": 5000,
    "budget_note": "Budget explanation"
}}

Requirements:

1. Generate exactly {days} days.
2. Use INR for all estimated costs.
3. Keep the estimated total within the user's budget.
4. Include practical activities and local food.
5. Include a useful image prompt for every day.
6. Do not invent live availability, opening hours or verified prices.
7. Return numeric values for all costs.
8. Return JSON only. No Markdown or additional text.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:3000",
        "X-Title": "AI Buddy Travel"
    }

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a travel planning AI. "
                    "Always return valid JSON."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.5,
        "max_tokens": 4000
    }

    try:
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        content = result["choices"][0]["message"]["content"]

        itinerary = extract_json(content)

        if not isinstance(itinerary.get("days"), list):
            raise ValueError("Missing days in itinerary response.")

        if len(itinerary["days"]) != days:
            raise ValueError(
                f"Expected {days} days, got {len(itinerary['days'])}."
            )

        return itinerary

    except requests.Timeout:
        raise RuntimeError("OpenRouter request timed out.")

    except requests.RequestException as error:
        if error.response is not None:
            raise RuntimeError(
            f"OpenRouter API error: "
            f"HTTP {error.response.status_code} - "
            f"{error.response.text}"
        )

        raise RuntimeError(f"OpenRouter connection error: {error}")

    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        raise RuntimeError(f"Invalid AI response: {error}")
