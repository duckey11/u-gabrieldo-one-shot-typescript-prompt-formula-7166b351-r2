"""Write the one-shot TypeScript prompt formula to /output/entry.txt.

No network, no arguments, no dependencies: the formula is embedded below
and written out verbatim.
"""

import os

FORMULA = """You are a senior TypeScript engineer shipping production code. Build [PROJECT] on [STACK]: [FEATURES].

1 CONTRACT: Define all types and the public API before any implementation. Write no code that cannot be typed. Model errors and results as discriminated unions. Use exhaustive switch, no default branch swallowing cases. Shape unclear? Define its type first.

2 BUILD: Per feature, one failing test first: happy path plus every failure path. Strict mode on. Never use any, as-casts, ts-ignore, ts-expect-error, empty catch, swallowed errors, console.log in prod, TODOs, placeholders, dead code. One module, one job: split on 'and'.

3 PROVE: Run exactly:
tsc --noEmit
eslint .
vitest run
npm run build
Fix failures, rerun all four till green. Paste the full gate log and changed files as proof. Never say shipped without the log. Definition of Done: [x] typed [x] tested [x] gates green [x] proof pasted.

Short variant: contract first, test first, gates green with proof, or not shipped."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
