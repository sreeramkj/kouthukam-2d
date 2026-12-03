# Kouthukam 2D

Turn a prompt into an editable Python animation with Claude. The included six-second loop follows a train across the Kerala backwaters.

![Kerala train loop](demo.gif)

## Try it in Claude

Download **kouthukam-2d.zip** from this repository. In Claude, open Customize → Skills, choose the option to upload a skill and select the ZIP. Enable the skill and code execution if available. Ask in plain language:

> Use Kouthukam 2D to make a 12-second vertical animation showing how a toy phone works. Start with a button press, reveal the chip and animate the speaker. Give me the MP4 and editable source.

## Try it in Claude Code

From the repository root, copy the skill into your personal skills directory on macOS or Linux. This command stops if a copy already exists.

```sh
mkdir -p ~/.claude/skills
test ! -e ~/.claude/skills/kouthukam-2d && cp -R skills/kouthukam-2d ~/.claude/skills/
```

Start a new Claude Code session and try:

```text
/kouthukam-2d Animate a red Kerala bus driving through monsoon rain. Make a seamless 8-second landscape loop with moving wipers and reflections.
```

## Render the example without Claude

Use Python 3.10+ and install FFmpeg with libx264 on your PATH. From the repository root:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install "Pillow>=10"
cd skills/kouthukam-2d/scripts
python render.py train.py preview.png --at 2 --size 360x640
python render.py train.py train.mp4 --size 960x540 --fps 24
```

For Windows use `.venv\Scripts\activate` in Command Prompt. The renderer runs the supplied Python file, so review scenes before running them. The example is silent. Voiceover muxing is documented in SKILL.md. The renderer works offline once dependencies are installed.

## Make your own scene

Copy train.py and change the drawing functions. Each call to draw receives a fresh canvas, pixel dimensions and the current time in seconds. The default 2× supersampling improves edge quality. Use --scale 1 for faster drafts. Choose a new filename on each run.

To rebuild the upload ZIP from the repository root after committing changes:

```sh
git archive --format=zip --output=kouthukam-2d.zip HEAD:skills kouthukam-2d
```

[Claude skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)
