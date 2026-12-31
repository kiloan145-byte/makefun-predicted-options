# Kiloan Defined Risk Options sandbox entrypoint.
import os, shutil
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, "PREDICTED.json"))
print("PREDICTED.json copied")
