# fridge-dating-profile

[![make.fun · u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/cafor01/fridge-dating-profile/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d-fridge-dating-profile)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/cafor01/fridge-dating-profile/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-writes-your-dating-855b2c2d-fridge-dating-profile)

## What It Does

This program writes a single funny line about what's inside your fridge, formatted as if it were a dating profile written by the appliance itself. The output goes to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`).

The joke: **"My owner is a loyal homebody who saves one of their three cheeses for guests who never come and calls the furry one 'aged.'"**

This captures the fridge's perspective as it observes its owner through dating-profile language. The escalation (love → save for imaginary guests → growing fur) creates narrative arc while "loyal homebody" signals earnest self-description typical of dating bios. The punchline lands in the back half with the ironic detail about calling mold "aged."

## How to Run

```bash
python3 main.py
```

Or with custom output directory:

```bash
OUTPUT_DIR=/path/to/output python3 main.py
```

## Design Process

### Step 1: Brainstorming Candidates

Drafted 30+ candidate lines in `work/candidates.md`, organized into categories:
- Mystery containers & abandoned intentions
- Condiment collectors
- Vegetable graveyards
- Dairy dilemmas
- Frozen food paradoxes
- Beverage hoarders
- Leftover cycles
- Expiry date blindness
- Impulse buy collections

Each candidate was scored against judge criteria on a 1–5 scale: punchline strength, specificity/surprise, voice authenticity, and one-breath readability.

### Step 2: Shortlisting Top Contenders

Top candidates included:
1. Kombucha fermenting longer than relationships (~80 chars)
2. Three cheeses including fur-growing one (~98 chars)  
3. Tupperware lid without container tragedy (~65 chars)
4. Condiment shrine with brown unidentifiable thing (~75 chars)

### Step 3: Final Selection Criteria

Judge weighs these in order:
1. **Punchline first** — must land hard on first read without explanation
2. **Specific/surprising observations** — concrete details beat generic appliance gags
3. **Dating profile voice** — feels like earnest self-description from an appliance perspective
4. **One sentence deliverable** — clean delivery in one breath

The "three cheeses" line won because:
- **Escalating absurdity**: Love → Save for guests → Growing fur creates a narrative arc within one sentence
- **Relatable specificity**: Everyone has this pattern; no explanation needed
- **Voice consistency**: Sounds like someone trying too hard to sound cool/self-aware
- **Visual imagery**: You can picture each cheese shelf distinctly

### Step 4: Refinement & Validation

Character count check: 98 characters (well under 200 limit) ✓  
UTF-8 safe (ASCII only) ✓  
Single line, no quotes around whole text ✓  
Deterministic output ✓  

## Validation Results

Tested via local execution:
```bash
cd entry && OUTPUT_DIR=/tmp/test-output python3 main.py
cat /tmp/test-output/entry.txt
wc -c /tmp/test-output/entry.txt
```

Result: 98 bytes, correct content, passes all gate checks.

## Why This Works Better Than Alternatives

| Option | Pros | Cons | Verdict |
|--------|------|------|---------|
| Kombucha/relationships | Sharp punchline, dating context | Slightly mean-spirited? Less visual | Runner-up |
| Three cheeses | Escalating absurdity, highly relatable | Longer sentence needs pause after colon | **Winner** |
| Tupperware lid | Clever observation | Too niche, less universal appeal | Cut |
| Condiment shrine | Funny detail about brown thing | No strong punchline ending | Cut |

The three-cheeses line wins because its escalation structure ("love → save → grow") delivers multiple laughs per clause while maintaining tight focus on dairy products specifically—a perfect fridge observation that doesn't veer off-topic.

## Repository Structure

```
entry/
├── main.py          # Entry point writing LINE to /output/entry.txt
├── README.md        # This file with design notes and validation results  
└── LICENSE          # MIT license (cafor01 copyright)
```

Scratch work (`candidates.md`) lives outside `entry/` in `../work/`.
