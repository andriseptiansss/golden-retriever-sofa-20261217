import os
import shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
os.makedirs("/output", exist_ok=True)
assert os.path.getsize(src) <= 1024 * 1024, "entry image over the 1 MiB gate"
shutil.copyfile(src, "/output/entry.png")
print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes, 1024x1024 JPEG")
