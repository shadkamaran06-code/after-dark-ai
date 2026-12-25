# AFTER DARK AI

**AFTER DARK AI** is an experimental, cloud-rendered pipeline for creating original, blocky 3D horror shorts. It combines procedural Blender scenes, generated story text, speech synthesis, and FFmpeg into a downloadable vertical video.

> **Project status: early prototype.** The current scene is intentionally simple. The workflow is a proof of concept, not a production-ready video generator. Output quality, reliability, accessibility, and runtime are still being improved.

## What it does today

1. **Story generation:** `scripts/generate_episode.py` requests episode metadata and narration from the Gemini API when `GEMINI_API_KEY` is configured.
2. **Offline fallback:** If no key is configured or the request fails, the script writes a built-in sample episode instead.
3. **3D scene:** `blender/generate_scene.py` builds a simple corridor, door, and blocky watcher, then renders image frames.
4. **Voice:** GitHub Actions uses eSpeak NG to create narration audio.
5. **Video assembly:** FFmpeg combines the rendered frames and narration into an MP4.
6. **Artifact:** The workflow uploads the finished video and episode metadata for download.

The current implementation uses procedural 3D animation. It does **not** generate full AI video footage.

## Run it in GitHub Actions

1. Fork this repository.
2. (Optional) Add a repository Actions secret named `GEMINI_API_KEY` if you want Gemini story generation. The workflow also runs with its built-in fallback when the secret is absent.
3. Open the **Actions** tab.
4. Choose **Render a horror short**.
5. Select **Run workflow**.
6. When the run completes, download the `after-dark-video` artifact.

The workflow is manually triggered; it does not schedule recurring jobs or publish to social platforms.

## Run locally

You need Python 3, Blender, FFmpeg, and eSpeak NG installed and available on your PATH.

```bash
python3 scripts/generate_episode.py
blender --background --python blender/generate_scene.py
espeak-ng -v en-us -s 145 -p 38 -f output/narration.txt -w output/narration.wav
ffmpeg -y -framerate 12 -i output/frame_%04d.png -i output/narration.wav \
  -map 0:v:0 -map 1:a:0 -c:v libx264 -preset veryfast -crf 24 \
  -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart \
  output/after_dark_episode.mp4
```

The Blender script currently renders a low-resolution 360×640, 12 FPS preview. This is a deliberate starting point for testing, not the intended final quality.

## Configuration

| Variable | Purpose | Default |
|---|---|---|
| `GEMINI_API_KEY` | Optional Gemini API key | Not set |
| `GEMINI_MODEL` | Gemini model name | `gemini-3.5-flash-lite` |

Never commit API keys, passwords, access tokens, or other secrets. Use GitHub Actions secrets for cloud runs.

## Repository layout

```text
.
├── .github/workflows/render.yml   # Manual cloud-render workflow
├── blender/generate_scene.py      # Procedural Blender scene
├── scripts/generate_episode.py    # Story and narration metadata
└── README.md
```

## Current limitations

- The Blender scene is a single simple corridor setup; story-specific visual generation is not implemented yet.
- Narration uses eSpeak NG, so voice quality is basic.
- The current render is low resolution and 12 FPS.
- The Gemini model name may need updating as provider models change.
- GitHub-hosted runner quotas and availability apply; this is not unlimited free compute.
- Social-media publishing, accounts, and monetization are not implemented.
- Generated content should be reviewed before publication. Platform eligibility and revenue are never guaranteed.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned improvements and [CONTRIBUTING.md](CONTRIBUTING.md) for ways to help.

## Project goals

The goal is to make an understandable, low-cost starting point for experimenting with automated short-form 3D storytelling. The project prioritizes reproducible steps, transparent limitations, and contributions that improve the actual output.

## License

No open-source licence has been selected yet. Until a licence is added, standard copyright applies and reuse or redistribution is not automatically permitted. If you want others to contribute and reuse the code, choose and add a licence before describing this repository as openly licensed.
