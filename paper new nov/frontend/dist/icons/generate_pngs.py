#!/usr/bin/env python3
"""
Generate PNG icons from the SVG design using PIL.
This draws the same design pixel by pixel since we can't easily rasterize SVG with PIL alone.
"""
from PIL import Image, ImageDraw
import os

def create_icon(size):
    """Create the icon at the given size."""
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Scale factor
    scale = size / 512

    # Colors
    LINEN = (247, 245, 240, 255)        # #F7F5F0
    LINEN_DARK = (237, 232, 224, 255)   # #EDE8E0
    SAGE = (61, 107, 94, 255)           # #3D6B5E
    TERRACOTTA = (194, 101, 74, 255)    # #C2654A
    BORDER = (216, 208, 192, 255)       # #D8D0C0
    WHITE = (247, 245, 240, 255)        # #F7F5F0

    # Rounded square background (with subtle gradient simulated)
    margin = int(16 * scale)
    radius = int(80 * scale)
    inner_size = size - 2 * margin

    # Draw rounded rect background
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=radius,
        fill=LINEN
    )

    # Inner border
    inner_margin = int(24 * scale)
    inner_radius = int(72 * scale)
    draw.rounded_rectangle(
        [inner_margin, inner_margin, size - inner_margin, size - inner_margin],
        radius=inner_radius,
        outline=BORDER,
        width=max(1, int(2 * scale))
    )

    # Center for monogram
    cx = size // 2
    cy = size // 2
    circle_r = int(140 * scale)

    # Sage circle base
    draw.ellipse(
        [cx - circle_r, cy - circle_r, cx + circle_r, cy + circle_r],
        fill=SAGE
    )

    # Terracotta accent ring (partial arc at top)
    # Draw as a thick arc
    ring_width = max(1, int(8 * scale))
    # We'll draw a partial arc using pieslice - from -90 to 90 degrees (top half)
    draw.arc(
        [cx - circle_r, cy - circle_r, cx + circle_r, cy + circle_r],
        start=-90, end=90,
        fill=TERRACOTTA,
        width=ring_width
    )

    # S shape (Sinha) - simplified geometric paths
    stroke_w = max(1, int(14 * scale))

    # S shape coordinates relative to center
    # Upper loop of S
    s_points_upper = [
        (cx - int(55*scale), cy - int(45*scale)),
        (cx - int(35*scale), cy - int(45*scale)),
        (cx - int(20*scale), cy - int(35*scale)),
        (cx - int(20*scale), cy - int(10*scale)),
        (cx - int(20*scale), cy + int(15*scale)),
        (cx - int(35*scale), cy + int(25*scale)),
        (cx - int(55*scale), cy + int(25*scale)),
        (cx - int(75*scale), cy + int(25*scale)),
        (cx - int(90*scale), cy + int(15*scale)),
        (cx - int(90*scale), cy - int(10*scale)),
        (cx - int(90*scale), cy - int(35*scale)),
        (cx - int(75*scale), cy - int(45*scale)),
        (cx - int(55*scale), cy - int(45*scale)),
    ]

    # Draw S as a thick line
    for i in range(len(s_points_upper) - 1):
        draw.line([s_points_upper[i], s_points_upper[i+1]], fill=WHITE, width=stroke_w)

    # Inner S path
    s_points_inner = [
        (cx - int(55*scale), cy - int(45*scale)),
        (cx - int(70*scale), cy - int(45*scale)),
        (cx - int(80*scale), cy - int(30*scale)),
        (cx - int(80*scale), cy - int(10*scale)),
        (cx - int(80*scale), cy + int(10*scale)),
        (cx - int(70*scale), cy + int(25*scale)),
        (cx - int(55*scale), cy + int(25*scale)),
        (cx - int(40*scale), cy + int(25*scale)),
        (cx - int(30*scale), cy + int(10*scale)),
        (cx - int(30*scale), cy - int(10*scale)),
        (cx - int(40*scale), cy - int(25*scale)),
        (cx - int(55*scale), cy - int(25*scale)),
        (cx - int(55*scale), cy - int(45*scale)),
    ]

    for i in range(len(s_points_inner) - 1):
        draw.line([s_points_inner[i], s_points_inner[i+1]], fill=WHITE, width=stroke_w)

    # F shape (Family) - terracotta
    f_stroke_w = max(1, int(14 * scale))

    # F vertical stem
    draw.line([
        (cx + int(20*scale), cy - int(45*scale)),
        (cx + int(20*scale), cy + int(45*scale))
    ], fill=TERRACOTTA, width=f_stroke_w)

    # F top horizontal
    draw.line([
        (cx + int(20*scale), cy - int(45*scale)),
        (cx + int(70*scale), cy - int(45*scale))
    ], fill=TERRACOTTA, width=f_stroke_w)

    # F middle horizontal
    draw.line([
        (cx + int(20*scale), cy),
        (cx + int(60*scale), cy)
    ], fill=TERRACOTTA, width=f_stroke_w)

    # F bottom horizontal
    draw.line([
        (cx + int(20*scale), cy + int(45*scale)),
        (cx + int(55*scale), cy + int(45*scale))
    ], fill=TERRACOTTA, width=f_stroke_w)

    # Connecting bridge
    bridge_w = max(1, int(6 * scale))
    draw.line([
        (cx - int(20*scale), cy),
        (cx, cy - int(10*scale)),
        (cx + int(20*scale), cy)
    ], fill=(*WHITE[:3], int(255*0.6)), width=bridge_w)

    # Decorative accent dots
    dot_r1 = max(1, int(8 * scale))
    dot_r2 = max(1, int(6 * scale))

    # Top-left - terracotta
    draw.ellipse([
        int(120*scale) - dot_r1, int(120*scale) - dot_r1,
        int(120*scale) + dot_r1, int(120*scale) + dot_r1
    ], fill=(*TERRACOTTA[:3], int(255*0.3)))

    # Bottom-right - sage
    draw.ellipse([
        int(392*scale) - dot_r1, int(392*scale) - dot_r1,
        int(392*scale) + dot_r1, int(392*scale) + dot_r1
    ], fill=(*SAGE[:3], int(255*0.3)))

    # Top-right - terracotta smaller
    draw.ellipse([
        int(392*scale) - dot_r2, int(120*scale) - dot_r2,
        int(392*scale) + dot_r2, int(120*scale) + dot_r2
    ], fill=(*TERRACOTTA[:3], int(255*0.2)))

    # Bottom-left - sage smaller
    draw.ellipse([
        int(120*scale) - dot_r2, int(392*scale) - dot_r2,
        int(120*scale) + dot_r2, int(392*scale) + dot_r2
    ], fill=(*SAGE[:3], int(255*0.2)))

    return img

# Generate both sizes
for size in [192, 512]:
    img = create_icon(size)
    output_path = os.path.join(os.path.dirname(__file__), f'icon-{size}.png')
    img.save(output_path, 'PNG')
    print(f'Generated {output_path} ({size}x{size})')

print('Done!')