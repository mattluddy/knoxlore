"""Make 480px-wide WebP thumbnails for cards and lists (site/assets/photos/s/). Run by build.py.
Only creates what is missing or older than its original, so normal builds stay fast."""
import pathlib
S = pathlib.Path(__file__).parent/'site'
def make(records):
    out = S/'assets'/'photos'/'s'; out.mkdir(parents=True, exist_ok=True); done = {}
    for r in records:
        src = S/r['path'].lstrip('/'); dst = out/src.name
        if r['width'] <= 600 or not src.exists(): continue
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            from PIL import Image
            with Image.open(src) as im:
                im = im.convert('RGB'); im.resize((480, round(im.height*480/im.width)), Image.LANCZOS).save(dst, 'WEBP', quality=72, method=6)
        done[r['path']] = '/assets/photos/s/'+src.name
    return done
