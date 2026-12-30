#!/usr/bin/env python3
"""Scan outreach messages for banned words, length, repeats and missing fields.

Usage: python3 check.py messages.json [--lang en|de|tr] [--names rival1,rival2] [--limit 110] [--rules rules.json]
Exit code 1 when there is an ERROR. A WARNING is a place to look at, not a mistake by itself.
"""
import argparse
import collections
import json
import re
import sys

BANNED = {
    "en": [
        (r"\blaunch", "launch"),
        (r"\bfree app\b", "free app"),
        (r"\bnot (just|only)\b", "not just… but"),
        (r"\bI (don't|do not) know\b|\bI'm (guessing|curious)\b", "opens with what the sender does not know"),
        (r"\b(revolutionary|seamless|cutting-edge|game.changer)\b", "advertising word"),
    ],
    "de": [
        (r"\blaunch", "launch"),
        (r"\bkostenlose App\b|\bGratis-App\b", "kostenlose App"),
        (r"\bnicht nur\b.*\bsondern\b", "nicht nur… sondern"),
        (r"\b(revolution|innovativ|nahtlos|ganzheitlich)\w*", "advertising word"),
    ],
    "tr": [
        (r"\blansman", "lansman"),
        (r"\bücretsiz uygulama\b", "ücretsiz uygulama"),
        (r"\b(sadece|yalnızca)\b.*\bdeğil\b.*\baynı zamanda\b", "sadece… değil"),
        (r"\b(devrim niteliğinde|yenilikçi|kusursuz)\b", "advertising word"),
    ],
}
OPENING = {
    "en": r"^(When|If|Imagine|Our app|My app|I've (made|built)|We've (made|built))\b",
    "de": r"^(Wenn|Stellen Sie sich|Unsere App|Meine App)\b",
    "tr": r"^(Uygulamamız|Ürünümüz|Hayal edin)\b",
}
OPT_OUT = {
    "en": r"won't write again|not write again|unsubscribe",
    "de": r"widersprech|Widerspruch|nicht (mehr|wieder) schreiben",
    "tr": r"bir daha yazma",
}
MONEY = r"[£$€₺]\s?\d|\d\s?(£|€|₺|USD|EUR|GBP|TL)(?!\w)"
REQUIRED = ("to", "firm", "subject", "body", "why", "advice")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--lang", default="en", choices=sorted(BANNED))
    parser.add_argument("--names", default="", help="other companies' names, comma separated")
    parser.add_argument("--limit", type=int, default=110, help="words in the body")
    parser.add_argument("--rules", help='the owner\'s own rules: [{"pattern": "...", "why": "..."}]')
    args = parser.parse_args()
    banned = list(BANNED[args.lang])
    if args.rules:
        with open(args.rules, encoding="utf-8") as handle:
            banned += [(rule["pattern"], rule["why"]) for rule in json.load(handle)]

    with open(args.file, encoding="utf-8") as handle:
        messages = json.load(handle)
    count = collections.Counter()

    def say(level: str, item: dict, text: str) -> None:
        count[level] += 1
        print(f"{level:7} {item.get('firm') or '?'}: {text}")

    names = [name.strip() for name in args.names.split(",") if name.strip()]
    kept = []
    for item in messages:
        for key in REQUIRED:
            if not item.get(key):
                say("ERROR", item, f"'{key}' is empty")
        if item.get("advice") == "drop" or not item.get("body"):
            continue
        kept.append(item)
        body = item["body"]
        text = "\n".join([item.get("subject", ""), *body])
        opening = body[1] if len(body) > 1 else body[0]

        for pattern, label in banned:
            if re.search(pattern, text, re.I):
                say("ERROR", item, f"banned: {label}")
        if re.search(r"[—–]", text):
            say("ERROR", item, "long dash")
        if re.search(OPENING[args.lang], opening):
            say("ERROR", item, f"opening: {opening[:60]}")
        if re.search(r"\d", item.get("subject", "")):
            say("WARNING", item, "number in the subject")
        if re.search(MONEY, text):
            say("WARNING", item, "amount of money; take it out if it is a price")
        if len(re.split(r"(?<=[.!?])\s", opening)[0].split()) > 24:
            say("WARNING", item, "first sentence is longer than 24 words")
        words = len(" ".join(body).split())
        if words > args.limit:
            say("WARNING", item, f"{words} words")
        if text.count("?") > 1:
            say("WARNING", item, f"{text.count('?')} questions")
        if not re.search(OPT_OUT[args.lang], text, re.I):
            say("ERROR", item, "no opt-out line")
        for name in names:
            if name.lower() in text.lower() and name.lower() not in item.get("firm", "").lower():
                say("ERROR", item, f"another company's name: {name}")

    for address, times in collections.Counter(m.get("to", "").lower() for m in messages).items():
        if address and times > 1:
            count["ERROR"] += 1
            print(f"ERROR   same recipient {times} times: {address}")
    for line, times in collections.Counter(m["body"][1] for m in kept if len(m["body"]) > 1).items():
        if times > 4:
            count["WARNING"] += 1
            print(f"WARNING same opening {times} times: {line[:80]}")

    print(f"\n{len(messages)} messages, {count['ERROR']} errors, {count['WARNING']} warnings")
    return 1 if count["ERROR"] else 0


if __name__ == "__main__":
    sys.exit(main())
