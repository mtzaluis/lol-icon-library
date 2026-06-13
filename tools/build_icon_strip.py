from pathlib import Path
from PIL import Image
import argparse

ROOT = Path(__file__).resolve().parents[1]

def locate(token: str) -> Path:
    # Accepted form: item4:r02:c07 or a relative PNG path under compact_icons.
    if token.endswith('.png'):
        p = ROOT / token
        if not p.exists():
            p = ROOT / 'compact_icons' / token
        return p
    sprite, row, col = token.split(':')
    return ROOT / 'compact_icons' / sprite / f'{sprite}_{row}_{col}.png'

def main():
    parser = argparse.ArgumentParser(description='Create a compact LoL item build strip.')
    parser.add_argument('icons', nargs='+', help='Tile keys such as item4:r02:c07')
    parser.add_argument('-o','--output', required=True)
    parser.add_argument('--gap', type=int, default=2)
    args=parser.parse_args()
    images=[Image.open(locate(t)).convert('RGBA') for t in args.icons]
    width=sum(i.width for i in images)+args.gap*(len(images)-1)
    strip=Image.new('RGBA',(width,max(i.height for i in images)),(0,0,0,0))
    x=0
    for i in images:
        strip.alpha_composite(i,(x,0)); x += i.width+args.gap
    out=Path(args.output)
    out.parent.mkdir(parents=True,exist_ok=True)
    strip.save(out)
    print(out)

if __name__=='__main__':
    main()
