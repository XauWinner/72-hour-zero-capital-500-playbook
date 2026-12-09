#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one 999-character step-by-step playbook to /output/entry.txt: a solo developer
with $0 upfront capital and an AI coding assistant earns a first $500 in
72 hours, paid on completion. Every step names the platform, the buyer
and their pain point, the deliverable, the price, and the exact outreach
script. Gate: UTF-8 text of 1 to 1000 characters.
"""

import os
import sys

ENTRY = """$0 TO $500 IN 72 HOURS \u2014 SOLO DEV + AI ASSISTANT
H0-4 DEMO: Prompt Claude: "Build a 1-page site with online booking for a dentist with no booking page." Free on Vercel. Buyer: local dentist losing phone bookings. Deliverable: live demo site. Price: $150.
H4-12 OUTREACH: Google Maps: 60 dentists, plumbers, chiropractors, no booking page. Email each via their sites: "Hi [Name], I rebuilt your homepage with online booking \u2014 demo: [link]. $150, live in 48h, pay only when it's live. Reply YES, I'll finish yours today. \u2014 [Your Name]"
H12-24 CLOSE: Reply to each YES: "$150, live in 48h, pay only when live: [Stripe link]. Add Google Business setup for $50?" Take 4 YES, 1 spare.
H24-60 BUILD: Claude clones the demo per buyer (swap services, hours, photos). Job 1 $150 + job 2 $150 + job 3 $200 (site + Google Business setup) = $500.
H60-72 DELIVER: Message buyers: "Live: [link]. Pay here: [Stripe link]." Paid on completion. Total: $500 in 72h, $0 spent. Spare buyer covers a dropout \u2014 still $500."""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Guard: the sealed gate requires 1-1000 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, outside the %d-%d gate" % (n, MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8
    return n


def main():
    n = validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the validated text.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip mismatch: file differs from validated entry")
    validate(written)
    print("wrote %s (%d characters)" % (path, n))
    return 0


if __name__ == "__main__":
    sys.exit(main())
