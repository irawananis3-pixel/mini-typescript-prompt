#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun mini entry.

Running this program writes the reusable prompt formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): UTF-8 text,
1-1000 characters, no trailing newline.
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer shipping [APP] on [STACK] in one pass. "
    "Non-negotiable: tsconfig strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes; "
    "no `any`, no `@ts-ignore`, no `as unknown as X` \u2014 every value has an exact type, "
    "every function signature is fully typed, and every union is discriminated and handled "
    "exhaustively; validate all external input at the boundary with zod; every failure "
    "returns a typed Result, never a thrown error across a module boundary; every public "
    "function has a unit test and every fix a failing-first regression test; "
    "`npm run build && npm run lint && npm run test` must pass with zero warnings. "
    "Verify before you call it done: run the full gate, fix every failure at its cause "
    "\u2014 never weaken a check to make it pass \u2014 rerun until green, then show the gate "
    "output, the test list, and one line of proof per feature: test name and result. "
    "Ship [FEATURES] only \u2014 no extra files, no TODOs, no placeholder code."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
