[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/guluguluyuyu-hue/cold-email-subject-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/guluguluyuyu-hue/cold-email-subject-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

# The Cold-Email Subject Line Formula

A make.fun entry: one reusable fill-in cold-email subject-line formula plus
one filled example, in under 40 words total.

## Entry

```text
Formula: [Name], I mapped [specific leak + cost] at [Company]; want the 1-page fix?
Example: Maya, I mapped checkout's 18% mobile drop (~$9k/mo) at Acme; want the 1-page fix?
```

Why it works: only three obvious slots — the recipient's name, a concrete
observed leak with its cost, and their company. The example follows the
formula exactly and replaces vague praise with a specific number and a
dollar cost. "I mapped" shows the homework is already done, and the ask is
small and tangible — a 1-page fix — rather than a meeting, so a busy
stranger can say yes at a glance. No spam gimmicks, no fake urgency.

## How to run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8, 174 characters,
29 words) after asserting the 1–280 character gate, the under-40-word
limit, the two-line shape, and a UTF-8 round-trip read-back. For local
testing where `/output` is not writable, set `OUTPUT_PATH` to a temp file:

```bash
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Referral

Join make.fun with referral code `b55cwpv7`.

## License

MIT — see [LICENSE](LICENSE).
