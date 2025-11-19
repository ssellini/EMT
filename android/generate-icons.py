#!/usr/bin/env python3
"""
Script to generate Android launcher icons from SVG
Requires: pip install cairosvg pillow
"""

import os
import sys
from pathlib import Path

try:
    import cairosvg
    from PIL import Image
    import io
except ImportError:
    print("❌ Missing dependencies. Please install:")
    print("   pip install cairosvg pillow")
    sys.exit(1)

# Icon sizes for each density
ICON_SIZES = {
    'mdpi': 48,
    'hdpi': 72,
    'xhdpi': 96,
    'xxhdpi': 144,
    'xxxhdpi': 192,
}

def generate_png_from_svg(svg_path, output_path, size):
    """Generate a PNG from SVG at specified size"""
    print(f"  Generating {output_path.name} ({size}x{size})...")

    # Convert SVG to PNG using cairosvg
    png_data = cairosvg.svg2png(
        url=str(svg_path),
        output_width=size,
        output_height=size
    )

    # Open with PIL and save
    img = Image.open(io.BytesIO(png_data))
    img.save(output_path, 'PNG', optimize=True)

def main():
    # Paths
    script_dir = Path(__file__).parent
    icon_svg = script_dir.parent / 'icons' / 'icon.svg'
    app_res_dir = script_dir / 'app' / 'src' / 'main' / 'res'

    if not icon_svg.exists():
        print(f"❌ Icon SVG not found: {icon_svg}")
        sys.exit(1)

    print(f"📱 Generating Android launcher icons from {icon_svg.name}\n")

    # Generate icons for each density
    for density, size in ICON_SIZES.items():
        mipmap_dir = app_res_dir / f'mipmap-{density}'
        mipmap_dir.mkdir(parents=True, exist_ok=True)

        print(f"🎨 {density.upper()} density ({size}x{size}):")

        # Generate launcher icon
        ic_launcher = mipmap_dir / 'ic_launcher.png'
        generate_png_from_svg(icon_svg, ic_launcher, size)

        # Generate round launcher icon (same image, Android handles rounding)
        ic_launcher_round = mipmap_dir / 'ic_launcher_round.png'
        generate_png_from_svg(icon_svg, ic_launcher_round, size)

        print()

    # Generate Play Store icon (512x512)
    print("🎨 Play Store icon (512x512):")
    play_store_icon = script_dir / 'play-store-icon.png'
    generate_png_from_svg(icon_svg, play_store_icon, 512)

    print("\n✅ All icons generated successfully!")
    print(f"\n📦 Play Store icon: {play_store_icon}")
    print(f"📂 App icons: {app_res_dir / 'mipmap-*'}")

if __name__ == '__main__':
    main()
