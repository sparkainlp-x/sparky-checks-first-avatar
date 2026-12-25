# Sparky Avatar — Checks First

A beaver who checks first, keeps the break, and nobody is left behind.

Prototype avatar that responds to questions **only from approved scripts**, with confidence gating:

- **< 0.60 — escalate:** refuse to guess, ask a human.
- **0.60–0.85 — forming:** hedged answer, check with a human.
- **≥ 0.85 — confident:** approved script with source.
- Medical / legal / financial / private / emergency terms always escalate, regardless of score.

## Honest limits
Classical toy prototype only. No consciousness, sentience, felt-empathy, medical, therapeutic, or learning-outcome claim. Empathy here = behaviour rules + approved scripts + confidence gating. Confidence is a disclosed keyword-coverage score, not calibrated probability; calibration on real question corpora is the next falsifiable test. Story packs / community scripts require consent, cultural authority, provenance, and right to refuse/withdraw before any public use. Zero external replication; untested with learners.

## Run
```bash
python3 sparky_avatar.py "symmetry mirror helps hurts"
python3 sparky_avatar.py "zebra nebula"   # escalates
python3 -m unittest -v                    # 6/6
```
Open `index.html` in a browser for the local demo page (same bands, simplified scoring).

## Next falsifiable steps
1. Calibration: real questions, confident-band error must beat forming-band error or bands demote to ordinal tags.
2. Script coverage audit per community/language, with consent receipts.
3. Outside runner replication before any classroom/pilot claim.

Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) — AGPL-3.0-only
