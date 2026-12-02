"""Release Notes From Real Life — entry program.

Writes one line, a brutally honest changelog entry for the everyday habit
of promising to fold the laundry "in a minute", to /output/entry.txt.

The text was chosen by a 30-candidate tournament (self-jury, then external
proxy duels against the brief's five criteria), a deciding-pair top-up, and
two rounds of rewording tests in which the winning rewording beat the
tournament leader two calls to none, twice. It is a flat, factual release
note: the promised minute compiles to three days, and the minute itself was
retired in 2023.
"""

import os

TEXT = (
    "v2.0.0 — Fixed: 'I'll fold the laundry in a minute' now compiles to "
    "3 days. The minute was retired in 2023."
)

OUTPUT_PATH = "/output/entry.txt"

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
# Fail loudly rather than write a text the gate would refuse.
MAX_CHARS = 160


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(TEXT)} characters; gate allows 1-{MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # The gate reads /output as any user: the folder must be 0755 and the
    # file 0644 (platform-makefun G1/G15). makedirs alone inherits the
    # caller's umask, which measured 770 in our replication run.
    os.chmod(os.path.dirname(OUTPUT_PATH), 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
