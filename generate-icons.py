#!/usr/bin/env python3
"""Generate Brain Gym app icons with brain and lightning bolt visuals."""

from PIL import Image, ImageDraw
import os
import sys

# Force UTF-8 output
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

def generate_icon(size, maskable=False):
    """Generate a Brain Gym icon with brain and lightning bolt."""

    # Colors
    bg_dark = (13, 17, 23)      # #0d1117
    accent = (196, 168, 130)    # #c4a882
    light = (230, 237, 243)     # #e6edf3

    # Create image with background
    img = Image.new('RGBA', (size, size), bg_dark + (255,))
    draw = ImageDraw.Draw(img)

    margin = int(size * 0.1)
    inner_size = size - (margin * 2)

    # Draw gradient effect (simulate with circles)
    center_x = size // 2
    center_y = size // 2

    # Draw background circle
    if maskable:
        # For maskable icons, draw a circle background
        circle_margin = int(size * 0.05)
        draw.ellipse(
            [(circle_margin, circle_margin),
             (size - circle_margin, size - circle_margin)],
            fill=bg_dark,
            outline=None
        )

    # Brain shape (simplified)
    brain_y_offset = int(size * 0.15)
    brain_size = int(size * 0.35)

    # Draw brain lobes (circles representing brain structure)
    lobe_offsets = [
        (-brain_size // 3, 0),
        (0, -brain_size // 4),
        (brain_size // 3, 0),
        (0, brain_size // 4)
    ]

    for dx, dy in lobe_offsets:
        x = center_x + dx
        y = center_y - brain_y_offset + dy
        radius = int(brain_size * 0.25)
        draw.ellipse(
            [(x - radius, y - radius), (x + radius, y + radius)],
            fill=accent,
            outline=light,
            width=2
        )

    # Draw center brain core
    radius = int(brain_size * 0.15)
    draw.ellipse(
        [(center_x - radius, center_y - brain_y_offset - radius),
         (center_x + radius, center_y - brain_y_offset + radius)],
        fill=light,
        outline=None
    )

    # Lightning bolt (representing energy/cognitive boost)
    bolt_x = center_x
    bolt_y = center_y + int(size * 0.1)
    bolt_width = int(size * 0.08)

    # Lightning bolt points
    bolt_points = [
        (bolt_x, bolt_y - int(size * 0.15)),                    # top
        (bolt_x + bolt_width, bolt_y - int(size * 0.08)),       # right
        (bolt_x + bolt_width // 2, bolt_y),                     # middle right
        (bolt_x + bolt_width, bolt_y + int(size * 0.15)),       # bottom right
        (bolt_x, bolt_y + int(size * 0.08)),                    # bottom center
        (bolt_x - bolt_width // 2, bolt_y),                     # middle left
        (bolt_x - bolt_width, bolt_y + int(size * 0.15))        # bottom left
    ]

    draw.polygon(bolt_points, fill=(255, 215, 79), outline=accent, width=2)  # #ffd74f (yellow)

    return img

def generate_maskable_icon(size):
    """Generate a maskable icon (solid background with safe zone)."""
    img = generate_icon(size, maskable=True)
    return img

# Generate icons
output_dir = os.path.dirname(os.path.abspath(__file__))

print("Generating Brain Gym icons...")

# 192x192 standard
img_192 = generate_icon(192)
img_192.save(os.path.join(output_dir, 'icon-192.png'))
print("[OK] icon-192.png")

# 512x512 standard
img_512 = generate_icon(512)
img_512.save(os.path.join(output_dir, 'icon-512.png'))
print("[OK] icon-512.png")

# Maskable icons
img_192_maskable = generate_maskable_icon(192)
img_192_maskable.save(os.path.join(output_dir, 'icon-192-maskable.png'))
print("[OK] icon-192-maskable.png")

img_512_maskable = generate_maskable_icon(512)
img_512_maskable.save(os.path.join(output_dir, 'icon-512-maskable.png'))
print("[OK] icon-512-maskable.png")

print("\nAll icons generated successfully!")
