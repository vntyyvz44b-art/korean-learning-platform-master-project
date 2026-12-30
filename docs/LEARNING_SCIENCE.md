# Learning science: what the evidence supports, and what we build from it

Source IDs refer to `SOURCES.md`. Several were read directly; the rest are abstracts or excerpts, so treat effect sizes as approximate.

## The findings that shape the product

| Finding | Confidence | Consequence for the design |
|---|---|---|
| Practice is largely skill-specific (L6) | Fairly high | Every item is tracked separately for reading, listening, speaking and writing. Reading a word well never raises its listening score. |
| Spacing improves retention, and longer gaps help delayed recall. Equal and expanding gaps do equally well (L1) | High | Spaced review for words and patterns, with success measured at delay rather than in the session |
| Spacing helps when retrieval succeeds (L18) | Moderate | Target roughly 85–90% recall, not maximum difficulty |
| Explicit teaching is efficient, but the tests used favour explicit knowledge (L5) | High on the first part, contested on the second | Explain grammar clearly, then require timed, meaning-focused use before calling it learned |
| Blocked, then mixed practice (L6) | Moderate | New pattern: short blocked set, then interleaved with its confusable neighbours |
| Prompting the learner to self-correct beats handing over the correction (L9) | High | Feedback ladder: signal the error, locate it, give the rule, then the answer |
| Ear training works and lasts for months (L2). Gains level off near 400 minutes. Extra voices did not help lower-level learners. | High | A sound strand of short sessions, about 5–6 hours in total, then stop. Begin with 2–4 voices and add up to six later. |
| Ear training transfers weakly to *saying* new words; explaining how the sound is made helps (L3) | Moderate | Pronunciation needs its own practice, with a short articulation explanation |
| Pronunciation teaching helps monitored speech; spontaneous speech is unclear (L13) | High | Teach features that affect being understood, and test them in free speech separately |
| Reading comfort needs high known-word coverage; listening tolerates a little less (L7) | Moderate; English data | Recommend texts by the learner's own known words. Recalibrate thresholds for Korean. |
| Extensive reading has a modest positive effect (L8) | Moderate | Include it as steady volume, with no compulsory quizzes |
| Korean captions help listening (L15) | Moderate | Korean transcript before English translation; support fades |
| Dialogue systems help speaking, about g = 0.6; goal-oriented ones with sound and visuals do best (L11) | Moderate; mostly not generative AI | Conversation practice has a goal (buy it, fix it, arrange it), not open small talk. Scripted versions come first. |
| Task-based teaching helps, by a disputed amount (L12) | Contested | Tasks close each unit; they do not replace teaching |
| Shadowing helps rhythm and fluency, not reliably single sounds (L10) | Weak to moderate | Offer it for rhythm. Do not use it to fix ㄱ/ㄲ/ㅋ. |
| Games help, about d = 0.5, and **entertainment games beat educational ones** (L14) | Moderate | Korean World must be a game worth playing, with Korean as the way to act. Also suggest playing a favourite commercial game set to Korean. |
| Self-study software loses most users (L16) | Moderate | Short valid sessions, painless returns, no debt |

## Positions on contested theories

- **Input only ("just watch, don't speak").** Rejected as a complete method. Dreaming Spanish advises roughly 600 silent hours according to a reviewer, and no controlled outcome data for it turned up. Large amounts of understandable input remain essential.
- **Output from day one.** Accepted in low-pressure form: chunks and short sentences.
- **Learning styles.** Not used (C).
- **One threshold for mastery.** Rejected. See `LEARNER_MODEL.md`.
- **Translation is harmful.** Rejected. Useful for diagnosis and quick meaning checks, and faded because it practises the wrong skill for conversation.

## "Thinking in Korean"

No evidence was found that thinking exercises have a special effect. The best-supported explanation is that thinking in a language is what fast, direct access feels like. So it becomes a **property of exercises** (picture or situation in, Korean out, time pressure, no English shown) available from the first weeks, rather than a separate mode with special claims. Self-talk and daily narration stay as optional practice, labelled as a reasonable idea and not a proven one.

## Scheduling: a correction to the usual story

"FSRS is the best algorithm" is repeated everywhere. The benchmark's own table (T1, about 350 million evaluated reviews) is more modest:

| Method | Log loss (lower is better) |
|---|---|
| Moving average of recent results, no tuning | 0.3369 |
| FSRS-7, recency-weighted | 0.3370 |
| FSRS-7 | 0.3401 |
| FSRS-6, tuned per user | 0.3460 |
| FSRS-7, default settings | 0.3620 |
| User's constant average | 0.3945 |

- FSRS ranks better on telling hard items from easy ones (AUC 0.703 for FSRS-6 and 0.722 for FSRS-7 recency, against 0.700 for the moving average). FSRS-6's margin there is tiny.
- The moving average as described uses recent success, not elapsed time, so it cannot itself choose an interval.
- Better prediction in this benchmark is not evidence of more Korean learned. The data are self-graded Anki reviews.

**Conclusion:** use FSRS because it is open, maintained and sets intervals sensibly. Do not market it or over-engineer it. What is reviewed, and in which skill, matters more.

## Principles we adopt

1. Meaning first, then form, then speed, then mixing, then transfer.
2. No skill gets credit for another skill's evidence.
3. New language is met in sound as well as text whenever audio is possible.
4. Every pattern ends in something the learner says or writes for a reason.
5. Feedback asks before it tells.
6. Assessment uses sentences the learner has not seen.
7. Support (English, slow audio, transcripts, hints) is always available, always recorded, and gradually withdrawn.
