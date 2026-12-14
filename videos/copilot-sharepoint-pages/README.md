# Create SharePoint pages with Copilot (57 s explainer)

A 1080p, 30 fps how-to video. It explains how to create a SharePoint page with Copilot in four steps: New → Page with Copilot, pick a template, describe the page, review and refine, then preview and publish.

- **Final video:** `render/Copilot-SharePoint-pages.mp4` (57 s, H.264 + AAC, voice normalised to about -16 LUFS)
- **Voice:** ElevenLabs, voice "Jerome", model `eleven_v4`, take 1 (55.07 s). File: `project/assets/voiceover.mp3`
- **Visuals:** HyperFrames (HTML compositions animated with GSAP, rendered locally)
- **Sources for the steps:** Microsoft Support, "Create pages with AI in SharePoint" and "Create pages from page templates with prompts"

## Layout

| Path | What it is |
| --- | --- |
| `build_video.py` | Generates `project/index.html` and the 7 scene files. Edit the text, colours and timing here. |
| `project/index.html` | Root composition: the 7 scenes plus the voiceover track |
| `project/compositions/*.html` | One scene each: intro, step1–step4, publish, outro |
| `project/assets/` | Voiceover MP3 and a local copy of GSAP 3.15 |
| `render/` | The delivered MP4 |

## Scene timing (follows the voiceover)

| Scene | Start (s) | Length (s) | Voice line |
| --- | --- | --- | --- |
| intro | 0.0 | 6.8 | "Need a SharePoint page, fast?…" |
| step1 | 6.8 | 6.9 | "Select New… choose Page with Copilot" |
| step2 | 13.7 | 8.1 | "Pick a template…" |
| step3 | 21.8 | 13.4 | "In the Copilot panel, describe the page…" |
| step4 | 35.2 | 9.5 | "Review the draft…" |
| publish | 44.7 | 6.7 | "Preview the whole page and select Publish…" |
| outro | 51.4 | 5.6 | "Copilot writes the first draft. You make it right." |

Animations start at the times ElevenLabs gives for the words that name them. If you record a new voiceover, update these times in `build_video.py`.

## Rebuild and render

Requires Node.js, FFmpeg and Chrome.

```bash
python3 build_video.py
```

```bash
cd project && npx hyperframes check
```

```bash
cd project && npx hyperframes render -q delivery -o ../render/Copilot-SharePoint-pages.mp4
```

The raw render's voice sits at about -19 LUFS. To normalise it to about -16 LUFS without re-encoding the video:

```bash
ffmpeg -i render/Copilot-SharePoint-pages.mp4 -c:v copy -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:a aac -b:a 192k -ar 48000 render/final.mp4
```

To keep editing visually, run `npx hyperframes preview` inside `project/`.
