# 3D AI Viral Studio & Auto-Publisher

An all-in-one browser-based **3D Reel & Video Creation Studio** built with HTML5 Canvas/WebGL and Web Speech API. Designed for generating vertical (9:16) short-form reels and long-form videos (up to 20 minutes) with Urdu/Hindi voiceovers, customizable 3D characters, viral hooks, and social media auto-publishing workflows.

🔗 **Live Studio:** [https://github.io](https://github.io)

---

## ✨ Key Features
1. **AI Viral Script & Trending Hashtags Generator:** Enter any topic to generate an engaging hook, structured script (from 30 seconds up to 20 minutes), and viral hashtags for TikTok, Instagram Reels, and YouTube Shorts.
2. **Urdu & Hindi Built-in Voiceover:** Uses native browser Speech Synthesis (`ur-PK` and `hi-IN`) with live synchronized on-screen subtitles.
3. **Customizable 3D Character with Lip-Sync:** Choose between a Male Host, Female Host, or AI Cyber Bot, customize skin tone, outfit color, and neon glasses, with real-time mouth movement synced to speech.
4. **In-Browser Video Recording:** Exports 9:16 vertical videos directly as `.webm` files.
5. **Social Media Auto-Publish Integration:** Supports direct webhook payloads (compatible with Make.com, Zapier, n8n, or custom Node.js backends) alongside 1-click caption copying for TikTok, Instagram, and YouTube.

---

## 🛠️ Project Structure
- `index.html`: Complete single-file application containing the UI, 3D character rendering engine, Urdu/Hindi TTS voiceover controller, video recorder, and webhook publisher.
- `README.md`: Project documentation for developers and AI assistants (such as Claude).

---

## 🚀 How to Extend with AI (Claude / Gemini)
When modifying `index.html`:
- Keep everything self-contained in `index.html` so it continues to run seamlessly on **GitHub Pages** without build steps.
- Ensure `<canvas id="studioCanvas" width="540" height="960">` maintains its 9:16 aspect ratio for vertical video recording.
