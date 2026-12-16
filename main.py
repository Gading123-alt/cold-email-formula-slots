import os

ENTRY = """SUBJECT (pick 1): 1) [Name], [Company]'s [specific result]? 2) [number]% less [problem] at [Company] 3) Saw [verified observation]
Hi [Name] — noticed [verified observation] at [Company]. Teams like yours lose [measurable cost] to [specific problem]; [product] fixes that step without replacing [current tool].
[Similar company] cut [problem] by [number]% in [timeframe]. I'll show their exact setup in [15] minutes — no deck, just workflow and numbers.
Reply "send" for the one-page [Company] breakdown; if useful, we pick a time.
— [Your name], [role]
FOLLOW-UP (day 3): Hi [Name], floating this up. Not a priority? Reply "close" and I'll stop. If it is, want the [number]% breakdown for [Company]?
RULES: fill every [slot] from a real source; one observation, one number, one small ask. No hype, no caps, no unproven claim. No observation? Use a trigger: new hire, funding, pricing change. No proof yet? Offer instead: "Want me to map where [problem] leaks [cost]?"
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
