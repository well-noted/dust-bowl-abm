"""Assemble info/dust-storm-run.gif from the frames of a run of a copy of the model.

    python tools/make_storm_gif.py FRAMES-DIR [OUT.gif]

The frames are the NetLogo views saved while seed 1935 ran (every setting at its default,
show-wind? on) from October 1935 to April 1936: one file per step of the dust storms'
wind (sNNNNN-mMM.png, MM the month's number, 1 = January 1930) and one at the end of each
month (sNNNNN-mMM-end.png). The copy of the model is the shipped file with one line
added next to the `display` in blow-dust that saves each frame; it draws on no random numbers
and changes no state. Pillow is needed.
"""
import pathlib
import re
import sys

from PIL import Image, ImageDraw, ImageFont

WIDTH = 640          # pixels, the view scaled up from its 384
STRIP = 30           # label strip under the view
FPS = 10
# Dust storm days of each month in this run (the model's storms-this-year / dust-days-this-month)
DAYS = {70: 6, 71: 6, 72: 5, 73: 2, 74: 7, 75: 9, 76: 15}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]


def name_of(m):
    return f"{MONTHS[(m - 1) % 12]} {1930 + (m - 1) // 12}"


def font(size):
    for f in ("segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    src = pathlib.Path(sys.argv[1])
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path("info") / "dust-storm-run.gif"
    files = sorted(src.glob("s*.png"))
    f = font(17)
    frames, durations = [], []
    for p in files:
        m = int(re.search(r"-m(\d+)", p.name).group(1))
        end = p.name.endswith("-end.png")
        im = Image.open(p).convert("RGB")
        im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
        canvas = Image.new("RGB", (WIDTH, im.height + STRIP), (255, 255, 255))
        canvas.paste(im, (0, 0))
        d = ImageDraw.Draw(canvas)
        if end:
            text = f"End of {name_of(m)}"
        else:
            text = f"{name_of(m)}: a dust storm blowing ({DAYS[m]} storm days this month)"
        d.text((8, im.height + 5), text, fill=(20, 20, 20), font=f)
        frames.append(canvas)
        durations.append(round(1000 / FPS) * (3 if end else 1))
    durations[-1] = 2000
    pal = [fr.quantize(colors=64, method=Image.MEDIANCUT, dither=Image.NONE) for fr in frames]
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True, disposal=1)
    print(out, len(frames), "frames", out.stat().st_size, "bytes", frames[0].size)


if __name__ == "__main__":
    main()
