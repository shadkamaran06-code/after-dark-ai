#!/usr/bin/env python3
"""Generate one original AFTER DARK AI episode with Gemini; use a safe fallback offline."""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

OUT = Path("output")
OUT.mkdir(exist_ok=True)
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
FALLBACK = {
    "title": "THE DOOR WAS LOCKED FROM THE INSIDE",
    "description": "A late-night walk through an empty building turns into something impossible. #horror #roblox #shorts",
    "hashtags": ["#horror", "#roblox", "#shorts", "#scarystory"],
    "narration": "At 2 AM, I found a door at the end of the corridor. It was locked from my side. Then someone inside whispered, you are standing in the wrong room.",
    "visual_notes": "A deserted concrete corridor, a stained door, a distant blocky silhouette, cold blue lights and one red warning lamp."
}

def generate():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        print("GEMINI_API_KEY is missing; using the built-in fallback episode.")
        return FALLBACK
    prompt = """Create one original, highly engaging 35-45 second Roblox-style blocky horror short.
Make it suspenseful, coherent, suitable for a broad teen audience, and end with a strong twist.
Avoid gore, real-person claims, copyrighted characters, and recycled generic plots.
Return ONLY valid JSON with exactly these keys:
title (under 70 characters, curiosity-driven),
description (2 short sentences, then relevant hashtags),
hashtags (array of 4-6 strings),
narration (90-115 spoken words, natural spoken English, no stage directions),
visual_notes (one concise paragraph describing a single corridor/door/shadow scene that can be represented with simple 3D blocks).
Do not include markdown fences."""
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.95, "responseMimeType": "application/json"}
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            data = json.loads(response.read().decode("utf-8"))
        text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
        text = re.sub(r"^\x60{3}(?:json)?\s*|\s*\x60{3}$", "", text, flags=re.I)
        episode = json.loads(text)
        for field in ("title", "description", "narration", "visual_notes"):
            if not isinstance(episode.get(field), str) or not episode[field].strip():
                raise ValueError(f"Missing or invalid {field}")
        if not isinstance(episode.get("hashtags"), list):
            episode["hashtags"] = FALLBACK["hashtags"]
        episode["title"] = episode["title"][:90]
        episode["narration"] = episode["narration"][:1800]
        episode["generation"] = {"provider": "Google Gemini API", "model": MODEL}
        print(f"Generated episode with {MODEL}.")
        return episode
    except (urllib.error.URLError, urllib.error.HTTPError, KeyError, IndexError, ValueError, json.JSONDecodeError) as exc:
        print(f"Gemini generation unavailable ({type(exc).__name__}); using fallback episode.")
        return FALLBACK

episode = generate()
if "generation" not in episode:
    episode["generation"] = {"provider": "offline fallback", "model": None}
(OUT / "episode.json").write_text(json.dumps(episode, ensure_ascii=False, indent=2), encoding="utf-8")
(OUT / "narration.txt").write_text(episode["narration"].strip(), encoding="utf-8")
(OUT / "title.txt").write_text(episode["title"].strip(), encoding="utf-8")
print("Episode metadata and narration saved.")
