"""Render the podcast teaser from original dialogue and a generated still.

Pillow draws typography layers only. FFmpeg edits the actual video and places
the independently generated image. It does not synthesize faces or speech.
"""

from pathlib import Path
import json
import subprocess
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
EDIT = ROOT / 'edit'
FONT = str(Path.home() / 'Library/Fonts/Inter-VariableFont_slnt,wght.ttf')
IVORY = '#F6F0E5'
RED = '#FF2D20'
BLACK = '#0D0D0D'
FPS = 30
QUOTE_START = 1.5  # source excerpt starts at 10:27; cut begins at 10:28.5
QUOTE_DURATION = 15.5
END_DURATION = 2.5
CAPTIONS = [
    (0.0, 3.5, 'I did one prompt\nto audit my codebase.'),
    (3.5, 5.4, 'And he took your money.'),
    (6.3, 11.9, 'The five-hour limit\nwent to half...'),
    (11.9, 14.3, '...and 30% on\nthe weekly one.'),
    (14.3, 15.5, 'So, yeah.'),
]


def font(size, bold=True):
    f = ImageFont.truetype(FONT, size)
    f.set_variation_by_name('Bold' if bold else 'Regular')
    return f


def centered(draw, text, y, size, width, fill=IVORY, bold=True):
    f = font(size, bold)
    while draw.textbbox((0, 0), text, font=f)[2] > width - 130:
        size -= 2
        f = font(size, bold)
    box = draw.textbbox((0, 0), text, font=f)
    x = (width - (box[2] - box[0])) / 2 - box[0]
    draw.text((x, y), text, font=f, fill=fill)


def overlay(path, width, height, kind, caption=None):
    im = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    vertical = height > width
    if kind == 'header':
        hh = 210 if vertical else 125
        d.rectangle((0, 0, width, hh), fill=BLACK)
        centered(d, 'SHIP SH!T SHOW', 24 if vertical else 15,
                 30 if vertical else 28, width, RED)
        centered(d, 'MUSE WONDER', 78 if vertical else 48,
                 82 if vertical else 54, width)
        d.rectangle((60, hh - 8, width - 60, hh - 3), fill=RED)
    elif kind == 'caption':
        top = 1640 if vertical else 835
        d.rectangle((0, top, width, height), fill=(13, 13, 13, 245))
        lines = caption.split('\n')
        y = top + (60 if len(lines) == 1 else 26)
        for line in lines:
            centered(d, line, y, 62 if vertical else 68, width)
            y += 86 if vertical else 89
        if vertical:
            centered(d, 'Full episode  ·  @ShipShitShow', 1842, 30, width, RED)
    elif kind == 'end':
        if vertical:
            centered(d, 'SHIP SH!T SHOW', 105, 48, width, RED)
            centered(d, 'MUSE WONDER', 205, 84, width)
            centered(d, 'ONE PROMPT.', 1110, 100, width)
            centered(d, 'HALF THE LIMIT.', 1240, 92, width, RED)
            centered(d, "Vincent's five-hour allowance", 1390, 37, width)
            centered(d, 'Watch the full episode', 1565, 55, width)
            centered(d, '@ShipShitShow', 1660, 43, width, RED)
        else:
            d.rectangle((0, 760, width, height), fill=(13, 13, 13, 249))
            centered(d, 'ONE PROMPT.  HALF THE LIMIT.', 789, 84, width)
            centered(d, "Vincent's five-hour allowance", 895, 38, width)
            centered(d, 'FULL EPISODE  ·  @ShipShitShow', 974, 41, width, RED)
    im.save(path)


def run(args):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
                    '-filter_complex_threads', '2', *args], check=True)


def render(vertical):
    w, h = (1080, 1920) if vertical else (1920, 1080)
    suffix = 'vertical' if vertical else 'landscape'
    header = EDIT / f'header-{suffix}.png'
    end = EDIT / f'end-{suffix}.png'
    overlay(header, w, h, 'header')
    overlay(end, w, h, 'end')
    layers = []
    for i, (_, _, text) in enumerate(CAPTIONS):
        p = EDIT / f'caption-{suffix}-{i}.png'
        overlay(p, w, h, 'caption', text)
        layers.append(p)
    inputs = ['-i', str(ROOT / 'sources/quote-10m27s.mp4'),
              '-loop', '1', '-framerate', str(FPS), '-i', str(header)]
    for path in layers:
        inputs += ['-loop', '1', '-framerate', str(FPS), '-i', str(path)]
    if vertical:
        layout = ('[a]crop=480:420:0:0,scale=960:840[v];'
                  '[b]crop=480:420:0:650,scale=960:840[m];'
                  '[v][m]vstack=inputs=2,pad=1080:1920:60:210:color=0x0d0d0d[layout]')
    else:
        layout = ('[a]crop=480:420:0:0[v];'
                  '[b]crop=480:420:0:650[m];'
                  '[v][m]hstack=inputs=2,scale=1920:840,'
                  'pad=1920:1080:0:125:color=0x0d0d0d[layout]')
    graph = (f'[0:v]trim=start={QUOTE_START}:duration={QUOTE_DURATION},'
             f'setpts=PTS-STARTPTS,fps={FPS},split=2[a][b];{layout};'
             '[layout][1:v]overlay=0:0:shortest=1[p0];')
    for i, (start, stop, _) in enumerate(CAPTIONS):
        graph += (f"[p{i}][{i + 2}:v]overlay=0:0:shortest=1:"
                  f"enable='gte(t,{start})*lt(t,{stop})'[p{i + 1}];")
    graph += (f'[p{len(CAPTIONS)}]format=yuv420p[out];'
              f'[0:a]atrim=start={QUOTE_START}:duration={QUOTE_DURATION},'
              'asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,'
              'afade=t=in:d=0.025,afade=t=out:st=15.35:d=0.15[audio]')
    quote = EDIT / f'quote-{suffix}.mp4'
    run([*inputs, '-filter_complex', graph, '-map', '[out]', '-map', '[audio]',
         '-t', str(QUOTE_DURATION), '-c:v', 'libx264', '-preset', 'fast',
         '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2',
         '-b:a', '192k', '-movflags', '+faststart', str(quote)])

    # The AI still receives a tiny optical push; the people are not regenerated.
    if vertical:
        picture = ('[0:v]scale=1080:608,pad=1080:1920:0:405:color=0x0d0d0d,'
                   'setsar=1[image];[image][1:v]overlay=0:0:shortest=1,format=yuv420p[out]')
    else:
        picture = ("[0:v]scale=2304:1296,zoompan=z='1.00+on*0.0003':"
                   "x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1920x1080:fps=30,"
                   'setsar=1[image];[image][1:v]overlay=0:0:shortest=1,format=yuv420p[out]')
    endvideo = EDIT / f'end-{suffix}.mp4'
    run(['-loop', '1', '-framerate', str(FPS), '-i', str(ROOT / 'video-reference.png'),
         '-loop', '1', '-framerate', str(FPS), '-i', str(end),
         '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
         '-filter_complex', picture, '-map', '[out]', '-map', '2:a',
         '-t', str(END_DURATION), '-c:v', 'libx264', '-preset', 'fast',
         '-crf', '20', '-c:a', 'aac', '-ar', '48000', '-ac', '2',
         '-b:a', '192k', str(endvideo)])
    concat = EDIT / f'concat-{suffix}.txt'
    concat.write_text(f"file '{quote}'\nfile '{endvideo}'\n")
    run(['-f', 'concat', '-safe', '0', '-i', str(concat), '-c', 'copy',
         '-movflags', '+faststart', str(ROOT / f'podcast-teaser-{suffix}.mp4')])


if __name__ == '__main__':
    for portrait in (False, True):
        render(portrait)
    (EDIT / 'timing.json').write_text(json.dumps({
        'episode': 'https://www.youtube.com/watch?v=M1EEEl4M6-4',
        'quote_source_start': '00:10:28.500',
        'quote_source_end': '00:10:44.000',
        'reference_frame': '00:01:11.000',
        'duration_seconds': QUOTE_DURATION + END_DURATION,
        'captions': CAPTIONS,
        'note': 'Real footage and voices. Edited still only; no generated video.'
    }, indent=2) + '\n')
