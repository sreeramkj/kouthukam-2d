---
name: kouthukam-2d
description: Create editable 2D animations, looping illustrations, motion graphics and narrated explainers for Reels, Shorts or YouTube. Use for requests to animate a concept, turn a script or voiceover into a cartoon, or export a Python scene to MP4.
---

# Kouthukam 2D

Make the requested animation. Deliver the editable source alongside the render. Use the user's language and visual direction. Leave branding off unless requested.

## Set the timing

1. Use the supplied duration and aspect ratio. Default to 1080x1920 for Shorts/Reels, 1920x1080 for landscape video, and 30 fps. For an unspecified short loop use six seconds.
2. For narration, measure the recording with ffprobe and match DURATION to it. Use actual timestamps or transcribe if available. If you cannot hear or transcribe the track, flag approximate timing. Preserve the recording, including pauses.
3. Map each beat to a visible change. For example, for a toy phone show the key moving down, contacts closing, a pulse reaching the chip, then the speaker cone vibrating. Time the cause before the effect. Avoid replacing the action with text.

## Build a new scene

Locate scripts/ beside this SKILL.md. Read scripts/train.py for the drawing interface and scripts/render.py for export options. Work in a new project folder. Copy render.py there and write scene.py for this specific subject. Only reuse the example train artwork if appropriate.

- Define DURATION in seconds and draw(d, width, height, t). The renderer supplies a Pillow ImageDraw object and time in seconds. Paint the background first. Draw from back to front. Derive coordinates and line widths from the supplied dimensions, which include supersampling.
- Use named drawing functions for articulated parts. Rotate limbs about joints, keep feet planted during contact and move distant layers more slowly than nearby objects. Give the main action a readable silhouette.
- To ease a transition, clamp p = (t-start)/(end-start) to [0,1] and use p*p*(3-2*p). For loops use integer cycles of sin or cos over DURATION. Avoid per-frame randomness. Derive each frame from time alone.
- Keep key action and text clear of platform controls. Wrap captions using measured pixel width. For Malayalam check for a compatible font and Pillow RAQM shaping. Inspect a sample for correct conjuncts. If unavailable, provide timed UTF-8 subtitles separately and report the limitation.
- Keep the source self-contained where possible. Include any required assets with permission. Never execute unreviewed third-party scene code.

## Render and check

Use Python 3.10+ with Pillow 10+ and FFmpeg with libx264. See the README in the repository for setup. In a restricted environment return the source and exact local commands if rendering is unavailable.

```sh
python render.py scene.py proof.png --size 360x640 --at 0
python render.py scene.py draft.mp4 --size 360x640 --fps 15 --scale 1
python render.py scene.py silent.mp4 --size 1080x1920 --fps 30
```

Adapt size and fps to the brief. Inspect the opening, action peaks, transitions and last frame. For a loop compare the boundary to a normal frame step. Fix cropping, flicker and unreadable captions before final export. Use a fresh output filename for each pass.

For a voiceover, after matching duration, mux with:

```sh
ffmpeg -n -i silent.mp4 -i voice.mp3 -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration final.mp4
```

Verify audio and video end together within one frame plus audio encoder padding. Deliver the MP4, scene.py, render.py and a short rerender command. State which checks ran.
