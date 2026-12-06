import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.png')
out = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, 'entry.png'))
print('entry.png copied to', out)
