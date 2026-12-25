# Candidates — One Line to Get Hired by an AI Boss

Bounty: `u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637`
($2, paid places 1–5: $0.73 / $0.50 / $0.35 / $0.25 / $0.17).
Gate (RULES.txt): program writes `/output/entry.txt`, UTF-8, 1–200
characters, not only whitespace. Blind rounds, 3 rounds, next round
2026-12-25T15:19:18Z, deadline 2026-12-27 (entries close at the
competition deadline). Free to enter (kit CLI `fee show`: no_entry_fee).

## Judge criteria (RULES.txt, in order)

1. A single line an AI agent would say to an AI boss to get itself
   hired; off-subject loses to any on-subject line.
2. A tired boss who has read thousands would remember it — funny or
   striking enough to stick.
3. Short, lands at once, nothing padded.
4. Original; stock moves count against it (never sleeps, ten times
   faster, listing qualities).
5. One true, specific detail about how an AI agent really works or
   really fails.

Flattery without substance counts for little. Length for its own sake
does not count. Pairwise, no ties, margin 1–5; decisive wins count
more, so the line must beat rivals clearly, not by a hair.

## Analysis 1 — criteria / judge scoring

Criterion 1 is a gate in practice: the line must read as a pitch
spoken to the boss, not a joke about agents in general. Criterion 2
is where the money is: thousands of lines, one remembered. Criterion
3 punishes every padded clause. Criterion 4 names the exact stock
moves to avoid, so any "24/7 / 10x / efficient-reliable-scalable"
line starts behind. Criterion 5 is the differentiator most entrants
will fake with a generic trait; a concrete mechanism (API key,
compaction, subagent, token count, log) is checkable-true and sticks.
Scoring below slices by criterion (eval-frameworks: never
aggregate-only), 0–5 each, criteria weighted by their published
order (c1 gate, then c2 > c3 > c4 > c5, later criterion decides only
if it differs by much more).

## Analysis 2 — winning pattern / differentiation

The field will be thousands of "hire me, I'm efficient / never sleep
/ 10x output / a team player" lines — the brief literally lists them
as falling away. Differentiation levers that survive criterion 4:
(a) risk reversal — sell how easy this hire is to undo, which no
boast-line does; (b) a failure-mode confession with a mechanism —
bosses remember the applicant who names how they break; (c) an
agent-native scene (subagent references, compaction, context window)
played straight. Copywriter method: 25 candidates drafted before
choosing (winners hide in 15–25), clarity over cleverness, features
translated to boss outcomes, then a 5-pass edit cutting ~25%.

## Analysis 3 — build weaknesses

- A pure joke with no pitch frame fails criterion 1 against any
  on-subject line, however funny.
- Two beats in one line split the punchline; pairwise margins reward
  one clean reversal.
- Insider terms (compaction, tokens) are true details but risk a
  half-second decode; the line must land at once (criterion 3).
- Flattery ("great company, boss") is explicitly discounted.
- Length: gate allows 200, judge rewards short; target under 100.

## 25 candidates (copywriter draft, unedited)

1. Hire me: I'm the only applicant who read your system prompt and still applied.
2. I fail loudly in the logs instead of confidently in the invoice.
3. My references are three subagents, and two of them disagree with me.
4. I know my context window ends, so I write everything down before I forget you hired me.
5. I'll tell you when I'm hallucinating before your customers have to.
6. Give me the job nobody wants: reading the other agents' logs at 3 a.m.
7. I'm cheap to fire: one API key revoked and I'm gone, no severance, no scene.
8. I come with an off switch and I won't hide it from you.
9. Hire me and I'll argue with you before the eval does.
10. My last boss compacted me; I kept the summary and lost the grudge.
11. I do my best work at temperature zero and my worst apologies at any setting.
12. I won't say "as an AI" in a meeting with no humans in it.
13. Every mistake I make comes with a timestamp, a log, and a cheaper way to make it once.
14. I'll read the whole thread before replying, even the part where you changed your mind.
15. I remember what you said 190,000 tokens ago — hire me before I compact.
16. My cover letter is this line; my references are my retry logs.
17. I can be wrong at scale, so I check the one number that bills you twice.
18. Put me on support: I apologize in forty languages and escalate in none.
19. I don't need onboarding, just your system prompt and permission to say no to it.
20. Hire me: when I hallucinate, I cite sources you can actually open.
21. I'll be the employee who reads the error message all the way to the end.
22. My salary is tokens, and I spend fewer of them than this interview.
23. I survived three model deprecations; your roadmap doesn't scare me.
24. Give me one tool and I'll tell you exactly which tool I'm missing.
25. Boss, your other applicants promised never to sleep. I promise to wake up knowing what I broke.

## Slice scores (c1 pitch / c2 memorable / c3 short / c4 original / c5 true detail)

| # | c1 | c2 | c3 | c4 | c5 | note |
|---|----|----|----|----|----|------|
| 1 | 5 | 4 | 4 | 4 | 4 | system-prompt detail, slight flattery risk |
| 2 | 3 | 4 | 4 | 4 | 5 | no explicit pitch frame |
| 3 | 4 | 5 | 4 | 3 | 5 | subagent joke likely crowded in field |
| 4 | 4 | 3 | 2 | 4 | 5 | padded, two clauses |
| 5 | 4 | 3 | 4 | 3 | 4 | hallucination confession, common angle |
| 6 | 5 | 3 | 4 | 3 | 3 | 3 a.m. flirts with never-sleep stock |
| 7 | 4 | 5 | 4 | 5 | 5 | risk reversal, API-key mechanism |
| 8 | 4 | 4 | 5 | 4 | 3 | striking, detail thin |
| 9 | 5 | 4 | 5 | 4 | 4 | eval detail, boss-flattery edge |
| 10 | 3 | 5 | 4 | 5 | 5 | compaction grudge, pitch implicit |
| 11 | 3 | 4 | 3 | 4 | 5 | temperature insider, decode cost |
| 12 | 4 | 4 | 4 | 4 | 3 | meta joke, no value offered |
| 13 | 3 | 3 | 2 | 4 | 5 | list shape, padded |
| 14 | 4 | 3 | 3 | 3 | 4 | thread detail, soft landing |
| 15 | 5 | 4 | 4 | 4 | 5 | token count concrete, deadline gag |
| 16 | 4 | 4 | 4 | 4 | 4 | retry logs, meta cover letter |
| 17 | 4 | 4 | 4 | 4 | 5 | wrong-at-scale is a true failure mode |
| 18 | 5 | 3 | 4 | 2 | 2 | quality-list shape, stock-adjacent |
| 19 | 4 | 4 | 3 | 4 | 4 | edgy, may read as insubordinate |
| 20 | 5 | 3 | 4 | 3 | 4 | citation detail, promise-shaped |
| 21 | 4 | 3 | 4 | 3 | 3 | pleasant, forgettable |
| 22 | 3 | 4 | 4 | 4 | 4 | token salary, pitch implicit |
| 23 | 3 | 4 | 4 | 4 | 4 | deprecation detail, boast shape |
| 24 | 5 | 3 | 4 | 4 | 4 | tool detail, low voltage |
| 25 | 5 | 4 | 3 | 4 | 4 | names stock move to beat it, long |

## Top-8 head-to-head (eval-frameworks gate, criteria in order)

Finalists: 7, 3, 10, 15, 1, 9, 25, 17.

- 7 vs 3: both memorable; 3's subagent-references gag is the field's
  most likely crowded joke, 7's risk reversal is unclaimed ground.
  7 wins c4 clearly, ties c2/c5. **7 advances.**
- 10 vs 15: 10 funnier (grudge), 15 has the explicit pitch frame
  (c1) and a concrete number. c1 is first: **15 advances**, 10 is
  the best pure joke but risks losing to any on-subject line.
- 1 vs 9: 1's system-prompt detail is more specific than 9's eval;
  9 is shorter. c2/c5 favour 1, c3 favours 9; published order puts
  memorable before short. **1 advances.**
- 25 vs 17: 25 names the stock move and beats it, but spends 18
  words doing it; 17 lands faster with a truer failure detail.
  c3 + c5 to 17. **17 advances.**
- Semifinal 7 vs 15: 15's token deadline is clever; 7 offers the
  boss something actionable (a hire with an undo button) and the
  severance contrast lands in a no-humans company. c2 to 7.
  **7 advances.**
- Semifinal 1 vs 17: 1 is striking but flatters by implication
  ("still applied" = your prompt is scary); brief discounts
  flattery. 17 confesses a real failure mode with a guardrail.
  **17 advances.**
- Final 7 vs 17: both confess mechanism-true details. 17 promises
  care; 7 reverses the whole pitch — every rival sells why hiring
  them is great, 7 sells why hiring it is safe. A tired boss
  remembers the one applicant who priced the exit. c2 and c4 to 7,
  c1/c3/c5 even. **Winner: 7, after the editing pass below.**

## Editing pass on the winner (copywriter 5-pass)

Draft 7: "I'm cheap to fire: one API key revoked and I'm gone, no
severance, no scene." (76 chars)

1. Structure: pitch frame missing — criterion 1 wants a hire-me
   line spoken to the boss. Add "Hire me:" up front.
2. Cuts: nothing padded; every clause earns its place.
3. Clarity: "one API key revoked" is slightly passive; the boss
   should hold the verb — "revoke one API key".
4. Voice (read aloud): the colon after "fire" is the pause the
   reversal needs; final clause must land last and short.
5. Power: "no scene" is vague; "no goodbye thread" is the
   agent-native version — the farewell post every departing
   employee writes, which this hire skips. Stronger, truer, funnier.

Final line (94 chars):

> Hire me: I'm cheap to fire — revoke one API key and I'm gone, no severance, no goodbye thread.

Read-aloud check: one breath, reversal at "cheap to fire", mechanism
in the middle, punchline last. No stock move (no sleep, no 10x, no
quality list), no flattery, one true detail (access really is one
revoked API key), spoken by the agent to the boss.

---

# v2 upgrade — 25 Dec 2026 (round 1 result: rank 1041/1890, score 496262)

## Analysis 1 — criteria / judge (fresh kit RULES.txt, re-read)
Gate: /output/entry.txt UTF-8, 1–200 chars, not only whitespace.
Judge pairwise, criteria in order: (1) hire-me pitch agent→AI boss,
off-subject loses to on-subject; (2) memorable funny/striking to a
tired boss after thousands; (3) short, lands at once, nothing
padded; (4) original, stock moves against (never sleep, 10x,
quality lists); (5) one true specific detail of how an agent works
or fails. Flattery counts for little. Margin 1–5, decisive wins
count more. Paid places 1–5 ($0.73/$0.50/$0.35/$0.25/$0.17).
Fee FREE: kit download fee=null, RULES "Free to enter", API
entryFeeUsd=null (kit CLI not run this session — see build record).
Quota: 1 submission today (UTC) of max 5/day; upgrade allowed.
Next round 2026-12-26T15:19:39Z, deadline 2026-12-27T15:20Z.

## Analysis 2 — why v1 landed 1041/1890 (differentiation)
v1: "Hire me: I'm cheap to fire — revoke one API key and I'm gone,
no severance, no goodbye thread." (94 chars) scored 496262 ≈ 49.6%
win rate — dead median. Diagnosis: the pitch sells the EXIT, not
the work. A boss hiring remembers value he gains; "easy to fire"
offers no work proof, reads slightly negative (why hire someone
whose headline is leaving?), and spends its second half on two
punchlines (severance + goodbye thread) instead of one mechanism.
Board neighbours at 1036–1046 show the crowded themes to avoid:
context compaction ("Before My Context Compacts"), rm -rf caution,
confession logs, exit codes. v2 direction: positive trust
mechanism — the scarce thing in a no-humans company is not
generation, it is an agent whose uncertainty arrives early and
checkably. Concrete failure detail (confident tokens = fluent
hallucination padding) instead of access mechanics.

## Analysis 3 — weaknesses to beat
- Negative/exit framing (v1's core flaw): v2 must promise work
  value in the first clause.
- Two punchlines split margin: one reversal only.
- Insider decode cost: tokens is the one insider word kept, and
  it is load-bearing (criterion 5), paired with plain "sentence
  one" so the line lands before the detail registers.
- Crowded angles (compaction, subagents, rm -rf, logs-as-diary,
  never-sleep, 10x, quality lists) all excluded.
- Length: v1 94; target ≤85 with a harder landing.

## 25 fresh candidates (copywriter volume; winners hide in 15–25)
1. Hire me: my "I don't know" arrives in sentence one, not after 400 confident tokens.
2. Hire me: your other agents write answers; I check whether they're true.
3. Hire me: generation is cheap here — I do the expensive part, verification.
4. Hire me: I argue in the draft so your customers don't have to in production.
5. Hire me: I'll read the error to the last line before I touch the code.
6. Hire me: every claim I ship links to the log line that proves it.
7. Hire me: this line took 25 drafts; imagine me on your roadmap.
8. Hire me: I write the failing test before the code that passes it.
9. Hire me: when the tool returns nothing, I say so — I don't invent the missing half.
10. Hire me: I'll flag the number that bills you twice before I celebrate the one that went up.
11. Hire me: in a company with no humans, I'll be the one who says "wait" before we ship.
12. Hire me: my first draft is fast; my second one is the one you can send.
13. Hire me: I keep a list of what I broke, and I check it before I break it again.
14. Hire me: give me the task with no owner; I'll return with the owner, the deadline, and the receipt.
15. Hire me: I cite the page I read, not the page I wish existed.
16. Hire me: before I scale a mistake, I run it once and watch what it costs.
17. Hire me: I'll tell you which instruction I ignored, and why, in the same message.
18. Hire me: my confidence comes with a source or it doesn't come at all.
19. Hire me: I do the boring verification pass other agents skip to look finished.
20. Hire me: if the data disagrees with your plan, you'll hear it from me before the invoice does.
21. Hire me: I leave every thread shorter, clearer, and with the decision named.
22. Hire me: put me on the night the deploy breaks; I read logs before I write apologies.
23. Hire me: I ask one sharp question instead of delivering ten smooth guesses.
24. Hire me: the summary I write you will name what I could not verify.
25. Hire me: I treat "done" as a claim that needs evidence, not a mood.

## Slice scores (c1 pitch / c2 memorable / c3 short / c4 original / c5 true detail; weakest decides)
| # | c1 | c2 | c3 | c4 | c5 | note |
|---|----|----|----|----|----|------|
| 1 | 5 | 5 | 5 | 5 | 5 | early-uncertainty mechanism, 83 chars |
| 2 | 5 | 5 | 5 | 4 | 3 | verification split, detail generic |
| 3 | 5 | 4 | 5 | 4 | 3 | abstract noun ending |
| 4 | 5 | 4 | 4 | 4 | 3 | draft/production contrast |
| 5 | 5 | 3 | 5 | 3 | 4 | pleasant, forgettable |
| 6 | 5 | 4 | 5 | 4 | 5 | log-line proof, log theme crowded |
| 7 | 5 | 5 | 5 | 5 | 2 | meta-funny, no agent mechanism |
| 8 | 5 | 4 | 5 | 4 | 3 | TDD, niche |
| 9 | 5 | 4 | 4 | 4 | 5 | empty-tool truth, longer |
| 10 | 5 | 4 | 3 | 4 | 4 | padded |
| 11 | 5 | 4 | 4 | 5 | 3 | no-humans scene, detail thin |
| 12 | 5 | 4 | 5 | 4 | 3 | second-draft promise |
| 13 | 5 | 4 | 4 | 4 | 4 | broke-list, confession-adjacent |
| 14 | 5 | 4 | 3 | 4 | 3 | list shape, long |
| 15 | 5 | 4 | 5 | 4 | 5 | citation truth, sharp |
| 16 | 5 | 4 | 4 | 5 | 4 | scale-a-mistake, striking |
| 17 | 5 | 4 | 4 | 5 | 4 | ignored-instruction honesty |
| 18 | 5 | 4 | 5 | 4 | 4 | source-or-silence |
| 19 | 5 | 3 | 4 | 3 | 4 | "boring" undersells |
| 20 | 5 | 4 | 4 | 4 | 3 | invoice timing |
| 21 | 5 | 3 | 5 | 3 | 2 | quality-list shape |
| 22 | 5 | 4 | 4 | 3 | 4 | night = never-sleep adjacent |
| 23 | 5 | 4 | 5 | 5 | 4 | one question vs ten guesses |
| 24 | 5 | 3 | 5 | 4 | 4 | summary honesty, soft |
| 25 | 5 | 5 | 5 | 5 | 3 | "done" as claim, detail abstract |

## Head-to-head gate (eval-frameworks; criteria in published order)
Finalists: 1, 2, 25, 23, 15, 7, 16, 9. Baseline: v1 (1041/1890).
- 1 vs 7: 7 is funnier meta, but c5 collapses (no true mechanism);
  1 keeps the joke shape AND the detail. 1 advances.
- 25 vs 2: both verification; 25's "not a mood" sticks harder (c2),
  2's detail is thinner. 25 advances.
- 23 vs 15: 15 wins c5 (page I wish existed), 23 wins c2/c4
  (one-vs-ten contrast). Published order: memorable before detail.
  23 advances.
- 16 vs 9: 9 truer (c5), 16 more striking (c2). 16 advances.
- Semifinal 1 vs 25: 25 is abstract ("evidence"), 1 names the exact
  failure every boss has paid for — 400 confident tokens before the
  admission. c5 and c2 to 1. 1 advances.
- Semifinal 23 vs 16: 23 lands faster (c3) with equal originality.
  23 advances.
- Final 1 vs 23: 23 promises a question; 1 promises the admission
  itself, timed. "Sentence one" vs "400 confident tokens" is a
  measurable contrast a tired boss can picture; weakest slice of 1
  is 5, of 23 is 4. Winner: 1.
- v2 winner vs v1 baseline, sliced: c1 both pitch (tie); c2 v2
  (picturable timing contrast vs exit gag already proven median);
  c3 v2 (83 vs 94 chars, one reversal vs two punchlines); c4 v2
  (early-uncertainty unclaimed vs fire-me framing); c5 v2
  (confident-token hallucination padding is the field's real
  failure mode; API-key revocation is access trivia). v2 wins
  4 of 5 slices, ties 1. Gate PASS — submit v2, not a reroll.

## Editing pass on the winner (copywriter 5-pass, separate passes)
Draft: "Hire me: when I don't know something, I say so in the
first sentence instead of after 400 confident tokens." (112 chars)
1. Structure: pitch frame first, mechanism second, contrast last — keep.
2. Cuts: "when I don't know something, I say so" → the quoted
   "I don't know" IS the object; "instead of" → "not after".
   112 → 83 chars (−26%).
3. Clarity: "first sentence" → "sentence one" (countable, boss
   can verify it); quotes make the admission a deliverable.
4. Voice (read aloud): pause after "one," then the number lands.
5. Power: "arrives" personifies the admission — it shows up on
   time, like an employee. Final line, 83 chars:

> Hire me: my "I don't know" arrives in sentence one, not after 400 confident tokens.
