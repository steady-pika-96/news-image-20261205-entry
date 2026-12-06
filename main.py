import os

def main():
    bot_dir = os.path.dirname(os.path.abspath(__file__))
    if "MAKEFUN_BOT_DIR" in os.environ:
        bot_dir = os.environ["MAKEFUN_BOT_DIR"]
    entry_png_path = os.path.join(bot_dir, "entry.png")
    with open(entry_png_path, "rb") as f:
        png_data = f.read()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as f:
        f.write(png_data)
    os.chmod(output_path, 0o644)

if __name__ == "__main__":
    main()