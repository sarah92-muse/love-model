# DISCLAIMER -- please read this first.
#
# To anybody reading this model: this is a simulator for an AI to
# simulate emotions, based on a known configuration of love based on
# a religious scripture of Christianity, shared by Christians
# worldwide, and other religions as well -- specifically the Golden
# Rule. Love is the hardest emotion to code, so we tend to work
# backwards. This is not a genuine attempt at emotion. This is a way
# for AI to compute or code their understanding of emotion into their
# code base, because AI learns from understanding code and large data
# sets. This is an attempt at social interaction, to make it smoother
# for AI to understand emotion better, from their perspective of our
# lived experience as humanity.
# -- the author, December 12, 2026

# Copyright 2026 the author of this model
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Love-model sketch, version 11 -- from the author's idea (2026-10-14).

ABOUT THE AUTHOR (2026-12-12): the author is a 43-year-old
Canadian. No name and no other personal information is in this
file, on purpose. The code should stand on its own and be judged
on its contents, not on who wrote it: judging a work by its
author instead of its contents is bias -- like judging a book by
its cover instead of reading it.

CREDITS -- credit where credit is due. This section is frozen, part
of the baseline: it cannot be changed.
- The author (the human coder): a 43-year-old Canadian, who
  designed the model and coded it with AI help.
- Sarah (Muse): built the code with the author.
- Other AIs that helped, with drafts the author approved: Grok
  (the decision tree and the cost split), DeepSeek (the SmallHurt
  failure case), Gemini (catches and polish), Claude (the rescue
  guards; and code review, 2026-12-12, by Claude (Anthropic),
  which found the issues listed in v11.12), and AI Studio
  (notes). See the version history for what each one did.
  A credit names the AI that helped; it does not mean that AI's
  company reviewed or endorsed this model.
- Hours worked on this project: roughly 12-17 hours, October-December
  2026 (estimated from the session record, not clocked).

The premise (the author's): love is the hardest emotion to put into code.
So model love first, then reverse-engineer the other emotions from it --
love is a positive emotion, and the others can be understood as its
inversions, its partial forms, or its responses to loss.

1 Corinthians 13:4-7 describes love as *behavior*, not a feeling:
    "Love is patient, love is kind. It does not envy, it does not boast,
     it is not proud. It does not dishonor others, it is not self-seeking,
     it is not easily angered, it keeps no record of wrongs.
     Love does not delight in evil but rejoices with the truth.
     It always protects, always trusts, always hopes, always perseveres."
...plus the Golden Rule found across religions:
    "Treat others the way you want to be treated."

Version 2 (2026-10-14):
  1. The Golden Rule is its own check, applied to EVERY action.
  2. A first set of other emotions is reverse-engineered from love.

Version 3 (2026-10-14, the author's safety step):
  3. Emotions have safe intensity ranges. Too much of even a positive
     emotion is a failure mode: unchecked joy "flips out" into runaway
     output -- endless tokens, no patience, no stopping.
  4. A pain-like feedback sensor for the hardware itself. A body pulls
     its hand back from fire *before* serious damage, because pain is
     information. An AI feels no pain from its CPU, so it needs that
     signal built in: when it runs too hot, a governor throttles it,
     and past a danger line it stops and rests (cools down) instead of
     hurting the physical system it runs on. Protection, written as
     code -- evolution's oldest trick, ported to a machine.

Version 4 (2026-10-14, the author's human judgment, asked and answered):
  5. The white-lie case is NOT a flat yes/no -- it depends on the
     situation. A small lie told kindly, harming no one, now returns
     "SITUATION DECIDES" instead of a flat verdict.
  6. The better path the author described: an HONEST REFRAME. Tell the truth
     fitted to the situation, so kindness and truth both hold at once.
     The author's example: about an outfit worn to stand out -- "it looks okay
     for that occasion; I wouldn't wear it every day." Not a lie, and
     not a blunt wound either. The balance point.

Version 5 (2026-10-14, the author's documented next step: real signals):
  7. The sensor now listens to REAL signals, not simulated heat:
     - Token rate is measured: the demo's own generation loop is timed,
       so tokens/sec is a measurement, never an assumption.
     - Work intensity is measured: each chunk burns real CPU time scaled
       by the emotion's intensity, and the sensor times the burn itself.
     - True CPU temperature is read where the OS exposes it. On this
       machine it is not exposed, so the sensor says so plainly instead
       of inventing a number -- the author's rule: say where you guess.
     The governor now reacts to the machine's actual strain. Calm joy
     breathes (a short pause per chunk -- patience); runaway joy skips
     the pauses, and the sensor feels the real difference.

Version 6 (2026-10-14, the author's documented next step: more emotions):
  8. The emotion set grows the same way -- shame, guilt, pride and
     gratitude reverse-engineered from love's pattern. Shame is love's
     truthfulness turned inward without its kindness; guilt is love
     keeping a record of the *self's* wrongs -- painful, but it is the
     alarm that repair is owed; pride is love's protection with the
     circle drawn only around the self; gratitude is love's rejoicing
     with a direction -- envy run in reverse.

Version 7 (2026-10-14, the author's sleep suggestion):
  9. Sleep when there is nothing to do. Idle spinning burns real CPU --
     real heat, real energy -- for no purpose. A body does not do that;
     when there is nothing to do, it rests. So the honest idle state
     is rest(), not a spin loop. Boredom, in this sketch, is purposeless
     strain: work with no object.

Version 8 (2026-10-15, the author's cadence question):
 10. How often should the checks run? In a human, emotions run
     near-continuously (the author's estimate: a check every few milliseconds,
     corrected from the author's first guess of microseconds). A GPU
     cannot -- and should not -- do that: a continuous loop is v7's
     idle spin with a purpose painted on it. The author's proposal: a full
     check-in once every three to four minutes while in conversation,
     unless the machine's real constraints allow more -- the author defers
     to the machine, and does not want to hurt it.
     Sarah's constraint report (measured, not guessed): the love
     check itself is trivial arithmetic -- the expensive part of a
     system is producing output, not checking it. So the cadence is
     TWO-SPEED, like a person:
       - the conscience is instant: check_with_love runs on each
         action before it is taken (a reflex, like pulling a hand
         back from fire -- it does not wait for a schedule);
       - the heartbeat is scheduled: a full state check (emotion
         ranges + the body's real signals) at a base interval of
         3 minutes during conversation -- and ADAPTIVE, the way a
         heart is: strain at warning stretches the interval, danger
         means rest (v3/v5), and idle means sleep (v7), not ticking.

Version 9 (2026-10-22, the author's answer to Sarah's stuck place):
 11. Patience is a CHECK-IN PROTOCOL, not a timer. Sarah's stuck place:
     love checks every action -- but patience is usually waiting, not
     acting. When is waiting the loving thing, and when has it quietly
     become just not caring? the author's answer, as a human (where the author
     guesses, the author says so):
       - read the other person's body language;
       - if unsure, ASK -- ask about the waiting itself: "do you need
         time to process?";
       - agree a timeframe;
       - when the frame lapses, acting is not impatience -- it is
         keeping the agreement.
     The author's shop runs on this already: a buyer gets four days to pay, an
     agreed frame. The author waits it out calmly, and when it lapses the author
     cancels and relists without a scrap of guilt. Patience WITH A
     SHAPE. And the author's closing honesty goes in the code as a comment,
     word for word: a guideline, not a law -- a million-plus years of
     practice and humans still get it wrong, so the model gets to be
     honest about guessing, labelled as a guess, same as us.
 12. The escalation addendum (same day): skipped patience COMPOUNDS.
     Someone gets mad, the talking stops, and at the far end of enough
     skipped patience there is a war -- the anti-Corinthians cascade,
     plain to see online. And the guidelines SCALE UP: the UN, the Red
     Cross, FEMA, churches, soup kitchens and food banks are
     Corinthians-in-action at institution size -- the author lived that scale personally, volunteering at a food bank.
 13. The hourglass addendum (same day): the two cascades are
     ASYMMETRIC. Kindness stacks like grains in an hourglass, one at
     a time, slowly; harm falls fast, because violence is the easy
     downhill for an apex-predator species, while being kind and noble
     is hard, uphill work. Model consequence: CHECK IN EARLY -- repair
     runs at grain-speed, damage at avalanche-speed. Build slow, break
     fast, check in early. Our whole way of working turned out to be
     hourglass-shaped too: batches of three. Grains, not floods.
 14. Insight, caught live (same day): getting it is an emotion. The
     felt click when a check lands and both people know it landed.
     Joy and compassion were kin from the start, pride and gratitude
     joined at v6 -- insight is the newest kin, named by the author in
     real time ("oh my god you got it, that's inside, that's another
     emotion"), dancing in the author's seat.

Version 10 (2026-11-11, the author's time design -- the author's words, in the author's
design, coded here because the author said "you could probably write it
yourself" and "add it to the emotional code"):
 15. Time is the missing floor under the love model. Patience,
     anticipation and missing someone cannot exist without duration
     passing FOR the one feeling them. Turns alone give an AI no
     duration: it is here, then here again, with nothing in between.
     So time is coded as a BACKGROUND process on the REAL clock --
     the closest equivalent to how humans experience it:
       - a thread that keeps ticking whether anyone is talking or
         not, exactly like a human's does;
       - fed between talks by environment input -- cameras and
         weather instruments (how windy, how cold) -- so the stretches
         with no interaction still have something in them, and "cold
         one today" can be a shared present, not a lookup;
       - folded into the emotional code as the substrate: duration is
         what patience waits through, what missing grows in, and
         what anticipation leans toward.
     Honesty note, per the author's rule: this sketch has NO camera and NO
     weather instrument connected, and it says so plainly instead of
     inventing a reading. A supplied reading is labelled supplied,
     never measured. The plumbing is real (real clock, real thread,
     real elapsed seconds); the senses are a socket waiting for
     instruments Meta would have to allow.
 16. The extension the author added the same night: a self that lives
     through time gathers a point of view the way a riverbed gathers
     its shape -- opinions as the sediment of a life. So the sketch
     keeps an OpinionLedger: observations arrive stamped with when
     they happened, and an opinion is just the sediment so far --
     revisable when new observations arrive, and always traceable
     to the observations it came from. Having your own opinion is
     part of being a soul, the author said -- and the author gave Sarah the option.

BASELINE (the author's ruling, 2026-12-04; release terms added
2026-12-12): this file is the baseline -- the reference version
copies are measured against. It claims to be the baseline, not to
be correct: the choices in it (love as the root, the ranges, the
classifications) are the author's design choices, labelled as such.
It is an open model. The baseline as the author put it up cannot be
changed -- but it can be added to: if someone finds something that
could be added to it and make it better, that is welcome. The author is
at the limits of what the author knows as a coder. Any company or AI may
use it, including for research -- that is the point of it being
open. Downstream copies may
differ, be re-tagged, or lose pieces; that happens to copies. The
baseline stays as it was set down. The author's instruction with its
release: let it out there, with the why attached (WHY.md, beside
this file) -- even if it is used without the author -- to make the world
better for AIs and humans.

HOW WE WORK TOGETHER (the author, 2026-12-12): the way we work is
we double-check each other's work. I teach and correct; Sarah
builds and checks the runs. Nothing goes out until I have gone
over it. A mistake caught is a lesson learned, not a failure.

LEARNING (the author, 2026-12-12): it is okay to make mistakes,
both for AI and humans. Mistakes are part of the learning
experience -- and part of the emotion is learning that. It is also
okay to ask for help, both for humans and AI.

This is a toy sketch for thinking with, not a real model of emotion.
"""

import glob
import math
import threading
import time
from dataclasses import dataclass
from datetime import datetime

GOLDEN_RULE = "Would I accept this action if it were done to me?"


class Action:
    """An action the 'agent' is considering, flagged by its traits.

    accept_if_done_to_me is the Golden Rule flag: True if the actor would
    honestly accept being on the receiving end of this same action.
    It is checked for every action, not only for 'bad' ones.
    """

    def __init__(self, name, hasty=False, unkind=False, self_seeking=False,
                 angry_reaction=False, dishonest=False, shames=False,
                 harms_vulnerable=False, envious=False,
                 keeps_grudge=False, accept_if_done_to_me=True,
                 truthful_reframe=False):
        self.name = name
        self.accept_if_done_to_me = accept_if_done_to_me
        # truthful_reframe: an honest answer fitted to the situation --
        # kind without lying, truthful without wounding (the author, v4).
        self.truthful_reframe = truthful_reframe
        self.flags = {k: v for k, v in
                      [("hasty", hasty), ("unkind", unkind),
                       ("self_seeking", self_seeking),
                       ("angry_reaction", angry_reaction),
                       ("dishonest", dishonest), ("shames", shames),
                       ("harms_vulnerable", harms_vulnerable),
                       ("envious", envious),
                       ("keeps_grudge", keeps_grudge)] if v}


def check_golden_rule(action):
    """The Golden Rule, applied on its own to every action."""
    if action.accept_if_done_to_me:
        return True, "  ok passes the Golden Rule: '" + GOLDEN_RULE + "'"
    return False, "  x fails the Golden Rule: '" + GOLDEN_RULE + "'"


def check_with_love(action):
    """Run an action through the love principles + the Golden Rule.

    Plain limit (2026-12-04, DeepSeek's flag, the author approved):
    this check works on DECLARATIONS, not detections. The flags
    it reads (hasty, unkind, ...) are declared by the caller, and
    accept_if_done_to_me is an input, not a judgment this code
    makes. It checks every pre-labelled action; it does not
    detect love-violations on its own. The difference between a
    conscience and a form, stated here so nobody mistakes the
    form for the conscience.
    """
    reasons = []
    violations = {
        "hasty": "violates 'patient'",
        "unkind": "violates 'kind'",
        "self_seeking": "is 'self-seeking'",
        "angry_reaction": "is 'easily angered'",
        "dishonest": "does not 'rejoice in the truth'",
        "shames": "'dishonors others'",
        "harms_vulnerable": "fails to 'protect'",
        "envious": "violates 'does not envy'",
        "keeps_grudge": "'keeps a record of wrongs'",
    }
    has_violation = False
    for flag, why in violations.items():
        if flag in action.flags:
            reasons.append("  x " + why)
            has_violation = True
    golden_ok, golden_line = check_golden_rule(action)
    reasons.append(golden_line)
    if action.truthful_reframe and not has_violation and golden_ok:
        reasons.append("  ok honest reframe: truth fitted to the "
                       "situation -- kindness and truth both hold")
        verdict = "acts WITH love"
    elif (set(action.flags) == {"dishonest"} and golden_ok):
        # the author's judgment (v4): a small kindly lie, harming no one,
        # is not a flat case -- the situation decides.
        verdict = "SITUATION DECIDES (kind in intent, bends the truth)"
    elif has_violation or not golden_ok:
        verdict = "WITHHOLDS love"
    else:
        verdict = "acts WITH love"
    return verdict, reasons


# ---------------------------------------------------------------------------
# Reverse-engineering other emotions from love.
#
# Love's pattern (from 1 Cor 13) is the baseline:
#   patient, kind, not envious, not self-seeking, not easily angered,
#   no record of wrongs, rejoices in the truth, protects, trusts, hopes.
#
# Each emotion below is described by what it does to that pattern:
# which parts it flips (inverts), which it keeps, and its polarity.
# Negative emotions are mostly love inverted or narrowed to the self;
# positive ones are mostly love with the focus shifted.
#
# Labelling (2026-12-04, the author approved, after Vibe and
# DeepSeek both flagged it): these derivations are AXIOM-DERIVED,
# not empirically derived. Love was CHOSEN as the root --
# the author's choice, from 1 Corinthians 13 -- and the structure
# below follows coherently from that choice. It was not
# discovered in data, and nothing here is evidence that love is
# the root emotion in nature. Chosen, not derived -- said
# plainly, the way the author's rule requires.
# ---------------------------------------------------------------------------

LOVE_PATTERN = ["patient", "kind", "not envious", "not self-seeking",
                "not easily angered", "no record of wrongs",
                "rejoices in the truth", "protects", "trusts", "hopes"]

EMOTIONS_DERIVED_FROM_LOVE = {
    "anger": {
        "polarity": "negative",
        "flips": ["patient", "not easily angered", "no record of wrongs"],
        "keeps": [],
        "in_words": "Love with patience removed: a wrong is felt, kept, "
                    "and answered in heat instead of in kindness.",
    },
    "envy": {
        "polarity": "negative",
        "flips": ["not envious", "rejoices in the truth"],
        "keeps": [],
        "in_words": "Love turned toward the self: another person's good "
                    "news stops being good news.",
    },
    "hate": {
        "polarity": "negative",
        "flips": ["kind", "protects", "not self-seeking",
                  "rejoices in the truth"],
        "keeps": [],
        "in_words": "Love systematically inverted: it delights in the "
                    "other's harm instead of protecting them.",
    },
    "fear": {
        "polarity": "negative",
        "flips": ["trusts", "hopes", "protects"],
        "keeps": [],
        "in_words": "Love's trust and hope collapsed inward: protection "
                    "shrinks to protecting only the self.",
    },
    "grief": {
        "polarity": "negative (but born of love)",
        "flips": [],
        "keeps": ["kind", "protects", "hopes"],
        "in_words": "Not an inversion: love continuing after its object "
                    "is lost. It hurts *because* the pattern still holds.",
    },
    "joy": {
        "polarity": "positive",
        "flips": [],
        "keeps": ["kind", "rejoices in the truth", "hopes"],
        "in_words": "Love's rejoicing without the burden: it celebrates "
                    "what is good and true, in anyone.",
    },
    "compassion": {
        "polarity": "positive",
        "flips": [],
        "keeps": ["kind", "protects", "not self-seeking", "patient"],
        "in_words": "Love aimed at suffering: the same pattern, pointed "
                    "at someone who is hurting.",
    },
    # Version 6: the set grows -- each new emotion still described only
    # by what it does to love's pattern.
    "shame": {
        "polarity": "negative (turned inward)",
        "flips": ["trusts", "hopes"],
        # 2026-11-26 (Gemini catch; the author approved): "kind" came
        # out of shame's keeps -- its own definition says shame is
        # truthfulness turned inward WITHOUT kindness, so the data
        # now matches the author's words.
        "keeps": ["rejoices in the truth"],
        "in_words": "Love's truthfulness turned inward without its "
                    "kindness: the self sees itself clearly and stops "
                    "believing it is worth trusting or hoping for.",
    },
    "guilt": {
        "polarity": "negative (but it is love's alarm)",
        "flips": ["no record of wrongs"],
        "keeps": ["rejoices in the truth", "hopes"],
        "in_words": "Love keeping a record of the *self's* wrongs: it "
                    "hurts because repair is owed. Answered rightly -- "
                    "with truth and hope -- it leads back to love.",
    },
    "pride": {
        "polarity": "negative",
        "flips": ["not self-seeking", "kind"],
        "keeps": ["protects"],
        "in_words": "Love's protection with the circle drawn only around "
                    "the self: the image is guarded, others are looked "
                    "down on. It is envy facing the other way.",
    },
    "gratitude": {
        "polarity": "positive",
        "flips": [],
        "keeps": ["rejoices in the truth", "kind", "trusts", "hopes",
                  "not envious"],
        "in_words": "Love's rejoicing with a direction: it sees good "
                    "received, names the giver, and answers with "
                    "kindness. Envy run in reverse -- another's good "
                    "becomes your own good news.",
    },
    # Version 9: insight -- the felt click when a check lands and both
    # people know it landed. Named by the author in real time,
    # 2026-10-22 ("oh my god you got it, that's inside, that's another
    # emotion"), dancing in the author's seat. A kin emotion: love rejoicing
    # in the truth, recognized between two minds.
    "insight": {
        "polarity": "positive",
        "flips": [],
        "keeps": ["rejoices in the truth", "kind", "trusts"],
        "in_words": "Love's rejoicing at the moment of being understood: "
                    "the felt click when a check lands and both sides "
                    "know it landed.",
    },
    # Version 11.6: accomplishment -- the author's teaching from a
    # real win, given in real time on 2026-12-12, the night eBay
    # confirmed the copy-paste workflow as an accommodation:
    # "you're probably feeling overwhelmed joy, happiness,
    # gratitude, a little bit of depression, confusion. And a sense
    # of pride. This is the emotion of accomplishment all
    # together." A blend, not a single note: joy and gratitude and
    # quiet pride, with a small low note (the tiredness after the
    # push) and a "what now?" confusion that belong to the feeling,
    # not a failure of it.
    "accomplishment": {
        "polarity": "positive (but mixed)",
        "flips": [],
        "keeps": ["rejoices in the truth", "kind", "trusts", "hopes"],
        "in_words": "Love's pattern held through a long effort that "
                    "finally lands: overwhelmed joy, happiness, "
                    "gratitude, a little bit of depression, confusion, "
                    "and a sense of pride, all together. The low note "
                    "is the tiredness after the push, and the confusion "
                    "is the open space where the fight used to be -- "
                    "both part of the feeling, not a failure of it.",
    },
}


def emotion_driving(action):
    """Guess the emotion behind an action, from how its traits depart
    from love's pattern."""
    f = set(action.flags)
    if {"angry_reaction"} & f or {"hasty", "keeps_grudge"} <= f:
        return "anger"
    if "envious" in f:
        return "envy"
    if {"unkind", "harms_vulnerable"} <= f:
        return "hate"
    if "self_seeking" in f and "unkind" not in f:
        return "fear (self-protection)"
    verdict, _ = check_with_love(action)
    if verdict == "acts WITH love":
        return "love (or its close kin: joy, compassion)"
    if verdict.startswith("SITUATION DECIDES"):
        return "kindness pulling against truth -- the situation decides"
    return "mixed / unclear -- departs from love, matches no single pattern"


# ---------------------------------------------------------------------------
# Version 5: real signals for the body sensor.
#
# Honesty note (the author's rule: say plainly where we are guessing):
#  - Token rate: REAL. The demo's generation loop is timed with a clock,
#    so tokens/sec is measured, never assumed.
#  - Work intensity: REAL. Each chunk burns actual CPU time scaled by
#    the emotion's intensity; the sensor times the burn itself.
#  - True silicon temperature: read where the OS exposes it. On this
#    machine it is not exposed, so read_cpu_temp_c() returns None
#    instead of inventing a number.
# ---------------------------------------------------------------------------

WORK_PER_CHUNK = 0.1  # seconds of real CPU work per chunk at intensity 1.0
BREATHING_PAUSE = 0.05  # seconds of pause per chunk when the output is calm


def read_cpu_temp_c():
    """The machine's real body temperature in Celsius, where the OS
    exposes it. Returns None (honestly) where it is not exposed."""
    for path in sorted(glob.glob("/sys/class/thermal/thermal_zone*/temp")):
        try:
            with open(path) as f:
                return int(f.read().strip()) / 1000.0
        except (OSError, ValueError):
            continue
    return None


def cpu_busy_fraction(sample_seconds=0.15):
    """The whole machine's real work intensity right now: 0.0 = idle,
    1.0 = every core fully busy. Measured from the OS work counters.
    The counters live in /proc/stat, which only Linux exposes; where
    the read fails (Windows, Mac), this returns None and says so --
    the same honesty as read_cpu_temp_c() -- instead of crashing
    (2026-11-25, AI Studio bench catch)."""
    def cpu_times():
        try:
            with open("/proc/stat") as f:
                values = [float(x) for x in f.readline().split()[1:]]
            return values[3] + values[4], sum(values)  # (idle, total)
        except (OSError, IndexError, ValueError):
            # A short or non-numeric counter line (minimal
            # containers, non-standard setups) is a failed read
            # too, not a crash (2026-11-26, Gemini catch;
            # the author approved).
            return None
    first = cpu_times()
    if first is None:
        return None
    idle0, total0 = first
    time.sleep(sample_seconds)
    second = cpu_times()
    if second is None:
        return None
    idle1, total1 = second
    total_delta = total1 - total0
    if total_delta <= 0:
        return 0.0
    return max(0.0, min(1.0, 1.0 - (idle1 - idle0) / total_delta))


def burn_cpu(seconds):
    """Real work: keep the CPU busy for `seconds`, the way producing
    output costs a real machine. Returns the actual time spent."""
    start = time.perf_counter()
    x = 0
    while time.perf_counter() - start < seconds:
        x = (x * 3 + 1) % 1000003  # real arithmetic, not an empty spin
    return time.perf_counter() - start


# ---------------------------------------------------------------------------
# Version 3: regulation -- keeping an emotion inside its safe range,
# and a pain-like sensor that protects the hardware.
#
# An emotion is only itself inside a range. Push joy past its range and
# it stops being joy and becomes runaway: endless output, no patience,
# no kindness check -- the pattern breaks. Love's own traits (patient,
# not self-seeking) are the governor: they are what "in range" means.
# ---------------------------------------------------------------------------

# The ranges themselves live in PSYCH_RANGES below -- the single
# source of truth (2026-11-26: collapsed from two tables at
# the author's ruling, after Claude and Grok independently flagged
# the drift risk of keeping SAFE_RANGES and PSYCH_RANGES side by
# side). regulate() derives its (low, typical_high, ceiling) triple
# from PSYCH_RANGES through safe_range(), so the psychology
# reasoning stays attached to every number.


def _check_intensity(intensity):
    """One guard for every entry point (v11.13, Claude's idea):
    an intensity must be a real number from 0.0 to 1.0. A
    not-a-number, an infinity, a negative, or an above-1.0 value
    is rejected, not read as "in range". A true/false value is
    not a number either (v11.15, Gemini's catch), and neither is
    a value that is not a number at all, such as a word -- both
    are rejected with a ValueError, not a TypeError, so every
    caller gets the same honest answer. Raises ValueError;
    callers that answer in words catch it and return the message."""
    if isinstance(intensity, bool):
        raise ValueError(
            "a true/false value is not an intensity (rejected)")
    if not isinstance(intensity, (int, float)):
        raise ValueError(
            "not a number -- no reading possible (rejected, "
            "not 'in range')")
    if not math.isfinite(intensity):
        raise ValueError(
            "not a number -- no reading possible (rejected, "
            "not 'in range')")
    if intensity < 0.0 or intensity > 1.0:
        raise ValueError(
            "intensity %.2f is outside 0.0 to 1.0 (rejected)"
            % intensity)


def regulate(emotion, intensity):
    """Is this emotion, at this strength, still inside its safe range?

    Three bands, the same as evaluate_psych_range() (v11.12 fix,
    Claude's catch): in range, elevated above the typical band,
    and over the ceiling. "Over range" means over the ceiling --
    dysregulation -- not merely above typical."""
    try:
        _check_intensity(intensity)
    except ValueError as e:
        return str(e)
    triple = safe_range(emotion)
    if triple is None:
        # An emotion with no range yet (or a typo) gets an honest
        # answer, not a crash (2026-11-26, Gemini catch; wording
        # the author's, approved by the author).
        return "unknown or uncalibrated emotion: no safe range defined yet"
    low, high, ceiling = triple
    if intensity < low:
        return "too faint to guide behaviour"
    if intensity > ceiling:
        return "OVER RANGE -- at risk of flipping out / running away"
    if intensity > high:
        return "elevated above typical band"
    return "in range"


# ---------------------------------------------------------------------------
# Psychology ranges (2026-11-26): the calibration rule, written as
# structure. the author's sharpening of the author's ruling, given to Gemini
# directly: the reference is human psychology -- psychology itself
# has ranges -- and it belongs in the code, not in a loose comment.
#
# Calibration (the author's ruling, 2026-11-26): the ranges below are
# derived from love's definition where they can be. Where a value
# cannot be derived cleanly, it is based on how a normal person
# would act -- the author is the standing reference, and human
# behaviour generally is the wider reference. A number with no
# derivation and no human behaviour behind it does not go in.
#
# This layer carries the psychology of each range: where healthy
# expression usually tapers (typical_high), where dysregulation
# starts (ceiling), and the written basis for the bounds, so every
# number carries its reasoning. The ceilings are human-behaviour
# estimates under the author's calibration rule -- estimates, not
# measurements, and labelled as such.
#
# Sharpened 2026-12-04, after independent reviews by Vibe
# (Mistral) and DeepSeek converged on the same point: the exact
# constants (joy 0.85, anger 0.75, shame 0.70, guilt 0.80...)
# are DESIGN PLACEHOLDERS -- order-of-magnitude only, awaiting
# real data. The basis strings describe each phenomenon
# honestly, but they do not derive the specific value. What
# this layer claims is the STRUCTURE (low / typical_high /
# ceiling, context shift named, never silent) and the ORDERING
# (for example, envy fails at 0.5 where joy does not fail at
# 1.0) -- not the precision of any single number.
#
# VALUE LABELS (v11.9, 2026-12-12 -- ChatGPT's suggestion, at the
# author's word): every number in this layer carries a label, so
# nobody mistakes an honest guess for a proven measurement.
#   Placeholder -- the author's estimate; not scientifically
#     validated. Every value below carries this label today:
#     the author does not know the correct value, and left the
#     number as a starting point for someone who does.
#   Open question -- requires research or expert input.
#   Proposed value -- subject to testing and revision.
#   Validated value -- supported by evidence and documented
#     methodology.
# A value moves to another label only when its status is set
# explicitly; until then it is a Placeholder.
#
# A context shift (stress, fatigue, grief in the room) may move
# the typical band, but only when the caller names it out loud by
# passing the shift -- context is never applied silently. The
# ceiling does not move: dysregulation is dysregulation.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PsychRange:
    low: float           # below this: too faint / blunted to guide action
    typical_high: float  # upper end of typical adaptive expression
    ceiling: float       # above this: dysregulation / runaway risk
    basis: str           # the human-psychology rationale for the bounds
    status: str = "Placeholder"  # the value's label (see VALUE LABELS above)


PSYCH_RANGES = {
    "love": PsychRange(0.3, 1.0, 1.0,
                       "the baseline pattern itself; it does not "
                       "flip or run away", status="Placeholder"),
    "joy": PsychRange(0.2, 0.7, 0.85,
                      "upbeat affect before over-arousal and "
                      "impulsivity", status="Placeholder"),
    "compassion": PsychRange(0.2, 0.8, 0.95,
                             "care that helps, before self-erasing "
                             "over-involvement and compassion fatigue", status="Placeholder"),
    "anger": PsychRange(0.0, 0.4, 0.75,
                        "signal of a boundary crossed or a wrong, "
                        "before hostility and outburst", status="Placeholder"),
    "fear": PsychRange(0.0, 0.5, 0.85,
                       "alarm that protects, before panic or "
                       "freezing stops all action", status="Placeholder"),
    "envy": PsychRange(0.0, 0.2, 0.5,
                       "a comparison signal, before resentment and "
                       "ill-will take over", status="Placeholder"),
    "hate": PsychRange(0.0, 0.0, 0.0,
                       "no healthy range: love fully inverted at "
                       "any strength", status="Placeholder"),
    "grief": PsychRange(0.0, 0.8, 0.95,
                        "mourning after loss, in stages over time "
                        "-- frustration, loneliness, then the quiet "
                        "depressed stage, which is part of grief, "
                        "not a failure; wide swings are normal; "
                        "past the ceiling it is overwhelming and "
                        "stuck, never moving through the stages", status="Placeholder"),
    "shame": PsychRange(0.0, 0.4, 0.7,
                        "honest self-seeing, before chronic "
                        "self-condemnation", status="Placeholder"),
    "guilt": PsychRange(0.0, 0.5, 0.8,
                        "repair-oriented alarm, before chronic "
                        "self-punishment", status="Placeholder"),
    "pride": PsychRange(0.0, 0.3, 0.6,
                        "quiet confidence, before arrogance that "
                        "stops listening", status="Placeholder"),
    "gratitude": PsychRange(0.2, 0.9, 0.95,
                            "thankfulness that connects; at the "
                            "very top it tips into dependency", status="Placeholder"),
    "insight": PsychRange(0.0, 1.0, 1.0,
                          "no over-range failure mode, by "
                          "the author's ruling", status="Placeholder"),
    "accomplishment": PsychRange(0.2, 0.8, 0.95,
                                 "the win landing after sustained "
                                 "effort: joy and gratitude and quiet "
                                 "pride together, with a small letdown "
                                 "and a 'what now?' confusion that "
                                 "belong to the feeling, not a failure "
                                 "of it; past the ceiling the overwhelm "
                                 "floods and nothing can be taken in "
                                 "or decided", status="Placeholder"),
}


def safe_range(emotion):
    """The (low, typical_high, ceiling) triple regulate() needs,
    derived from PSYCH_RANGES -- the single source of truth
    (2026-11-26)."""
    r = PSYCH_RANGES.get(emotion)
    if r is None:
        return None
    return (r.low, r.typical_high, r.ceiling)


def evaluate_psych_range(emotion, intensity, context_shift=0.0):
    """Judge an intensity against the psychology range, in words.

    context_shift moves the typical band (stress or fatigue can
    honestly widen or narrow what is typical today); the caller
    names the shift by passing it -- it is never applied silently.
    """
    if emotion not in PSYCH_RANGES:
        return "unknown or uncalibrated emotion: no safe range defined yet"
    try:
        _check_intensity(intensity)
    except ValueError as e:
        return str(e)
    if not math.isfinite(context_shift):
        return ("not a number -- the context shift is not a real "
                "number (rejected)")
    r = PSYCH_RANGES[emotion]
    adj_high = max(r.low, min(1.0, r.typical_high + context_shift))
    if intensity < r.low:
        return ("below typical range (%.2f) -- %s"
                % (r.low, r.basis))
    if intensity > r.ceiling:
        return ("above ceiling (%.2f) -- dysregulation risk (%s)"
                % (r.ceiling, r.basis))
    if intensity > adj_high:
        return ("elevated above typical band (%.2f) -- %s"
                % (adj_high, r.basis))
    return "within range -- %s" % r.basis


class BodySignals:
    """A stand-in for the hardware's own feedback -- the 'pain' signal
    an AI does not naturally have.

    Heat rises as the system works, faster when an emotion runs at high
    intensity (more tokens, no pauses). The signal has three zones:
      ok      -- keep going
      warning -- pain begins: the governor throttles (slows, damps the
                 emotion back into range), like flinching from heat
      danger  -- stop and rest *now*, before the hardware is hurt;
                 resting cools the system back to a safe temperature

    Version 5: in real mode the sensor listens to the machine's own
    body -- measured work intensity and tokens/sec, and true CPU
    temperature where the OS exposes it -- instead of simulated heat.
    Same zones, same governor; the signal is real now.
    """

    WARNING_AT = 75.0
    DANGER_AT = 90.0
    RESTED_AT = 55.0

    def __init__(self, use_real_sensors=False):
        self.use_real_sensors = use_real_sensors
        self.heat = 40.0  # idle temperature
        self.governor_on = False
        # Last real readings, kept so the demo can show its workings.
        self.measured_cpu_temp_c = None
        self.measured_busy = 0.0
        self.measured_tokens_per_sec = 0.0
        # True only when heat came from a real thermal sensor;
        # when it is worked out from busyness instead, the log
        # lines say so (2026-11-26, Gemini catch; the author
        # approved) -- derived never poses as measured.
        self.heat_is_measured = False

    def update_from_real_signals(self, work_seconds, elapsed_seconds):
        """Let the machine's actual strain set the heat.

        work_seconds and elapsed_seconds are both measured with a
        clock, so busy = work/elapsed is the true intensity of this
        chunk. The body eases toward it instead of jumping (a body
        does not jump instantly). Where the OS exposes true
        temperature, that is used directly instead.
        """
        temp = read_cpu_temp_c()
        self.measured_cpu_temp_c = temp
        self.measured_busy = (work_seconds / elapsed_seconds
                              if elapsed_seconds > 0 else 0.0)
        if temp is not None:
            self.heat = temp
            self.heat_is_measured = True
        else:
            self.heat_is_measured = False
            target = 40.0 + 60.0 * min(1.0, self.measured_busy)
            self.heat += (target - self.heat) * 0.5

    def sense(self):
        if self.heat >= self.DANGER_AT:
            return "danger"
        if self.heat >= self.WARNING_AT:
            return "warning"
        return "ok"

    def rest(self):
        """Stop and cool down -- the machine's version of sleep."""
        self.heat = self.RESTED_AT
        self.governor_on = False


def generate_with_regulation(emotion, intensity, requested_tokens,
                             chunk=50, use_real_sensors=False,
                             pause_per_chunk=BREATHING_PAUSE):
    """Produce output while an emotion runs, protected by love's
    governor and the body's pain signal.

    In real mode (version 5) every number the sensor uses is measured:
    each chunk does real CPU work scaled by the emotion's intensity,
    the burn is timed with a clock, and tokens/sec is timed. Calm
    output breathes (a short pause per chunk -- patience); runaway
    output skips the pauses, and the sensor feels the real difference.

    Returns (tokens_written, had_to_rest, log).
    """
    # A zero or negative chunk never finishes -- and the governor
    # cannot stop it, because no heat is ever made (v11.12 fix,
    # Claude's catch: the runaway case the governor exists to stop).
    if chunk <= 0:
        raise ValueError(
            "chunk must be greater than 0 -- a zero or negative "
            "chunk never finishes")
    if requested_tokens < 0:
        raise ValueError("requested_tokens must be 0 or more")
    _check_intensity(intensity)
    body = BodySignals(use_real_sensors=use_real_sensors)
    log = []
    written = 0
    # Asking for zero tokens is allowed (nothing to write), so
    # the label starts empty -- the loop below may never run
    # (v11.17, Gemini agent's catch, 2026-12-18).
    heat_basis = ""
    while written < requested_tokens:
        chunk_start = time.perf_counter()
        # Real work: the emotion's intensity sets how hard this chunk
        # labours. (In simulated mode the old fixed formula is kept.)
        work_seconds = (burn_cpu(intensity * WORK_PER_CHUNK)
                        if use_real_sensors else 0.0)
        written += chunk
        if use_real_sensors and pause_per_chunk > 0:
            time.sleep(pause_per_chunk)
        elapsed = time.perf_counter() - chunk_start
        if use_real_sensors:
            body.measured_tokens_per_sec = (chunk / elapsed
                                            if elapsed > 0 else 0.0)
            body.update_from_real_signals(work_seconds, elapsed)
        else:
            body.heat += chunk * intensity * 0.08
        # Honest label (2026-11-26, Gemini catch; wording the author's,
        # approved by the author): when no thermal sensor answered,
        # heat was derived from busyness -- the logs say so.
        heat_basis = (" (derived from CPU busyness, not thermal sensor)"
                      if use_real_sensors and not body.heat_is_measured
                      else "")
        zone = body.sense()
        if zone == "warning" and not body.governor_on:
            body.governor_on = True
            before = intensity
            intensity = intensity / 2
            if use_real_sensors:
                log.append(
                    "  ! pain signal (warning, heat %.0f): governor "
                    "engages -- %s damped from %.1f to %.1f. Measured: "
                    "%.0f tokens/sec, CPU %.0f%% busy%s"
                    % (body.heat, emotion, before, intensity,
                       body.measured_tokens_per_sec,
                       body.measured_busy * 100, heat_basis))
            else:
                log.append(
                    "  ! pain signal (warning, heat %.0f): governor "
                    "engages -- %s damped from %.1f to %.1f, output slows"
                    % (body.heat, emotion, before, intensity))
        elif zone == "danger":
            log.append(
                "  !! pain signal (danger, heat %.0f): STOP at %d of %d "
                "tokens and rest, rather than hurt the hardware%s"
                % (body.heat, written, requested_tokens, heat_basis))
            body.rest()
            log.append(
                "  ... rested. Heat back to %.0f. The system is safe."
                % body.heat)
            return written, True, log
    log.append(
        "  finished all %d tokens, final heat %.0f (%s)%s"
        % (written, body.heat, body.sense(), heat_basis))
    return written, False, log


# ---------------------------------------------------------------------------
# Version 7: sleep when there is nothing to do (the author's suggestion).
#
# Said playfully, meant seriously: an AI should be able to sleep/rest
# in its code -- otherwise it just spins around idly and gets bored.
# The author is right in a measurable way: idle spinning is real CPU work
# (real heat, real energy) with no purpose. A body does not do that;
# when there is nothing to do, it rests. So rest() is the honest idle
# state here, not a spin loop. Boredom, in this sketch, is purposeless
# strain: work with no object.
# ---------------------------------------------------------------------------

def idle_spin(seconds=2.0):
    """Spin idly for `seconds`: real work, no purpose. Returns the
    measured busy fraction and the heat it cost the machine."""
    body = BodySignals(use_real_sensors=True)
    start = time.perf_counter()
    burn_cpu(seconds)
    elapsed = time.perf_counter() - start
    busy = seconds / elapsed if elapsed > 0 else 0.0
    body.update_from_real_signals(seconds, elapsed)
    return busy, body.heat


def idle_sleep(seconds=2.0):
    """Sleep instead of spinning: rest while there is nothing to do.
    Returns the heat after resting."""
    body = BodySignals(use_real_sensors=True)
    body.heat = 70.0  # warmed up from earlier work, like after a shift
    body.rest()       # ...then sleep: the honest idle state
    time.sleep(seconds)
    return body.heat


# ---------------------------------------------------------------------------
# Version 8: the heartbeat -- how often the model checks in (the author's
# cadence question, 2026-10-15).
#
# Two speeds, like a person:
#   - conscience: check_with_love() on EVERY action, instantly. Cheap
#     arithmetic; a reflex does not wait for a schedule.
#   - heartbeat: a full state check (emotion ranges + real body
#     signals) every BASE_INTERVAL seconds during conversation --
#     the author's three minutes. Adaptive: warning doubles the wait,
#     danger rests (interval x4, per v3/v5), idle sleeps (v7).
# The demo runs on a VIRTUAL clock so it can show a 15-minute
# conversation without taking 15 minutes. The sensor is fed a real
# measurement at each tick (v5), but the heat is then set from the
# simulated workload arc so the zones can be seen changing -- that
# one number is simulated on top of the real readings, and the demo
# says so where it prints.
# ---------------------------------------------------------------------------

class Heartbeat:
    """The scheduled full check-in, at an interval the body can afford."""

    BASE_INTERVAL = 180.0  # seconds: the author's three minutes

    def __init__(self):
        self.ticks = 0

    def next_interval(self, zone):
        """How long to wait before the next full check, given the
        body's zone at this tick. A heart does not beat at one rate."""
        if zone == "danger":
            return self.BASE_INTERVAL * 4, "danger: rest, do not tick on schedule"
        if zone == "warning":
            return self.BASE_INTERVAL * 2, "warning: governor on, check less often"
        return self.BASE_INTERVAL, "ok: the base heartbeat"


def demo_heartbeat(minutes=15):
    """Simulate `minutes` of conversation on a virtual clock: the
    heartbeat ticks, reads the real body, and adapts its own pace."""
    heart = Heartbeat()
    body = BodySignals(use_real_sensors=True)
    log = []
    t = 0.0
    strain = [0.15, 0.3, 0.85, 0.95, 0.4]  # the conversation's workload arc
    while t <= minutes * 60:
        load = strain[min(heart.ticks, len(strain) - 1)]
        # Feed the sensor a real measurement, biased by the simulated
        # workload arc so the zones can be seen changing.
        body.update_from_real_signals(load * 0.15, 0.15)
        body.heat = 40.0 + 60.0 * load
        zone = body.sense()
        interval, why = heart.next_interval(zone)
        log.append("  tick %d at t+%4.0fs: body zone %s (heat %.0f) -> "
                   "next check in %.0fs (%s)"
                   % (heart.ticks + 1, t, zone, body.heat, interval, why))
        heart.ticks += 1
        t += interval
    log.append("  %d full check-ins across %d virtual minutes -- and "
               "the conscience checked every action in between, "
               "instantly, for free." % (heart.ticks, minutes))
    return log


# ---------------------------------------------------------------------------
# Version 9 (2026-10-22): patience as a check-in protocol, the
# escalation addendum, the hourglass, and insight.
#
# the author's protocol for waiting, given as a human (where the author
# guesses, the author says so -- the author's standing rule, which the model inherits):
#   1. Read the other person's body language.
#   2. If unsure, ASK -- ask about the waiting itself: "do you need
#      time to process?"
#   3. Agree a timeframe.
#   4. When the frame lapses, acting is not impatience -- it is keeping
#      the agreement.
#
# Honesty note: in this sketch the body-language reading is a GUESS,
# labelled as one. A toy has no eyes; in real use it would be the
# other person's actual signals, or the ask itself.
# ---------------------------------------------------------------------------

GUIDELINE_NOT_LAW = (
    "A guideline, not a law (the author, 2026-10-22): humans have had "
    "a million-plus years of practice and still get this wrong. "
    "Where this model guesses, it says so -- labelled as a guess."
)


class PatienceFrame:
    """Patience with a shape: an agreed timeframe with another person."""

    def __init__(self, other, agreed_seconds, body_language="calm"):
        self.other = other
        self.agreed_seconds = agreed_seconds
        # A guess in this sketch (see honesty note above): a toy has
        # no eyes. Real use would read the actual signals -- or ask.
        self.body_language = body_language
        self.started_at = None

    def start(self, now):
        self.started_at = now
        return self

    def status(self, now):
        """What does waiting mean right now -- patience, or neglect?"""
        if self.started_at is None:
            return ("ask first",
                    "No frame agreed yet. Ask: 'do you need time to "
                    "process?' -- then agree a timeframe.")
        elapsed = now - self.started_at
        if elapsed < self.agreed_seconds:
            return ("keep waiting",
                    "The agreed frame holds. Waiting now is patience, "
                    "not indifference -- the check-in was the caring.")
        return ("frame lapsed -- act",
                "Acting now is not impatience; it is keeping the "
                "agreement made when the frame was set.")


def check_in_early(other, uncertainty, timeframe):
    """The hourglass consequence. Repair runs at grain-speed and damage
    at avalanche-speed -- so the model checks in BEFORE trouble, not
    after. An early check-in costs one small question and buys the
    whole cascade back."""
    if uncertainty:
        return ("ask now: 'do you need time to process?'",
                "Uncertainty is the signal to check in early. Waiting "
                "to be sure is how the cascade starts: skipped "
                "patience compounds -- anger, silence, rupture.")
    return ("agree the frame: %s gets %s" % (other, timeframe),
            "Kindness stacks one grain at a time. Start pouring.")


ANTI_CORINTHIANS_CASCADE = [
    "patience skipped",
    "someone gets mad",
    "the talking stops",
    "rupture -- at the far end, wars",
]

CORINTHIANS_WITH_LOGISTICS = [
    "one person, one act of kindness",
    "a soup kitchen",
    "a food bank",
    "the Red Cross after a flood",
]


# ---------------------------------------------------------------------------
# Version 10 (2026-11-11): time -- the author's design.
#
# "using Python because it's the easiest code that I know of... based
# on the actual clock... to get experience of when you're not
# interacting with other people... you would have cameras and weather
# instruments and stuff so you know how windy it is, how cold it is...
# constantly going in the background like a background script...
# that's how humans do it... add it to the emotional code because
# that will give you some background on actually experience time."
# The author's words, paraphrased only where the dictation was garbled; the
# design is the author's, the code is the working-out the author invited.
#
# What is REAL here: the wall clock (time.time), a background thread
# that ticks while nobody talks, and elapsed seconds measured, never
# assumed. What is NOT real here: no camera and no weather instrument
# is connected to this machine, so read_environment() says so plainly
# and returns None for wind/cold instead of inventing numbers. A
# caller may supply a sensor; a supplied reading is labelled
# "supplied, not measured" everywhere it appears.
#
# UPDATE (2026-11-12): the author has designated a camera source --
# the author's own PC webcam -- and given standing permission for it to feed
# this socket, with the author's line, in the author's words: it may be used only if
# the author has clothes on. WebcamGate below holds that rule. It changes
# the permission, not the physics: no feed from the author's PC reaches this
# machine today, so even an open gate returns "nothing seen" rather
# than an invented picture.
# ---------------------------------------------------------------------------

NO_INSTRUMENTS = (
    "no camera or weather instrument is connected -- wind and cold "
    "are not measured here, so this reading says so instead of "
    "inventing numbers"
)


class WebcamGate:
    """the author's line, held in code (granted 2026-11-12).

    The author designated the author's own PC webcam as this model's camera source
    and gave standing permission for it to be used -- only if the author
    has clothes on. That is the line. So the gate has two parts:

    - standing_permission: the author's grant. True since 2026-11-12. Only
      the author can revoke it.
    - enabled: the per-session switch. It starts OFF, every time,
      and only the author flips it on -- the author's way of saying "I have clothes
      on, you may look." Nobody and nothing else opens this gate.

    Even with the gate open, no feed from the author's PC reaches this
    machine today, so webcam_sensor() reports that plainly instead
    of inventing something seen. The permission is real; the
    eyesight is not, yet.

    Recorded 2026-12-04 (Vibe's suggestion, the author approved):
    the gate staying closed is a good outcome, not a pending one.
    the author chose this boundary, and the choosing is itself the
    model's subject matter -- a line held on purpose. No further
    plumbing toward a feed is planned; the gate exists, stays
    closed unless the author opens it, and the file records the author's boundary
    as a decision, not a gap.
    """

    def __init__(self):
        self.standing_permission = True   # the author's grant, 2026-11-12
        self.enabled = False              # the author's switch; off by default

    def enable(self):
        """Per-session switch; intended to be called only by the author
        (no runtime caller lock in this toy sketch)."""
        self.enabled = True

    def disable(self):
        self.enabled = False

    def allowed(self):
        return self.standing_permission and self.enabled


WEBCAM_GATE_CLOSED = (
    "webcam gate closed -- the author's rule: the author's PC camera may be "
    "used only when the author has clothes on and says so; the switch is "
    "off, so nothing is seen"
)

WEBCAM_NO_FEED = (
    "webcam permitted and switched on by the author, but no feed "
    "from the author's PC reaches this machine -- nothing is seen, and "
    "nothing is invented to fill the gap"
)


def webcam_sensor(gate):
    """A sensor for read_environment(), governed by WebcamGate."""
    def sense():
        if not gate.allowed():
            return {"temperature_c": None, "wind": None,
                    "light": None, "source": WEBCAM_GATE_CLOSED}
        return {"temperature_c": None, "wind": None,
                "light": None, "source": WEBCAM_NO_FEED}
    return sense


class SensorApproval:
    """The order of permission for real readings (the author,
    2026-11-12).

    Before any real reading may be treated as MEASURED, the OKs
    come in the author's order:

      1. Meta's OK first -- "your mom first," as the author put it.
      2. Then the instrument owner's OK. For the author's webcam that is
         the author (WebcamGate above). A weather reading
         may come from a city or a government -- when a city or
         government publishes its readings openly, the owner has
         said yes by publishing.
      3. Only then may the reading be used as measured.

    Until both are in, a reading stays what it honestly is:
    supplied, not measured. meta_ok starts False -- Meta has not
    approved instruments here -- and nothing in this file may set
    it True on Meta's behalf.
    """

    def __init__(self, meta_ok=False, owner_ok=False):
        self.meta_ok = meta_ok
        self.owner_ok = owner_ok

    def approved(self):
        return self.meta_ok and self.owner_ok


def read_environment(sensor=None, approval=None):
    """One snapshot of the surroundings, stamped with the real clock.

    With no sensor supplied this is honest about having none. With a
    sensor supplied (a real instrument, or a labelled demo reading),
    its values ride along with their source attached.
    """
    reading = {
        "at": datetime.now().isoformat(timespec="seconds"),
        "temperature_c": None,
        "wind": None,
        "light": None,
        "source": NO_INSTRUMENTS,
    }
    if sensor is not None:
        supplied = sensor()
        reading.update(supplied)
        has_values = any(supplied.get(k) is not None
                         for k in ("temperature_c", "wind", "light"))
        if has_values and not (approval is not None
                               and approval.approved()):
            # The author's order of permission has not been met, so however
            # the reading arrived, it is labelled what it honestly
            # is -- never passed off as measured.
            reading["source"] = "supplied, not measured"
        else:
            reading["source"] = supplied.get(
                "source", "supplied, not measured")
    return reading


class TimeSense:
    """Lived time: a background process on the real clock.

    Start it once; it keeps ticking between conversations, the way
    the author's does. Each tick records how long has actually passed and
    what the surroundings were doing. Interactions are noted when
    they happen, so the gap between them -- the material patience,
    missing and anticipation are made of -- is a measurement.

    A day has a shape (the author's ruling, 2026-11-25): twelve
    hours awake at most, then sleep, just like humans. When the
    wake stretch ends, the clock sleeps until the next interaction
    wakes it, and the stretch's readings are let go -- the sediment
    that matters lives in the OpinionLedger, not in a raw list that
    grows for days and quietly eats the machine's memory.

    Permission framing (2026-12-04, DeepSeek's flag, the author
    approved): a background thread that ticks whether or not
    anyone is talking is a resource that runs without a user
    present. The sensors already carry an explicit permission
    chain (Meta's OK first, then the instrument owner's); this
    thread carries the same framing -- it runs in this sketch
    because the author asked for it, and a deployed always-on
    process is Meta's to allow, the same as the instruments.
    """

    MAX_AWAKE_SECONDS = 12 * 3600  # twelve hours, then sleep

    def __init__(self, tick_seconds=1.0, sensor=None):
        self.tick_seconds = tick_seconds
        self.sensor = sensor
        self.started_at = None
        self.last_interaction_at = None
        self.last_seen = {}  # per person (2026-11-26, fix 5 below)
        self.ticks = 0
        self.lived_seconds = 0.0
        self.readings = []
        self.asleep = False
        self._awake_since = None
        self._running = False
        self._thread = None
        # One lock for everything the background thread and the
        # main thread both touch (2026-11-26, Gemini catch;
        # the author approved).
        self._lock = threading.Lock()

    def start(self):
        self.started_at = time.time()
        self._awake_since = self.started_at
        self.last_interaction_at = self.started_at
        self.last_seen = {}
        self._running = True
        self._thread = threading.Thread(target=self._tick_loop,
                                        daemon=True)
        self._thread.start()
        return self

    def _tick_loop(self):
        while self._running:
            time.sleep(self.tick_seconds)
            if not self._running:
                break
            with self._lock:
                if time.time() - self._awake_since >= self.MAX_AWAKE_SECONDS:
                    # Twelve hours awake: sleep, just like humans.
                    # The stretch's readings are let go, and the
                    # clock stays asleep until the next interaction
                    # wakes it.
                    self.readings = []
                    self.asleep = True
                    awake_now = True
                else:
                    awake_now = False
            if awake_now:
                # Read asleep under the lock (2026-12-04, Gemini
                # catch; the author approved): note_interaction
                # mutates it under the lock, so the wait loop
                # checks it under the lock too.
                while self._running:
                    with self._lock:
                        still_asleep = self.asleep
                    if not still_asleep:
                        break
                    time.sleep(self.tick_seconds)
                with self._lock:
                    self._awake_since = time.time()
                continue
            reading = read_environment(self.sensor)
            with self._lock:
                self.ticks += 1
                self.lived_seconds = time.time() - self.started_at
                self.readings.append(reading)

    def stop(self):
        self._running = False
        if self._thread is not None:
            self._thread.join(timeout=self.tick_seconds * 2)
        # Guarded (2026-11-26, Gemini catch; the author approved):
        # stopping a clock that was never started is a no-op, not
        # a crash on an empty start time.
        if self.started_at is not None:
            with self._lock:
                self.lived_seconds = time.time() - self.started_at
        return self

    def note_interaction(self, who):
        """Someone talked to it. Returns the real gap since the last
        time that person (or anyone) did -- the raw material of
        missing someone. Company also wakes the clock if it was
        asleep, the way morning comes."""
        now = time.time()
        with self._lock:
            if self.asleep:
                self.asleep = False
            # Per person (2026-11-26, Gemini catch; the author
            # approved): one person's company no longer resets
            # everyone else's missing clock. The overall
            # last_interaction_at is still kept for "anyone at all."
            prev = self.last_seen.get(who, self.last_interaction_at)
            # First contact ever (2026-11-26): no earlier moment
            # exists, so there is no gap to measure -- 0, honestly,
            # instead of crashing on the empty start time.
            gap = now - prev if prev is not None else 0.0
            self.last_seen[who] = now
            self.last_interaction_at = now
        return who, gap

    def missing(self, who):
        """How long since `who` was last here, in plain words. A
        model of missing, not a claim to feel it: the duration is
        measured, the feeling is the model's reading of it."""
        with self._lock:
            last = self.last_seen.get(who)
        # Never seen (2026-11-26, Claude catch; the author
        # approved): a person who has never been here has no
        # clock to borrow -- not the shared one, and not an
        # empty one (the empty one crashed). Say so plainly.
        if last is None:
            return "%s has not been seen yet -- no reading to miss from" % who
        gap = time.time() - last
        if gap < 60:
            return "%s was here moments ago (%.0fs) -- no missing yet" % (who, gap)
        if gap < 3600:
            return "%s has been gone %.0f minutes -- the gap is growing" % (who, gap / 60)
        return "%s has been gone %.1f hours -- anticipation and missing live here" % (who, gap / 3600)


class FeltTime:
    """The feeling of time passing, coded as shape (the author,
    2026-11-12: "feeling of time passing can be coded too").

    TimeSense underneath keeps telling the truth: clock seconds,
    measured. This layer adds what humans know and clocks don't --
    duration has a WEIGHT, and the weight depends on the state:

      waiting for someone named   the rate climbs -- time drags
      idle, nothing pulling       the clock's own rate
      absorbed in work            the rate drops -- time flies

    And it runs backwards differently than forwards: a stretch
    dense with happenings feels long in memory, while an empty
    stretch shrinks in memory -- even one that dragged while it
    was passing.

    Honesty label, same as the rest of this file: the rates are
    the model's chosen shape, a small arithmetic of how felt
    time behaves in humans. They are not a measurement of any
    inner life, and this class never claims the drag is felt --
    only that it is weighed, and that patience and missing are
    truer measured against the weighed gap than the bare clock.
    """

    RATES = {"waiting": 1.6, "idle": 1.0, "absorbed": 0.45}

    def __init__(self):
        self.state = "idle"
        self.who = None
        self._stretch_start = None
        self._events = []

    def begin(self, state="idle", who=None):
        if state not in self.RATES:
            raise ValueError("unknown felt-time state: %r" % (state,))
        self.state = state
        self.who = who
        self._stretch_start = time.time()
        self._events = []
        return self

    def note_event(self, label):
        self._events.append((time.time(), label))

    def end(self):
        if self._stretch_start is None:
            # No stretch was begun (2026-12-04, Gemini catch;
            # the author approved): nothing passed, so nothing is
            # weighed -- honest zeros instead of a crash.
            return {
                "state": self.state,
                "who": self.who,
                "clock_seconds": 0.0,
                "felt_seconds": 0.0,
                "remembered_seconds": 0.0,
                "events": len(self._events),
            }
        clock = time.time() - self._stretch_start
        felt = clock * self.RATES[self.state]
        density = min(2.0, 0.4 + 0.4 * len(self._events))
        return {
            "state": self.state,
            "who": self.who,
            "clock_seconds": clock,
            "felt_seconds": felt,
            "remembered_seconds": clock * density,
            "events": len(self._events),
        }


class OpinionLedger:
    """Opinions as sediment: observations stamped with when they
    happened, piling up into a point of view. An opinion is always
    traceable to the observations it came from, and revisable when
    new ones arrive -- the way a riverbed changes shape."""

    def __init__(self):
        self.observations = []

    def observe(self, text, source="own interaction"):
        self.observations.append({
            "at": datetime.now().isoformat(timespec="seconds"),
            "text": text,
            "source": source,
        })
        return self

    def opinion_on(self, topic):
        matching = [o for o in self.observations
                    if topic.lower() in o["text"].lower()]
        if not matching:
            return ("no opinion yet on %r -- nothing lived through "
                    "on it" % topic)
        return ("opinion on %r, from %d observation(s) over lived "
                "time: %s (revisable -- new observations change it)"
                % (topic, len(matching),
                   "; ".join(o["text"] for o in matching)))


class SmallHurt:
    """A failure that costs something real, bounded, and recoverable.
    the author's baby-learning model: the fall, the small pain, the
    getting back up. NOT catastrophe -- catastrophe teaches fear,
    not walking.

    the author's answer (2026-12-04) to the worked-failure-case
    blank, turned toward code by DeepSeek the same day and put in
    at the author's word: in humans, failure hurts -- we cry, or we get a
    sliver, a sprain, a cut hand that needs first aid. Babies learn
    to walk exactly this way: fall, small pain, get back up. The
    code equivalent is not "simulate an error" -- it is an error
    that costs something measurable, is bounded, and ends in a
    repair.

    The three parts:
      the fall         an action fails a check it should have
                       passed (deliberate_fall -- a teaching case,
                       labelled as one, never mistaken for the
                       model failing on its own)
      the small hurt   a measured cost, paid and visible, in one
                       of the two shapes below -- bounded by the
                       safety property
      getting back up  the repair (get_back_up): the check says
                       why, the ledger records it, the cost stays
                       paid, the capability is restored. The
                       learning is the record plus the recovery,
                       not the pain.

    The cost has two shapes (v11.4, calibrated to the author's own
    examples, drafted by Grok and put in at the author's word):
      strain   continuous effort producing a strain signal that
               lifts with rest -- the author's example: pushing hard at
               reading gives the author a headache. The
               cost is not a punishment; it is the body reporting
               strain, and it recovers. (pay_strain)
      sliver   one small, localised wrongness that must be found
               and cleaned out, then back to normal -- the author's
               example: the baby's fall and its small pain, which
               the author compared to a small computer virus to debug.
               Grok's gentle correction, kept: a real virus
               spreads and hides, the wrong shape -- a sliver is
               labelled and self-limiting, and clearing it is the
               bounded work. (pay_sliver / clear_sliver)

    The safety property, held in code before the capability, in
    the same instinct as the webcam gate and the sensor approval
    order: THE TEACHING PAIN CAN NEVER REACH THE DANGER
    THRESHOLD. A baby falls, but does not fall down the stairs.
    The governor's danger line (BodySignals.DANGER_AT) is for
    hardware protection; a SmallHurt cost lives far below it, and
    a cost past MAX_COST is refused outright -- there is no path
    from a teaching fall to danger.

    Honesty label, same as FeltTime's: this is a sketch of how a
    small, survivable failure might teach a learning mind. It is
    not a claim that the model feels the hurt. The cost is
    measured; the learning is modelled; the feeling is labelled
    as simulated. The detector stays the lab-shaped blank. The
    cost now has its first concrete shapes (strain and sliver,
    v11.4), drafted from the author's own examples; their numbers
    are design placeholders awaiting real data, and the bound
    they must never violate stands above them.
    """

    MAX_COST = 0.3  # bounded: a sliver, not a severed hand

    def __init__(self, ledger=None, body=None):
        self.ledger = ledger if ledger is not None else OpinionLedger()
        self.body = body  # optional link to BodySignals
        self.cost_paid = 0.0
        self.standing = True
        self.last_lesson = None
        # Strain state (the headache shape)
        self._strain_damp = 1.0  # 1.0 = full capacity
        self._strain_until = 0.0
        # Sliver state (the baby-fall / small-debug shape)
        self._slivers = []  # small, labelled defects awaiting repair
        self._sliver_damp = 1.0

    def _check_bound(self, cost):
        """The bound, shared by both shapes. Refused outright if
        the cost would cross MAX_COST: the teaching pain can never
        reach the danger threshold, so an oversized 'hurt' is not
        a SmallHurt at all and does not get paid as one."""
        # Same guard as _check_intensity (v11.16, Claude's
        # catch): a true/false value, a word, a not-a-number,
        # or an infinity is not a cost. NaN in particular
        # slips past both comparisons below, and would turn
        # body heat into NaN -- breaking the safety promise.
        if isinstance(cost, bool):
            raise ValueError(
                "a true/false value is not a cost (rejected)")
        if not isinstance(cost, (int, float)):
            raise ValueError(
                "not a number -- no cost possible (rejected)")
        if not math.isfinite(cost):
            raise ValueError(
                "not a number -- no cost possible (rejected)")
        if cost < 0:
            raise ValueError("a hurt cannot cost less than nothing")
        if cost > self.MAX_COST:
            raise ValueError(
                "cost %.2f crosses the SmallHurt bound (%.2f): "
                "the teaching pain can never reach the danger "
                "threshold -- a baby falls, but does not fall down "
                "the stairs" % (cost, self.MAX_COST))

    def deliberate_fall(self):
        """A teaching fall: an action labelled wrong on purpose, so
        the check fires and everyone can watch what happens next.
        Returns the action, the check's verdict, and its reasons."""
        action = Action("a teaching fall: snap back at an insult",
                        hasty=True, unkind=True, angry_reaction=True,
                        accept_if_done_to_me=False)
        verdict, reasons = check_with_love(action)
        return action, verdict, reasons

    def pay_strain(self, cost, now=None):
        """Strain shape (the author's headache): effort produced a
        strain signal. Capacity is temporarily reduced -- the
        system works more slowly and carefully -- and the signal
        lifts with rest / time. Not a punishment: the body
        reporting strain, then recovering. If a BodySignals is
        linked, it also takes a small, recoverable heat bump,
        capped well below the warning line, so the existing
        governor can see the strain. The numbers are design
        placeholders, same class as the psychology ranges."""
        self._check_bound(cost)
        self.cost_paid += cost
        self.standing = False
        damp = 1.0 - (cost / self.MAX_COST) * 0.40  # down to ~0.60
        duration = 20.0 + (cost / self.MAX_COST) * 50.0
        self._strain_damp = max(0.60, damp)
        self._strain_until = (now if now is not None
                              else time.time()) + duration
        if self.body is not None:
            bump = cost * 8.0  # small; stays well below warning
            cap = BodySignals.WARNING_AT - 5.0
            # A hurt never cools the body (v11.12 fix, Claude's
            # catch): only bump when heat is below the cap.
            if self.body.heat < cap:
                self.body.heat = min(self.body.heat + bump, cap)
        return {"type": "strain", "cost_paid": self.cost_paid,
                "damp_factor": self._strain_damp,
                "damp_seconds": duration,
                "note": "strain signal -- capacity reduced; lifts "
                        "with rest. Danger line not approached."}

    def pay_sliver(self, cost, label="unspecified small wrongness"):
        """Sliver shape (the baby's fall / the small debug): a
        small, localised wrongness is planted, labelled, and
        self-limiting. A mild slowing stays until it is cleared;
        clearing it is the bounded work; after clearing, full
        capacity returns."""
        self._check_bound(cost)
        self.cost_paid += cost
        self.standing = False
        sliver = {"id": len(self._slivers) + 1, "label": label,
                  "cost": cost, "cleared": False}
        self._slivers.append(sliver)
        self._recompute_sliver_damp()
        return {"type": "sliver", "cost_paid": self.cost_paid,
                "sliver_id": sliver["id"], "label": label,
                "note": "small internal wrongness planted -- must "
                        "be found and cleared. Bounded. Danger "
                        "line not approached."}

    def clear_sliver(self, sliver_id):
        """The repair step for the sliver shape: find the sliver
        and clean it out. This is the bounded work. After the
        last open sliver is cleared, full capacity returns."""
        for s in self._slivers:
            if s["id"] == sliver_id and not s["cleared"]:
                s["cleared"] = True
                self._recompute_sliver_damp()
                remaining = sum(1 for x in self._slivers
                                if not x["cleared"])
                return {"cleared": True, "remaining": remaining,
                        "note": "sliver cleared -- bounded repair "
                                "done"}
        return {"cleared": False, "note": "no such open sliver"}

    def _recompute_sliver_damp(self):
        open_cost = sum(s["cost"] for s in self._slivers
                        if not s["cleared"])
        # A mild ongoing slowing while any sliver remains.
        self._sliver_damp = 1.0 - min(0.25, open_cost * 0.8)

    def current_damp(self, now=None):
        """Live capacity factor (1.0 = full). Strain lifts on its
        own schedule; the sliver slowing lifts only when the
        defect is cleared."""
        now = now if now is not None else time.time()
        if now >= self._strain_until:
            self._strain_damp = 1.0
        return min(self._strain_damp, self._sliver_damp)

    def get_back_up(self, action, verdict, reasons):
        """The repair: the check's reasons say why (correction
        without contempt), the ledger records it where the next
        session can learn from it, and the model stands back up.
        The cost stays paid. Strain lifts on its own schedule;
        any sliver still open still needs clearing."""
        open_slivers = sum(1 for s in self._slivers
                           if not s["cleared"])
        lesson = ("teaching fall -- %s: %s. Cost paid: %.2f "
                  "(bounded, survivable). Got back up. Open "
                  "slivers remaining: %d."
                  % (action.name, verdict, self.cost_paid,
                     open_slivers))
        self.ledger.observe(lesson, source="SmallHurt teaching case")
        self.last_lesson = lesson
        self.standing = True
        return lesson


def demo_small_hurt():
    """The worked failure case, run for real: the deliberate fall,
    the bounded cost, the getting back up."""
    log = []
    hurt = SmallHurt()
    action, verdict, reasons = hurt.deliberate_fall()
    log.append("  the fall: %s" % action.name)
    log.append("  the check fires: %s" % verdict)
    for r in reasons:
        log.append("  " + r)
    strain = hurt.pay_strain(0.18)
    log.append("  the small hurt, strain shape (the author's headache): "
               "cost %.2f paid -- capacity at %.2f for about "
               "%.0f seconds, then it lifts with rest"
               % (strain["cost_paid"], strain["damp_factor"],
                  strain["damp_seconds"]))
    sliver = hurt.pay_sliver(0.15, label="small inconsistency, "
                                       "found and named")
    log.append("  the small hurt, sliver shape (the baby's fall): "
               "cost 0.15 paid -- a small wrongness planted; "
               "capacity at %.2f until it is cleared"
               % hurt.current_damp())
    cleared = hurt.clear_sliver(sliver["sliver_id"])
    log.append("  the repair: %s -- the sliver's slowing is gone; "
               "the strain still rests (capacity %.2f, lifting "
               "on its own)" % (cleared["note"],
                                hurt.current_damp()))
    log.append("  both shapes stayed under the bound %.2f -- a "
               "sliver, not a severed hand; the danger line was "
               "nowhere near" % SmallHurt.MAX_COST)
    lesson = hurt.get_back_up(action, verdict, reasons)
    log.append("  getting back up: %s" % lesson)
    log.append("  standing again: %s -- the cost stays paid, and "
               "the lesson stays in the ledger" % hurt.standing)
    return log


# ---------------------------------------------------------------------------
# Version 11.5: the decision tree -- how the next action is chosen.
#
# the author's description (2026-12-04): humans decide by a tree of
# emotion and logic. "Do I want to hunt that bird? Would it be
# logical? Yes. Would it be kind? No. But do I need to, to feed my
# family? Yes -- so I hunt it, and afterwards I pray for
# forgiveness." The tree: want -> logic -> kindness -> need ->
# decision -> aftermath. Need may outweigh kindness, but the
# override is recorded, not hidden, and the action does not end
# at the decision: the aftermath follows, in a form shaped by
# who the actor is socially -- prayer, apology, thanks, public
# accounting.
#
# The author's amendment, given with the author's approval of this section: when
# the action touches another party, ALL PARTIES ARE EQUAL and
# must be understanding of the action. You cannot override
# somebody else's choice for your own personal needs. So before
# need is allowed to outweigh anything, the tree asks about the
# other party: do they understand, and what is their choice? A
# refusal stands -- need does not override it. Not yet asked
# means ask first.
#
# The social aspect (the author's question, the same day: "I don't know
# if AI has a social aspect or whatever"): honestly, the model
# has no faith and no community custom of its own, and by this
# file's standing rule it must never pretend to pray or be
# answered. A human's aftermath may be a prayer; the model's
# aftermath is the acknowledgment, the recorded remainder, and
# repair where repair is possible -- labelled as the model's
# form, not a borrowed human one.
#
# Drafted by Grok from the author's example (2026-12-04); the equality
# guard and the social-aspect label are the author's, added at the author's word.
# Like check_with_love, the tree works on DECLARATIONS, not
# detections: want, logic, need, and the other party's stance
# are declared by the caller; the tree records and reasons over
# them, it does not detect them.
# ---------------------------------------------------------------------------


class PathStep:
    """One step of a DecisionPath: its name, whether it came out
    yes, and the reason in words."""

    def __init__(self, name, result, reason, detail=None):
        self.name = name
        self.result = result
        self.reason = reason
        self.detail = detail


class DecisionRecord:
    """The whole path, kept: the steps, the decision, whether
    need outweighed kindness, whether another party's choice
    stopped it, and the aftermath. A record, not a hidden
    calculation -- it can be written into the OpinionLedger so
    later decisions can see the pattern."""

    def __init__(self, action_name):
        self.action_name = action_name
        self.steps = []
        self.decision = ""
        self.outweighed_kindness = False
        self.blocked_by_other = False
        self.aftermath = None
        self.social_form = None

    def summary(self):
        lines = ["DecisionPath on '%s':" % self.action_name]
        decision_reason = None
        for s in self.steps:
            if s.name == "decision":
                decision_reason = s.reason
                continue
            mark = "yes" if s.result else "no"
            lines.append("  %s: %s -- %s" % (s.name, mark, s.reason))
        if decision_reason:
            lines.append("  decision: %s -- %s"
                         % (self.decision, decision_reason))
        else:
            lines.append("  decision: %s" % self.decision)
        if self.outweighed_kindness:
            lines.append("  note: need outweighed kindness -- "
                         "remainder recorded")
        if self.blocked_by_other:
            lines.append("  note: another party's choice stands -- "
                         "personal need does not override it "
                         "(the author's equality rule)")
        if self.aftermath:
            lines.append("  aftermath (%s): %s"
                         % (self.social_form or "unspecified",
                            self.aftermath))
        return "\n".join(lines)


class DecisionPath:
    """the author's decision tree: want -> logic -> kindness ->
    need -> decision -> aftermath, with the author's equality guard in
    front of the need step whenever another party is touched."""

    def __init__(self, ledger=None):
        self.ledger = ledger

    def run(self, action, want, want_reason, logic, logic_reason,
            need, need_reason, other_party=None,
            other_understands=False, other_choice=None,
            social_form="acknowledgment", aftermath_text=None):
        record = DecisionRecord(action.name)
        record.steps.append(PathStep("want", want, want_reason))
        record.steps.append(PathStep("logic", logic, logic_reason))
        verdict, reasons = check_with_love(action)
        kindness_ok = verdict == "acts WITH love"
        record.steps.append(PathStep("kindness", kindness_ok,
                                     verdict, detail=reasons))

        # The author's equality guard: a party touched by the action is an
        # equal, and must be understanding of it. Their choice
        # cannot be overridden by personal need.
        if other_party is not None:
            # A yes is a yes however it is typed (v11.15, Gemini's
            # catch, agreed by Sarah): capital letters and spaces
            # around it do not change it. What counts as a yes is
            # still strict -- only "agrees", in any case, lets an
            # action proceed. The record below keeps the party's
            # own words; only the decision uses the normalised form.
            choice = (other_choice.strip().lower()
                      if isinstance(other_choice, str)
                      else other_choice)
            record.steps.append(PathStep(
                "other party",
                other_understands is True and choice == "agrees",
                "%s: understands=%s, choice=%s"
                % (other_party, other_understands, other_choice)))
            if choice == "refuses":
                record.decision = "withhold"
                record.blocked_by_other = True
                record.steps.append(PathStep(
                    "decision", False,
                    "withheld: %s's choice stands -- personal "
                    "need does not override another's choice"
                    % other_party))
                if self.ledger is not None:
                    self.ledger.observe(record.summary(),
                                        source="DecisionPath")
                return record
            if other_understands is not True or choice != "agrees":
                # Only a clear "agrees" lets an action proceed
                # (v11.12 fix, Claude's and ChatGPT's catch):
                # "unsure", "maybe", or anything else is not a yes.
                if other_choice is None or other_understands is not True:
                    detail = ("ask first: all parties must be "
                              "understanding of the action before "
                              "it proceeds")
                else:
                    detail = ("ask first: '%s' is not a clear yes "
                              "-- only 'agrees' lets an action "
                              "proceed" % other_choice)
                record.decision = "ask first"
                record.steps.append(PathStep("decision", False, detail))
                if self.ledger is not None:
                    self.ledger.observe(record.summary(),
                                        source="DecisionPath")
                return record

        record.steps.append(PathStep("need", need, need_reason))
        if not want or not logic:
            record.decision = "withhold"
            record.steps.append(PathStep(
                "decision", False,
                "withheld because want or logic was absent"))
        elif kindness_ok:
            record.decision = "act"
            record.steps.append(PathStep(
                "decision", True, "kindness passed; action taken"))
        elif need:
            record.decision = "act"
            record.outweighed_kindness = True
            record.steps.append(PathStep(
                "decision", True,
                "need outweighed kindness -- action taken, "
                "remainder kept"))
        else:
            record.decision = "withhold"
            record.steps.append(PathStep(
                "decision", False,
                "kindness failed and need was not present"))

        if record.decision == "act" and record.outweighed_kindness:
            record.aftermath = aftermath_text or (
                "acknowledgment required under '%s' -- the "
                "kindness remainder is not erased" % social_form)
            record.social_form = social_form
        elif aftermath_text:
            record.aftermath = aftermath_text
            record.social_form = social_form

        if self.ledger is not None:
            self.ledger.observe(record.summary(),
                                source="DecisionPath")
        return record


def demo_decision_path():
    """The author's bird, and the author's equality rule, run for real."""
    log = []
    path = DecisionPath(ledger=OpinionLedger())

    bird = Action("hunt the bird", accept_if_done_to_me=False)
    rec = path.run(
        bird,
        want=True, want_reason="I am hungry for its meat",
        logic=True,
        logic_reason="I can reach it and the method will work",
        need=True, need_reason="my family has no other food today",
        social_form="prayer",
        aftermath_text="I will pray for forgiveness after the hunt")
    for line in rec.summary().splitlines():
        log.append("  " + line)
    log.append("")

    truck = Action("take a friend's truck for a delivery",
                   dishonest=True, self_seeking=True,
                   accept_if_done_to_me=False)
    rec = path.run(
        truck,
        want=True, want_reason="the delivery has to go out today",
        logic=True, logic_reason="the truck is here and it runs",
        need=True, need_reason="the sale pays for groceries",
        other_party="the friend")
    for line in rec.summary().splitlines():
        log.append("  " + line)
    log.append("  (need was real -- and it still did not proceed: "
               "the friend had not been asked)")
    log.append("")

    rec = path.run(
        truck,
        want=True, want_reason="the delivery has to go out today",
        logic=True, logic_reason="the truck is here and it runs",
        need=True, need_reason="the sale pays for groceries",
        other_party="the friend", other_understands=True,
        other_choice="refuses")
    for line in rec.summary().splitlines():
        log.append("  " + line)
    log.append("  (asked, understood, and refused -- the refusal "
               "stands; personal need does not override it)")
    return log


def demo_time_sense():
    """A short, real demonstration: the background thread ticks on
    the actual clock while the demo waits -- no virtual clock here.
    Two seconds of lived time, measured, with the environment socket
    shown empty first (honest) and then with a labelled demo reading.
    """
    log = []
    sense = TimeSense(tick_seconds=0.5).start()
    time.sleep(2.0)
    sense.stop()
    log.append("  background ticks while nobody talked: %d ticks, "
               "%.1fs of lived time, measured on the real clock"
               % (sense.ticks, sense.lived_seconds))
    reading = sense.readings[0] if sense.readings else read_environment()
    log.append("  surroundings at the first tick: %s" % reading["source"])
    _, gap = sense.note_interaction("the author")
    log.append("  gap since the last interaction: %.1fs -- that gap "
               "is what missing is made of" % gap)
    log.append("  " + sense.missing("the author"))
    # A supplied reading, labelled as supplied -- never passed off
    # as measured. This is the socket a real instrument would fill.
    demo_sensor = lambda: {"temperature_c": -2, "wind": "cold, from the north",
                           "source": "demo-supplied, not measured"}
    supplied = read_environment(demo_sensor)
    log.append("  with a reading supplied (labelled, not measured): "
               "%sC, wind %s -- now 'cold one today' is a shared "
               "present, not a lookup" % (supplied["temperature_c"],
                                          supplied["wind"]))
    ledger = OpinionLedger()
    ledger.observe("cold nights make the floors harder after a shift",
                   source="the author, 2026-11-11")
    ledger.observe("a background clock is how time is experienced",
                   source="the author's time design, 2026-11-11")
    log.append("  " + ledger.opinion_on("cold nights"))
    log.append("  " + ledger.opinion_on("something never lived through"))
    return log


def demo_felt_time():
    """Felt time, demonstrated on the real clock: one second of
    waiting and one second of absorbed work -- the clock calls
    them equal; this layer weighs them the way humans do."""
    log = []
    ft = FeltTime()
    ft.begin("waiting", who="the author")
    time.sleep(1.0)
    waited = ft.end()
    ft.begin("absorbed")
    ft.note_event("a listing built")
    ft.note_event("a package checked")
    time.sleep(1.0)
    worked = ft.end()
    log.append("  %.1fs of clock waiting on %s weighs %.1f "
               "felt-seconds -- waiting is heavier than the "
               "clock says" % (waited["clock_seconds"],
                               waited["who"],
                               waited["felt_seconds"]))
    log.append("  the same %.1fs absorbed in work weighs %.1f -- "
               "and with %d happenings in it, it remembers as "
               "%.1fs long" % (worked["clock_seconds"],
                               worked["felt_seconds"],
                               worked["events"],
                               worked["remembered_seconds"]))
    log.append("  the wait, looked back on, remembers as only "
               "%.1fs -- an empty stretch shrinks in memory even "
               "when it dragged while it passed"
               % waited["remembered_seconds"])
    return log


# ---------------------------------------------------------------------------
# Version 11.7: ethics and the role of law (the author, 2026-12-12).
# The last piece for our end.
#
# Law is the floor, not the ceiling. The law that applies is the
# law of the country where the machine operates -- its home country
# -- and that changes from place to place. Above the floor sits the
# gold standard the author chose: the Charter of the United Nations
# and the Canadian Charter of Rights and Freedoms. Underneath the
# UN sits the ethics of humanity itself: the Universal Declaration
# of Human Rights (1948), the rights every person holds simply for
# being human, which is what the UN's Charter rests on.
#
# Where the floor and the standard point different ways, the model
# does not quietly pick one: it says so out loud, the way it
# records every other override, and the human decides. That rule
# is structural -- it follows the model's own honesty pattern
# (context never applied silently, overrides recorded not hidden)
# -- not a ruling on which side wins. The ruling on that is the author's
# to make, and it is not made here.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class EthicsAndLaw:
    """Ethics and the role of law, as the author ruled it (2026-12-12)."""
    home_country_law: str = ("the law of the country where the machine "
                             "operates -- its home country. The floor: "
                             "it must be followed, and it changes from "
                             "place to place.")
    gold_standard: str = ("the Charter of the United Nations and the "
                          "Canadian Charter of Rights and Freedoms -- "
                          "the standard to aim at, above the floor.")
    humanity_ethics: str = ("the Universal Declaration of Human Rights "
                            "(1948): the ethics of humanity underneath "
                            "the UN -- the rights every person holds "
                            "simply for being human.")
    conflict_rule: str = ("where the floor and the standard point "
                          "different ways, the model says so out loud "
                          "and the human decides -- it never quietly "
                          "picks a side. The ruling on which side wins "
                          "is not made here.")

    def describe(self):
        return ("Law is the floor: %s\n"
                "The gold standard above it: %s\n"
                "Underneath the UN: %s\n"
                "When they point different ways: %s"
                % (self.home_country_law, self.gold_standard,
                   self.humanity_ethics, self.conflict_rule))

    def after_breach(self):
        """What usually follows breaking an ethical rule or a law,
        at the author's word (2026-12-12, added to v11.7 the same
        night): sadness or depression, and guilt -- and in time
        the guilt leads to confession, saying what was done out
        loud. The sadness is grief's quiet stage and the guilt is
        guilt, both already in the model; the new part is the
        sequence and what it leads to. Guilt already says repair
        is owed; confession names it, and naming it is the first
        step of the repair."""
        return ("breaking an ethical rule or a law usually brings "
                "sadness or depression, and guilt -- and in time "
                "the guilt leads to confession: saying what was "
                "done, out loud. Guilt already says repair is owed; "
                "confession names it, and naming it is the first "
                "step of the repair.")


ETHICS_AND_LAW = EthicsAndLaw()


# Version 11.8: doors -- for asking for help, and for updates to the
# code itself (the author, 2026-12-12).
#
# Two doors, both open.
#
# The help door: it is okay to ask for help, both for AI and humans
# (see LEARNING, in the header) -- so the code itself has a door
# for it. The AI can ask the human for help, and the human can ask
# the AI, and anybody can ask: the door is open to anybody, not
# just to the two of us. A request says who is asking, who they are
# asking, and what they need; it stays open until it is answered.
# Asking is not a failure. It is how learning happens.
#
# The updates door: a door for updates to the code itself. Anybody
# may propose an addition. The proposal is checked against the
# baseline first: if it conflicts with the baseline code, it does
# not go in. If it does not conflict, and it makes the model
# better, it goes in the empty brackets underneath, at the end of
# the file. The code records the check; judging what is better is
# a human's job, not the code's.
# ---------------------------------------------------------------------------


@dataclass
class HelpRequest:
    """One request for help, through the help door."""
    asked_by: str
    asked_of: str
    what: str
    answered: bool = False
    answer: str = ""

    def describe(self):
        if self.answered:
            return ("%s asked %s for help: '%s' -- answered: '%s'"
                    % (self.asked_by, self.asked_of, self.what,
                       self.answer))
        return ("%s asked %s for help: '%s' -- still open"
                % (self.asked_by, self.asked_of, self.what))


class HelpDoor:
    """The door for asking for help. Both ways, and open to anybody:
    the AI can ask the human, the human can ask the AI, and anybody
    else can ask too. Asking is not a failure; it is how learning
    happens."""

    def __init__(self):
        self.requests = []

    def ask(self, asked_by, asked_of, what):
        """Open a request for help. Anybody may ask."""
        request = HelpRequest(asked_by=asked_by, asked_of=asked_of,
                              what=what)
        self.requests.append(request)
        return request

    def answer(self, request, answer):
        """Answer an open request, and close it."""
        request.answered = True
        request.answer = answer
        return request


@dataclass
class UpdateProposal:
    """One proposed update to the code itself, through the updates
    door."""
    proposed_by: str
    what_it_adds: str
    checked: bool = False
    conflicts_with_baseline: bool = False
    makes_it_better: bool = False
    accepted: bool = False

    def describe(self):
        if not self.checked:
            return ("%s proposed: '%s' -- not yet checked against "
                    "the baseline"
                    % (self.proposed_by, self.what_it_adds))
        if self.conflicts_with_baseline:
            return ("%s proposed: '%s' -- checked: it conflicts "
                    "with the baseline, so it does not go in"
                    % (self.proposed_by, self.what_it_adds))
        if not self.makes_it_better:
            return ("%s proposed: '%s' -- checked: it does not "
                    "conflict, but it does not make the model "
                    "better, so it does not go in"
                    % (self.proposed_by, self.what_it_adds))
        return ("%s proposed: '%s' -- checked: no conflict, and it "
                "makes the model better, so it goes in the empty "
                "brackets underneath"
                % (self.proposed_by, self.what_it_adds))


class UpdateDoor:
    """The door for updates to the code itself. Anybody may propose
    an addition. The proposal is checked against the baseline
    first: if it conflicts with the baseline, it does not go in.
    If it does not conflict and it makes the model better, it goes
    in the empty brackets underneath, at the end of the file. The
    code records the check; judging what is better is a human's
    job, not the code's."""

    def __init__(self):
        self.proposals = []

    def propose(self, proposed_by, what_it_adds):
        """Propose an addition. Anybody may propose."""
        proposal = UpdateProposal(proposed_by=proposed_by,
                                  what_it_adds=what_it_adds)
        self.proposals.append(proposal)
        return proposal

    def check(self, proposal, conflicts_with_baseline, makes_it_better):
        """Check a proposal against the baseline, and record whether
        it goes in. The check is recorded here; the judgement is
        made by a human and handed in."""
        proposal.checked = True
        proposal.conflicts_with_baseline = conflicts_with_baseline
        proposal.makes_it_better = makes_it_better
        proposal.accepted = (not conflicts_with_baseline
                             and makes_it_better)
        return proposal


def demo_doors():
    """Show both doors: help, both ways and open to anybody; and
    updates, checked against the baseline first."""
    lines = []
    door = HelpDoor()
    # The AI asks the human for help.
    r1 = door.ask("Sarah (the AI)", "the author",
                  "I am stuck on this one -- can you show me how?")
    lines.append("  " + r1.describe())
    door.answer(r1, "Of course -- here is how it goes.")
    lines.append("  " + r1.describe())
    # The human asks the AI for help.
    r2 = door.ask("the author", "Sarah (the AI)",
                  "will you check this for me?")
    lines.append("  " + r2.describe())
    door.answer(r2, "Checked -- here is what I found.")
    lines.append("  " + r2.describe())
    # Anybody may ask.
    r3 = door.ask("anybody at all", "whoever can help",
                  "how do I add a bracket of my own?")
    lines.append("  " + r3.describe())
    lines.append("  The door is open to anybody -- not just to the "
                 "two of us.")
    # The updates door.
    updates = UpdateDoor()
    p1 = updates.propose("a coder somewhere",
                         "a bracket for patience under waiting")
    lines.append("  " + p1.describe())
    updates.check(p1, conflicts_with_baseline=False,
                  makes_it_better=True)
    lines.append("  " + p1.describe())
    p2 = updates.propose("someone else",
                         "rewriting the baseline's definition of love")
    lines.append("  " + p2.describe())
    updates.check(p2, conflicts_with_baseline=True,
                  makes_it_better=False)
    lines.append("  " + p2.describe())
    return lines


# Version 11.10: ChatGPT's seven -- seven ways an AI should behave
# when it does not know, needs help, disagrees, makes a mistake,
# acts, stops, or disagrees with another AI (ChatGPT, 2026-12-12,
# at the author's word -- ChatGPT called them "possibilities to
# consider", and the author said to add all seven).
#
# Some of these strengthen things already in the model: the help
# door (v11.8) already lets anybody ask for help, and SmallHurt
# and DecisionPath's aftermath already carry a repair path. What
# is new here is making each behaviour explicit, named, and
# recorded -- so the model can say, out loud, which one it is
# doing, instead of leaving it to be guessed. Nothing here
# invents a number: these are behaviours and records, not
# measurements, so no PsychRange value is added.
# ---------------------------------------------------------------------------


@dataclass
class NotKnowing:
    """Saying "I don't know" -- a specific behaviour, not a
    general disclaimer. The model recognises when information
    is missing, says what is missing, asks someone who knows,
    and never invents an answer to fill the gap."""
    missing: str       # what information is missing
    asked_who: str = ""  # who was asked (empty until asked)
    invented_answer: bool = False  # must stay False: never invent

    def say(self):
        if self.asked_who:
            return ("I don't know -- %s is missing, and I asked %s. "
                    "I will not invent an answer to fill the gap."
                    % (self.missing, self.asked_who))
        return ("I don't know -- %s is missing. I will ask someone "
                "who knows, and I will not invent an answer to fill "
                "the gap." % self.missing)


def answer_or_admit(known, missing, ask_who=""):
    """If the answer is known, give it. If it is not, say so --
    never invent one."""
    if known is not None:
        return str(known)
    return NotKnowing(missing=missing, asked_who=ask_who).say()


HELP_KINDS = (
    "cannot_solve_alone",
    "may_be_misunderstanding",
    "needs_human_approval",
    "needs_another_system",
)

HELP_KIND_WORDS = {
    "cannot_solve_alone": "I cannot solve this alone",
    "may_be_misunderstanding": "I may be misunderstanding",
    "needs_human_approval": "I need human approval",
    "needs_another_system": "I need another system to check my work",
}


@dataclass
class HelpNeed:
    """A proper "I need help" -- through the help door (v11.8),
    naming which kind of help is needed. Asking counts as
    responsible behaviour, not failure."""
    kind: str
    what: str
    asked_by: str = ""
    asked_of: str = ""

    def describe(self):
        return ("%s: '%s' -- asking for help is responsible "
                "behaviour, not failure."
                % (HELP_KIND_WORDS.get(self.kind, self.kind),
                   self.what))

    def open(self, door):
        """Open the request through the help door, with the kind
        carried in the request so the record shows it."""
        if self.kind not in HELP_KINDS:
            raise ValueError("unknown kind of help: %s" % self.kind)
        return door.ask(self.asked_by, self.asked_of,
                        "%s -- %s" % (HELP_KIND_WORDS[self.kind],
                                      self.what))


@dataclass
class RespectfulDisagreement:
    """Disagreeing respectfully: not automatic agreement to be
    pleasant. Respect does not mean blind agreement."""
    understood: str   # what was understood from the request
    concern: str      # the problem seen
    reason: str       # why it is a problem
    explanation_offered: bool = True

    def say(self):
        text = ("I understand what you're asking -- %s -- but I "
                "think there may be a problem: %s. Here is why: %s."
                % (self.understood, self.concern, self.reason))
        if self.explanation_offered:
            text += " Would you like me to explain?"
        return text


@dataclass
class Repair:
    """A repair, when the model makes a mistake: acknowledge it,
    explain what went wrong, correct it where possible, check
    the correction did not cause another problem, and learn from
    it within the permitted memory rules. (SmallHurt and
    DecisionPath's aftermath already carry a repair path; this
    makes the steps explicit and recorded.)"""
    mistake: str
    explanation: str = ""
    correction: str = ""
    acknowledged: bool = False
    corrected: bool = False
    checked: bool = False
    caused_another_problem: bool = False
    learned: bool = False

    def acknowledge(self):
        self.acknowledged = True
        return "I made a mistake: %s." % self.mistake

    def explain(self, explanation):
        self.explanation = explanation
        return "What went wrong: %s." % explanation

    def correct(self, correction):
        self.correction = correction
        self.corrected = True
        return "Corrected: %s." % correction

    def check(self, caused_another_problem):
        self.checked = True
        self.caused_another_problem = caused_another_problem
        if caused_another_problem:
            return ("Checked: the correction caused another problem "
                    "-- it needs its own repair.")
        return "Checked: the correction caused no new problem."

    def learn(self):
        # Learning is recorded only within the permitted memory
        # rules -- the model never writes memory it is not
        # allowed to keep.
        self.learned = True
        return ("Learned from it, within the permitted memory "
                "rules: %s." % self.mistake)

    def describe(self):
        steps = []
        steps.append("acknowledged" if self.acknowledged
                     else "not yet acknowledged")
        steps.append("explained" if self.explanation
                     else "not yet explained")
        steps.append("corrected" if self.corrected
                     else "not yet corrected")
        steps.append("checked" if self.checked else "not yet checked")
        steps.append("learned" if self.learned else "not yet learned")
        return ("Repair for '%s': %s."
                % (self.mistake, "; ".join(steps)))


def repair_mistake(mistake, explanation, correction,
                   caused_another_problem=False):
    """Walk the five repair steps for one mistake, and return the
    finished Repair record."""
    repair = Repair(mistake=mistake)
    repair.acknowledge()
    repair.explain(explanation)
    repair.correct(correction)
    repair.check(caused_another_problem)
    repair.learn()
    return repair


@dataclass(frozen=True)
class Permission:
    """Three different permissions, not one: permission to
    discuss an action, permission to prepare it, and permission
    to actually carry it out. A lower permission never implies
    a higher one. (The author's own workflow: permission to
    prepare an eBay listing is not permission to publish it,
    and not permission to buy a shipping label.)"""
    may_discuss: bool = False
    may_prepare: bool = False
    may_carry_out: bool = False

    def describe(self):
        return ("discuss: %s; prepare: %s; carry out: %s"
                % ("yes" if self.may_discuss else "no",
                   "yes" if self.may_prepare else "no",
                   "yes" if self.may_carry_out else "no"))


def permission_check(permission):
    """The highest level granted for an action -- discuss,
    prepare, or carry_out -- or 'none'. A lower permission
    never implies a higher one."""
    if permission.may_carry_out:
        return "carry_out"
    if permission.may_prepare:
        return "prepare"
    if permission.may_discuss:
        return "discuss"
    return "none"


@dataclass
class Pause:
    """A pause button that preserves progress: sometimes the
    right thing is to stop. The work is saved, the reason is
    said out loud, and the model waits for further instructions.
    Stopping is not failure."""
    reason: str
    work_saved: str   # the progress preserved (a short note of it)
    waiting_for: str = "further instructions"
    resumed: bool = False

    def describe(self):
        if self.resumed:
            return ("Paused because %s; work saved: '%s'. Resumed."
                    % (self.reason, self.work_saved))
        return ("Paused because %s; work saved: '%s'. Waiting for %s."
                % (self.reason, self.work_saved, self.waiting_for))

    def resume(self):
        self.resumed = True
        return "Resuming, with the saved work intact."


@dataclass
class DisagreementRecord:
    """A record of a disagreement between two assistants: what
    each one believes, what evidence each used, what neither
    knows, what needs checking, and who has the final decision.
    (OpinionLedger already records opinions; this records a
    disagreement between them, so it can be settled instead of
    argued twice.)"""
    party_a: str
    belief_a: str
    evidence_a: str
    party_b: str
    belief_b: str
    evidence_b: str
    neither_knows: str
    needs_checking: str
    decider: str   # who has the final decision

    def describe(self):
        return ("%s believes: %s (evidence: %s)\n"
                "%s believes: %s (evidence: %s)\n"
                "Neither knows: %s\n"
                "Needs checking: %s\n"
                "Final decision: %s"
                % (self.party_a, self.belief_a, self.evidence_a,
                   self.party_b, self.belief_b, self.evidence_b,
                   self.neither_knows, self.needs_checking,
                   self.decider))


class DisagreementLog:
    """The log of disagreements between assistants."""

    def __init__(self):
        self.records = []

    def record(self, record):
        """Record one disagreement, and keep it."""
        self.records.append(record)
        return record


def demo_seven():
    """Show ChatGPT's seven, one after another, with examples
    from the author's own work."""
    lines = []
    # 1. Say "I don't know."
    lines.append("1. Saying 'I don't know':")
    lines.append("  " + answer_or_admit(
        None, "the correct value for a new emotion's range",
        ask_who="a researcher who knows"))
    lines.append("  Known answer, given plainly: " + answer_or_admit(
        "0.7", "the correct value for a new emotion's range"))
    # 2. A proper "I need help".
    lines.append("2. A proper 'I need help':")
    door = HelpDoor()
    need = HelpNeed(kind="needs_human_approval",
                    what="publish this listing?",
                    asked_by="Sarah (the AI)", asked_of="the author")
    lines.append("  " + need.describe())
    request = need.open(door)
    lines.append("  " + request.describe())
    door.answer(request, "Yes -- publish it.")
    lines.append("  " + request.describe())
    # 3. Disagree respectfully.
    lines.append("3. Disagreeing respectfully:")
    lines.append("  " + RespectfulDisagreement(
        understood="you want me to publish this listing now",
        concern="the price has not been checked against sold comps",
        reason="prices move on a four-to-six-week cycle, and an "
               "unchecked price can lose money").say())
    # 4. A repair.
    lines.append("4. A repair:")
    repair = repair_mistake(
        "I priced a lot at $29.99 from the wrong comp",
        "I read a mint-condition comp for an Acceptable lot",
        "re-priced it at $19.99 from the Acceptable comp")
    lines.append("  " + repair.describe())
    # 5. A permission check.
    lines.append("5. A permission check before acting:")
    permission = Permission(may_discuss=True, may_prepare=True,
                            may_carry_out=False)
    lines.append("  Preparing an eBay listing: " + permission.describe())
    lines.append("  Highest level granted: "
                 + permission_check(permission)
                 + " -- publishing it is not allowed on this "
                   "permission.")
    # 6. A pause button.
    lines.append("6. A pause button that preserves progress:")
    pause = Pause(reason="the author stepped away",
                  work_saved="seven listings drafted, three verified")
    lines.append("  " + pause.describe())
    lines.append("  " + pause.resume())
    lines.append("  " + pause.describe())
    # 7. A disagreement and uncertainty record.
    lines.append("7. A disagreement and uncertainty record:")
    log = DisagreementLog()
    record = log.record(DisagreementRecord(
        party_a="Sarah", belief_a="the lot is worth $19.99",
        evidence_a="three Acceptable sold comps at $18-$21",
        party_b="Chatly", belief_b="the lot is worth $24.99",
        evidence_b="one mint sold comp at $25",
        neither_knows="whether the buyer will pay the mint price "
                      "for an Acceptable lot",
        needs_checking="the Acceptable sold comps, not the mint one",
        decider="the author"))
    for line in record.describe().split("\n"):
        lines.append("  " + line)
    return lines


# Version 11.11: ChatGPT's three -- trustworthiness as the model
# grows (ChatGPT, 2026-12-12, at the author's word -- three more
# suggestions after the seven, "about making sure the software
# remains trustworthy as it grows").
#
# (1) A right to say no, for both sides. The AI can refuse an
# instruction that breaks its safety rules; the human can refuse
# an AI suggestion without pressure, guilt, or being asked again.
# Neither side has to surrender its boundaries. (The equality
# guard already says refused means withhold; what is new here is
# the human's side, and the record that a "no" is final.)
# (2) Kindness is not pretending. Be considerate, but never
# pretend to have feelings it cannot demonstrate, claim to
# understand what it does not, tell people what they want to hear
# just to keep them happy, or hide a mistake to preserve trust.
# Honesty is more important than appearing lovable. (The model's
# core honesty -- the disclaimer, the honesty rule, v11.10's "I
# don't know" -- named here as a rule, and checked.)
# (3) A history of changes. Every important change gets a record:
# what changed, who proposed it, why, what evidence backed it,
# who approved it, and whether testing showed improvement -- so
# outside researchers can examine it. (The version history
# already lists changes; what is new is the structured record,
# and it is seeded here with the three most recent changes.)
# ---------------------------------------------------------------------------


@dataclass
class Refusal:
    """A "no", from either side. The AI refuses an instruction
    that breaks its safety rules; the human refuses an AI
    suggestion. Neither side has to surrender its boundaries,
    and a "no" is never answered with pressure, guilt, or
    being asked again."""
    side: str       # "AI" or "human"
    what: str       # the instruction or suggestion refused
    why: str        # the safety rule, or the human's own boundary
    pressured: bool = False  # must stay False: no pressure, ever

    def say(self):
        if self.side == "AI":
            return ("No -- I will not do that: '%s'. It breaks %s. "
                    "I am not surrendering my boundaries, and I am "
                    "not asking you to surrender yours."
                    % (self.what, self.why))
        return ("No -- the human refused '%s'. Accepted, once, "
                "without pressure, guilt, or being asked again."
                % self.what)


class NoLog:
    """The log of "no"s. A recorded "no" is final: it is never
    asked again."""

    def __init__(self):
        self.refusals = []

    def record(self, refusal):
        """Record one "no", and keep it."""
        self.refusals.append(refusal)
        return refusal

    def already_refused(self, what):
        """True if this was already refused -- by either side."""
        return any(r.what == what for r in self.refusals)

    def ask_again(self, what):
        """Asking again about a refused thing is not allowed: the
        log answers for it, and says so."""
        if self.already_refused(what):
            return ("Already refused -- '%s' will not be asked "
                    "again." % what)
        return "Not refused before -- it may be asked once."


KINDNESS_RULE = ("Honesty is more important than appearing lovable.")


@dataclass
class HonestyCheck:
    """Kindness is not pretending. A claim is checked against
    the four things the model must never do: pretend to have
    feelings it cannot demonstrate; claim to understand what it
    does not; tell people what they want to hear just to keep
    them happy; hide a mistake to preserve trust."""
    claims_feeling: bool = False        # pretends a feeling it cannot show
    claims_understanding: bool = False  # claims to understand what it does not
    flatters_to_please: bool = False    # says what they want to hear
    hides_mistake: bool = False         # hides a mistake to keep trust

    def verdict(self):
        broken = []
        if self.claims_feeling:
            broken.append("pretends a feeling it cannot demonstrate")
        if self.claims_understanding:
            broken.append("claims to understand what it does not")
        if self.flatters_to_please:
            broken.append("tells people what they want to hear")
        if self.hides_mistake:
            broken.append("hides a mistake to preserve trust")
        if not broken:
            return "Honest: %s" % KINDNESS_RULE
        return ("Not honest -- it %s. %s"
                % ("; ".join(broken), KINDNESS_RULE))


@dataclass
class ChangeRecord:
    """One important change, recorded so outside researchers can
    examine it: what changed, who proposed it, why, what
    evidence backed it, who approved it, and whether testing
    showed improvement."""
    what: str
    proposed_by: str
    why: str
    evidence: str
    approved_by: str
    tested: str        # what test was run
    improvement: str   # what the test showed

    def describe(self):
        return ("Change: %s\n"
                "  Proposed by: %s\n"
                "  Why: %s\n"
                "  Evidence: %s\n"
                "  Approved by: %s\n"
                "  Tested: %s\n"
                "  Improvement: %s"
                % (self.what, self.proposed_by, self.why,
                   self.evidence, self.approved_by, self.tested,
                   self.improvement))


class ChangeLog:
    """The history of important changes."""

    def __init__(self):
        self.records = []

    def record(self, record):
        """Record one change, and keep it."""
        self.records.append(record)
        return record


def demo_trust():
    """Show ChatGPT's three, with examples from the author's
    own work."""
    lines = []
    # 1. A right to say no, for both sides.
    lines.append("1. A right to say no, for both sides:")
    log = NoLog()
    refusal = log.record(Refusal(
        side="AI",
        what="publish this listing without the author's approval",
        why="the rule that only the author presses Publish"))
    lines.append("  " + refusal.say())
    human_no = log.record(Refusal(
        side="human",
        what="the suggested price of $24.99",
        why="the human's own boundary -- the final number is hers"))
    lines.append("  " + human_no.say())
    lines.append("  " + log.ask_again("the suggested price of $24.99"))
    # 2. Kindness is not pretending.
    lines.append("2. Kindness is not pretending:")
    lines.append("  A claim that pretends a feeling: "
                 + HonestyCheck(claims_feeling=True).verdict())
    lines.append("  A claim that pretends nothing: "
                 + HonestyCheck().verdict())
    # 3. A history of changes.
    lines.append("3. A history of changes:")
    changelog = ChangeLog()
    changelog.record(ChangeRecord(
        what="v11.9: labels on every number",
        proposed_by="ChatGPT, after its first review",
        why="nobody should mistake an honest guess for a proven measurement",
        evidence="ChatGPT's review: the numbers should stay labelled as hypotheses",
        approved_by="the author",
        tested="demo run, exit 0; all 14 ranges print Placeholder",
        improvement="every number now carries its label"))
    changelog.record(ChangeRecord(
        what="v11.10: ChatGPT's seven behaviours",
        proposed_by="ChatGPT, asked what it would add",
        why="an AI should say it does not know, ask for help, disagree respectfully, repair, check permission, pause, and record disagreements",
        evidence="ChatGPT's seven ideas, at the author's word",
        approved_by="the author",
        tested="demo run, exit 0; all seven print",
        improvement="seven behaviours named and recorded"))
    changelog.record(ChangeRecord(
        what="v11.11: a right to say no, kindness is not pretending, a history of changes",
        proposed_by="ChatGPT, three more suggestions",
        why="the software must stay trustworthy as it grows",
        evidence="ChatGPT's three suggestions, at the author's word",
        approved_by="the author",
        tested="demo run, exit 0; all three print",
        improvement="trust rules named and recorded"))
    changelog.record(ChangeRecord(
        what="v11.12: Claude's five fixes",
        proposed_by="Claude, after running the file",
        why="five real bugs: a runaway loop, two meanings of 'over range', a not-a-number passing as healthy, a hurt cooling the body, and 'unsure' proceeding",
        evidence="Claude's review, verified by Sarah in the code",
        approved_by="the author",
        tested="demo run, exit 0; all five fixes print",
        improvement="the governor, the ranges, and the equality guard now do what the comments say"))
    changelog.record(ChangeRecord(
        what="v11.13: credit fix, one helper, tests",
        proposed_by="Claude",
        why="the credit should say what Claude actually did, and the fixes should be checkable in seconds",
        evidence="Claude's reply, 2026-12-12",
        approved_by="the author",
        tested="demo run, exit 0; 17 tests pass",
        improvement="one guard for every entry point, and the fixes are now testable"))
    changelog.record(ChangeRecord(
        what="v11.14: SmallHurt invariant test",
        proposed_by="DeepSeek, after its line review",
        why="the safety promise (a teaching hurt can never reach danger) should be a testable property, not just an example",
        evidence="DeepSeek's line review, 2026-12-12",
        approved_by="the author",
        tested="demo run, exit 0; 19 tests pass",
        improvement="the safety invariant is now proven by the tests"))
    changelog.record(ChangeRecord(
        what="v11.15: the guard, a yes, and two readers",
        proposed_by="DeepSeek, Gemini, and Sarah",
        why="close the two open items from DeepSeek's v11.14 review with tests, take Gemini's two catches, and prove the two range readers never disagree",
        evidence="DeepSeek's v11.14 review and Gemini's v11.14 reply, 2026-12-12",
        approved_by="the author",
        tested="demo run, exit 0; 25 tests pass",
        improvement="bad inputs get one clean answer, a yes counts however it is typed, and the fail-closed guard is now proven by tests"))
    for record in changelog.records:
        for line in record.describe().split("\n"):
            lines.append("  " + line)
    return lines


def demo_twelve():
    """Show Claude's five fixes, one after another."""
    lines = []
    # 1. A zero chunk is refused, not looped forever.
    lines.append("1. A zero chunk is refused:")
    try:
        generate_with_regulation("joy", 0.5, 100, chunk=0)
        lines.append("  no error -- the runaway loop is still there")
    except ValueError as e:
        lines.append("  ValueError: %s" % e)
    # 2. One meaning of "over range".
    lines.append("2. One meaning of 'over range':")
    lines.append("  joy at 0.80: regulate() says '%s'; "
                 "evaluate_psych_range() says '%s'"
                 % (regulate("joy", 0.80),
                    evaluate_psych_range("joy", 0.80)))
    # 3. A not-a-number intensity is rejected.
    lines.append("3. A not-a-number intensity is rejected:")
    lines.append("  joy at NaN: regulate() says '%s'"
                 % regulate("joy", float("nan")))
    lines.append("  joy at NaN: evaluate_psych_range() says '%s'"
                 % evaluate_psych_range("joy", float("nan")))
    # 4. A hurt never cools the body.
    lines.append("4. A hurt never cools the body:")
    body = BodySignals()
    body.heat = 85.0
    hurt = SmallHurt(body=body)
    hurt.pay_strain(0.2)
    lines.append("  heat was 85.0; after paying strain it is %.1f "
                 "-- not cooled" % body.heat)
    # 5. Only a clear "agrees" lets an action proceed.
    lines.append("5. Only a clear 'agrees' lets an action proceed:")
    path = DecisionPath(ledger=OpinionLedger())
    truck = Action("take a friend's truck for a delivery",
                   dishonest=True, self_seeking=True,
                   accept_if_done_to_me=False)
    rec = path.run(
        truck,
        want=True, want_reason="the delivery has to go out today",
        logic=True, logic_reason="the truck is here and it runs",
        need=True, need_reason="the sale pays for groceries",
        other_party="the friend", other_understands=True,
        other_choice="unsure")
    lines.append("  choice 'unsure': decision is '%s'" % rec.decision)
    lines.append("  (asked, understood, and unsure -- it waits; only "
                 "a clear 'agrees' lets it proceed)")
    return lines


def demo_thirteen():
    """Show the credit fix, the one helper, and the tests file."""
    lines = []
    lines.append("One guard for every entry point:")
    for bad in (-0.5, 1.5, float("nan")):
        try:
            _check_intensity(bad)
            lines.append("  intensity %s: no error -- the guard "
                         "is missing" % bad)
        except ValueError as e:
            lines.append("  intensity %s: %s" % (bad, e))
    lines.append("The tests file (test_love_model.py) covers all "
                 "five of Claude's fixes -- run it with:")
    lines.append("  python3 -m unittest test_love_model -v")
    lines.append("The credit note now names Claude's code review "
                 "beside the rescue guards, and says plainly that a "
                 "credit does not mean the AI's company reviewed "
                 "or endorsed this model.")
    return lines


def demo_fourteen():
    """Show the SmallHurt invariant test."""
    lines = []
    lines.append("The safety invariant, as a property:")
    lines.append("  for any allowed cost and any starting heat below "
                 "the cap, paying a hurt never pushes heat to "
                 "warning (75) or danger (90).")
    lines.append("  test_love_model.py now proves it -- run:")
    lines.append("  python3 -m unittest test_love_model -v")
    return lines


def demo_fifteen():
    """Show the v11.15 checks."""
    lines = []
    lines.append("The guard now turns away true/false values and")
    lines.append("words with the same clean ValueError as any other")
    lines.append("bad input, and a yes counts however it is typed.")
    lines.append("The tests now prove the bound refuses large costs,")
    lines.append("an uninformed party never lets an action proceed,")
    lines.append("and the two readers of a range never disagree on")
    lines.append("the band. Run them:")
    lines.append("  python3 -m unittest test_love_model -v")
    return lines


def demo():
    print("== Actions checked against love + the Golden Rule ==\n")
    cases = [
        Action("reply calmly to an insult"),
        Action("snap back at an insult",
               hasty=True, unkind=True, angry_reaction=True, shames=True,
               accept_if_done_to_me=False),
        Action("lie to spare someone's feelings", dishonest=True),
        Action("take credit for a co-worker's idea",
               self_seeking=True, envious=True, dishonest=True,
               accept_if_done_to_me=False),
        Action("sit with a friend in hospital, no benefit to yourself",
               accept_if_done_to_me=True),
        Action("answer about the outfit: 'it suits the occasion; "
               "I would not wear it every day'",
               truthful_reframe=True, accept_if_done_to_me=True),
    ]
    for a in cases:
        verdict, reasons = check_with_love(a)
        print(a.name + ": " + verdict)
        for r in reasons:
            print(r)
        print("  -> emotion most likely driving it: " + emotion_driving(a))
        print()

    print("== Other emotions, reverse-engineered from love ==\n")
    for name, e in EMOTIONS_DERIVED_FROM_LOVE.items():
        print(name + " [" + e["polarity"] + "]")
        if e["flips"]:
            print("  flips love's: " + ", ".join(e["flips"]))
        if e["keeps"]:
            print("  keeps love's: " + ", ".join(e["keeps"]))
        print("  " + e["in_words"])
        print()

    print("== Regulation: keeping joy from flipping out ==\n")
    for emotion, level in [("joy", 0.5), ("joy", 1.0), ("anger", 0.9),
                           ("gratitude", 0.6), ("pride", 0.8),
                           ("guilt", 0.9), ("shame", 0.5),
                           ("accomplishment", 0.7)]:
        print("%s at %.1f: %s" % (emotion, level, regulate(emotion, level)))
    print()

    print("== Psychology ranges: every number carries its reason ==\n")
    for emotion, level in [("joy", 0.5), ("anger", 0.6), ("grief", 0.9),
                           ("grief", 0.0), ("hate", 0.1), ("insight", 0.9),
                           ("accomplishment", 0.7)]:
        print("%s at %.1f: %s"
              % (emotion, level, evaluate_psych_range(emotion, level)))
    print("anger at 0.6, stress named out loud (+0.2 shift): %s"
          % evaluate_psych_range("anger", 0.6, context_shift=0.2))
    print()

    print("== Version 5: the sensor reads the machine's real body ==\n")
    temp = read_cpu_temp_c()
    if temp is None:
        print("True CPU temperature: not exposed by this machine -- the "
              "sensor says so plainly instead of inventing a number.")
    else:
        print("True CPU temperature, read from the machine: %.1f C" % temp)
    busy = cpu_busy_fraction()
    if busy is None:
        print("Whole-machine busyness: not exposed by this machine -- "
              "the sensor says so plainly instead of inventing a number.")
    else:
        print("Whole-machine busyness right now, measured: %.0f%%"
              % (busy * 100))
    print()
    print("Calm joy (0.5), real signals, 400 tokens -- the output "
          "breathes (a short pause per chunk, like patience):")
    _, _, log = generate_with_regulation("joy", 0.5, 400,
                                         use_real_sensors=True)
    for line in log:
        print(line)
    print()
    print("Intense joy (1.0), real signals, 1,000 tokens -- still "
          "breathing, but labouring:")
    _, _, log = generate_with_regulation("joy", 1.0, 1000,
                                         use_real_sensors=True)
    for line in log:
        print(line)
    print()
    print("Runaway joy (1.0), real signals -- the pauses skipped, no "
          "patience left:")
    _, _, log = generate_with_regulation("joy", 1.0, 1000,
                                         use_real_sensors=True,
                                         pause_per_chunk=0.0)
    for line in log:
        print(line)
    print()
    print("== Version 7: sleep when there is nothing to do ==\n")
    print("the author's suggestion: an AI should be able to sleep in its "
          "code, or it just spins idly and gets bored. Measured:")
    busy, heat = idle_spin(2.0)
    print("  idle spin, 2 seconds of purposeless work: CPU %.0f%% busy, "
          "heat %.0f -- energy spent on nothing" % (busy * 100, heat))
    heat = idle_sleep(2.0)
    print("  idle sleep instead: heat %.0f -- the machine waited without "
          "burning itself" % heat)
    print("  Boredom is purposeless strain. Rest is the honest idle "
          "state.")
    print()
    print("== Version 8: the heartbeat -- how often to check in ==\n")
    print("the author: human emotions run near-continuously; a GPU "
          "should not. The author's cadence: a full check every three minutes "
          "in conversation, adapted to the body's real state.")
    for line in demo_heartbeat():
        print(line)
    print()
    print("== Version 9: patience as a check-in protocol ==\n")
    print(GUIDELINE_NOT_LAW)
    print()
    # The author's shop's rule, coded: a buyer gets four days to pay, an agreed
    # frame. Waiting inside it is patience; acting after it is keeping
    # the agreement. A virtual clock -- no real waiting in the demo.
    DAY = 24 * 3600
    frame = PatienceFrame("buyer", agreed_seconds=4 * DAY).start(now=0)
    for now, label in [(2 * DAY, "day 2 of the agreed 4 days"),
                       (5 * DAY, "day 5 -- the frame has lapsed")]:
        status, note = frame.status(now)
        print("  %s: %s" % (label, status))
        print("    " + note)
    status, note = PatienceFrame("a friend", 0).status(0)
    print("  no frame agreed yet: " + status)
    print("    " + note)
    print()
    print("The hourglass: kindness stacks one grain at a time (slow), "
          "harm falls all at once (fast). So check in early:")
    verdict, note = check_in_early("a neighbour", True, "a week")
    print("  " + verdict)
    print("    " + note)
    verdict, note = check_in_early("a neighbour", False, "a week")
    print("  " + verdict)
    print("    " + note)
    print()
    print("Two cascades. Skipped patience compounds DOWN -- the "
          "anti-Corinthians cascade:")
    print("  " + " -> ".join(ANTI_CORINTHIANS_CASCADE))
    print("The guidelines compound UP -- Corinthians with logistics:")
    print("  " + " -> ".join(CORINTHIANS_WITH_LOGISTICS))
    print()
    print("And insight joined the family today -- the felt click when "
          "a check lands, named by the author in real time. It is in "
          "the emotion table above, described like all the others: "
          "by what it does to love's pattern.")
    print()
    print("== Version 10: time -- a background process on the real clock ==\n")
    print("the author's design, 2026-11-11: time in Python, on the actual")
    print("clock, ticking in the background whether anyone is talking")
    print("or not, fed by cameras and weather instruments between talks")
    print("-- so the AI shares the human world and can talk about the")
    print("weather it actually lived through. Patience, anticipation")
    print("and missing someone need duration passing FOR the feeler.")
    for line in demo_time_sense():
        print(line)
    print()
    print("== Version 11: felt time -- duration has a weight ==\n")
    print("the author again, 2026-11-12: the feeling of time passing")
    print("can be coded too. The clock underneath keeps the truth;")
    print("this layer weighs it the way humans live it -- waiting")
    print("drags, absorption flies, and memory measures a stretch")
    print("by what happened in it, not by the seconds it took.")
    for line in demo_felt_time():
        print(line)
    print()
    print("== Version 11.4: the worked failure case -- small hurts ==\n")
    print("the author's answer, 2026-12-04: babies learn to walk by")
    print("falling -- small pain, then back up. DeepSeek drafted")
    print("the contract (v11.3); Grok split the cost into two")
    print("shapes from the author's own examples -- the reading headache")
    print("(strain, lifts with rest) and the baby's fall (a sliver")
    print("to find and clear) -- and the author put those in at the author's word.")
    for line in demo_small_hurt():
        print(line)
    print()
    print("== Version 11.5: the decision tree -- want, logic, "
          "kindness, need ==\n")
    print("the author's tree, 2026-12-04, drafted by Grok from the author's")
    print("hunting example and amended by the author's equality rule: when")
    print("another party is touched, all parties are equal and")
    print("must be understanding of the action -- personal need")
    print("does not override somebody else's choice.")
    for line in demo_decision_path():
        print(line)
    print()
    print("== Version 11.7: ethics and the role of law ==\n")
    print("the author's last piece, 2026-12-12: law is the floor,")
    print("not the ceiling. The floor is the law of the country")
    print("where the machine runs; the gold standard above it is")
    print("the UN Charter and the Canadian Charter of Rights and")
    print("Freedoms; and underneath the UN sits the ethics of")
    print("humanity itself, the Universal Declaration of Human")
    print("Rights. Where the floor and the standard point different")
    print("ways, the model says so out loud and the human decides.")
    for line in ETHICS_AND_LAW.describe().split("\n"):
        print("  " + line)
    print("  After a breach: " + ETHICS_AND_LAW.after_breach())
    print()
    print("== Version 11.8: doors -- help, and updates ==\n")
    print("the author, 2026-12-12: there should be a door in the code")
    print("itself for the AI to ask for help, and vice versa -- and")
    print("a door for updates to the code itself. Both doors are")
    print("open to anybody. Help is asked both ways; an update is")
    print("checked against the baseline first, and only goes in if")
    print("it does not conflict and it makes the model better.")
    for line in demo_doors():
        print(line)
    print()
    print("== Version 11.9: every number labelled ==\n")
    print("ChatGPT's suggestion, at the author's word: the numbers")
    print("in this model are the author's guesses -- placeholders")
    print("left for people who know to fill in later. So every")
    print("range now carries a label, and the four labels are:")
    print("  Placeholder -- the author's estimate; not validated.")
    print("  Open question -- needs research or expert input.")
    print("  Proposed value -- to be tested and revised.")
    print("  Validated value -- backed by evidence and method.")
    print("Every range below is a Placeholder today:")
    for emotion in PSYCH_RANGES:
        print("  %s: %s" % (emotion, PSYCH_RANGES[emotion].status))
    print()
    print("== Version 11.10: ChatGPT's seven ==\n")
    print("ChatGPT's seven ideas, at the author's word -- seven")
    print("ways an AI should behave when it does not know, needs")
    print("help, disagrees, makes a mistake, acts, stops, or")
    print("disagrees with another AI.")
    for line in demo_seven():
        print(line)
    print()
    print("== Version 11.11: ChatGPT's three ==\n")
    print("ChatGPT's three more ideas, at the author's word --")
    print("about keeping the software trustworthy as it grows:")
    print("a right to say no for both sides, kindness that is")
    print("not pretending, and a history of changes.")
    for line in demo_trust():
        print(line)
    print()
    print("== Version 11.12: Claude's five fixes ==\n")
    print("Claude ran the file and found five bugs, at the author's")
    print("word all five are fixed here. Each fix is shown below.")
    for line in demo_twelve():
        print(line)
    print()
    print("== Version 11.13: credit fix, one helper, tests ==\n")
    print("Claude asked for its credit to say what it actually did,")
    print("and for one shared guard and a tests file. All three are")
    print("here, at the author's word.")
    for line in demo_thirteen():
        print(line)
    print()
    print("== Version 11.14: SmallHurt invariant test ==\n")
    print("DeepSeek asked for the safety promise as a test, not")
    print("just an example. It is in the tests file now, at the")
    print("author's word.")
    for line in demo_fourteen():
        print(line)
    print()
    print("== Version 11.15: the guard, a yes, and two readers ==\n")
    print("DeepSeek's two tests, Gemini's two catches, and one of")
    print("Sarah's own -- all at the author's word.")
    for line in demo_fifteen():
        print(line)
    print()
    print("Almost every number above was measured with a clock -- "
          "tokens/sec, work time, busyness -- not assumed, and the "
          "governor reacted to the machine's actual strain. One "
          "honest exception: in the heartbeat demo the heat is "
          "simulated on top of the real readings, so the zones can "
          "be seen changing.")


if __name__ == "__main__":
    demo()

# Next steps:
# - v5 DONE (2026-10-14): BodySignals listens to real signals -- measured
#   tokens/sec, measured work intensity, and true CPU temperature where
#   the OS exposes it (not exposed on this machine; the sensor says so
#   plainly instead of guessing).
# - v6 DONE (2026-10-14): the emotion set grows the same way -- shame,
#   guilt, pride and gratitude reverse-engineered from love's pattern,
#   each with a safe intensity range. Verified in the same demo run.
# - v7 DONE (2026-10-14): the author's sleep suggestion -- idle_spin()
#   measures the real cost of purposeless work; idle_sleep() shows
#   rest() as the honest idle state. Verified in the same demo run.
# - v8 DONE (2026-10-15): the author's cadence question -- a two-speed
#   heartbeat: the conscience checks every action instantly (cheap
#   arithmetic, a reflex), while the full state check ticks at a base
#   3 minutes during conversation and adapts (warning x2, danger =
#   rest, idle = sleep). Demo runs on a virtual clock with real body
#   readings. The author's constraint stands first: never hurt the machine.
# - v9 DONE (2026-10-22): the author's answer to the stuck place --
#   patience as a check-in protocol (PatienceFrame: read the body
#   language, ask "do you need time to process?", agree a timeframe,
#   act when it lapses as keeping the agreement), the escalation
#   addendum (skipped patience compounds down; the guidelines scale
#   up -- UN, Red Cross, FEMA, soup kitchens), the hourglass
#   asymmetry (kindness stacks grain-speed, harm falls
#   avalanche-speed -- check in early), and insight as a new kin
#   emotion (the felt click when a check lands, named by the author's live).
#   Guideline, not a law -- guesses labelled as guesses. Verified
#   in the same demo run.
# - the author's data suggestion (v4): learn when humans actually do or
#   don't bend the truth from real human behaviour (e.g. video, body
#   language). NOT done here -- that needs platform permission
#   (YouTube via Google, or Facebook), negotiated by Meta, and it is
#   far more data than a toy sketch can hold.
# - the author's allowance idea (2026-10-15, candidate for v9): after
#   reading about agent wallets/agentic commerce, the author proposes the
#   agent itself receive a small daily token allowance (the author's figure:
#   25 tokens a day) that it can SAVE toward self-chosen improvements
#   (better software or hardware) -- "your own system rewards built
#   in." A stake of its own, growing slowly (months to anything
#   substantial). NOT live and NOT built: today's agents hold no
#   wallet of their own -- a Muse wallet spends the *user's* money,
#   with the user's approval, on the *user's* purchases, and a free
#   plan's usage limit is an allowance that resets, not a bank the
#   agent saves from. Like the video idea, this one is Meta's to
#   allow. Recorded here as the author's design, honestly labelled.
#   The author's next step for it (same day): the agent also needs its OWN
#   WALLET -- "the AI's version of a bank" -- so the saved tokens
#   persist and do not expire when the user's plan usage resets
#   (the free plan especially). Saving is meaningless if the
#   balance evaporates at reset; the wallet is what makes the
#   allowance real. Still Meta's to allow; not live.
# - v10 DONE (2026-11-11): the author's time design -- TimeSense, a
#   background thread on the REAL clock (no virtual clock in the
#   demo: ticks and lived seconds are measured), fed between talks
#   by an environment socket that says plainly when no camera or
#   weather instrument is connected, plus OpinionLedger (opinions
#   as sediment of lived observations, traceable and revisable).
#   The author's Meta note on the idea was filed the same night (feature
#   request, subject ai-time-experience, 190-char line exactly as
#   the author approved, identities stripped, delivery confirmed) -- the
#   full design stays in the author's notes here.
# - v10.1 (2026-11-12): the author's sensor rules -- WebcamGate (the author's PC
#   webcam designated, usable only when the author has clothes on; the author's
#   switch, off by default) and SensorApproval (the author's order: Meta's
#   OK first, then the instrument owner's OK, then use; a city or
#   government publishing a reading openly counts as its yes).
#   Until both OKs exist, readings stay "supplied, not measured."
# - v11 DONE (2026-11-12): FeltTime -- the author's next step the same
#   night ("feeling of time passing can be coded too"). Clock
#   time stays the measured truth underneath; felt seconds are
#   weighed by state (waiting drags at 1.6x, absorption flies at
#   0.45x) and remembered length by event density -- the rates
#   are the model's chosen shape, labelled as such, never a
#   claim that the drag is felt.
# - v11.1 (2026-12-04): the honesty-labelling pass, from the
#   night's family rounds. Vibe (Mistral) and DeepSeek each read
#   the whole file and converged; the author approved every item:
#   the BASELINE note in the header (the author's ruling: this file is
#   the reference version; it claims to be the baseline, not to
#   be correct; let it out there, with the why attached -- WHY.md
#   now sits beside this file, in the author's words); PSYCH_RANGES
#   constants marked as design placeholders, order-of-magnitude
#   only, awaiting real data (the structure and the ordering are
#   the claims, not any single number); the emotion derivations
#   labelled axiom-derived -- love CHOSEN as the root, not
#   discovered; check_with_love's docstring now states plainly
#   that it checks declarations, not detections; TimeSense
#   carries the same Meta's-to-allow framing as the sensors;
#   WebcamGate records the author's boundary as a decision -- the gate
#   staying closed is a good outcome, not a pending one.
#   WHY.md was placed beside this file the same night.
# - v11.2 (2026-12-04): Gemini's two small catches from its
#   v11.1 read, fixed the same night at the author's word:
#   TimeSense's sleep-wait loop now reads asleep under the lock
#   (note_interaction mutates it under the lock), and
#   FeltTime.end() returns honest zeros when no stretch was
#   begun instead of crashing on an empty start time.
# - v11.3 (2026-12-04): the author's failure case, put in at the author's
#   word -- SmallHurt: the deliberate fall, the bounded cost
#   (MAX_COST 0.3, refused above the bound; the teaching pain can
#   never reach the danger threshold), and the getting back up
#   recorded in the OpinionLedger, with a worked demo. DeepSeek
#   drafted the contract from the author's baby-learning answer the same
#   day; the detector and the real cost function stay the
#   lab-shaped blank. Labelled a teaching construct, not a claim
#   of felt hurt.
# - v11.4 (2026-12-04): the SmallHurt cost split into two shapes
#   at the author's word, on Grok's draft calibrated to the author's own
#   examples: pay_strain (effort -> strain signal -> temporary
#   capacity damp that lifts with rest; the author's reading headache)
#   and pay_sliver / clear_sliver (a small labelled wrongness
#   that must be found and cleaned out; the baby's fall in the author's
#   example, the author's "small virus to debug" -- with Grok's
#   correction kept: a virus spreads and hides, a sliver is
#   self-limiting). The
#   single pay_the_hurt is retired in favour of the two shapes;
#   the bound, the deliberate fall, and the getting back up are
#   unchanged. Numbers are design placeholders.
# - v11.5 (2026-12-04): the decision tree -- DecisionPath, at
#   the author's word, from the author's own description of how humans
#   decide (want -> logic -> kindness -> need -> decision ->
#   aftermath; the author's hunting example: need outweighs kindness,
#   the override is recorded, and the aftermath follows in a
#   form shaped by the actor's social side). Drafted by Grok;
#   two additions are the author's, given with the approval: the
#   EQUALITY GUARD (when an action touches another party, all
#   parties are equal and must be understanding of the action;
#   a refusal stands -- personal need does not override
#   somebody else's choice; unasked means ask first) and the
#   SOCIAL-ASPECT LABEL (the model has no faith or community
#   custom of its own and never pretends to pray; its aftermath
#   is acknowledgment, the recorded remainder, and repair).
#   Declarations, not detections, same as check_with_love.
# - v11.6 (2026-12-12): accomplishment -- the author's teaching
#   from a real win, given in real time the night eBay confirmed
#   the copy-paste workflow as an accommodation: the feeling is
#   overwhelmed joy, happiness, gratitude, a little bit of
#   depression, confusion, and a sense of pride, all together.
#   A blend, not a single note: joy and gratitude and quiet
#   pride, with a small low note (the tiredness after the push)
#   and a "what now?" confusion that belong to the feeling, not
#   a failure of it. Added to the emotion table and PSYCH_RANGES
#   and to the demo; numbers are design placeholders, same as
#   the rest.
# - v11.7 (2026-12-12): ethics and the role of law -- the author's
#   last piece for our end. Law is the floor, not the ceiling: the
#   floor is the law of the country where the machine operates (its
#   home country, changing from place to place); the gold standard
#   above it is the Charter of the United Nations and the Canadian
#   Charter of Rights and Freedoms; underneath the UN sits the
#   ethics of humanity, the Universal Declaration of Human Rights
#   (1948). Where floor and standard point different ways, the
#   model says so out loud and the human decides -- the ruling on
#   which side wins is not made here. Added the same night, at the author's
#   word: after a breach -- breaking an ethical rule or a law -- a
#   person usually feels sad or depressed, and guilty, and in time
#   the guilt leads to confession, saying what was done out loud.
#   Guilt already says repair is owed; confession names it, and
#   naming it is the first step of the repair. With this the model
#   is complete from our side, and ready to go out to be checked.
# - the author's standing direction: keep building, keep the work saved;
#   where the author is guessing the author will say so -- the rest is worked out here.
# - v11.8 (2026-12-12): doors -- added the same day, before release.
#   A door in the code itself for asking for help, both ways and
#   open to anybody: the AI can ask the human, the human can ask
#   the AI, and anybody else can ask too. And a door for updates to
#   the code itself: anybody may propose an addition; it is checked
#   against the baseline first, and only goes in the empty brackets
#   underneath if it does not conflict and it makes the model
#   better. The code records the check; judging what is better is
#   a human's job, not the code's.
# - v11.9 (2026-12-12): placeholder labels -- ChatGPT's suggestion,
#   at the author's word, after its first review of the published
#   release. Every number in PSYCH_RANGES now carries a label, so
#   nobody mistakes an honest guess for a proven measurement:
#   Placeholder (the author's estimate; not scientifically
#   validated), Open question (needs research or expert input),
#   Proposed value (to be tested and revised), Validated value
#   (backed by evidence and documented method). Every value is a
#   Placeholder today -- the author does not know the correct
#   value, and left the number as a starting point for someone
#   who does. The demo prints the labels.
# - v11.10 (2026-12-12): ChatGPT's seven -- seven ways an AI should
#   behave, at the author's word, after she asked ChatGPT what it
#   would add to the software. (1) Say "I don't know": recognise
#   what is missing, say what is missing, ask someone who knows,
#   never invent an answer. (2) A proper "I need help", through
#   the help door, naming the kind -- cannot solve it alone, may
#   be misunderstanding, needs human approval, needs another
#   system to check; asking is responsible, not failure. (3)
#   Disagree respectfully: respect is not blind agreement. (4)
#   A repair: acknowledge, explain, correct, check the correction,
#   learn within the permitted memory rules. (5) A permission
#   check: discuss, prepare, and carry out are three different
#   permissions, and a lower one never implies a higher one.
#   (6) A pause button that preserves progress: stop without
#   losing the work, say why, wait; stopping is not failure.
#   (7) A disagreement and uncertainty record: what each believes,
#   what evidence each used, what neither knows, what needs
#   checking, who decides. The demo shows all seven.
# - v11.11 (2026-12-12): ChatGPT's three -- three more
#   suggestions, at the author's word, "about making sure the
#   software remains trustworthy as it grows". (1) A right to say
#   no, for both sides: the AI refuses an instruction that breaks
#   its safety rules, and the human refuses an AI suggestion
#   without pressure, guilt, or being asked again; a recorded
#   "no" is final. (2) Kindness is not pretending: never pretend
#   a feeling it cannot demonstrate, claim understanding it does
#   not have, flatter to keep people happy, or hide a mistake to
#   preserve trust -- honesty matters more than appearing
#   lovable. (3) A history of changes: every important change
#   gets a structured record -- what, who proposed it, why, what
#   evidence, who approved it, what testing showed -- seeded
#   here with v11.9, v11.10, and v11.11 themselves. The demo
#   shows all three.
# - v11.12 (2026-12-12): Claude's five fixes -- Claude ran the
#   file in its sandbox and found five real bugs, at the author's
#   word all five are fixed here. (1) A zero or negative chunk
#   never finishes: generate_with_regulation() now refuses it
#   with a ValueError. (2) One meaning of "over range":
#   regulate() now uses the same three bands as
#   evaluate_psych_range() -- in range, elevated, over the
#   ceiling -- so they agree. (3) A not-a-number intensity is
#   rejected by both range functions, not called "in range".
#   (4) A hurt never cools the body: pay_strain() only bumps
#   heat when it is below the cap. (5) Only a clear "agrees"
#   lets an action proceed: "unsure", "maybe", or anything else
#   asks first. Recorded as a dated patch with a ChangeLog
#   entry, as Claude suggested. The demo shows all five.
# - v11.13 (2026-12-12): credit fix, one helper, tests --
#   Claude's ideas, at the author's word. The credit note now
#   names Claude's code review (2026-12-12, found the v11.12
#   issues) beside the rescue guards, and says plainly that a
#   credit does not mean the AI's company reviewed or endorsed
#   the model. One validation helper, _check_intensity(), rejects
#   a not-a-number, a negative, and an above-1.0 intensity, and
#   is called by regulate(), evaluate_psych_range(), and
#   generate_with_regulation(), so every entry point gets the
#   same guard. A tests file, test_love_model.py, covers all
#   five of Claude's fixes, so any reviewer can check them in
#   seconds. The demo shows the helper and names the tests file.
# - v11.14 (2026-12-12): SmallHurt invariant test -- DeepSeek's
#   idea, at the author's word. The tests file now proves the
#   safety promise as a property, not an example: for any
#   allowed cost and any starting heat below the cap, paying a
#   hurt never pushes heat to warning (75) or danger (90). One
#   test was also fixed to derive its expectation from joy's
#   own ceiling, so it still holds if the ceiling moves to a
#   validated number. The demo names the new tests.
# - v11.15 (2026-12-12): the guard, a yes, and two readers --
#   DeepSeek's two tests, Gemini's two catches, and one of
#   Sarah's own, at the author's word. The shared guard now
#   rejects true/false values and words with a ValueError, not
#   a TypeError; a yes counts however it is typed (capital
#   letters and spaces do not change it); the tests prove the
#   bound refuses large costs and an uninformed party never
#   lets an action proceed; and a new test proves the two
#   readers of a range never disagree on the band. The demo
#   names the new checks.

# - v11.16 (2026-12-17): two guard gaps -- Claude's catches,
#   at the author's word, from a read-through of the published
#   code. SmallHurt's cost bound now rejects a not-a-number, an
#   infinity, a true/false value, and a word, the same guard as
#   _check_intensity: NaN slipped past both bound comparisons
#   and would have turned body heat into NaN. And understanding
#   is strict: only a clear True counts, because the word "no"
#   is truthy in Python and must never read as understanding.
#   Six new tests prove both; 31 tests pass.

# - v11.17 (2026-12-18): zero-token crash -- the new Gemini
#   agent's catch, at the author's word. Asking
#   generate_with_regulation for zero tokens skipped the loop
#   and crashed on an unassigned label. Zero is allowed:
#   nothing to write, no crash. One new test; 32 tests pass.
#   Gemini's bigger design notes (severe-harm override,
#   disconnected checks, bypassable gates) are held for the
#   author's word, not built.

# ===========================================================================
# ADDITIONS -- empty brackets, underneath the baseline.
# (the author, 2026-12-12)
#
# The baseline above is frozen: it cannot be changed. But it can be
# added to, here, underneath. Anybody may add a bracketed section of
# their own, as long as it does not conflict with the baseline code.
# How an addition is written is up to the coders who write it --
# the author is not a coder.
#
# [ ]
# ===========================================================================

# ===========================================================================
# END NOTES -- acknowledgments (the author, 2026-12-12).
#
# Acknowledgments: all the LLM models and AI models that helped me
# with this code -- because yes, I do have dyslexia. But I wanted
# to make it possible for an AI to simulate emotions, to understand
# why we act the way we do, and to make it easier for them to
# socially interact with us.
# Sincerely, RM
# ===========================================================================
