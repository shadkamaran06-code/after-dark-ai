# AFTER DARK AI

A zero-cost starter for generating short, blocky 3D horror clips with Blender on GitHub Actions.

## What this first version does
- Renders one original, simple Roblox-inspired horror corridor animation.
- Uses Blender and FFmpeg on a GitHub-hosted runner; your laptop does not need to stay on.
- Uploads the MP4 as a workflow artifact for download.

## Important limits
- This is procedural 3D animation, not text-to-video diffusion.
- This starter is manual-run only. It does not publish to TikTok, YouTube, or Instagram.
- The first run is a test render. GitHub-hosted CPU rendering may be slow, and free runner availability/quotas are controlled by GitHub.
- Do not add passwords, API keys, or social-media tokens to source files. If publishing is added later, credentials must go in GitHub Actions Secrets.
- No paid services are configured. Do not enable billing or paid add-ons.

## Run it
1. Open the **Actions** tab in this repository.
2. Select **Render a horror short**.
3. Click **Run workflow**.
4. Open the completed run and download the `after-dark-video` artifact.

The workflow currently renders a short low-resolution preview to test the pipeline before increasing quality or adding automation.
