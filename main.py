"""Write out the mince-pie excuse where the robot did nothing wrong.

The whole entry is a single sentence; this script just persists it
to entry.txt in whichever output location is available.
"""

import os

ENTRY = "The robot followed my recipe exactly, which is how the mince pies got minced twice and seasoned with my own bad instructions."


def resolve_output_dir():
    # /output is where the evaluation harness expects the entry.
    candidate = "/output"
    if os.path.isdir(candidate):
        return candidate
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    path = os.path.join(resolve_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print("entry saved:", path)


if __name__ == "__main__":
    main()
