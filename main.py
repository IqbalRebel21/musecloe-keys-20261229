#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse.

The keys speak for themselves: one sentence, first-person plural,
aimed at the owner standing at the door. A setup and a bite are
not enough to win a pairwise heat -- the line needs a second turn
after the bite, a concrete everyday detail that exposes the
owner's habits or shame, and a personal punch as the very last
word, not an object noun trailing off.

Candidates are scored in the judge's published order -- comic
voice, concrete everyday specificity, a joke landing in one
line, a fresh angle -- then played head-to-head, mirroring the
pairwise judging. Stock excuses (a day off, a strike, tired of
your pocket) are kept out of the field entirely: hundreds of
entries will already be saying them.

Deterministic, standard library only. Writes exactly one
sentence (1-200 characters, line end counted) to entry.txt.
"""

import os
import sys

# (line, voice, detail, landing, fresh) -- each 0..10, judged by
# hand against the brief, flaws first.
CANDIDATES = [
    # The rehearsed traffic lie: the keys have heard the excuse
    # practised in the mirror before the owner has even left, so
    # staying inside makes the lie true. Specific scene, quoted
    # words, 'liar' catches him. Flaw: 'make you honest' explains
    # the mechanism a little, and the mirror is a second location
    # competing with the door.
    ("We heard you rehearsing 'sorry, traffic was awful' to the "
     "bathroom mirror before you'd even left, so we stayed "
     "inside to make you honest for once, liar.",
     9, 10, 9, 8),
    # Remembered only when it is too late: the door clicking shut
    # is the exact moment every owner remembers the keys, and the
    # second turn says that is also how he treats his mother's
    # birthday -- remembered only when she calls. 'Son' is the
    # most personal final word in the field: the keys stop being
    # objects and become the disappointed family. One scene, one
    # habit, one wince, and the excuse is stated outright.
    ("You only remember us when the door clicks shut, the same "
     "way you remember your mother's birthday only when she "
     "calls, so tonight we stayed in, son.",
     9, 10, 10, 9),
    # The spare at the neighbour's: a real arrangement ('for
    # emergencies') turned against him by the 2 a.m. karaoke
    # knock. Vivid and fresh, but the final word is a label
    # ('embarrassment'), not a name he answers to, and the
    # neighbour steals focus from the keys' own grievance.
    ("You gave our spare to the neighbor 'for emergencies,' "
     "then knocked on her door at 2 a.m. smelling of karaoke, "
     "so tonight we stayed in to spare her, embarrassment.",
     8, 10, 7, 9),
    # The chipped bowl by the door, shared with dead batteries
    # and foreign coins: lovely everyday detail, but the keys
    # sound merely neglected, and 'forgotten' ends on their
    # feelings instead of his shame.
    ("For six years you've dropped us in the chipped bowl with "
     "dead batteries and foreign coins, so tonight we stayed "
     "in and let you feel forgotten, Dad.",
     8, 10, 8, 7),
    # Yesterday's jeans: the pocket-pat order (phone, wallet,
    # dignity, keys last) is instantly recognisable. Flaw: the
    # keys never actually chose anything -- they are just where
    # he left them, so the excuse reads as an accident report.
    ("We are still in yesterday's jeans because you check your "
     "phone, wallet, and dignity before us, in that order, "
     "every single morning, genius.",
     7, 9, 8, 8),
    # Jingled at the cat like a toy, then hidden in the coat he
    # swore he would dry-clean: two good details, but they are
    # two separate grievances in one breath and 'monster' is a
    # stock insult anyone could say.
    ("You jingle us at the cat like a toy every night, then "
     "wonder why we hid in the coat you swore you'd dry-clean, "
     "monster.",
     8, 9, 7, 8),
    # 'Just popping out for five minutes' that ends at midnight:
    # the quoted promise is strong, but smelling of someone
    # else's cooking hints at an affair the line never commits
    # to, so 'cheat' accuses more than the scene proves.
    ("You say 'just popping out for five minutes' and come "
     "home at midnight smelling of someone else's cooking, so "
     "tonight we popped out first, cheat.",
     8, 9, 8, 7),
    # The spare under the mat waiting six years for one heroic
    # moment: a sweet premise, but the keys are being noble on
    # someone else's behalf, and noble is not funny -- the
    # grievance evaporates.
    ("We stayed inside because the spare under the mat has "
     "waited six years for one heroic moment, and we refuse "
     "to steal it from him, coward.",
     7, 9, 7, 9),
    # 'Make yourselves at home' while hiding the good snacks:
    # the hypocrisy is real and 'host' is a neat title to end
    # on, but the keys have no stake in the snacks -- they are
    # narrating his character, not excusing themselves.
    ("We locked ourselves in because you tell guests 'make "
     "yourselves at home' and then hide the good snacks "
     "before they arrive, host.",
     7, 9, 8, 8),
    # Blamed for growing legs every time he loses them, so
    # tonight they used the legs: a clean reversal with a
    # quoted phrase, but 'grew legs' is a familiar idiom and
    # the demand for an apology softens the landing.
    ("Every time you lose us you tell everyone we 'grew legs,' "
     "so tonight we used them, and we are not coming back "
     "until you apologize, Dad.",
     8, 8, 8, 7),
    # The car key in its leather fob versus the house keys
    # riding against loose change: jealousy between keys is a
    # fresh angle, but 'favorite-picker' is a clunky coinage
    # and the sentence spends its words on the fob, not him.
    ("The car key gets a leather fob and a warm pocket while "
     "we ride against loose change, so tonight the house keys "
     "stayed home, favorite-picker.",
     7, 9, 6, 9),
    # Apologising to the door before apologising to the keys:
    # the pocket-pat and the blame are true to life, but the
    # second turn never exposes anything worse than rudeness,
    # so 'traitor' lands heavier than the scene earns.
    ("We stayed in because you pat your pockets, blame the "
     "door, and apologize to it before you ever apologize to "
     "us, traitor.",
     8, 9, 7, 7),
]

# Polish round: wordings of the winning premise -- remembered
# only when it is too late, like his mother's birthday --
# re-judged flaws-first against each other and the strongest
# runner-up. What every wording must keep: the door clicking
# shut (the exact second he remembers), the second turn that
# exposes the same habit aimed at his mother, the refusal
# stated outright, and one personal word after it with nothing
# following. What kills wordings: the keys losing their agency,
# the mother turning sentimental, or a second punch competing
# with the final word.
POLISH = [
    # CONTROL, the traffic-mirror runner-up: quoted lie and a
    # pictured scene, but 'make you honest' explains itself and
    # 'liar' is an insult any object could throw. The winner
    # must beat it on the final word alone.
    ("We heard you rehearsing 'sorry, traffic was awful' to the "
     "bathroom mirror before you'd even left, so we stayed "
     "inside to make you honest for once, liar.",
     9, 10, 9, 8),
    # The candidate-round wording. 'The same way' spells out the
    # comparison the reader has already made, and 'only when she
    # calls' repeats 'only' -- two small sags before the punch.
    ("You only remember us when the door clicks shut, the same "
     "way you remember your mother's birthday only when she "
     "calls, so tonight we stayed in, son.",
     9, 10, 10, 9),
    # Dropping 'the same way' for a bare 'like' tightens the
    # hinge, but 'remembered her birthday' in the past tense
    # makes it one forgotten year instead of a lifelong habit.
    ("You only remember us when the door clicks shut, like you "
     "remembered your mother's birthday when she called, so "
     "tonight we stayed in, son.",
     9, 9, 10, 9),
    # Fronting the refusal gives the keys the first word, but
    # then the sentence ends explaining the mother, and 'son'
    # arrives as a tag on an explanation instead of the blow.
    ("We stayed in tonight because you only remember us when "
     "the door clicks shut, like your mother's birthday when "
     "she calls, son.",
     8, 10, 9, 9),
    # 'Every year' gives the habit its history and 'waited for
    # her call' is sadder -- too sad: the wince tips into pity
    # for the mother and the comedy leaks out before 'son'.
    ("You only remember us when the door clicks shut, like "
     "your mother's birthday every year when she calls to "
     "remind you, so tonight we stayed in, son.",
     8, 10, 9, 9),
    # Ending on 'call her' turns the punch into an instruction;
    # the keys become his conscience giving homework, and the
    # personal blow of being named is traded for a to-do.
    ("You only remember us when the door clicks shut, like "
     "your mother's birthday until she calls, so tonight we "
     "stayed in -- call her.",
     8, 10, 8, 9),
    # THE FINAL. 'Like' carries the comparison without spelling
    # it out, the present tense keeps both habits alive and
    # recurring, and 'until she calls' is the whole shame in
    # three words: he does not forget, he waits to be reminded.
    # The refusal is stated plain -- 'we stayed in' -- and then
    # one word names what he is. Against the mirror line it
    # needs no quoted lie and no mechanism; against every other
    # wording here it is the only one where the second turn
    # hurts more than the first and nothing follows the hurt.
    ("You only remember us when the door clicks shut, like "
     "your mother's birthday until she calls, so tonight we "
     "stayed in, son.",
     10, 10, 10, 9),
]

# Judge order: voice and the landing decide first, detail next,
# freshness breaks close calls -- mirroring the brief, where a
# later criterion only overturns an earlier one if it differs
# by much more.
WEIGHTS = (0.30, 0.25, 0.30, 0.15)


def score(entry):
    return sum(w * s for w, s in zip(WEIGHTS, entry[1:]))


def tournament(entries, label):
    """Round-robin pairwise play; returns entries best-first."""
    wins = {id(e): 0.0 for e in entries}
    for i, a in enumerate(entries):
        for b in entries[i + 1:]:
            diff = score(a) - score(b)
            if diff > 0:
                wins[id(a)] += 1
            elif diff < 0:
                wins[id(b)] += 1
            else:
                wins[id(a)] += 0.5
                wins[id(b)] += 0.5
    ranked = sorted(entries, key=lambda e: (wins[id(e)], score(e)),
                    reverse=True)
    print(f"--- {label} ---", file=sys.stderr)
    for e in ranked:
        print(f"{wins[id(e)]:5.1f} wins  {score(e):.2f}  {e[0]}",
              file=sys.stderr)
    return ranked


def gate(line):
    """The hard gate, plus the judge's subject rules.

    One sentence, 1-200 characters with the line end counted;
    spoken by the keys themselves (first person) at their owner
    (second person); and no stock excuse.
    """
    assert line.strip(), "empty entry"
    assert "\n" not in line, "more than one line"
    assert len(line) + 1 <= 200, f"too long: {len(line) + 1} with line end"
    # Exactly one sentence: one terminal mark, at the very end.
    assert line[-1] in ".!?", "no sentence ending"
    body = line[:-1]
    for mark in ".!?":
        assert mark not in body, f"extra sentence mark {mark!r}"
    words = {w.strip(".,;:!?\"'").lower() for w in line.split()}
    assert words & {"i", "i'm", "i've", "we", "us", "our"}, "no key voice"
    assert words & {"you", "you're", "your", "you've"}, "not aimed at owner"
    lowered = line.lower()
    for stock in ("day off", "strike", "union", "tired of your pocket"):
        assert stock not in lowered, f"stock excuse: {stock}"
    return line


def main():
    finalists = tournament(CANDIDATES, "candidates")
    print(f"\nwinning premise: {finalists[0][0]}\n", file=sys.stderr)

    polished = tournament(POLISH, "polish")
    line = gate(polished[0][0])

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"\nwrote {path}: {len(line)} chars + line end = "
          f"{len(line) + 1} of 200, {len(line.split())} words",
          file=sys.stderr)


if __name__ == "__main__":
    main()
