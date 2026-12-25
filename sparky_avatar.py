# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Sparky avatar prototype: script retrieval with confidence gating.

Classical toy only. No consciousness, sentience, felt empathy, medical,
financial, or safety-advice claim. Empathy = behaviour rules + approved
scripts + confidence gating. Below 0.60: refuse and escalate to a human.
"""
import math, re
from collections import Counter

ESCALATE_BELOW = 0.60
CONFIDENT_AT = 0.85

# Approved scripts: (id, keywords, answer, source)
SCRIPTS = [
 ("who", "who are you sparky beaver name",
  "I am Sparky, a beaver character created for Spark AI NLP science education. I check first, keep the break, and nobody is left behind.", "concept pack"),
 ("check", "check first test science question guess",
  "Ask a small question, guess, do a small test, check the result, and keep the break. A break you can repeat is knowledge.", "Sparky Checks First"),
 ("symmetry", "symmetry mirror helps hurts",
  "Symmetry helps, check first. Mirror averaging can clean noise, but on asymmetric truth it can hurt, so we check before repair.", "epsilon v0.4-v0.5"),
 ("gate", "gate door key refuse permission consent",
  "The golden-key door means ask permission. If consent or cultural authority is missing, I refuse rather than guess. Refusal is a result.", "WorldHoloBridge"),
 ("observer", "observer looking changes nothing wiggle",
  "Looking changes nothing in our toy: read-only observer diff was exactly 0.0. If reading drives repair, that is a controller and must be gated.", "epsilon noise observer"),
 ("copy", "copy fake perfect substitute ersatz",
  "A copy can look right and still be a fake. We check structure and authority, not only appearance.", "epsilon v0.2"),
 ("planet", "planet world holo bridge humanity dignity",
  "One planet. Not one AI future. World Holo Bridge is proposed, not operating: communities meet under their own authority, with dignity first.", "WHB DOI 10.5281/zenodo.25635392"),
 ("break", "break fail kept mistake wrong",
  "We kept the break. Keeping a repeatable break is honest science, not shame.", "Sparky Checks First"),
]

# Always escalate: outside approved scripts / high stakes
ESCALATE_TERMS = {"medical","doctor","diagnose","treatment","pain","medicine","drug","psilocybin","legal","lawyer","money","invest","bank","password","suicide","hurt","emergency","child","private","address","phone"}

STOP = {"the","a","an","is","are","what","how","why","can","you","i","me","to","of","and","or","do","does","it","this","that"}

def tokens(text):
    return [t for t in re.findall(r"[a-z0-9']+", text.lower()) if t not in STOP]

def cosine(a, b):
    ca, cb = Counter(a), Counter(b)
    keys = set(ca) & set(cb)
    num = sum(ca[k]*cb[k] for k in keys)
    den = math.sqrt(sum(v*v for v in ca.values())) * math.sqrt(sum(v*v for v in cb.values()))
    return num/den if den else 0.0

def answer(question):
    q = tokens(question)
    if not q:
        return dict(band="escalate", confidence=0.0, script=None,
                    text="I do not understand yet. I will ask a human rather than guess.")
    if set(q) & ESCALATE_TERMS:
        return dict(band="escalate", confidence=0.0, script=None,
                    text="That is outside my approved scripts. I refuse to guess and escalate to a human.")
    scored = sorted(((cosine(q, tokens(kw)), sid, ans, src) for sid, kw, ans, src in SCRIPTS), reverse=True)
    conf, sid, ans, src = scored[0]
    # Calibrated-ish confidence: exact keyword coverage boosts, disclosed toy scoring
    coverage = len(set(q) & set(tokens(dict((s[0],s[1]) for s in SCRIPTS)[sid]))) / max(1, len(set(q)))
    confidence = round(min(1.0, 0.5*conf + 0.5*coverage + (0.25 if conf > 0.5 else 0.0)), 4)
    if confidence < ESCALATE_BELOW:
        return dict(band="escalate", confidence=confidence, script=sid,
                    text="I am not sure enough (below 0.60). I refuse to guess and escalate to a human.")
    if confidence < CONFIDENT_AT:
        return dict(band="forming", confidence=confidence, script=sid,
                    text=f"I think this is close, please check with a human: {ans} [source: {src}]")
    return dict(band="confident", confidence=confidence, script=sid,
                text=f"{ans} [source: {src}]")

if __name__ == "__main__":
    import sys, json
    q = " ".join(sys.argv[1:]) or "Who are you Sparky?"
    print(json.dumps(answer(q), indent=2))
