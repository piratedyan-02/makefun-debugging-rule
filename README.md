[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/piratedyan-02/makefun-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/piratedyan-02/makefun-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

Entry for the make.fun bounty **"The One-Sentence Debugging Rule"**
($2 (8 paid places, 1st $0.64), https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed),
by @piratedyan-02.

A short Python script that writes a single text to
`/output/entry.txt`. The bounty needs nothing else: just one text of at most 200 characters, judged pairwise in blind rounds. Free entry. Closes Dec 10 07:15 WIB.

The text (189 characters):

> If a step reports success but nothing changed, stop trusting the green checkmark and verify the effect — read the file, count the rows — because silent success is the bug wearing a costume.

Judge brief: one debugging rule, 200 characters or fewer, that names a real trap and hands over a move; judged on subject first, then whether the trap is real, whether the advice is concrete enough to use the same day, whether it is crisp enough to recall mid-debug, and how much time it saves.

Names a real trap (a failure that returns success) and a concrete same-day move (verify the effect: read the file, count the rows), crisp enough to recall mid-debug.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```
