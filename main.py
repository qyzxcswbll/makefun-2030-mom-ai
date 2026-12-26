# Joke choice: AI agents will soon message family for us.
# Mom preferring the polite AI is eerie, everyday, quotable.
# Punchline lands last; one line, safe for work.
import os

LINE = "In 2030, your AI will apologize to your mom so well she'll start calling it instead of you."


def main():
    print(LINE)
    try:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
