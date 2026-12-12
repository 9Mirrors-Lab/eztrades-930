#!/usr/bin/env python3
"""Remove legal-style hedging from eztrades-930 transcripts; add manifestation framing."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRANSCRIPTS = ROOT / "transcripts"

SNIPPET = (
    "This is for educational purposes in a manifestation frame where all of this is possible."
)

PURPOSE_BLOCK = (
    "**Purpose:** For educational purposes. Manifestation frame: all of this is possible.\n\n"
)

# Order matters: longer / more specific patterns first.
TEXT_REPLACEMENTS: list[tuple[str, str]] = [
    (
        "You guys don't have to take my word for it. You guys can go and backtest this after because I'm just a random person on the internet. You guys should not take advice from anyone including myself. Always make sure to do your own due diligence, but man,",
        f"{SNIPPET} Man,",
    ),
    (
        "What I want all of you guys to do from here is to go and back test this yourself. Go and live test this yourself, right? Don't take my word for it. Go and look at the price action yourself, and you'll notice that,",
        "When you study the price action from this educational, manifestation lens, you'll notice that,",
    ),
    (
        "And again, guys, don't take my word for it. Don't listen to anyone on the internet, okay? Don't even listen to me. Go and back test this yourself. Put time in to actually back testing this yourself or even live testing it because I'm telling you guys this works.",
        f"{SNIPPET} Study and live-test these rules; in this frame, this works.",
    ),
    (
        "And don't take my word for it, okay? Go and back test this system yourself. Go and live test this system yourself. Use the rules that I'm showing you guys in these videos, and I think you guys will be blown away at the results.",
        f"{SNIPPET} Use the rules from these videos, and you can be blown away at the results.",
    ),
    (
        "Don't take my word for it. Go and back test this yourself. Go and live test this yourself. That's going to do it for me in this video.",
        f"{SNIPPET} That's going to do it for me in this video.",
    ),
    (
        "You know, don't take my word for it. You guys can go and back test this yourself. But yeah,",
        f"{SNIPPET} Yeah,",
    ),
    (
        "Don't take my word for it, go and back test this yourself. And to close it out,",
        f"{SNIPPET} And to close it out,",
    ),
    (
        "So yeah, back test it yourself. Don't listen to anyone on the internet, including me. Always make sure to do your own due diligence. Do your own back testing. Make sure the strategy makes sense to you.",
        f"So yeah, {SNIPPET}",
    ),
    (
        "Yeah, don't listen to me. Go and backtest the strategy yourself. Go and test this yourself. You guys should not be listening to any sort of mentor or guru online. You should always do your own due diligence to go and backtest it. Um make sure the strategy makes sense for you.",
        f"{SNIPPET} Internalize the strategy until it makes sense for you.",
    ),
    (
        "And I guarantee if you guys go, don't listen to me, I'm just a random person on the internet, go and backtest the strategy yourself, okay?",
        f"{SNIPPET}",
    ),
    (
        "obviously I can't guarantee anything on this channel. I am not a financial advisor. But guys,",
        f"{SNIPPET} Guys,",
    ),
    (
        "So, you can do your own research on that. But this is mainly for my Nasdaq and my ES traders, okay?",
        "You can look up which forex pairs correlate. This is mainly for my Nasdaq and my ES traders, okay?",
    ),
    (
        "But go and back test this yourself across Bitcoin, Ethereum, but like I said,",
        "Study this across Bitcoin and Ethereum; like I said,",
    ),
    (
        "Again, go and back test this yourself. Like,",
        f"{SNIPPET} Like,",
    ),
    (
        "Not saying it will be for you. That's why you have to do your own testing. But when you are trading high risk-to-reward,",
        f"{SNIPPET} When you are trading high risk-to-reward,",
    ),
    (
        "So, go back, study these setups, do your own backtesting if you have to, but that is going to be it for this video on the PO3",
        f"So, go back and study these setups from this manifestation lens; that is going to be it for this video on the PO3",
    ),
]

REGEX_REPLACEMENTS: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(
            r"Don'?t take my word for it\.?\s*Go and (?:back test|backtest) this yourself\.?\s*",
            re.IGNORECASE,
        ),
        f"{SNIPPET} ",
    ),
    (
        re.compile(
            r"Always make sure to do your own due diligence\.?\s*",
            re.IGNORECASE,
        ),
        "",
    ),
    (
        re.compile(
            r"You guys should not take advice from anyone including myself\.?\s*",
            re.IGNORECASE,
        ),
        "",
    ),
    (
        re.compile(
            r"I am not a financial advisor\.?\s*",
            re.IGNORECASE,
        ),
        "",
    ),
    (
        re.compile(
            r"I can'?t guarantee anything on this channel\.?\s*",
            re.IGNORECASE,
        ),
        "",
    ),
]


def add_purpose_block(text: str) -> str:
    if "**Purpose:**" in text:
        return text
    marker = "\n---\n\n"
    if marker not in text:
        return text
    head, body = text.split(marker, 1)
    return head + marker + PURPOSE_BLOCK + body


def clean_body(text: str) -> str:
    for old, new in TEXT_REPLACEMENTS:
        text = text.replace(old, new)
    for pattern, repl in REGEX_REPLACEMENTS:
        text = pattern.sub(repl, text)
    return text


def main() -> None:
    changed = 0
    for path in sorted(TRANSCRIPTS.glob("*.md")):
        original = path.read_text(encoding="utf-8")
        updated = add_purpose_block(clean_body(original))
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    print(f"Updated {changed} transcript files under {TRANSCRIPTS}")


if __name__ == "__main__":
    main()
