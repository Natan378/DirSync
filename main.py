#TODO: add logging
#TODO: add GUI to edit the config
#TODO: add CLI to edit the config
#TODO: add bisyncronization
#TODO: add venv and dependencies tracker
#TODO: add scheduler
#TODO: add editable configuration of the scheduler
#TODO: add builder for any OS

import configparser
import shutil
import os

def load_config(config_file):
    config = configparser.ConfigParser()
    config.read(config_file)
    print(config.sections())
    return config

def compare_files(src, dst):
""" Compare last modified time and size of two files """
    if os.path.exists(dst):
        if os.path.getmtime(src) == os.path.getmtime(dst) and os.path.getsize(src) == os.path.getsize(dst):
            return False
        else:
            return True
    else:
        return True
 
def sync_dirs(src, dst):
#TODO: validate input absolute path
    for root, dirs, files in os.walk(src):
        relpath = os.path.relpath(root, src)
        for file in files:
            srcpath = os.path.normpath(os.path.join(src, relpath, file))
            print("srcpath: " + srcpath)
            dstpath = os.path.normpath(os.path.join(dst, relpath, file))
            print("dstpath: " + dstpath)
            dstdir = os.path.dirname(dstpath)
            if not os.path.exists(dstdir):
                os.makedirs(dstdir)
            if compare_files(srcpath, dstpath):
                shutil.copy2(srcpath, dstpath)
                print("File copied")
            print()

def main():
    config = load_config("config.ini")
    for section in config.sections():
        print(section)
        sync_dirs(config[section]["src"], config[section]["dst"])

main()
