"""Make a lexicon card image: python3 lex_img.py <id> <source image> [focal_y 0-1]
Crops 4:5 around focal_y, 800x1000, burns the notat.sa mark (inset clear of rounded corners), writes assets/lex/<id>.jpg.
Keep the unmarked source in src/img_src/ so marks are never stacked."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wm import wm, crop, Image
i, src = sys.argv[1], sys.argv[2]; fy = float(sys.argv[3]) if len(sys.argv) > 3 else .5
root = os.environ.get('NOTAT_ROOT', '/home/claude/site2')
wm(crop(Image.open(src), 4/5, fy).resize((800, 1000), Image.LANCZOS), 0.075, 0.11).save(f'{root}/assets/lex/{i}.jpg', quality=85)
print('ok', i)
