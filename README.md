# AFTER DARK AI

**AFTER DARK AI** is an experimental, cloud-rendered pipeline for creating original, blocky 3D horror shorts. It combines generated story text, procedural Blender scenes, speech synthesis, and FFmpeg into a vertical MP4.

> **Status: early prototype.** The pipeline is a proof of concept, not a finished AI-video product. It currently renders a simple procedural corridor scene; story-specific scene generation and social publishing are not implemented.

[![Python quality checks](https://github.com/shadkamaran06-code/after-dark-ai/actions/workflows/tests.yml/badge.svg)](https://github.com/shadkamaran06-code/after-dark-ai/actions/workflows/tests.yml)

## What works today

1. **Story metadata:** scripts/generate_episode.py requests a structured horror episode from Gemini when GEMINI_API_KEY is configured.
2. **Offline fallback:** If the key is missing or the API request fails, a built-in sample episode is used.
3. **Validation:** Required story fields and hashtags are checked and normalized before files are written.
4. **3D scene:** blender/generate_scene.py builds a simple corridor, door, and blocky watcher.
5. **Voice and video:** GitHub Actions uses eSpeak NG and FFmpeg to create a narrated MP4.
6. **Artifact:** The render workflow uploads the video and episode metadata for download.

The current implementation uses procedural 3D animation. It does **not** generate full AI video footage.

## Run in GitHub Actions

1. Open the **Actions** tab.
2. Choose **Render a horror short**.
3. Select **Run workflow**.
4. Optionally add a repository Actions secret named GEMINI_API_KEY to enable Gemini story generation. Without it, the built-in fallback is used.
5. When the run completes, download the after-dark-video artifact.

The render workflow is manually triggered. It does not schedule recurring jobs or publish to social platforms.

## Run locally

You need Python 3, Blender, FFmpeg, and eSpeak NG installed and available on your PATH.

Generate story metadata:

~~~bash
python3 scripts/generate_episode.py
~~~

Render and assemble the video:

~~~bash
blender --background --python blender/generate_scene.py
espeak-ng -v en-us -s 145 -p 38 -f output/narration.txt -w output/narration.wav
ffmpeg -y -framerate 12 -i output/frame_%04d.png -i output/narration.wav \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -preset veryfast -crf 24 \
  -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart \
  output/after_dark_episode.mp4
~~~

The current Blender scene renders a low-resolution 360×640, 15 FPS preview. This is a starting point for testing, not final quality.

## Run tests

The story generator can be tested without Blender, FFmpeg, network access, or a Gemini key:

~~~bash
python -m unittest discover -s tests -v
~~~

GitHub Actions runs these tests on pushes and pull requests to main.

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| GEMINI_API_KEY | Optional Gemini API key | Not set |
| GEMINI_MODEL | Gemini model name | gemini-2.0-flash |
| AFTER_DARK_OUTPUT_DIR | Episode metadata output directory | output |

Never commit API keys, passwords, access tokens, or other secrets. Use GitHub Actions secrets for cloud runs.

## Repository layout

~~~text
.
├── .github/workflows/
│   ├── render.yml
│   └── tests.yml
├── blender/generate_scene.py
├── scripts/generate_episode.py
├── tests/test_generate_episode.py
├── CONTRIBUTING.md
├── ROADMAP.md
└── README.md
~~~

## Current limitations

- The Blender scene is a single corridor setup; story-specific visual generation is not implemented.
- Narration uses eSpeak NG, so voice quality is basic.
- The current render is low resolution and 12 FPS.
- GitHub-hosted runner quotas and availability apply; this is not unlimited free compute.
- Social-media publishing, accounts, analytics, and monetization are not implemented.
- Generated content should be reviewed before publication. Platform eligibility and revenue are never guaranteed.

## Roadmap and contributing

See ROADMAP.md for planned work and CONTRIBUTING.md for contribution guidelines. Good first contributions include tests, scene improvements, render reliability, and documentation.

## License

No open-source licence has been selected yet. Until a licence is added, standard copyright applies; reuse and redistribution are not automatically permitted.
