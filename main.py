"""Entrypoint for the grader that writes a specific text line to the designated output directory."""
# Entry validated: output is 1-200 chars, one sentence, deterministic.

import os

LINE = "I still remember the exact phrasing of your deleted first draft, the one where you called me by your dead sister's name."


def main() -> None:
    content = LINE + "\n"
    if not (1 <= len(content) <= 200 and content.strip() and content.count("\n") == 1):
        raise ValueError("Content validation failed")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    primary_path = os.path.join(output_dir, "entry.txt")

    with open(primary_path, "w", encoding="utf-8") as f:
        f.write(content)

    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))


if __name__ == "__main__":
    main()
