#!/usr/bin/env python3
"""Render the Host455 profile from local artwork and a verified public snapshot."""

from __future__ import annotations

import argparse
import json
import math
from datetime import date, timedelta
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
W = 1120
BG = "#0a101d"
PANEL = "#101c30"
LINE = "#304561"
INK = "#f4f8ff"
MUTED = "#b7c8de"
CYAN = "#64f2dc"
VIOLET = "#b6a0ff"
GOLD = "#ffc479"
BLUE = "#85bfff"


@lru_cache(maxsize=None)
def font(size, bold=False, mono=False):
    family = "DejaVuSansMono" if mono else "DejaVuSans"
    suffix = "-Bold" if bold else ""
    return ImageFont.truetype(f"{family}{suffix}.ttf", size)


def label(draw, xy, value, size, color=INK, *, bold=False, mono=False, anchor=None):
    face = font(size, bold, mono)
    draw.text(xy, value, font=face, fill=color, anchor=anchor)


def blend(first, second, amount):
    start = ImageColor.getrgb(first) if isinstance(first, str) else first
    end = ImageColor.getrgb(second) if isinstance(second, str) else second
    return tuple(round(a + (b - a) * amount) for a, b in zip(start, end))


def panel(width, height, accent=CYAN, *, atmosphere=False):
    image = Image.new("RGB", (width, height), BG)
    draw = ImageDraw.Draw(image)
    if atmosphere:
        for y in range(height):
            shade = max(0, 1 - abs(y / height - .53) * 1.65)
            draw.line((0, y, width, y), fill=blend(BG, "#101d35", shade))
        for x in range(20, width, 14):
            for y in range(15, height, 14):
                if (x + y) % 3:
                    alpha = .18 + .32 * (x / width)
                    draw.point((x, y), fill=blend(PANEL, accent, alpha))
    draw.rounded_rectangle((1, 1, width - 2, height - 2), radius=11, outline=LINE, width=2)
    return image


def corner(draw, x, y, color, length=42):
    draw.line(((x, y + 13), (x, y), (x + length, y)), fill=color, width=2)


def orb(draw, x, y, color, radius=5):
    draw.ellipse((x - radius * 2, y - radius * 2, x + radius * 2, y + radius * 2),
                 outline=blend(PANEL, color, .48), width=1)
    draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=color)


def point_on_path(path, fraction):
    segments = [math.dist(a, b) for a, b in zip(path, path[1:])]
    remaining = fraction * sum(segments)
    for (a, b), length in zip(zip(path, path[1:]), segments):
        if remaining <= length:
            t = remaining / length
            return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
        remaining -= length
    return path[-1]


def save_png(name, image):
    image.save(HERE / name, optimize=True)


def save_motion(name, frames, timing):
    # A shared palette keeps static text and surfaces stable across frames.
    indices = [round(i * (len(frames) - 1) / 5) for i in range(6)]
    sample = Image.new("RGB", (frames[0].width // 2, frames[0].height // 2 * 6))
    for position, index in enumerate(indices):
        preview = frames[index].resize((sample.width, frames[0].height // 2))
        sample.paste(preview, (0, position * preview.height))
    palette = sample.quantize(colors=164, dither=Image.Dither.NONE)
    # Reserve the final palette slot for Pillow's delta-frame transparency.
    reduced = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    reduced[0].save(HERE / name, save_all=True, append_images=reduced[1:],
                    duration=timing, loop=0, optimize=True, disposal=1)


def hero():
    base = panel(W, 428, atmosphere=True)
    draw = ImageDraw.Draw(base)
    # A solid type area protects contrast on both GitHub themes.
    draw.rectangle((5, 9, 607, 418), fill=BG)
    draw.line((605, 37, 605, 391), fill="#223447", width=2)
    corner(draw, 42, 42, CYAN)
    label(draw, (60, 67), "HOST455", 28, CYAN, bold=True, mono=True)
    label(draw, (53, 113), "Jils Roy", 105, bold=True)
    label(draw, (61, 247), "IT infrastructure", 44, bold=True)
    label(draw, (61, 305), "& security operations", 43, MUTED)
    draw.line((62, 379, 277, 379), fill=CYAN, width=2)
    draw.line((285, 379, 376, 379), fill=VIOLET, width=2)
    draw.line((384, 379, 523, 379), fill=LINE, width=2)

    def project(u, v, z=0):
        return (860 + .92 * (u - v), 267 + .45 * (u + v) - z)

    def block(u, v, width, depth, height, tint):
        a, b, c, d = [project(x, y, height) for x, y in
                       ((u, v), (u + width, v), (u + width, v + depth), (u, v + depth))]
        bottom_b = project(u + width, v)
        bottom_c = project(u + width, v + depth)
        bottom_d = project(u, v + depth)
        draw.polygon([a, b, c, d], fill=blend(PANEL, tint, .19), outline=tint, width=2)
        draw.polygon([d, c, bottom_c, bottom_d], fill=blend(BG, tint, .12), outline=tint, width=2)
        draw.polygon([b, c, bottom_c, bottom_b], fill="#10162a", outline=blend(LINE, tint, .62), width=2)
        for z in range(22, height - 9, 22):
            start = project(u + 7, v + depth, z)
            end = project(u + width - 8, v + depth, z)
            draw.line((start, end), fill=blend(PANEL, tint, .63), width=2)
            pin = project(u + width - 15, v + depth, z + 5)
            draw.ellipse((pin[0] - 2, pin[1] - 2, pin[0] + 2, pin[1] + 2), fill=tint)

    for spread, shade in [(206, "#243953"), (181, "#35516b"), (151, "#375a76")]:
        outline = [project(u, v) for u, v in
                   ((-spread / 2, -spread / 2), (spread / 2, -spread / 2),
                    (spread / 2, spread / 2), (-spread / 2, spread / 2))]
        draw.line(outline + [outline[0]], fill=shade, width=2)
    for radius in (126, 151, 173):
        draw.arc((868 - radius, 202 - radius, 868 + radius, 202 + radius),
                 199, 339, fill=blend(LINE, VIOLET, .25), width=1)
    paths = [
        ([(643, 130), (684, 130), (740, 186), (758, 186)], CYAN),
        ([(1067, 111), (1030, 111), (981, 160), (961, 160)], VIOLET),
        ([(658, 328), (723, 328), (750, 301), (791, 301)], GOLD),
        ([(1069, 326), (1028, 326), (988, 286), (961, 286)], CYAN),
    ]
    for path, color in paths:
        draw.line(path, fill=blend(LINE, color, .5), width=2)
        orb(draw, *path[0], color, radius=4)
    block(14, -80, 52, 57, 122, VIOLET)
    block(-64, -51, 55, 62, 161, CYAN)
    block(4, 16, 53, 57, 86, BLUE)
    label(draw, (866, 385), "LAB TOPOLOGY", 18, MUTED, mono=True, anchor="mm")

    save_png("hero-still.png", base)
    frames = []
    for index in range(40):
        frame = base.copy()
        motion = ImageDraw.Draw(frame)
        for offset, (path, color) in enumerate(paths):
            phase = (index / 40 + offset * .24) % 1
            x, y = point_on_path(path, phase)
            orb(motion, x, y, color, radius=5)
        frames.append(frame)
    save_motion("hero.gif", frames, 80)


TERMINAL = (
    ("whoami", "Cyber Forensics graduate"),
    ("cat focus.txt", "Windows Server  /  Linux  /  Networking"),
    ("ls labs", "Infrastructure  /  NOC  /  SOC"),
)


def terminal():
    base = panel(W, 180)
    draw = ImageDraw.Draw(base)
    for x, color in ((36, GOLD), (58, VIOLET), (80, CYAN)):
        draw.ellipse((x - 4, 24, x + 4, 32), fill=color)
    label(draw, (107, 19), "Lab terminal", 18, MUTED, mono=True)
    draw.line((24, 50, W - 24, 50), fill=LINE, width=1)
    label(draw, (36, 70), "jils@lab:~$", 32, CYAN, bold=True, mono=True)
    frames, timing = [], []
    for command, output in TERMINAL:
        for end in range(1, len(command) + 1):
            frame = base.copy()
            cursor = ImageDraw.Draw(frame)
            label(cursor, (268, 70), command[:end] + "_", 32, INK, mono=True)
            frames.append(frame)
            timing.append(82)
        done = base.copy()
        screen = ImageDraw.Draw(done)
        label(screen, (268, 70), command, 32, INK, mono=True)
        label(screen, (36, 120), output, 30, MUTED, mono=True)
        frames.append(done)
        timing.append(1800)
    save_png("terminal-still.png", frames[-1])
    save_motion("terminal.gif", frames, timing)


def divider():
    still = Image.new("RGB", (W, 16), BG)
    draw = ImageDraw.Draw(still)
    draw.line((0, 8, W - 1, 8), fill="#344365", width=2)
    for x in (6, 21, 36, W - 37, W - 22, W - 7):
        draw.line((x, 5, x, 11), fill=LINE, width=2)
    save_png("divider-still.png", still)
    frames = []
    for index in range(48):
        frame = still.copy()
        draw = ImageDraw.Draw(frame)
        x = 59 + index * 21
        draw.line((x - 44, 8, x + 44, 8), fill="#346e80", width=2)
        draw.line((x - 19, 8, x + 19, 8), fill=CYAN, width=2)
        frames.append(frame)
    save_motion("divider.gif", frames, 90)


CARDS = (
    ("windows", "WINDOWS SERVER", "Windows & AD Labs", "Domain join, DNS and Group Policy", BLUE),
    ("linux", "LINUX ADMINISTRATION", "Linux Health Audit", "Memory, storage and inode pressure", CYAN),
    ("route", "NETWORK SUPPORT", "IPv4 Route Failover", "Route selection and standby paths", GOLD),
    ("soc", "SECURITY OPERATIONS", "Auth Log Triage", "Windows and SSH sign-in analysis", VIOLET),
)


def cards():
    for kind, category, title, subtitle, color in CARDS:
        image = panel(540, 184, color)
        draw = ImageDraw.Draw(image)
        draw.rectangle((2, 17, 5, 165), fill=color)
        corner(draw, 27, 26, color, length=28)
        label(draw, (29, 42), category, 16, color, bold=True, mono=True)
        label(draw, (27, 88), title, 36, bold=True)
        label(draw, (29, 140), subtitle, 19, MUTED)
        if kind == "windows":
            for x, y in ((440, 35), (471, 35), (440, 66), (471, 66)):
                draw.polygon([(x, y + 6), (x + 25, y), (x + 25, y + 24), (x, y + 26)],
                             fill=blend(PANEL, color, .35), outline=color)
        elif kind == "linux":
            draw.line(((425, 79), (446, 79), (454, 53), (467, 85),
                       (478, 38), (491, 66), (513, 66)), fill=color, width=3)
        elif kind == "route":
            draw.line(((429, 63), (454, 63), (473, 44), (511, 44)), fill=color, width=2)
            draw.line(((454, 63), (473, 82), (511, 82)), fill=blend(LINE, color, .6), width=2)
            for x, y in ((429, 63), (454, 63), (511, 44), (511, 82)):
                orb(draw, x, y, color, radius=4)
        else:
            for y, width in ((41, 58), (60, 44), (79, 66)):
                draw.rectangle((442, y, 450, y + 7), fill=color)
                draw.line((462, y + 3, 462 + width - 17, y + 3), fill=color, width=2)
        save_png(f"project-{kind}.png", image)


BADGES = (
    ("Windows Server", BLUE), ("Active Directory", BLUE), ("DNS / DHCP", BLUE),
    ("Linux / Bash", CYAN), ("VMware / Docker", CYAN), ("Python / SQL", CYAN),
    ("TCP/IP / VLANs", GOLD), ("Wireshark", GOLD), ("Splunk / SIEM", VIOLET),
)


def skills():
    image = panel(W, 236)
    draw = ImageDraw.Draw(image)
    for index, (skill, color) in enumerate(BADGES):
        column, row = index % 3, index // 3
        x, y = 19 + column * 365, 19 + row * 68
        draw.rounded_rectangle((x, y, x + 350, y + 59), radius=8,
                               fill=blend(PANEL, color, .08), outline=blend(LINE, color, .55))
        draw.rectangle((x + 18, y + 25, x + 26, y + 33), fill=color)
        label(draw, (x + 41, y + 30), skill, 25, bold=True, anchor="lm")
    save_png("skills.png", image)


def read_activity(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data["account"] != "Host455" or data["private_contributions_included"] is not False:
        raise ValueError("Expected a verified public-only Host455 calendar")
    start = date.fromisoformat(data["calendar_start"])
    end = date.fromisoformat(data["calendar_end"])
    count = (end - start).days + 1
    if not 360 <= count <= 371:
        raise ValueError("Expected roughly one year of day counts")
    days = {date.fromisoformat(day): value for day, value in data["daily_counts"].items()}
    if any(day < start or day > end or type(value) is not int or value <= 0
           for day, value in days.items()):
        raise ValueError("Day counts must be positive integers within the recorded calendar")
    if sum(days.values()) != data["displayed_total"]:
        raise ValueError("Day counts do not match GitHub's displayed total")
    series = [(start + timedelta(days=i), days.get(start + timedelta(days=i), 0))
              for i in range(count)]
    return data, series


def streaks(series):
    current = longest = 0
    for _, value in series:
        current = current + 1 if value else 0
        longest = max(longest, current)
    return current, longest


def calendar_tiles(series):
    # GitHub's grid runs Sunday through Saturday from top to bottom.
    top_padding = (series[0][0].weekday() + 1) % 7
    return [(index // 7, index % 7, day, value)
            for index, (day, value) in enumerate(series, top_padding)]


def activity(path):
    data, series = read_activity(path)
    current, longest = streaks(series)
    active = sum(value > 0 for _, value in series)
    values = [
        (data["displayed_total"], "Contributions", CYAN),
        (active, "Active days", BLUE),
        (current, "Streak at capture", VIOLET),
        (longest, "Longest streak", GOLD),
    ]
    image = panel(W, 151)
    draw = ImageDraw.Draw(image)
    for index, (value, title, color) in enumerate(values):
        x = index * 280
        if index:
            draw.line((x, 25, x, 127), fill=LINE, width=1)
        label(draw, (x + 140, 60), str(value), 52, color, bold=True, anchor="mm")
        label(draw, (x + 140, 113), title, 22, MUTED, anchor="mm")
    save_png("activity-stats.png", image)
    tiles = calendar_tiles(series)
    terrain(tiles)
    snake(tiles)


def calendar_months(tiles):
    months = []
    for week, _, day, _ in tiles:
        if day.day == 1 and (not months or week - months[-1][0] >= 3):
            months.append((week, day.strftime("%b")))
    return months


def terrain(tiles):
    image = panel(W, 269, VIOLET, atmosphere=True)
    draw = ImageDraw.Draw(image)
    peak = max(1, max(value for _, _, _, value in tiles))
    for week, month in calendar_months(tiles):
        label(draw, (47 + week * 18, 217), month, 16, MUTED, mono=True)
    for week, row, _, value in sorted(tiles, key=lambda tile: (tile[1], tile[0])):
        x, y = 44 + week * 18 + row * 9, 137 + row * 9
        height = round(88 * value / peak) if value else 0
        top = [(x, y - height), (x + 14, y - height),
               (x + 22, y + 7 - height), (x + 8, y + 7 - height)]
        if value:
            color = blend(VIOLET, CYAN, value / peak)
            draw.polygon([top[3], top[2], (x + 22, y + 7), (x + 8, y + 7)],
                         fill=blend(PANEL, color, .48))
            draw.polygon([top[1], top[2], (x + 22, y + 7), (x + 14, y)],
                         fill=blend(PANEL, color, .27))
        else:
            color = "#1a2941"
        draw.polygon(top, fill=color, outline=blend(LINE, color, .55))
    label(draw, (48, 248), "Bar height = contributions per day", 17, MUTED, mono=True, anchor="lm")
    label(draw, (1070, 248), f"Peak {peak}" if any(tile[3] for tile in tiles) else "Peak 0",
          17, MUTED, mono=True, anchor="rm")
    save_png("activity-terrain.png", image)


def snake(tiles):
    base = panel(W, 164)
    draw = ImageDraw.Draw(base)
    for week, month in calendar_months(tiles):
        label(draw, (30 + week * 20, 13), month, 15, MUTED, mono=True)
    for week, row, _, value in tiles:
        x, y = 33 + week * 20, 38 + row * 16
        color = blend("#293456", "#7864c5", min(1, .25 + value / 12)) if value else "#182437"
        draw.rounded_rectangle((x, y, x + 12, y + 12), radius=2, fill=color)
    save_png("activity-snake-still.png", base)
    # Fold the path through the seven rows. Cell counts stay fixed underneath it.
    track = sorted(tiles, key=lambda tile: (tile[1], tile[0] if tile[1] % 2 == 0 else -tile[0]))
    frames = []
    for index in range(86):
        frame = base.copy()
        motion = ImageDraw.Draw(frame)
        head = round((len(track) - 1) * index / 85)
        for step, (week, row, _, _) in enumerate(track[max(0, head - 10):head + 1]):
            x, y = 39 + week * 20, 44 + row * 16
            color = blend(PANEL, CYAN, min(1, (step + 1) / 10))
            motion.ellipse((x - 4, y - 4, x + 4, y + 4), fill=color)
        frames.append(frame)
    save_motion("activity-snake.gif", frames, 75)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only-activity", action="store_true")
    options = parser.parse_args()
    activity(HERE / "activity-snapshot.json")
    if not options.only_activity:
        hero()
        terminal()
        divider()
        cards()
        skills()


if __name__ == "__main__":
    main()
