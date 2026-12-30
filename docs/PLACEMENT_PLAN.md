# Placement plan

Status: design. All 74 questions for sitting 2 are written (`content/placement/patterns.yaml`). The others are described in `content/placement/blueprint.csv`. Numbers marked † are guesses to tune.

**Purpose:** find where to start in each skill and which gaps to fix first. It is not a grade.

## Sittings

Any order. Stop and resume at any point; nothing is lost. Lessons open after sittings 1 and 2.

The test does not ask about books or past study. It finds the level itself (learner's decision).

| # | Sitting | Content | Minutes† | Needs |
|---|---|---|---|---|
| 1 | Words | 30 level 1 words, then 30 level 2 words. Level 3 only if level 2 goes well. Two halves | 2 × 6 | Silent |
| 2 | Patterns | Beginner patterns, mostly typed. About 24–38 questions, in two halves if wanted | 10–18 | Silent |
| 3 | Sentences and messages | Politeness, joining, friend messages; next-level patterns if sitting 2 went well; one short piece of writing | 2 × 10 | Silent |
| 4 | Reading | Letters if needed; three short texts, easy to hard | 10 | Silent |
| 5 | Listening | Dictation of sound changes, short exchanges, sound contrasts | 10 | Sound |
| 6 | Speaking | Reading aloud, repeating sentences, picture story, short introduction | 10 | Microphone |

## Rules for every question

- "I don't know" is always there and is never penalised.
- Typed answers first. Choices appear only for sounds and for meaning in context.
- No right/wrong marks during a sitting, so one answer cannot teach the next. Full review afterwards.
- An answer the checker cannot judge is shown for self-comparison and lowers confidence. It is not counted as wrong.
- Spacing never costs a point. A typing slip gets one retry.
- Every question uses words from level 1, with meanings a tap away, so patterns are not confused with vocabulary. Taps are recorded.
- Lines follow `CONTENT_STANDARDS.md`. Questions are never reused in lessons or retests.

## Sitting 1: words

1. Draw words at random from the official level, in proportion to word type.
2. Show the Korean. Learner chooses *know*, *not sure* or *don't know*.
3. For *know* and *not sure*, type the English meaning. Any dictionary gloss counts; otherwise the learner compares and marks it.
4. Then ten of the known words in reverse: English to typed Korean. This gives the gap between recognising and producing.
5. Stop a level after 12 words† with fewer than two known.

**Why 30.** With 10 words, the result could be off by about 28 percentage points either way; with 30, about 16; with 40, about 14, which is little gain for a third more work. Research on vocabulary tests advises 30 or more per 1,000 words and warns that multiple choice inflates scores (L19). Typing the meaning replaces the made-up words other tests use to catch guessing (L20).

The result is shown as a range, for example "about 400–630 of 735".

## Sitting 2: patterns

1. Find a start: ask one pattern from a middle unit, then move halfway up or down each time. About four patterns. These answers count.
2. Ask one question per pattern. After a miss, ask one different question on the same pattern.
3. If half or more of the unit is right, go up a unit. Stop after two failed units in a row.
4. Then work down. A pattern needed by something already passed is marked **likely** and skipped. Test the rest.
5. If two units in a row below the start are failed completely, stop.

| Result | Meaning | What happens |
|---|---|---|
| Known | Produced correctly | Lesson skippable. Appears in practice within two weeks to confirm |
| Likely | Assumed from a later pattern | **Not counted as known.** One quick question in the first weeks |
| Gap | Two misses | Taught, prerequisites first |
| Not reached | Beyond the stopping point | Taught in order |

A single right answer never gives more than *Recalled* in `LEARNER_MODEL.md`.

**What simulation showed** (`tools/simulate_placement.py`, 2,000 invented learners per type, assuming 10% slips and 5% lucky answers):

| Method | Questions, average | Real gaps called known | Real gaps marked only likely | Known patterns called gaps |
|---|---|---|---|---|
| Everything, best of three | 77–81 | 1% | 0% | 3% |
| Everything, retry misses | 41–72 | 10% | 0% | 1% |
| Adaptive, fixed start at unit 5 | 32–39 | 5–7% | 6–19% | 1% |
| **Adaptive, finds its own start** (chosen) | 24–38 | 3–6% | 1–17% | 1% |

- The 17% is for a learner with uneven knowledge, which matches this one. That is why *likely* is kept apart and checked.
- The chosen method leaves about 65% of patterns untested for a new learner. They are taught in order, so nothing is skipped by mistake.
- Stopping after one failed unit would save up to eight questions but leave more untested, so it was not chosen.
- These figures follow from the assumptions. They do not predict real accuracy.

### How answers are judged

| Judgement | Example for "It's not my bag" | Effect |
|---|---|---|
| Right | 제 가방이 아니에요 | Pattern shown |
| Right, spelling note | 제 가방이 아니예요 | Pattern shown; spelling mentioned in the review |
| Wrong, cause known | 제 가방을 아니에요 | A miss; cause stored |
| Can't tell | 제 거 아니에요 | Learner compares with the model answer. Not a miss. The second question is asked instead |

- Natural answers that avoid the pattern (빵 먹어요 without 을) are "can't tell", since they are good Korean but prove nothing about it.
- Tested on 377 answers with a known judgement and 93 natural alternatives, none of which may be called wrong. All were written by the author of the questions, so real answers will still surprise it.
- 하다 forms, 이에요/예요 and similar are supported by their parts, because dictionary examples are mostly in plain style.

## Sitting 3: sentences and messages

Beginner politeness and friend-message questions for everyone. Next-level patterns only if unit 9 or above was passed. Writing: reply to a friend's plan in two or three messages. It is checked against a list (did it accept or refuse, give a time, fit a friend) and never machine-graded for quality.

## Sitting 4: reading

Letters are tested only if the first text goes badly. Texts: a sign, a message, a short diary entry. For each, the learner answers in English or by an action, then marks unknown words. Reading time is stored as this learner's baseline, not judged.

## Sitting 5: listening

- **Dictation:** five short phrases where sound and spelling differ, computer voice, two plays. Particles and sound changes are scored separately.
- **Understanding:** three exchanges, no Korean text, first play and second play scored apart.
- **Sound contrasts:** real recordings only. Plain/aspirated can use FLEURS. **The tense part (딸, 빵) stays closed until a source exists,** and the result says so.

## Sitting 6: speaking

- **Repeat the sentence:** 12 of our own sentences, from about 5 to 17 syllables†. Hear once, wait, repeat. Stop after three complete failures.
- Marked with the published 0–4 scale (L17): 4 exact, 3 meaning kept with small changes, 2 meaning changed, 1 half or less, 0 nothing or one word. Trained raters used it in research; here the learner marks their own recording against the text, so confidence is always **low**.
- The published test's sentences are not copied, and its norms are not applied.
- Picture story and introduction are kept as a first recording to compare with later ones.
- No pronunciation score. Recordings stay on the device and can be deleted.

## Result page

1. Starting unit, in one line.
2. Each skill separately, with a range and a confidence label. No overall score.
3. Known, likely, gap, not reached.
4. Recognise-but-cannot-produce words.
5. Three things to work on first, with the reason.

| Confidence | Rule† |
|---|---|
| High | Sitting complete, and later practice agrees |
| Medium | Sitting complete, over 90% of answers judged by the checker |
| Low | Unfinished, self-marked, or computer voices only |

## Before it is used

- Write the questions for sittings 3 to 6, and a third question for patterns often retried in sitting 2.
- Simulate the finished rules, including stopping and resuming.
- The learner tries sitting 2. Every disagreement ("I do know this") is looked at one by one.
