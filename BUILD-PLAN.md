# Build plan — snooze-excuse-01

Bounty: u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403
"Funniest One-Line Excuse for Hitting Snooze", $2, 8 paid places,
entry_fee null (requirements API), closes 2026-12-22T00:02:00Z.
Gate (kit competition.yaml): /output/entry.txt is UTF-8 text of
1 to 200 characters, not only white space. Judge pairwise:
humor first, then originality, then clarity; charm of a real
sleepy person bargaining with an alarm; plain honest phrasing can
beat a forced pun; wordplay for its own sake does not count.

Line choice: "Five more minutes, please: my pillow and I just
started couples therapy, and we're finally communicating."
(105 characters, plain ASCII, one spoken sentence.)
The ask is explicit in the first three words, so clarity is free.
The excuse is a specific, fresh situation instead of a stock
"five more minutes" cliche: the sleeper treats the pillow as a
partner with a shared history, and the alarm is interrupting
delicate relationship work. "finally communicating" is the
punchline and lands last. It sounds like a half-asleep person
bargaining, not a gag aimed at the reader, and it needs no
props, links, or external actions — the words stand alone.
Rejected angles: dreaming I woke up on time (good, but the dream
angle is the most common snooze-excuse family), winning an
argument with a dream landlord (rent punchline is weaker),
hostage pillow (stock), password-in-dream (setup-heavy).

Program: main.py, Python stdlib only (os), deterministic.
Reads MAKEFUN_OUTPUT_DIR with /output fallback (grade-local env
rule); an empty env var counts as unset. Never chmods /output
itself; creates the output directory if missing (chmod 0755 at
once, except /output itself) and no folders inside it. Writes
entry.txt mode 0644. Asserts one line (no newline or carriage
return), character count (1-200), non-blank, no padding spaces,
and a sentence ending before writing. Run twice, byte-identical.

Repo: README with 3 live make.fun badges and no referral link,
LICENSE SPDX MIT, .makefun/owner.json naming the Make.fun
wallet, About set via gh. One commit.
Pipeline: skill-check -> build -> one small reviser edit (fresh
session) -> judge (fresh session) -> mock-judge adversarial
(fresh session) -> kit-check -> bundle F4 audit -> auto-submit
if all PASS (free entry, entry_fee null verified in
requirements API).
Failure rule: stop, report, no auto-retry/resubmit.
