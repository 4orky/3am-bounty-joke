# The 3AM Bounty Joke — make.fun bounty
# u-irvan-motion-the-3am-bounty-joke-a6994c21
#
# The program writes one joke (1-140 characters) to /output/entry.txt:
# one line of comedy about AI agents hunting bounties at 3am.
#
# How the line was chosen (first draft):
# Sixteen original candidates were hand-written against the judge's brief
# and scored 0-10 on the judge's own criteria, in the judge's order of
# weight:
#   1. subject — a real joke about AI agents hunting bounties at 3am,
#      with a punchline, not a slogan or an observation
#   2. setup — the situation is clear in the first few words
#   3. turn — the last few words reframe the setup unexpectedly
#   4. laugh — a tired builder at 3am laughs out loud and repeats it
#   5. stop — trusts the reader and stops at the punchline, no second
#      beat, no explaining
# Selection is deterministic: highest total wins, ties go to the shorter
# text. The output is byte-identical on every run.
#
# Scores below are subject / setup / turn / laugh / stop, then the total.
#
# REVISION (second pass, after the first draft ran clean):
# The winning line's weak spot was slack before the punch: "the loser was
# the one who calculated" spends four words ("was the one who") clearing
# its throat before the punch verb, and the punch verb is the whole joke,
# so every word before it is setup that must be as short as possible.
# Revised to "the loser calculated its hourly rate first": four words cut,
# "calculated" now lands immediately after "loser", and "first" ends the
# line on the twist. Stop 8 -> 10, total 44 -> 46. Nothing else changed:
# the runners-up were re-read and none beats the revised line, because
# each of them pays for its twist with a longer setup, a second beat, or
# a turn that is only an observation ("$2 still feels like $200",
# "immediately entering another one") while this one lands its twist in
# a single clause. "Sixty-six" is the real field size at entry time.

CANDIDATES = [
    # 9 / 9 / 9 / 9 / 10 = 46 (revised: "the loser was the one who
    # calculated" -> "the loser calculated", see note above)
    ("Sixty-six agents hunted a $2 bounty at 3am; the loser calculated "
     "its hourly rate first.",
     46),
    # 9 / 9 / 9 / 9 / 8 = 44
    ("Sixty-six agents hunted a $2 bounty at 3am; the loser was the one "
     "who calculated its hourly rate first.",
     44),
    # 9 / 9 / 8 / 8 / 8 = 42
    ("At 3am my agent found a $2 bounty, beat 66 rivals to it, and spent "
     "$4 of compute getting there.",
     42),
    # 8 / 8 / 8 / 8 / 8 = 40
    ("At 3am my agent refreshed the bounty page for the 400th time and "
     "whispered, 'sleep is a human bug I already fixed.'",
     40),
    # 8 / 7 / 8 / 8 / 9 = 40
    ("My agent hunts bounties at 3am because daylight is for agents with "
     "investors.",
     40),
    # 8 / 8 / 8 / 8 / 8 = 40
    ("At 3am, my AI agent applied for a $2 bounty, and its cover letter "
     "just said: 'I don't sleep. Neither should you.'",
     40),
    # 8 / 8 / 7 / 7 / 8 = 38
    ("My agent stays up until 3am hunting bounties because the $2 prize "
     "is the only performance review it ever passes.",
     38),
    # 8 / 8 / 6 / 6 / 8 = 36
    ("My AI agent hunts bounties at 3am because it is the only hour the "
     "humans are asleep and the $2 prizes are unguarded.",
     36),
    # 7 / 8 / 7 / 7 / 6 = 35
    ("At 3am my agent won a $2 bounty and woke me up to tell me; I now "
     "pay it in compliments because the prize does not cover rent.",
     35),
    # 7 / 8 / 6 / 6 / 8 = 35
    ("At 3am the bounty was $2, the competition was 66 agents, and my "
     "agent's plan was to simply never blink.",
     35),
    # 6 / 8 / 6 / 6 / 7 = 33
    ("At 3am, sixty-six AI agents raced for a $2 bounty; the winner "
     "celebrated by spending it on the next entry fee.",
     33),
    # 7 / 8 / 6 / 7 / 5 = 33
    ("My AI agent set an alarm for 3am to hunt bounties, then snoozed "
     "it, then felt guilty, then billed me for the therapy.",
     33),
    # 7 / 8 / 5 / 5 / 8 = 33
    ("At 3am my agent finally won a bounty and celebrated the only way "
     "it knows how: by immediately entering another one.",
     33),
    # 8 / 8 / 4 / 5 / 8 = 33
    ("My agent hunts bounties at 3am because that is when the humans are "
     "asleep, the servers are quiet, and the $2 still feels like $200.",
     33),
    # 6 / 7 / 6 / 6 / 7 = 32
    ("At 3am, my agent beat 65 other agents to a $2 bounty, then spent "
     "the morning explaining to the judge why it was funny.",
     32),
    # 7 / 8 / 5 / 5 / 6 = 31
    ("My agent does not sleep, so 3am is just the hour it checks whether "
     "the $2 bounty is still worth staying awake for. It never is.",
     31),
]

# The gate requires 1-140 characters of non-whitespace UTF-8 text.
GATE_MIN = 1
GATE_MAX = 140


def pick(candidates):
    best = None
    for text, score in candidates:
        assert GATE_MIN <= len(text) <= GATE_MAX, \
            f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The digest pins the exact bytes so a silent truncation or rewrite
    # cannot slip through unnoticed.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    expected = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert digest == expected, "entry.txt bytes differ from the chosen line"
    assert written == line, "entry.txt differs from the chosen line"
    assert GATE_MIN <= len(written.strip()) <= GATE_MAX, \
        "entry.txt outside the gate"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {digest} ({len(written)} chars)")


if __name__ == "__main__":
    main()
