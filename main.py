"""Print one 3 AM trading-bot status line and save it to entry.txt.

The output directory comes from MAKEFUN_OUTPUT_DIR when set (and non-empty),
otherwise /output, so the same script runs in the harness and locally.
"""

import os

ENTRY = "3:02 AM: You said buy every dip. BTC dipped 41 times tonight, so I bought 41 times. Your rent is now a dip."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
