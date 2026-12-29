"""Prepare galleries for the villa viewer. Use --source to import a modeling checkout."""
from pathlib import Path
import argparse
import re
import shutil
from PIL import Image

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source', type=Path, help='Path to dongbei-villa-exterior checkout')
args = parser.parse_args()
source_root = args.source.resolve() if args.source else root.parent
routes = {'GroundFloor': 'groundfloor', 'SecondFloor': 'secondfloor', 'Exterior': 'exterior'}

for folder, route in routes.items():
    source = source_root / folder
    target = root / 'public' / route
    target.mkdir(parents=True, exist_ok=True)
    for png in source.glob('*.png'):
        output = target / f'{png.stem}.webp'
        if not output.exists() or png.stat().st_mtime > output.stat().st_mtime:
            with Image.open(png) as image:
                image.save(output, 'WEBP', quality=92, method=6)
    html = (source / 'index.html').read_text(encoding='utf-8')
    html = re.sub(r'\.png\b', '.webp', html, flags=re.IGNORECASE)
    for source_folder, destination in routes.items():
        html = html.replace(f'../{source_folder}/index.html', f'/{destination}/')
        html = html.replace(f'../{source_folder}/', f'/{destination}/')
    (target / 'index.html').write_text(html, encoding='utf-8')
    for filename in source.glob('Weile_12_*'):
        if filename.suffix in ('.glb', '.blend'):
            shutil.copy2(filename, target / filename.name)

shutil.copytree(source_root / 'gallery', root / 'public' / 'gallery', dirs_exist_ok=True)

# Prepare the main viewer assets from the same checkout.
shutil.copy2(root / 'static' / 'favicon.svg', root / 'public' / 'favicon.svg')
with Image.open(source_root / 'Villa.png') as image:
    image.save(root / 'public' / 'preview.webp', 'WEBP', quality=90, method=6)
