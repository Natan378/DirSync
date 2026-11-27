#TODO: add logging
#TODO: config
#TODO: add GUI to edit the config
#TODO: add CLI to edit the config
#TODO: add bisyncronization
#TODO: add venv and dependencies tracker
#TODO: add scheduler
#TODO: add editable configuration of the scheduler
#TODO: add builder for any OS

import shutil
import os

#TODO: add basic copy functionality
#TODO: add retries, recursion, deletion and comparison logic
src = "./test/src"
dst = "./test/dst"

for root, dirs, files in os.walk(src):
    relpath = os.path.relpath(root, src)
    for file in files:
        srcpath = os.path.join(src, relpath, file)
        print("srcpath: " + srcpath)
        dstpath = os.path.join(dst, relpath, file)
        print("dstpath: " + dstpath)
        dstdir = os.path.dirname(dstpath)
        if not os.path.exists(dstdir):
            os.makedirs(dstdir)
        shutil.copy2(srcpath, dstpath)
        print()
