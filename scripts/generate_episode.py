#!/usr/bin/env python3
"""Generate one original AFTER DARK AI episode with Gemini or an offline fallback.

Importing this module never makes a network request or writes files.
"""
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

OUT = Path(os.getenv("AFTER_DARK_OUTPUT_DIR", "output"))
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
REQUIRED_TEXT_FIELDS = ("title", "description", "narration", "visual_notes")

FALLBACK = {
    "title": "THE DOOR WAS LOCKED FROM THE INSIDE",
    "description": "A late-night walk through an empty building turns into something impossible. #horror #roblox #shorts",
    "hashtags": ["#horror", "#roblox", "#shorts", "#scarystory"],
    "narration": (
        "At 2 AM, I found a door at the end of the corridor. It was locked "
        "from my side. Then someone inside whispered, you are standing in "
        "the wrong room."
    ),
    "visual_notes": (
        "A deserted concrete corridor, a stained door, a distant blocky "
        "silhouette, cold blue lights and one red warning lamp."
    ),
}


def validate_episode(episode):
    """Validate and normalize model output; raise ValueError for unusable data."""
    if not isinstance(episode, dict):
        raise ValueError("Episode must be a JSON object")
    normalized = dict(episode)
    for field in REQUIRED_TEXT_FIELDS:
        value = normalized.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Missing or invalid " + field)
    hashtags = normalized.get("hashtags", [])
    if not isinstance(hashtags, list):
        hashtags = []
    normalized["hashtags"] = [
        str(tag).strip() for tag in hashtags
        if isinstance(tag, (str, int, float)) and str(tag).strip()
    ][:8] or list(FALLBACK["hashtags"])
    normalized["title"] = normalized["title"].strip()[:90]
    normalized["description"] = normalized["description"].strip()[:500]
    normalized["narration"] = normalized["narration"].strip()[:2400]
    normalized["visual_notes"] = normalized["visual_notes"].strip()[:1200]
    return normalized


def generate_episode(api_key=None, model=None, timeout=45):
    """Generate an episode with Gemini; fall back cleanly if unavailable."""
    key = api_key if api_key is not None else os.getenv("GEMINI_API_KEY")
    model = model or MODEL
    if not key:
        print("GEMINI_API_KEY is missing; using the built-in fallback episode.")
        return {**FALLBACK, "generation": {"provider": "offline fallback", "model": None}}
    prompt = """Create one original, engaging 35-45 second Roblox-style blocky horror short.
Make it suspenseful, coherent, suitable for a broad teen audience, and end with a strong twist.
Avoid gore, real-person claims, copyrighted characters, and recycled generic plots.
Return ONLY valid JSON with exactly these keys:
title (under 70 characters, curiosity-driven),
description (two short sentences and relevant hashtags),
hashtags (array of 4-6 strings),
narration (90-115 spoken words, natural spoken English, no stage directions),
visual_notes (one concise paragraph describing a scene that can be represented with simple 3D blocks).
Do not include markdown fences."""
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.9, "responseMimeType": "application/json"},
    }
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        + model + ":generateContent"
    )
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            data = json.loads(response.read().decode("utf-8"))
        raw_text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        fence = chr(96) * 3
        raw_text = re.sub(r"^" + re.escape(fence) + r"(?:json)?\s*|\s*" + re.escape(fence) + r"$", "", raw_text, flags=re.I)
        episode = validate_episode(json.loads(raw_text))
        episode["generation"] = {"provider": "Google Gemini API", "model": model}
        print("Generated episode with " + model + ".")
        return episode
    except (
        urllib.error.URLError, urllib.error.HTTPError, TimeoutError,
        KeyError, IndexError, TypeError, ValueError, json.JSONDecodeError,
    ) as exc:
        print("Gemini generation unavailable (" + type(exc).__name__ + "); using fallback episode.")
        return {**FALLBACK, "generation": {"provider": "offline fallback", "model": None}}


def save_episode(episode, output_dir=OUT):
    """Write episode metadata and narration files to output_dir."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    episode = validate_episode(episode)
    (output_dir / "episode.json").write_text(
        json.dumps(episode, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (output_dir / "narration.txt").write_text(episode["narration"], encoding="utf-8")
    (output_dir / "title.txt").write_text(episode["title"], encoding="utf-8")
    print("Episode metadata and narration saved to " + str(output_dir) + ".")


def main():
    save_episode(generate_episode())


if __name__ == "__main__":
    main()
