"""The One-Sentence Office Joke-Off: one-line entry for make.fun.

The program writes exactly one line - One sentence for the office Joke-Off: the printer that has been 'low on toner' for six months is the team's most consistent performer. Fresh material, not a repeat of yesterday's quick-sync joke. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 113 UTF-8 characters, inside the 1-199 gate.
"""
import os

LINE = "Our printer has been 'low on toner' for six months, and honestly it is the most consistent performer on the team."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
