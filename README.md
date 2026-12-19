# AFTER DARK AI

A zero-cost-first prototype that renders original blocky 3D horror shorts in the cloud. Your Windows PC can stay off while GitHub Actions renders.

## Current prototype

- Blender creates a dark 3D corridor and a distant watcher.
- eSpeak NG generates a spoken horror narration without a paid voice API.
- FFmpeg combines the animation and voice into a vertical MP4.
- GitHub Actions stores the finished MP4 as a downloadable artifact.

This is procedural animation, not full text-to-video AI. The first target is one working short; quality and output volume come after a successful test.

## Run the first video

1. Open the **Actions** tab.
2. Select **Render a horror short**.
3. Click **Run workflow**.
4. Wait for the run to finish.
5. Open the run, then download **after-dark-video** under Artifacts.

## Cost and platform limits

- No paid APIs, subscriptions, rented servers, or billing are configured in this repository.
- GitHub-hosted runners have usage quotas and availability rules. This workflow is manual-run only for now; we will not schedule repeated jobs until the first render is verified.
- Google AI Plus gives access to Gemini/Flow features in Google's apps, but it does not automatically include Gemini API credits or API access for this code.
- TikTok, Instagram, and YouTube auto-publishing are not enabled. Each requires platform-specific authorization and eligibility. Never place passwords or tokens in source code.
- Revenue is not guaranteed. Monetization depends on original content, audience response, and each platform's eligibility rules.

## Next milestones

1. Verify the first MP4 and fix any render errors.
2. Improve the story, camera work, captions, sound design, and character animation.
3. Add a secure YouTube upload after you explicitly authorize it.
4. Evaluate TikTok and Instagram publishing separately.

**Project:** AFTER DARK AI
