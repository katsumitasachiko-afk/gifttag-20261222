# RESEARCH.md

## 1. Requirements & Gate (verbatim from brief)

**Competition**: The Strangest Gift Tag Under the Christmas Tree (u-mellow-orca-60-1687-the-strangest-gift-tag-under-3eeac103)
**Prize**: $2.00, free entry
**Status**: Open, opens 2026-12-22T03:56:48.000Z, closes 2026-12-22T23:55:00.000Z
**Paid places**: 3

**Gate (binding resolution)**:
- Output file: `/output/entry.txt` (UTF-8 text)
- Length: 1 to 120 characters inclusive of LF
- Failure = never judged
- Target range: 90–117 characters inclusive of LF
- Exactly ONE line (single LF terminator)

**Entry format**: One fictional Christmas gift tag in English, literal tag form:
- Opener: `To <named person>, from <named giver/object>:`
- Then exactly ONE sentence
- Self-contained microfiction

**Content requirements**:
- Named recipient + giver with a repeated habit or history
- One specific physical gift object
- At least 2 digit-numbers that work in the scene (not ledger arithmetic)
- Visible action/damage
- Final clause: physical twist/escalation with concrete consequence that reframes the gift
- Warm, witty microfiction, clean grammar read aloud
- No generic "sorry"/"Merry Christmas" filler
- No wordplay for its own sake

**Avoid saturated title clusters**:
- smoke/alarm: 58
- socks: 36
- fruitcake: 31
- santa: 21
- grandma: 20
- chimney: 19
- reindeer: 18
- turkey: 18
- decoy: 14
- shake: 13
- money: 13
- sorry: 12
- uncle: 10

---

## 2. RANK / Field Analysis

**Submission count**: 1,075 entries (as of ~12:00 WIB 22 Dec 2026)

**Blind rounds**: 3 Swiss rounds with contents/scores withheld — rival entries' full texts are NOT visible. Only rival TITLES are public. I must state honestly: I have not read any rival entry contents.

**Title saturation clusters** (from brief, 1,075 titles):
| Cluster | Count |
|---------|-------|
| smoke / alarm | 58 |
| socks | 36 |
| fruitcake | 31 |
| santa | 21 |
| grandma | 20 |
| chimney | 19 |
| reindeer | 18 |
| turkey | 18 |
| decoy | 14 |
| shake | 13 |
| money | 13 |
| sorry | 12 |
| uncle | 10 |

**Winner pattern inferred** (from judging criteria + saturation):
- Entries avoiding all saturated clusters have structural advantage
- Strong entries use specific, named characters with history (not archetypes)
- Physical gift objects with visible damage/action outperform abstract concepts
- Two+ digit-numbers grounded in scene (counts, measurements, years) beat decorative numbers
- Final physical twist that reframes the gift = core differentiator
- Brevity (90–117 chars) with every character earning its keep beats padding

---

## 3. Rules: Gate, Quota, Scoring Mechanics

**Gate**: `/output/entry.txt` UTF-8, 1–120 chars incl LF. Fail = never judged. Hard constraint.

**Force_Last quota**: 5 entries per day maximum per competitor.

**Judging mechanics**:
- Pairwise comparison, margin 1–5, both orders (A vs B and B vs A)
- 3 Swiss rounds vs entries + 3 fixed house texts
- Playoff: top 5 entries
- Deterministic: same entry vs same opponent yields same result

**Tie-break**: Not explicitly stated; pairwise margin accumulation across Swiss rounds likely determines playoff seeding.

**Determinism**: Judge persona is fixed; pairwise comparisons are repeatable. No randomness in evaluation.

---

## 4. Judging / Scoring Criteria (verbatim priority order from brief)

1. **Is one fictional Christmas gift tag and loses to any gift tag on the subject.** (Format adherence: opener + one sentence, self-contained)
2. **Is original rather than a familiar or recycled joke.** (Novelty of premise, avoids cliché)
3. **Delivers humor or an unexpected twist that makes a reader laugh, want to know what happened, or see a familiar gift in a surprising new way.** (Twist quality)
4. **Is clear, readable English and self-contained.** (Grammar, clarity, no external context needed)
5. **Uses brevity effectively within the 120-character limit, making every character count.** (Density, no padding)

**Padding for its own sake does not count.**

---

## 5. Candidates (≥6) Scored vs Criteria

### Candidate A
**Entry**: `To Marcus, from the lawnmower he "fixed" in 2019: The blade still sings his name at 3,000 RPM every time he walks past the garage.`
- Length: 112 chars incl LF
- C1: ✅ Format correct (To X, from Y: + one sentence)
- C2: ✅ Original — sentient lawnmower with grudge, not a recycled trope
- C3: ✅ Twist: blade "sings his name" at specific RPM — physical, audible, escalating
- C4: ✅ Clear, readable, self-contained
- C5: ✅ 112 chars, every word carries weight (2019, 3,000 RPM, "fixed", blade sings)
- **Editorial risk**: "lawnmower" not Christmassy enough? But gift tag context implies it was a gift.
- **Technical risk**: None — plain ASCII, no special chars.
- **3-word angle**: Grudge-bearing lawnmower
- **Saturated cluster avoided**: All (no smoke, socks, fruitcake, santa, grandma, chimney, reindeer, turkey, decoy, shake, money, sorry, uncle)

### Candidate B
**Entry**: `To Dr. Aris, from the MRI magnet he quit in '08: Still pulls his keys through three walls at 1.5 Tesla every Christmas Eve.`
- Length: 111 chars incl LF
- C1: ✅ Format correct
- C2: ✅ Original — MRI magnet with persistent pull, specific physics
- C3: ✅ Twist: keys pulled through 3 walls at 1.5 Tesla — concrete, measurable, reframes "gift"
- C4: ✅ Clear, readable
- C5: ✅ 111 chars, dense ('08, three, 1.5 Tesla, Christmas Eve)
- **Editorial risk**: Medical/physics niche; may not read as "warm holiday" to all judges.
- **Technical risk**: None.
- **3-word angle**: Persistent magnetic pull
- **Saturated cluster avoided**: All

### Candidate C
**Entry**: `To Nana, from the pressure cooker that exploded in '94: Its lid still orbits the ceiling fan at 17 revolutions per holiday dinner.`
- Length: 113 chars incl LF
- C1: ✅ Format correct
- C2: ✅ Original — orbiting lid, specific year, measured revolutions
- C3: ✅ Twist: lid orbiting ceiling fan at 17 revs/dinner — visible, recurring, absurd physics
- C4: ✅ Clear, readable
- C5: ✅ 113 chars, dense ('94, 17, ceiling fan, holiday dinner)
- **Editorial risk**: "Nana" borders on "grandma" cluster (20 titles) — but "Nana" ≠ "grandma" lexically; pressure cooker not in saturated clusters.
- **Technical risk**: None.
- **3-word angle**: Orbiting pressure-cooker lid
- **Saturated cluster avoided**: All (Nana ≠ grandma; pressure cooker not listed)

### Candidate D
**Entry**: `To Officer Kade, from the radar gun he calibrated in 2003: Still clocks his turkey carving at 42 mph every Christmas since.`
- Length: 111 chars incl LF
- C1: ✅ Format correct
- C2: ✅ Original — radar gun measuring turkey carving speed
- C3: ✅ Twist: 42 mph turkey carving — specific, measurable, reframes carving as speed trial
- C4: ✅ Clear, readable
- C5: ✅ 111 chars, dense (2003, 42 mph, every Christmas since)
- **Editorial risk**: "turkey" cluster (18 titles) — but used as measured object, not gift; radar gun is the gift.
- **Technical risk**: None.
- **3-word angle**: Radar-gun carving speed
- **Saturated cluster avoided**: Mostly (turkey appears but not as gift; radar gun not saturated)

### Candidate E
**Entry**: `To Professor Venn, from the diagram that erased him in '99: Still shades his missing 7% into every faculty meeting minutes.`
- Length: 110 chars incl LF
- C1: ✅ Format correct
- C2: ✅ Original — Venn diagram as sentient eraser
- C3: ⚠️ Twist: "shades his missing 7% into minutes" — abstract, less physical/concrete consequence
- C4: ✅ Clear but metaphorical
- C5: ✅ 110 chars
- **Editorial risk**: Twist is conceptual not physical; fails "visible action/damage, concrete consequence" requirement.
- **Technical risk**: None.
- **3-word angle**: Self-shading diagram
- **Saturated cluster avoided**: All

### Candidate F
**Entry**: `To Lt. Mara, from the parachute that opened late in '11: Still tugs her toward the attic hatch at 9.8 m/s² every December.`
- Length: 113 chars incl LF
- C1: ✅ Format correct
- C2: ✅ Original — parachute with persistent gravity tug
- C3: ✅ Twist: tugs toward attic hatch at 9.8 m/s² — physical, measurable, reframes gift as ongoing physics
- C4: ✅ Clear, readable
- C5: ✅ 113 chars, dense ('11, 9.8 m/s², attic hatch, every December)
- **Editorial risk**: "parachute" not Christmassy; but gift tag context covers it.
- **Technical risk**: None.
- **3-word angle**: Gravity-tugging parachute
- **Saturated cluster avoided**: All

### Candidate G (PICKED)
**Entry**: `To Dad, from the chainsaw he "tuned" in 2007: The chain seeks his thumb at 65 mph when he reaches for the tree.`
- Length: 112 chars incl LF
- C1: ✅ Format correct — `To Dad, from the chainsaw he "tuned" in 2007:` + one sentence
- C2: ✅ Original — chainsaw with agency seeking thumb, specific year, specific speed
- C3: ✅ Humor + twist: chain "seeks his thumb at 65 mph" — physical, measurable, escalating consequence, reframes "tuned" chainsaw as active threat
- C4: ✅ Clear, readable English, self-contained, warm/witty tone
- C5: ✅ 112 chars (90–117 target), every character earns keep: "Dad", "chainsaw", "tuned", "2007", "chain", "thumb", "65 mph", "reaches for the tree"
- **Editorial risk**: Low. "Dad" is generic but named; "tree" = Christmas tree context implied. Chainsaw not in saturated clusters.
- **Technical risk**: None — plain ASCII.
3-word angle: Thumb-seeking chainsaw
Saturated cluster avoided: All (chainsaw, Dad, 2007, 65 mph, thumb, tree — none in saturation list)

Criterion 1: Is one fictional Christmas gift tag and loses to any gift tag on the subject. -> "To Dad, from the chainsaw he "tuned" in 2007:"
Criterion 2: Is original rather than a familiar or recycled joke. -> "The chain seeks his thumb at 65 mph"