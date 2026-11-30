---
name: 3d-ai-viral-studio
description: Directly generates and renders 3D animated vertical reel videos (MP4/GIF) with Urdu/Hindi scripts, trending hashtags, and auto-post payloads using Python inside Claude.
---

# 3D AI Viral Studio (Direct Video Generation Skill)

## Execution Instructions
When the user asks to generate a 3D video or reel on any topic:
1. **Run the Video Generator Script Immediately:** Use your bash/code execution tool to run `python generate_video.py "<TOPIC>" <SECONDS>` (located in this skill folder) to generate an actual downloadable `.mp4` (or `.gif`) video file.
2. **Generate Urdu/Hindi Voiceover Audio (If TTS/gTTS/espeak is available):** Attempt to generate an `.mp3` voiceover file in Urdu (`ur`) or Hindi (`hi`) and merge it with `3d_viral_reel.mp4` using `ffmpeg` if available.
3. **Provide Ready-to-Use Assets in Chat:**
   - Provide the **downloadable video file** directly in the response.
   - Give the **Urdu/Hindi Voiceover Script** in a clean, plain text block (no tables) so it can be copied in 1 click.
   - Give the **Viral Caption & Trending Hashtags** for TikTok, Instagram Reels, and YouTube Shorts.
4. **Live Web Studio Backup:** Also share the user's live interactive studio link: `https://github.io`
