import os
import shutil

def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copy("/home/hatch/workspace/makefun/iso/news1205/repo/entry.png", "/output/entry.png")

if __name__ == "__main__":
    main()