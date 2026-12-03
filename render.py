"""Render a trusted local scene to PNG or silent H.264 video."""
import argparse
import runpy
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("scene", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--size", default="1280x720")
    p.add_argument("--fps", type=int, default=30)
    p.add_argument("--at", type=float, help="Save one PNG at this second")
    p.add_argument("--scale", type=int, default=2, choices=[1, 2, 3])
    a = p.parse_args()
    w, h = map(int, a.size.lower().split("x"))
    if min(w,h,a.fps) <= 0 or w%2 or h%2:
        p.error("Use positive even dimensions and a positive frame rate")
    if a.output.exists():
        p.error("Choose a new output path")
    scene = runpy.run_path(str(a.scene))
    duration = float(scene["DURATION"])
    def frame(t):
        im = Image.new("RGB", (w*a.scale,h*a.scale))
        scene["draw"](ImageDraw.Draw(im), *im.size, t)
        return im.resize((w,h), Image.Resampling.LANCZOS) if a.scale > 1 else im
    if a.at is not None:
        if not 0 <= a.at < duration or a.output.suffix.lower() != ".png":
            p.error("Use a time inside the scene and a .png output")
        frame(a.at).save(a.output)
        return
    count = round(duration*a.fps)
    if count < 1 or a.output.suffix.lower() != ".mp4":
        p.error("Use a .mp4 output and at least one frame")
    cmd = ["ffmpeg","-v","error","-n","-f","rawvideo","-pix_fmt","rgb24",
           "-s",f"{w}x{h}","-r",str(a.fps),"-i","pipe:0","-c:v","libx264",
           "-crf","17","-pix_fmt","yuv420p","-movflags","+faststart",str(a.output)]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        for i in range(count):
            proc.stdin.write(frame(i/a.fps).tobytes())
    if proc.returncode:
        raise SystemExit(proc.returncode)


if __name__ == "__main__":
    main()
