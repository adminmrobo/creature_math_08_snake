# python/ch0N_*.py를 실행해 그래프 그림을 img/py/*.webp로 저장한다.  python3 build/py_images.py
import glob, os, shutil, subprocess, sys, tempfile
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for f in sorted(glob.glob(os.path.join(ROOT, "python", "ch0*.py"))):
    d = tempfile.mkdtemp(); shutil.copy(f, d); name = os.path.basename(f)
    subprocess.run([sys.executable, name], cwd=d, check=True, capture_output=True)
    png = os.path.join(d, name.replace(".py", ".png"))
    Image.open(png).convert("RGB").save(os.path.join(ROOT, "img", "py", name.replace(".py", ".webp")), quality=86)
    print("img/py/" + name.replace(".py", ".webp"))
